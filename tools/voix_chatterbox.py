"""Voix Chatterbox d'un épisode : lit episodes/<id>/script.json, écrit episodes/<id>/voix.mp3.

Origine : ~/shorts-voix-test/scripts/gen_final.py + safe_gen.py, qui ont produit la voix de l'ép. 3 EN
v4/v5 (lancés par run_v4.sh / run_v5.sh avec .venv-chatterbox, PYTORCH_ENABLE_MPS_FALLBACK=1).
Voix figée = lettre B du test à l'aveugle n°4 :
  - Chatterbox Turbo (MIT), voix féminine intégrée par défaut (conds.pt), pas de clip de référence ;
  - réglages « posés » : temperature=0.5, top_p=0.85, graine torch 7 ;
  - génération phrase par phrase ; chaque phrase est transcrite par faster-whisper et régénérée
    (4 essais max) si un mot manque (score < 0.95) ou si elle est trop longue (> 0.55 s/mot + 1.5 s) ;
  - pauses 400 ms entre phrases, 550 ms entre lignes (une ligne de script.json = un paragraphe) ;
  - traitement ffmpeg : débit atempo=0.92 puis EQ chaude, de-esser, compresseur, loudnorm -14 LUFS,
    44,1 kHz mono, MP3 192 kb/s.
Durée typique sur le MacBook Air (MPS) : ~1 min 40 de génération pour ~60 s de voix sans cache
(100.7 s au test 4, sans contrôle Whisper) ; quelques dizaines de secondes quand des phrases sont en cache.

Variantes (VOIX_VARIANTE), d'après recherche/voix_elocution_pauses.md (23/10) :
  A  réglages de l'ép. 3 décrits ci-dessus (défaut) ;
  B  pauses selon le sens (250 ms entre phrases d'une ligne, 350 ms entre lignes, 400-450 ms après
     une question) et plus de ralentissement (atempo 1.0) ;
  C  B + chaque ligne générée d'un seul tenant (intonation continue), silences internes ramenés à
     300 ms au plus, et 2 candidats valides par ligne dont on garde le plus vivant (variation de hauteur).

Usage : python3 tools/voix_chatterbox.py episodes/<id>
Si le fichier de sortie existe déjà, le script s'arrête sans rien faire (une voix validée n'est jamais écrasée).
Variables d'environnement :
  VOIX_VARIANTE       A, B (défaut, choisie à l'aveugle par h le 23/10) ou C
  VOIX_SORTIE         fichier de sortie (défaut : episodes/<id>/voix.mp3), pour les tests à l'aveugle
  CHATTERBOX_DEVICE   mps (défaut), cpu ou cuda
  CHATTERBOX_CKPT     dossier local du modèle Turbo (défaut : téléchargé/caché par Hugging Face)
  WHISPER_MODEL       modèle faster-whisper du contrôle (défaut : base.en en anglais, base sinon)
  VOIX_CACHE          dossier du cache par phrase (défaut : episodes/<id>/cache_voix, non suivi par git)
"""
import os, re, sys, json, time, difflib, hashlib, subprocess, tempfile
os.environ.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")
import numpy as np, torch, librosa, soundfile as sf
from faster_whisper import WhisperModel
from chatterbox.tts_turbo import ChatterboxTurboTTS

T, P, PS, PP, TEMPO, SEED = 0.5, 0.85, 0.40, 0.55, 0.92, 7
VAR = os.environ.get("VOIX_VARIANTE", "B").upper()
if VAR not in ("A", "B", "C"): sys.exit("VOIX_VARIANTE : A, B ou C")
if VAR != "A": TEMPO = 1.0
MAX_CHARS, MAX_SIL, CANDS = 300, 0.30, (2 if VAR == "C" else 1)

def pause(chunk, last_in_line):
    """Silence après un morceau : fixe en A ; selon le sens en B et C (une question appelle un temps)."""
    if VAR == "A": return PP if last_in_line else PS
    q = chunk.rstrip().endswith("?")
    return (0.45 if q else 0.35) if last_in_line else (0.40 if q else 0.25)
WARM = ("highpass=f=80,equalizer=f=250:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1.5:g=-3.5,equalizer=f=6500:t=q:w=1:g=-1.5,"
        "deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1:LRA=7")
# Mots ignorés au contrôle (nombres écrits que Whisper rend souvent en chiffres) — liste de l'ép. 3 EN
NUM = {"a","hundred","and","thirty","ten","twenty","forty","six","seven","half","eight","quarter","percent","kilometers","per","hour","liters","an","one"}
TAG = re.compile(r"\[[a-z ]+\]")

def _norm(s): return [w for w in re.sub(r"[^a-z ]", " ", TAG.sub(" ", s.lower()).replace("'", "")).split() if w not in NUM]

def score(W, lang, text, wav, sr):
    y = librosa.resample(wav, orig_sr=sr, target_sr=16000)
    hyp = " ".join(s.text for s in W.transcribe(y, language=lang)[0])
    return difflib.SequenceMatcher(None, _norm(text), _norm(hyp)).ratio(), hyp

def sentences(p):
    out = []
    for x in re.split(r"(?<=[.?!])\s+", p):
        if out and len(out[-1].split()) < 4: out[-1] += " " + x
        else: out.append(x)
    return out

def cap_silences(w, sr, maxs=MAX_SIL):
    """Ramène chaque silence interne de plus de maxs secondes à maxs (jamais la parole)."""
    iv = librosa.effects.split(w, top_db=40, frame_length=1024, hop_length=256)
    out = [w[iv[0][0]:iv[0][1]]]
    for (a0, a1), (b0, b1) in zip(iv, iv[1:]):
        out += [w[a1:a1 + min(b0 - a1, int(maxs * sr))], w[b0:b1]]
    return np.concatenate(out)

