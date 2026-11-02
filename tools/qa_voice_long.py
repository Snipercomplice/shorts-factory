#!/usr/bin/env python3
"""Contrôle de la voix d'une vidéo longue (chaîne FR) : appelé par `qa_voice.py --long` et `qa_voice.py --mots-a-risque`.
  python3 tools/qa_voice.py --long episodes_fr/<id>            # Whisper FR sur voix.mp3 : mots, nombres, silences, coutures
  python3 tools/qa_voice.py --mots-a-risque episodes_fr/<id>   # extrait d'écoute des mots à risque pour h (~30 s)

--long (checkpoints 3.3, 3.4, 3.6, 3.7 ; code 1 s'il y a une ALERTE) :
  3.4 transcription Whisper `small` multilingue (openai-whisper, MIT ; WHISPER_MODEL pour un autre) de la voix
      assemblée, comparée mot à mot au texte validé, nombres ramenés en chiffres des deux côtés : ≥ 97 % des mots
      retrouvés, et 0 écart sur un nombre, un sigle ou un nom propre (liste des écarts avec l'instant, à écouter) ;
  3.6 aucun silence > 2,2 s hors changement de chapitre ; aucun silence < 1,2 s à un changement de chapitre ;
  3.3 bruits : aucun passage fort et plat comme un bruit blanc (audio_lib.bruits : clic, bloc de fichier lu comme du
      son, saturation ; 2/11/2026, gemini-3.8-flash-tts renvoie un WAV avec un bloc C2PA) ;
  3.3 coutures : F0 médiane de chaque morceau à ≤ 1 demi-ton de la médiane de l'épisode (voix_morceaux.json) ;
  3.7 monotonie : plage de hauteur p10-p90 ≥ 3 demi-tons par chapitre ; les 3 profils (récit, explication,
      révélation) présents.
  Écrit `qa_voix.json` (transcription horodatée, écarts) : srt_long.py et le calage s'en servent.
--mots-a-risque (3.5, B4) : chaque occurrence d'un sigle, d'un nombre, d'une unité ou d'un mot du dictionnaire de
  prononciation est découpée dans la voix (± 0,4 s) et mise bout à bout avec un bip : h écoute un seul fichier
  (`/mnt/project-files/voix/<id>/mots_a_risque.mp3`, liste dans `mots_a_risque.txt`) et répond « ok » ou la liste
  des fautes ; chaque faute devient une entrée de prononciation.json."""
import difflib
import json
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio_lib as A
import long_lib as L
import nombres_fr as N

COUVERTURE_MIN = 0.97
SIL_MAX, SIL_CHAP_MIN = 2.2, 1.2
F0_TOL, PLAGE_MIN = 1.0, 3.0


def norm_tokens(text):
    """Texte → jetons comparables : minuscules, sans ponctuation, nombres en chiffres, % collé."""
    t = N.en_chiffres(text.replace("’", "'"))
    t = t.lower().replace(" ", "").replace("\xa0", " ")
    t = re.sub(r"(\d)\s+(\d{3})\b", r"\1\2", t)
    t = re.sub(r"(\d) ?%", r"\1%", t)
    t = re.sub(r"[^\w%'\- ]", " ", t)
    out = []
    for w in t.split():
        out += [x for x in re.split(r"[-']", w) if x]
    return out


def phon(t):
    """Clé phonétique grossière d'un jeton français : deux homophones (pot/peau, il chauffe/ils chauffent,
    rouler/roulez) ont la même clé. Whisper ne peut pas les distinguer à l'oreille ; sans cette clé, 3 des 4 écarts
    de la 1re vraie voix (2/11/2026) étaient des fautes d'orthographe de Whisper, pas de la voix. Les nombres et
    sigles restent tels quels (comparés exactement)."""
    if re.search(r"\d", t):
        return t
    import unicodedata
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")
    t = re.sub(r"(eaux|eau|aux|au)", "o", t)
    t = t.replace("ph", "f").replace("qu", "k")
    t = re.sub(r"(.)\1+", r"\1", t)
    t = re.sub(r"(er|ez|ai|ais|ait|aient)$", "E", t)
    if len(t) > 4:
        t = re.sub(r"ent$", "", t)
    t = re.sub(r"[stxzdp]+$", "", t) if len(t) > 1 else t
    t = re.sub(r"(?<=.)e$", "", t)
    return t.replace("E", "e") or t


def transcribe(path, lang="fr"):
    """Mots horodatés [{w, start, end}]. QA_TRANSCRIPTION=fichier.json réutilise une transcription faite ailleurs
    (Mac : faster-whisper, même format), sans retélécharger de modèle."""
    if os.environ.get("QA_TRANSCRIPTION"):
        return json.load(open(os.environ["QA_TRANSCRIPTION"], encoding="utf-8"))
    import whisper
    m = whisper.load_model(os.environ.get("WHISPER_MODEL", "small"), device="cpu")
    r = m.transcribe(path, language=lang, word_timestamps=True, fp16=False, condition_on_previous_text=False)
    return [{"w": w["word"].strip(), "start": round(w["start"], 2), "end": round(w["end"], 2)} for s in r["segments"] for w in s.get("words", [])]