def liveliness(w, sr):
    """Variation de hauteur (écart type du log de f0 sur les trames voisées) : plus haut = moins monotone."""
    f0 = librosa.yin(w, fmin=70, fmax=400, sr=sr, frame_length=2048)
    rms = librosa.feature.rms(y=w, frame_length=2048, hop_length=512)[0][: len(f0)]
    v = f0[: len(rms)][rms > 0.3 * rms.max()]
    return float(np.std(np.log(v))) if len(v) > 5 else 0.0

def gen_sentence(m, W, lang, s, tries=4):
    nw = len(s.split()); max_d = 0.55 * nw + 1.5; best = None; good = []
    for k in range(tries + CANDS - 1):
        w = m.generate(s, temperature=T, top_p=P).squeeze().cpu().numpy()
        w, _ = librosa.effects.trim(w, top_db=40)
        if VAR == "C": w = cap_silences(w, m.sr)
        d = len(w) / m.sr
        sc, hyp = score(W, lang, s, w, m.sr)
        ok = sc >= 0.95 and d <= max_d
        cand = (ok, sc - (0.5 if d > max_d else 0), w)
        if best is None or cand[:2] > best[:2]: best = cand
        if ok:
            good.append(w)
            if len(good) == CANDS: break
            continue
        print(f"  retry {k+1}: score={sc:.2f} dur={d:.1f}s (max {max_d:.1f}) -> '{hyp.strip()[:70]}'", flush=True)
    if good:
        if len(good) > 1:
            lv = [liveliness(g, m.sr) for g in good]
            print(f"  candidats : variation de hauteur {', '.join(f'{x:.3f}' for x in lv)}", flush=True)
            return good[int(np.argmax(lv))]
        return good[0]
    if VAR == "C" and len(sentences(s)) > 1:
        # Une ligne entière qui ne passe jamais Whisper perd parfois une phrase (ép. 4, 23/10) :
        # on la refait phrase par phrase plutôt que de garder une version incomplète.
        print(f"  ligne refusée, repli phrase par phrase : {s[:60]}", flush=True)
        parts = []
        for x in sentences(s):
            parts += [gen_sentence(m, W, lang, x, tries), np.zeros(int(0.25 * m.sr), dtype=np.float32)]
        return np.concatenate(parts[:-1])
    print(f"  WARNING: meilleure version imparfaite pour: {s[:60]}", flush=True)
    return best[2]

def chunks(p):
    """A et B : phrase par phrase. C : la ligne entière, coupée entre phrases seulement si elle dépasse MAX_CHARS."""
    ss = sentences(p)
    if VAR != "C": return ss
    out = [ss[0]]
    for x in ss[1:]:
        if len(out[-1]) + 1 + len(x) <= MAX_CHARS: out[-1] += " " + x
        else: out.append(x)
    return out

def gen_text(m, W, lang, paras, cache):
    """Chaque phrase est gardée en cache sous un nom dérivé du texte et des réglages,
    donc modifier une phrase ne régénère qu'elle."""
    os.makedirs(cache, exist_ok=True); out = []
    for p in paras:
        ss = chunks(p)
        for si, s in enumerate(ss):
            key = f"{s}|{T}|{P}" + ("|C" if VAR == "C" else "")   # A et B partagent le cache (mêmes phrases)
            f = os.path.join(cache, hashlib.sha1(key.encode()).hexdigest()[:16] + ".wav")
            if os.path.exists(f):
                w = sf.read(f, dtype="float32")[0]; print(f"  cache: {s[:50]}", flush=True)
            else:
                w = gen_sentence(m, W, lang, s); sf.write(f, w, m.sr)
            out += [w, np.zeros(int(pause(s, si == len(ss) - 1) * m.sr), dtype=w.dtype)]
    return np.concatenate(out)

def main():
    if len(sys.argv) != 2: sys.exit("usage : python3 tools/voix_chatterbox.py episodes/<id>")
    ep = sys.argv[1].rstrip("/"); dest = os.environ.get("VOIX_SORTIE") or os.path.join(ep, "voix.mp3")
    if os.path.exists(dest):
        print(f"{dest} existe déjà : rien à faire."); return
    script = json.load(open(os.path.join(ep, "script.json")))
    paras = [l["text"].strip() for l in script["lines"] if l.get("text", "").strip()]
    lang = script.get("lang", "en")
    W = WhisperModel(os.environ.get("WHISPER_MODEL", "base.en" if lang == "en" else "base"), device="cpu", compute_type="int8")
    device = os.environ.get("CHATTERBOX_DEVICE", "mps")
    ckpt = os.environ.get("CHATTERBOX_CKPT")
    m = ChatterboxTurboTTS.from_local(ckpt, device) if ckpt else ChatterboxTurboTTS.from_pretrained(device=device)
    torch.manual_seed(SEED); t = time.time()
    print(f"variante {VAR} : atempo {TEMPO}, {CANDS} candidat(s) par morceau -> {dest}", flush=True)
    with tempfile.TemporaryDirectory(dir=ep) as tmp:
        raw, mp3 = os.path.join(tmp, "raw.wav"), os.path.join(tmp, "voix.mp3")
        sf.write(raw, gen_text(m, W, lang, paras, os.environ.get("VOIX_CACHE", os.path.join(ep, "cache_voix"))), m.sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", f"atempo={TEMPO}," + WARM,
                        "-ar", "44100", "-ac", "1", "-b:a", "192k", mp3], check=True)
        os.replace(mp3, dest)
    print("DONE_FINAL", round(time.time() - t, 1), "s ->", dest)

if __name__ == "__main__":
    main()