def risky(word_orig, rep):
    w = word_orig.strip(".,;:!?«»\"()")
    return bool(re.fullmatch(r"[A-ZÉ]{2,}\d*", w)) or w in rep or bool(re.search(r"\d", N.en_chiffres(w)))


def check(ep_dir):
    s = L.load(ep_dir)
    voice = os.path.join(ep_dir, "voix.mp3")
    if not os.path.exists(voice):
        raise SystemExit("voix.mp3 absent : voix_gemini.py --long d'abord")
    alerts, warns = [], []

    def say(level, num, msg):
        print(f"  {level:<9} {num:<4} {msg}")
        (alerts if level == "ALERTE" else warns if level == "ATTENTION" else []).append(msg)

    import voix_long
    rep = voix_long.prononciation(ep_dir)
    ph = L.phrases(s)
    print(f"\n{s['id']} : contrôle de la voix (Whisper {os.environ.get('WHISPER_MODEL', 'small')}, français)")
    # ---- 3.3 bis bruits : clic, bloc de fichier lu comme du son (C2PA de Gemini, 2/11/2026), saturation
    sig = A.read(voice, 24000)
    br = A.bruits(sig, 24000)
    if br:
        say("ALERTE", "3.3", f"{len(br)} bruit(s) dans la voix : " + ", ".join(f"{L.mmss(a)} ({d:.2f} s)" for a, d in br))
    else:
        say("ok", "3.3", "aucun clic ni bruit dans la voix")
    hw = transcribe(voice)
    # ---- 3.4 mots
    ref_tok, ref_src = [], []
    for p in ph:
        for w in p["dit"].split():
            for t in norm_tokens(w):
                ref_tok.append(t)
                ref_src.append((p["key"], w))
    hyp_tok, hyp_idx = [], []
    for i, w in enumerate(hw):
        for t in norm_tokens(w["w"]):
            hyp_tok.append(t)
            hyp_idx.append(i)
    sm = difflib.SequenceMatcher(a=[phon(t) for t in ref_tok], b=[phon(t) for t in hyp_tok], autojunk=False)
    found = sum(b.size for b in sm.get_matching_blocks())
    cov = found / max(1, len(ref_tok))
    ecarts = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        dit = " ".join(dict.fromkeys(ref_src[k][1] for k in range(i1, i2)))
        entendu = " ".join(hyp_tok[j1:j2])
        at = hw[hyp_idx[j1]]["start"] if j1 < len(hyp_idx) else (hw[hyp_idx[j1 - 1]]["end"] if j1 else 0)
        key = ref_src[i1][0] if i1 < len(ref_src) else ref_src[-1][0]
        grave = any(risky(ref_src[k][1], rep) or (ref_src[k][1][:1].isupper() and k > 0 and not ref_src[k - 1][1].endswith((".", "?", "!")))
                    for k in range(i1, i2))
        ecarts.append({"phrase": key, "a": round(at, 2), "dit": dit, "entendu": entendu, "grave": grave})
    if cov < COUVERTURE_MIN:
        say("ALERTE", "3.4", f"{100 * cov:.1f} % des mots retrouvés (au moins {100 * COUVERTURE_MIN:.0f} %)")
    else:
        say("", "3.4", f"{100 * cov:.1f} % des mots retrouvés")
    for e in ecarts:
        lvl = "ALERTE" if e["grave"] else "ATTENTION"
        say(lvl, "3.4", f"{L.mmss(e['a'])} ({e['a']:.1f} s) {e['phrase']} : dit « {e['dit']} », entendu « {e['entendu']} »"
            + (" : nombre, sigle ou nom propre, à écouter puis régénérer" if e["grave"] else ""))
    # ---- 3.6 silences
    x = A.read(voice)
    sr = 24000
    mor_p = os.path.join(ep_dir, "voix_morceaux.json")
    mor = json.load(open(mor_p, encoding="utf-8"))["morceaux"] if os.path.exists(mor_p) else []
    chap_gaps = [(mor[i - 1]["fin"], mor[i]["debut"]) for i in range(1, len(mor)) if mor[i]["chapitre"] != mor[i - 1]["chapitre"]]
    total = len(x) / sr
    for a, d in A.silences(x, sr, thr_db=-45, min_s=SIL_MAX):
        if a + d >= total - 1.0 or a < 0.05:
            continue
        if not any(ga - 0.3 <= a <= gb + 0.3 for ga, gb in chap_gaps):
            say("ALERTE", "3.6", f"silence de {d:.1f} s à {L.mmss(a)} ({a:.1f} s) hors changement de chapitre (au plus {SIL_MAX} s)")
    for ga, gb in chap_gaps:
        if gb - ga < SIL_CHAP_MIN:
            say("ALERTE", "3.6", f"blanc de chapitre de {gb - ga:.1f} s à {L.mmss(ga)} (au moins {SIL_CHAP_MIN} s : la musique y monte)")
    # ---- 3.3 / 3.7 coutures et monotonie
    if mor:
        f0s = [m["f0"] for m in mor if m["f0"] == m["f0"]]
        med = float(np.median(f0s))
        for m in mor:
            if m["f0"] == m["f0"] and abs(A.semitones(m["f0"], med)) > F0_TOL:
                say("ALERTE", "3.3", f"{m['paragraphe']} : F0 {m['f0']:.0f} Hz, {A.semitones(m['f0'], med):+.2f} demi-ton de la médiane (couture)")
        for c in s["chapitres"]:
            ms = [m for m in mor if m["chapitre"] == c["id"]]
            if ms:
                seg = x[int(ms[0]["debut"] * sr): int(ms[-1]["fin"] * sr)]
                _, plage = A.f0_stats(seg, sr)
                if plage == plage and plage < PLAGE_MIN:
                    say("ALERTE", "3.7", f"{c['id']} : plage de hauteur {plage:.1f} demi-tons (au moins {PLAGE_MIN}) : voix monotone")
        prof = {m["profil"] for m in mor}
        if len(s["chapitres"]) >= 6 and not {"recit", "explication", "revelation"} <= prof:
            say("ALERTE", "3.7", f"profils présents : {', '.join(sorted(prof))} (il faut récit, explication et révélation)")
    else:
        say("ATTENTION", "3.3", "voix_morceaux.json absent : coutures et blancs de chapitre non contrôlés")
    json.dump({"couverture": round(cov, 4), "ecarts": ecarts, "mots": hw}, open(os.path.join(ep_dir, "qa_voix.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=0)
    n = len(alerts)
    print(f"{n} ALERTE, {len(warns)} ATTENTION" + (" : bon pour l'écoute de h (3.9)" if not n else ""))
    return 1 if n else 0


def mots_a_risque(ep_dir):
    s = L.load(ep_dir)
    import voix_long
    rep = voix_long.prononciation(ep_dir)
    qp = os.path.join(ep_dir, "qa_voix.json")
    hw = json.load(open(qp, encoding="utf-8"))["mots"] if os.path.exists(qp) else transcribe(os.path.join(ep_dir, "voix.mp3"))
    # mots de la voix calés : words.json (align_voice.py) si présent, sinon la transcription
    wp = os.path.join(ep_dir, "words.json")
    words = json.load(open(wp, encoding="utf-8")) if os.path.exists(wp) and not json.load(open(os.path.join(ep_dir, "timeline.json"))).get("estimated") else None
    items = []
    if words:
        for i, w in enumerate(words):
            if risky(w["w"], rep):
                items.append((w["start"], w["end"], w["w"]))
    else:
        refs = [w for p in L.phrases(s) for w in p["dit"].split() if risky(w, rep)]
        nums = [n for p in L.phrases(s) for n in N.trouver(p["dit"])]
        targets = {t for w in refs for t in norm_tokens(w)} | {str(n["valeur"]) for n in nums}
        for w in hw:
            if any(t in targets for t in norm_tokens(w["w"])):
                items.append((w["start"], w["end"], w["w"]))
    x = A.read(os.path.join(ep_dir, "voix.mp3"))
    sr = 24000
    bip = (0.15 * np.sin(2 * np.pi * 880 * np.arange(int(0.12 * sr)) / sr)).astype(np.float32)
    parts, lines, t = [], [], 0.0
    for a, b, w in items:
        seg = x[max(0, int((a - 0.4) * sr)): int((b + 0.4) * sr)]
        parts += [seg, np.zeros(int(0.25 * sr), np.float32), bip, np.zeros(int(0.35 * sr), np.float32)]
        lines.append(f"{L.mmss(t)} dans l'extrait = {L.mmss(a)} dans la voix : « {w} »")
        t += (len(seg) + int(0.72 * sr)) / sr
    base = f"/mnt/project-files/voix/{s['id']}" if os.path.isdir("/mnt/project-files") and not s["id"].startswith("_") else ep_dir
    os.makedirs(base, exist_ok=True)
    if not parts:
        print("aucun mot à risque dans le texte")
        return 0
    A.write(os.path.join(base, "mots_a_risque.mp3"), np.concatenate(parts), sr)
    open(os.path.join(base, "mots_a_risque.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"{len(items)} mots à risque, {t:.0f} s à écouter → {base}/mots_a_risque.mp3")
    return 0


def main(argv):
    ep = next(a for a in argv if not a.startswith("--"))
    return mots_a_risque(ep) if "--mots-a-risque" in argv else check(ep)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
