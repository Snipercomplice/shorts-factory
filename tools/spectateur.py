#!/usr/bin/env python3
"""Voir et entendre un Reel comme un spectateur, sans Gemini (h 18/11 01:20 : « il est primordial que tu puisses lire la
vidéo et l'entendre comme un spectateur, sinon tu avances à l'aveugle »).

Claude n'entend pas et ne voit que des images fixes. Ce script transforme un export MP4 en un compte rendu seconde par
seconde que Claude lit (texte + deux planches d'images sous-titrées de ce qui s'entend), tout en local et gratuit.
Ce sont des MESURES, pas une perception : l'oreille et l'œil de h restent juges.

Usage :
  python3 tools/spectateur.py film.mp4 [--voix voix.mp3] [--script episodes/<id>/script.json] [--sortie dossier]
          [--sans-emotion] [--sans-evenements]
      → dossier/compte_rendu.md (à lire en premier), planche_0-3s.jpg et planche_film.jpg (à lire avec Read),
        mesures.json. Dossier par défaut : /tmp/spectateur/<nom du fichier>.
  python3 tools/spectateur.py prises p1.wav p2.wav … [--script script.json] [--reference prise_aimee.wav]
      → classe des prises de voix d'un même texte : mots manquants, débit, étendue de hauteur, pauses, fin de chaque
        phrase (montante / descendante / plate) contre le « ton » demandé dans script.json (moteur à scripts),
        éveil / valence / dominance ; distance à une prise aimée de h si --reference.
  python3 tools/spectateur.py externe echantillon.csv dossier_mp4/ [--json mesures/spectateur_externe.json]
      → Shorts d'autres chaînes (colonnes id, chaine, classe haut/bas, ratio ; corpus commun corpus_shorts) : voix, montage,
        bande-son, puis haut contre bas DANS chaque chaîne (signe par chaîne + permutation des étiquettes dans la chaîne).
  python3 tools/spectateur.py corpus [--json mesures/spectateur_corpus.json]
      → passe nos Reels publiés (episodes/*/statut.json → vidéo, mesures/accroche_ig.csv → balayage 3 s) et dit quelles
        mesures de l'ouverture séparent les Reels (Spearman + test de permutation). Long (≈ 1 min par Reel).

Ce qu'il mesure :
  Voix : transcription horodatée au mot (faster-whisper small.en, MIT) ; prosodie par Praat (parselmouth, GPL-3, appelé
    comme bibliothèque) : hauteur (Hz et demi-tons au-dessus du plancher du locuteur), étendue p10-p90, débit en syllabes/s,
    pauses ≥ 0,15 s, fin de phrase (pente des 400 dernières ms voisées) ; émotion en dimensions (éveil, dominance, valence,
    0-1) par le modèle WavLM de l'Odyssey 2024 (3loi/SER-Odyssey-Baseline-WavLM-Multi-Attributes, poids MIT ; le code du
    modèle est recopié ci-dessous et relu, rien n'est exécuté depuis Hugging Face).
    Sur l'export, la musique gêne un peu la hauteur : --voix (piste seule) la mesure proprement.
  Son : événements par seconde (AST AudioSet, MIT/ast-finetuned-audioset-10-10-0.4593, BSD-3), hors parole ; part de
    musique ; niveau par seconde (dBFS). Le rapport voix/fond détaillé reste dans tools/ecoute_mix.py.
  Image (10 i/s) : luminance, saturation, mouvement (mêmes calculs que tools/contraste_pic.py), coupes (histogramme
    couleur), texte à l'écran (RapidOCR, Apache-2.0) avec sa taille et s'il tombe dans le cinquième bas (interface),
    lisibilité à 0, 1 et 2 s : aire du plus grand objet détaché du fond, contraste objet/fond, nombre d'éléments.
Limites : les seuils n'existent pas encore (voir le corpus) ; l'émotion d'un modèle entraîné sur des podcasts n'est pas
l'émotion qu'un spectateur ressent ; une coupe détectée sur un zoom rapide peut être fausse ; aucune mesure ne dit si
c'est drôle, clair ou beau.
Premier lancement : télécharge ≈ 2 Go de poids (Hugging Face), mis en cache ensuite.
Dépendances : pip install faster-whisper praat-parselmouth opencv-python-headless rapidocr-onnxruntime scipy soundfile
              pillow ; torch torchaudio (--index-url https://download.pytorch.org/whl/cpu) ; transformers safetensors.
"""
import argparse, csv, glob, json, math, os, re, subprocess, sys, warnings
import numpy as np

warnings.filterwarnings("ignore")
SR = 16000
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SER_ID, SER_REV = "3loi/SER-Odyssey-Baseline-WavLM-Multi-Attributes", "00d0e12ba9bf957f5aeea36e8663c8c61cb50ac9"
AST_ID, AST_REV = "MIT/ast-finetuned-audioset-10-10-0.4593", "f826b80d28226b62986cc218e5cec390b1096902"
PAROLE = {"Speech", "Male speech, man speaking", "Female speech, woman speaking", "Narration, monologue", "Conversation",
          "Speech synthesizer", "Child speech, kid speaking", "Inside, small room", "Silence"}


# ---------------------------------------------------------------- décodage
def audio(f):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.float32).copy()


def duree(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout.strip() or 0)


def images(f, fps, w, h):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"fps={fps},scale={w}:{h},format=rgb24", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.uint8).reshape(-1, h, w, 3)


# ---------------------------------------------------------------- voix
_whisper = None


def transcrire(x):
    global _whisper
    from faster_whisper import WhisperModel
    if _whisper is None:
        _whisper = WhisperModel("small.en", device="cpu", compute_type="int8")
    segs, _ = _whisper.transcribe(x, language="en", word_timestamps=True, vad_filter=False)
    phrases = []
    for s in segs:
        mots = [{"mot": w.word.strip(), "t0": round(w.start, 2), "t1": round(w.end, 2), "p": round(w.probability, 2)} for w in (s.words or [])]
        if mots:
            phrases.append({"texte": s.text.strip(), "t0": mots[0]["t0"], "t1": mots[-1]["t1"], "mots": mots})
    return phrases


def syllabes(mot):
    m = re.sub(r"[^a-z]", "", mot.lower())
    if not m:
        return 1 if re.search(r"\d", mot) else 0
    n = len(re.findall(r"[aeiouy]+", m))
    if m.endswith("e") and not m.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(1, n)


def hauteur(x):
    """F0 toutes les 10 ms (Praat, autocorrélation), 0 = non voisé."""
    import parselmouth
    p = parselmouth.Sound(x.astype(np.float64), SR).to_pitch_ac(time_step=0.01, pitch_floor=75, pitch_ceiling=600)
    f0 = p.selected_array["frequency"].copy()
    v = f0 > 0
    if v.sum() > 20:  # erreurs d'octave (fréquentes sous la musique) : ramenées vers la médiane du locuteur
        med = np.median(f0[v])
        f0[v & (f0 < med / 1.6)] *= 2; f0[v & (f0 > med * 1.8)] /= 2
    return p.xs(), f0


def st(f, ref):
    return 12 * np.log2(np.maximum(f, 1e-6) / ref)


def fin_de_phrase(t, f0, t0, t1, ref):
    """Pente (demi-tons) des 400 dernières ms voisées de la phrase."""
    m = (t >= t0) & (t <= t1 + 0.05) & (f0 > 0)
    if m.sum() < 8:
        return None, "?"
    from scipy.stats import theilslopes
    # ne garder que les plages voisées continues ≥ 80 ms : les quelques trames isolées après le dernier mot
    # (souffle, « s » final, voix craquée) donnaient de fausses montées de 10 demi-tons
    idx = np.flatnonzero(m); runs = np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1)
    idx = np.concatenate([r for r in runs if len(r) >= 8] or [np.array([], int)])
    if len(idx) < 8:
        return None, "?"
    tv, fv = t[idx], st(f0[idx], ref)
    k = tv >= tv[-1] - 0.4
    if k.sum() < 5:
        return None, "?"
    a = theilslopes(fv[k], tv[k])[0] * min(0.4, tv[k][-1] - tv[k][0])  # pente robuste aux sauts isolés
    return round(float(a), 1), ("montante" if a > 1.5 else "descendante" if a < -1.5 else "plate")


def etendue(f0v, ref):
    if len(f0v) < 10:
        return None
    s = st(f0v, ref)
    return round(float(np.percentile(s, 90) - np.percentile(s, 10)), 1)


# ---------------------------------------------------------------- émotion (code du modèle recopié, relu le 18/11)
_ser = None


def _modele_ser():
    import torch, torch.nn as nn, torch.nn.functional as F
    from transformers import WavLMConfig, WavLMModel
    from huggingface_hub import hf_hub_download
    from safetensors.torch import load_file

    class ASP(nn.Module):  # Attentive statistics pooling
        def __init__(s, d):
            super().__init__(); s.sap_linear = nn.Linear(d, d); s.attention = nn.Parameter(torch.zeros(d, 1))

        def forward(s, x):
            h = torch.tanh(s.sap_linear(x)); w = F.softmax(torch.matmul(h, s.attention).squeeze(2), dim=1).unsqueeze(2)
            mu = (x * w).sum(1); rh = torch.sqrt(((x ** 2) * w).sum(1) - mu ** 2).clamp(min=1e-5)
            return torch.cat((mu, rh), 1)

    class Reg(nn.Module):
        def __init__(s, d, hdim, out):
            super().__init__()
            s.fc = nn.ModuleList([nn.Sequential(nn.Linear(d, hdim), nn.LayerNorm(hdim), nn.ReLU(), nn.Dropout(0.5))])
            s.out = nn.Sequential(nn.Linear(hdim, out))

        def forward(s, x):
            return s.out(s.fc[0](x))

    class SER(nn.Module):
        def __init__(s):
            super().__init__()
            s.ssl_model = WavLMModel(WavLMConfig.from_pretrained("microsoft/wavlm-large", revision="c1423ed94bb01d80a3f5ce5bc39f6026a0f4828c"))
            s.pool_model = ASP(1024); s.ser_model = Reg(2048, 1024, 3)

        def forward(s, x):
            return s.ser_model(s.pool_model(s.ssl_model(x).last_hidden_state))

    m = SER()
    sd = load_file(hf_hub_download(SER_ID, "model.safetensors", revision=SER_REV))
    manq = m.load_state_dict(sd, strict=False)
    if [k for k in manq.missing_keys if "masked_spec_embed" not in k]:
        raise RuntimeError(f"poids SER incomplets : {manq.missing_keys[:5]}")
    return m.eval()


def emotion(x):
    """[éveil, dominance, valence] ≈ 0-1 (moyenne MSP-Podcast ≈ 0,5)."""
    global _ser
    import torch
    if _ser is None:
        _ser = _modele_ser()
    if len(x) < SR * 0.6:
        return None
    w = torch.tensor((x - -8.278621631819787e-05) / (0.08485510250851999 + 1e-6)).unsqueeze(0)
    with torch.no_grad():
        a, d, v = _ser(w)[0].tolist()
    return {"eveil": round(a, 2), "dominance": round(d, 2), "valence": round(v, 2)}


# ---------------------------------------------------------------- événements sonores
_ast = None


def evenements(x):
    global _ast
    import torch
    from transformers import ASTFeatureExtractor, AutoModelForAudioClassification
    if _ast is None:
        _ast = (ASTFeatureExtractor.from_pretrained(AST_ID, revision=AST_REV),
                AutoModelForAudioClassification.from_pretrained(AST_ID, revision=AST_REV).eval())
    fe, m = _ast
    n = int(math.ceil(len(x) / SR)); res = []
    for i in range(0, n, 8):
        ch = [x[j * SR:(j + 1) * SR] for j in range(i, min(n, i + 8))]
        ch = [c if len(c) >= SR // 4 else np.pad(c, (0, SR // 4 - len(c))) for c in ch]
        with torch.no_grad():
            p = torch.sigmoid(m(**fe(ch, sampling_rate=SR, return_tensors="pt")).logits).numpy()
        for row in p:
            lab = m.config.id2label
            musique = float(row[[k for k, v in lab.items() if v == "Music"][0]])
            top = [(lab[int(k)], float(row[k])) for k in np.argsort(-row)[:12]]
            res.append({"musique": round(musique, 2),
                        "sons": [(l, round(s, 2)) for l, s in top if l not in PAROLE and l != "Music" and s >= 0.12][:3]})
    return res


# ---------------------------------------------------------------- image
def mesures_image(f):
    fr = images(f, 10, 270, 480).astype(np.float32)
    small = fr[:, ::2, ::2]  # ≈ 135×240, proche de contraste_pic (108×192)
    lum = small.mean((1, 2, 3)); sat = (small.max(3) - small.min(3)).mean((1, 2))
    mv = np.r_[0, np.abs(np.diff(small, axis=0)).mean((1, 2, 3))]
    import cv2
    hist = []
    for im in fr.astype(np.uint8):
        hsv = cv2.cvtColor(im, cv2.COLOR_RGB2HSV)
        hh = cv2.calcHist([hsv], [0, 1, 2], None, [12, 8, 8], [0, 180, 0, 256, 0, 256]); hist.append(cv2.normalize(hh, hh).flatten())
    d = np.r_[0, [1 - cv2.compareHist(hist[i - 1], hist[i], cv2.HISTCMP_CORREL) for i in range(1, len(hist))]]
    coupes = [round(i / 10, 1) for i in range(1, len(d)) if d[i] > 0.45 and mv[i] > max(8, 3 * np.median(mv))]
    coupes = [c for k, c in enumerate(coupes) if k == 0 or c - coupes[k - 1] > 0.25]
    return fr.astype(np.uint8), {"luminance": lum, "saturation": sat, "mouvement": mv}, coupes


def lisibilite(im):
    """Objet détaché du fond : fond = couleur médiane des bords ; aire, contraste, nombre d'éléments."""
    import cv2
    h, w, _ = im.shape; b = np.concatenate([im[:8].reshape(-1, 3), im[-8:].reshape(-1, 3), im[:, :8].reshape(-1, 3), im[:, -8:].reshape(-1, 3)])
    fond = np.median(b, 0); dist = np.linalg.norm(im.astype(np.float32) - fond, axis=2)
    m = (dist > 45).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, stats, cent = cv2.connectedComponentsWithStats(m)
    if n <= 1:
        return {"aire_objet_pct": 0.0, "contraste": 0.0, "elements": 0, "centre_dx": None}
    k = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA])); aire = stats[k, cv2.CC_STAT_AREA] / (h * w)
    lum = im.astype(np.float32) @ np.array([0.299, 0.587, 0.114])
    c = abs(float(lum[lab == k].mean()) - float(fond @ np.array([0.299, 0.587, 0.114])))
    elems = int((stats[1:, cv2.CC_STAT_AREA] > 0.005 * h * w).sum())
    return {"aire_objet_pct": round(100 * aire, 1), "contraste": round(c, 1), "elements": elems,
            "centre_dx": round(float(cent[k][0] / w - 0.5), 2)}


_ocr = None


def texte_ecran(f, dur):
    global _ocr
    from rapidocr_onnxruntime import RapidOCR
    if _ocr is None:
        _ocr = RapidOCR()
    fr = images(f, 2, 540, 960); vu = []
    for i, im in enumerate(fr):
        r, _ = _ocr(im)
        for box, txt, conf in (r or []):
            if float(conf) < 0.6 or len(txt.strip()) < 2:
                continue
            ys = [p[1] for p in box]; vu.append({"t": i / 2, "texte": txt.strip(), "haut_pct": round(100 * (max(ys) - min(ys)) / 960, 1),
                                                   "bas_interface": min(ys) > 0.8 * 960, "y_pct": round(100 * np.mean(ys) / 960)})
    # regrouper les apparitions successives d'un même texte
    blocs = []
    for v in vu:
        for b in blocs:
            if re.sub(r"\W", "", b["texte"].lower()) == re.sub(r"\W", "", v["texte"].lower()) and v["t"] - b["t1"] <= 0.6:
                b["t1"] = v["t"]; break
        else:
            blocs.append({**v, "t0": v["t"], "t1": v["t"]})
    for b in blocs:
        b.pop("t", None); b["t1"] = round(min(dur, b["t1"] + 0.5), 1)
    return blocs


# ---------------------------------------------------------------- planches
def police(n):
    from PIL import ImageFont
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, n)
    return ImageFont.load_default()


def planche(frames, legendes, chemin, cols, larg=180):
    from PIL import Image, ImageDraw
    h = int(larg * 16 / 9); bande = 64; rows = int(math.ceil(len(frames) / cols))
    can = Image.new("RGB", (cols * larg, rows * (h + bande)), (20, 20, 20)); d = ImageDraw.Draw(can); fo = police(13)
    for i, (im, lg) in enumerate(zip(frames, legendes)):
        x, y = (i % cols) * larg, (i // cols) * (h + bande)
        can.paste(Image.fromarray(im).resize((larg, h)), (x, y))
        lignes, cur = [], ""
        for w in lg.split():
            if d.textlength(cur + " " + w, font=fo) > larg - 6 and cur:
                lignes.append(cur); cur = w
            else:
                cur = (cur + " " + w).strip()
        lignes.append(cur)
        for k, l in enumerate(lignes[:4]):
            d.text((x + 3, y + h + 2 + 15 * k), l, fill=(240, 240, 230), font=fo)
    can.save(chemin, quality=85)


# ---------------------------------------------------------------- analyse d'un film
def mots_entre(phrases, a, b):
    return [m for p in phrases for m in p["mots"] if a <= (m["t0"] + m["t1"]) / 2 < b]


def analyser(f, voix=None, script=None, sortie=None, emo=True, ev=True, planches=True, bavard=True, ocr=True):
    dur = duree(f); x = audio(f); xv = audio(voix) if voix else x
    log = (lambda *a: print(*a, file=sys.stderr)) if bavard else (lambda *a: None)
    log("· transcription"); phrases = transcrire(xv)
    log("· prosodie"); tp, f0 = hauteur(xv)
    voise = f0[f0 > 0]; plancher = float(np.median(voise)) if len(voise) > 20 else 180.0  # référence = médiane du locuteur
    for p in phrases:
        m = (tp >= p["t0"]) & (tp <= p["t1"]) & (f0 > 0)
        p["hauteur_med_hz"] = round(float(np.median(f0[m])), 0) if m.sum() > 5 else None
        p["etendue_st"] = etendue(f0[m], plancher)
        p["fin_pente_st"], p["fin"] = fin_de_phrase(tp, f0, p["t0"], p["t1"], plancher)
        dt = max(0.3, p["t1"] - p["t0"]); p["syll_s"] = round(sum(syllabes(w["mot"]) for w in p["mots"]) / dt, 1)
    tous = [m for p in phrases for m in p["mots"]]
    pauses = [{"t": round(a["t1"], 2), "duree": round(b["t0"] - a["t1"], 2)} for a, b in zip(tous, tous[1:]) if b["t0"] - a["t1"] >= 0.15]
    if emo and phrases:
        log("· émotion de la voix")
        for p in phrases:
            p["emotion"] = emotion(xv[int(p["t0"] * SR):int((p["t1"] + 0.1) * SR)])
    sons = evenements(x) if ev else None
    if ev:
        log("· événements sonores")
    sec = np.arange(int(math.ceil(dur)))
    niv = [round(float(10 * np.log10(np.mean(x[i * SR:(i + 1) * SR] ** 2) + 1e-10)), 1) for i in sec]
    log("· image"); fr, ser, coupes = mesures_image(f)
    log("· texte à l'écran"); txt = texte_ecran(f, dur) if ocr else []
    lis = {f"{t}s": lisibilite(fr[min(len(fr) - 1, int(t * 10))]) for t in (0, 1, 2)}

    # ouverture : ce que le spectateur reçoit avant de décider de rester
    m2 = mots_entre(phrases, 0, 2.0); fv2 = f0[(tp < 2.0) & (f0 > 0)]
    p1 = phrases[0] if phrases else None
    ouverture = {
        "premier_mot_s": tous[0]["t0"] if tous else None,
        "mots_0_2s": len(m2), "syllabes_0_2s": sum(syllabes(m["mot"]) for m in m2),
        "texte_0_2s": " ".join(m["mot"] for m in m2),
        "etendue_0_2s_st": etendue(fv2, plancher),
        "hauteur_0_2s_st_sur_mediane": round(float(np.median(st(fv2, plancher))), 1) if len(fv2) > 10 else None,
        "eveil_0_2s": (emotion(xv[:2 * SR]) or {}).get("eveil") if emo else None,
        "phrase_1": p1["texte"] if p1 else None, "phrase_1_fin": p1["fin"] if p1 else None,
        "son_avant_voix": bool(sons and tous and tous[0]["t0"] >= 0.4 and sons[0]["sons"]),
        "sons_0_2s": [s for k in range(min(2, len(sons or []))) for s in sons[k]["sons"]] if sons else None,
        "coupes_0_3s": len([c for c in coupes if c < 3]),
        "mouvement_0_3s": round(float(ser["mouvement"][1:30].mean()), 1),
        "mouvement_film": round(float(np.median(ser["mouvement"])), 1),
        "luminance_0s": round(float(ser["luminance"][0]), 1), "luminance_film": round(float(np.median(ser["luminance"])), 1),
        "texte_ecran_0s": [b["texte"] for b in txt if b["t0"] <= 0.5],
        "lisibilite": lis,
    }
    R = {"fichier": f, "duree_s": round(dur, 2), "mediane_voix_hz": round(plancher), "ouverture": ouverture, "phrases": phrases,
         "pauses": pauses, "coupes_s": coupes, "texte_ecran": txt, "niveau_db_par_s": niv, "sons_par_s": sons,
         "image_par_s": {k: [round(float(v[i * 10:(i + 1) * 10].mean()), 1) for i in sec] for k, v in ser.items()},
         "debit_syll_s": round(sum(syllabes(m["mot"]) for m in tous) / max(0.5, sum(p["t1"] - p["t0"] for p in phrases)), 1) if tous else None}
    bornes = [0.0] + coupes + [dur]; plans = np.diff(bornes)
    R["montage"] = {"coupes": len(coupes), "coupes_par_10s": round(10 * len(coupes) / max(dur, 1), 1),
                    "plan_median_s": round(float(np.median(plans)), 1), "plan_max_s": round(float(plans.max()), 1)}
    if sons:
        R["bande_son"] = {"part_musique": round(float(np.mean([z["musique"] >= 0.2 for z in sons])), 2),
                          "sons_hors_parole_par_10s": round(10 * sum(1 for z in sons if z["sons"]) / max(dur, 1), 1),
                          "plage_niveau_db": round(float(np.percentile(niv, 90) - np.percentile(niv, 10)), 1)}
    if script:
        R["contre_script"] = contre_script(phrases, script)
    if sortie:
        os.makedirs(sortie, exist_ok=True)
        json.dump(R, open(os.path.join(sortie, "mesures.json"), "w"), ensure_ascii=False, indent=1)
        open(os.path.join(sortie, "compte_rendu.md"), "w").write(compte_rendu(R, tp, f0, plancher))
        if planches:
            idx = [int(t * 10) for t in np.arange(0, min(3.0, dur), 0.2)]
            lg = [f"{i / 10:.1f}s " + " ".join(m["mot"] for m in mots_entre(phrases, i / 10, i / 10 + 0.2)) for i in idx]
            planche([fr[min(i, len(fr) - 1)] for i in idx], lg, os.path.join(sortie, "planche_0-3s.jpg"), cols=5)
            idx = [min(len(fr) - 1, int(s * 10 + 5)) for s in sec]
            lg = []
            for s in sec:
                e = ", ".join(l for l, _ in (sons[s]["sons"] if sons and s < len(sons) else [])[:2])
                c = " ✂" if any(s <= c < s + 1 for c in coupes) else ""
                lg.append(f"{s}s{c} « " + " ".join(m["mot"] for m in mots_entre(phrases, s, s + 1)) + " »" + (f" [{e}]" if e else ""))
            planche([fr[i] for i in idx], lg, os.path.join(sortie, "planche_film.jpg"), cols=6)
    return R


def contre_script(phrases, script):
    """Mots du texte prévu absents de la voix, et fin de phrase demandée contre fin mesurée (format moteur à scripts)."""
    lignes = json.load(open(script)).get("lines", []) if isinstance(script, str) else script
    dit = re.findall(r"[a-z0-9']+", " ".join(p["texte"] for p in phrases).lower())
    res = []
    for ln in lignes:
        prevu = re.findall(r"[a-z0-9']+", ln.get("text", "").lower())
        manque = [w for w in prevu if w not in dit]
        ton = ln.get("ton") or {}
        # phrase mesurée = celle qui partage le plus de mots
        best = max(phrases, key=lambda p: len(set(prevu) & set(re.findall(r"[a-z0-9']+", p["texte"].lower()))), default=None)
        r = {"cle": ln.get("key"), "texte": ln.get("text"), "mots_manquants": manque}
        if best:
            r.update({"fin_mesuree": best["fin"], "eveil_mesure": (best.get("emotion") or {}).get("eveil")})
            if ton.get("fin"):
                demande = {"suspendue": "plate"}.get(ton["fin"], ton["fin"])
                r["fin_demandee"] = ton["fin"]; r["fin_ok"] = best["fin"] == demande
            if ton.get("eveil") and r.get("eveil_mesure") is not None:
                e = r["eveil_mesure"]; mes = "haut" if e >= 0.6 else "bas" if e < 0.45 else "moyen"
                r["eveil_demande"] = ton["eveil"]; r["eveil_ok"] = mes == ton["eveil"]
        res.append(r)
    return res


def compte_rendu(R, tp, f0, plancher):
    o = R["ouverture"]; L = []
    L.append(f"# Spectateur · {os.path.basename(R['fichier'])} · {R['duree_s']} s\n")
    L.append("Mesures locales, pas une perception : l'oreille et l'œil de h jugent. Lire aussi planche_0-3s.jpg et planche_film.jpg.\n")
    L.append("## Les 2 premières secondes")
    L.append(f"- Entendu : « {o['texte_0_2s']} » ({o['mots_0_2s']} mots, {o['syllabes_0_2s']} syllabes ; premier mot à {o['premier_mot_s']} s).")
    L.append(f"- Voix : étendue {o['etendue_0_2s_st']} demi-tons, médiane {o['hauteur_0_2s_st_sur_mediane']} dt par rapport à la médiane du locuteur "
             f"({R['mediane_voix_hz']} Hz)" + (f", éveil {o['eveil_0_2s']}" if o['eveil_0_2s'] is not None else "") + f" ; 1re phrase finit {o['phrase_1_fin']}.")
    L.append(f"- Son : {', '.join(f'{l} {s}' for l, s in (o['sons_0_2s'] or [])) or 'rien hors voix et musique'}"
             + (" ; un son passe AVANT la voix." if o["son_avant_voix"] else "."))
    li = o["lisibilite"]
    L.append(f"- Image : {o['coupes_0_3s']} coupe(s) avant 3 s ; mouvement 0-3 s {o['mouvement_0_3s']} (médiane du film {o['mouvement_film']}) ; "
             f"luminance à 0 s {o['luminance_0s']} (film {o['luminance_film']}).")
    L.append("- Objet détaché du fond : " + " · ".join(f"{k} aire {v['aire_objet_pct']} %, contraste {v['contraste']}, {v['elements']} élément(s)" for k, v in li.items()))
    L.append(f"- Texte à l'écran à 0 s : {', '.join(o['texte_ecran_0s']) or 'aucun'}.\n")
    mo = R.get("montage", {}); bs = R.get("bande_son")
    L.append(f"## Montage et bande-son\n- {mo.get('coupes')} coupe(s), {mo.get('coupes_par_10s')} par 10 s ; plan médian {mo.get('plan_median_s')} s, "
             f"le plus long {mo.get('plan_max_s')} s." + (f"\n- Musique audible {int(100 * bs['part_musique'])} % des secondes ; secondes avec un son hors "
             f"parole : {bs['sons_hors_parole_par_10s']} par 10 s ; écart de niveau p10-p90 {bs['plage_niveau_db']} dB." if bs else "") + "\n")
    L.append("## Phrases")
    L.append("| t | texte | syll/s | étendue dt | fin | éveil / dom. / val. |\n|---|---|---|---|---|---|")
    for p in R["phrases"]:
        e = p.get("emotion") or {}
        L.append(f"| {p['t0']:.1f}-{p['t1']:.1f} | {p['texte']} | {p['syll_s']} | {p['etendue_st']} | {p['fin']} ({p['fin_pente_st']}) | "
                 f"{e.get('eveil', '')} / {e.get('dominance', '')} / {e.get('valence', '')} |")
    L.append(f"\nDébit moyen {R['debit_syll_s']} syll/s. Pauses ≥ 0,15 s : " + (", ".join(f"{p['t']} s ({p['duree']})" for p in R["pauses"]) or "aucune") + ".\n")
    if R.get("contre_script"):
        L.append("## Contre le script")
        for c in R["contre_script"]:
            L.append(f"- {c['cle']} : manquants {c['mots_manquants'] or 'aucun'} ; fin {c.get('fin_mesuree')} (demandée {c.get('fin_demandee', '—')}) ; "
                     f"éveil {c.get('eveil_mesure')} (demandé {c.get('eveil_demande', '—')})")
        L.append("")
    L.append("## Seconde par seconde")
    L.append("| s | entendu | voix (dt / médiane) | son | niveau dB | lum. | mouv. | coupe | texte à l'écran |\n|---|---|---|---|---|---|---|---|---|")
    for s in range(len(R["niveau_db_par_s"])):
        mots = " ".join(m["mot"] for m in mots_entre(R["phrases"], s, s + 1))
        fv = f0[(tp >= s) & (tp < s + 1) & (f0 > 0)]
        v = f"{np.median(st(fv, plancher)):.0f} (±{np.std(st(fv, plancher)):.0f})" if len(fv) > 5 else ""
        so = R["sons_par_s"][s] if R["sons_par_s"] and s < len(R["sons_par_s"]) else None
        son = (", ".join(f"{l} {p}" for l, p in so["sons"]) + (f" · musique {so['musique']}" if so["musique"] >= 0.2 else "")) if so else ""
        cp = ", ".join(f"{c}" for c in R["coupes_s"] if s <= c < s + 1)
        tx = "; ".join(f"« {b['texte']} »" + (" (bas = interface)" if b["bas_interface"] else "") for b in R["texte_ecran"] if b["t0"] <= s < b["t1"])
        L.append(f"| {s} | {mots} | {v} | {son} | {R['niveau_db_par_s'][s]} | {R['image_par_s']['luminance'][s]} | {R['image_par_s']['mouvement'][s]} | {cp} | {tx} |")
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- prises de voix
def prises(fichiers, script=None, reference=None):
    profils = []
    for f in fichiers + ([reference] if reference else []):
        x = audio(f); ph = transcrire(x); tp, f0 = hauteur(x); v = f0[f0 > 0]
        pl = float(np.median(v)) if len(v) > 20 else 180.0
        for p in ph:
            m = (tp >= p["t0"]) & (tp <= p["t1"]) & (f0 > 0)
            p["etendue_st"] = etendue(f0[m], pl); p["fin_pente_st"], p["fin"] = fin_de_phrase(tp, f0, p["t0"], p["t1"], pl)
            p["emotion"] = emotion(x[int(p["t0"] * SR):int((p["t1"] + 0.1) * SR)])
        tous = [m for p in ph for m in p["mots"]]; fv2 = f0[(tp < 2) & (f0 > 0)]
        pr = {"fichier": f, "duree_s": round(len(x) / SR, 2), "texte": " ".join(p["texte"] for p in ph),
              "debit_syll_s": round(sum(syllabes(m["mot"]) for m in tous) / max(0.5, sum(p["t1"] - p["t0"] for p in ph)), 1) if tous else None,
              "etendue_st": etendue(v, pl), "etendue_0_2s_st": etendue(fv2, pl),
              "syllabes_0_2s": sum(syllabes(m["mot"]) for m in mots_entre(ph, 0, 2)),
              "pauses": sum(1 for a, b in zip(tous, tous[1:]) if b["t0"] - a["t1"] >= 0.15),
              "eveil": round(float(np.mean([p["emotion"]["eveil"] for p in ph if p.get("emotion")])), 2) if ph else None,
              "valence": round(float(np.mean([p["emotion"]["valence"] for p in ph if p.get("emotion")])), 2) if ph else None,
              "fins": [p["fin"] for p in ph]}
        if script:
            cs = contre_script(ph, script); pr["contre_script"] = cs
            pr["mots_manquants"] = sum(len(c["mots_manquants"]) for c in cs)
            pr["fins_ok"] = f"{sum(1 for c in cs if c.get('fin_ok'))}/{sum(1 for c in cs if 'fin_ok' in c)}"
            cib = (json.load(open(script)).get("cibles_voix") or {})
            pr["cibles"] = {k: ok for k, ok in (("plage_2s_st_min", (pr["etendue_0_2s_st"] or 0) >= cib.get("plage_2s_st_min", -1)),
                                                 ("syllabes_2s_min", pr["syllabes_0_2s"] >= cib.get("syllabes_2s_min", -1))) if k in cib}
        profils.append(pr)
    ref = profils.pop() if reference else None
    cles = ["debit_syll_s", "etendue_st", "etendue_0_2s_st", "eveil", "valence"]
    echelle = {"debit_syll_s": 1.0, "etendue_st": 3.0, "etendue_0_2s_st": 3.0, "eveil": 0.1, "valence": 0.1}
    for p in profils:
        if ref:
            p["distance_ref"] = round(float(np.sqrt(np.mean([((p[k] or 0) - (ref[k] or 0)) ** 2 / echelle[k] ** 2 for k in cles]))), 2)
        # rang : texte juste d'abord, puis fins demandées tenues, puis cibles, puis proximité de la prise aimée
        p["_cle"] = (p.get("mots_manquants", 0), -int((p.get("fins_ok") or "0/0").split("/")[0]),
                     -sum(p.get("cibles", {}).values()), p.get("distance_ref", 0), -(p["etendue_0_2s_st"] or 0))
    profils.sort(key=lambda p: p.pop("_cle"))
    print("Classement (texte juste > fins demandées tenues > cibles 0-2 s > proche de la prise aimée > étendue 0-2 s) :")
    for i, p in enumerate(profils, 1):
        print(f"{i}. {os.path.basename(p['fichier'])} · {p['duree_s']} s · {p['debit_syll_s']} syll/s · étendue {p['etendue_st']} dt "
              f"(0-2 s : {p['etendue_0_2s_st']} dt, {p['syllabes_0_2s']} syll) · éveil {p['eveil']} · valence {p['valence']} · fins {p['fins']}"
              + (f" · manquants {p['mots_manquants']} · fins tenues {p['fins_ok']} · cibles {p['cibles']}" if script else "")
              + (f" · distance à la prise aimée {p['distance_ref']}" if ref else ""))
    if ref:
        print(f"Référence {os.path.basename(ref['fichier'])} : {ref['debit_syll_s']} syll/s, étendue {ref['etendue_st']} dt, éveil {ref['eveil']}, valence {ref['valence']}")
    return {"prises": profils, "reference": ref}


# ---------------------------------------------------------------- corpus
def spearman(a, b):
    from scipy.stats import rankdata
    a, b = rankdata(a), rankdata(b)
    return float(np.corrcoef(a, b)[0, 1])


def permutation(a, b, n=5000, seed=1):
    r = spearman(a, b); rng = np.random.default_rng(seed); b = np.array(b)
    k = sum(abs(spearman(a, rng.permutation(b))) >= abs(r) for _ in range(n))
    return r, (k + 1) / (n + 1)


def corpus(sortie_json, emo=True):
    skip = {}
    for r in csv.DictReader(open(os.path.join(RACINE, "mesures/accroche_ig.csv"))):
        h = float(r["heures"]); e = r["episode"]
        if h >= 20 and (e not in skip or abs(h - 24) < abs(skip[e][0] - 24)):
            skip[e] = (h, float(r["valeur"]))
    vues = {}
    for r in csv.DictReader(open(os.path.join(RACINE, "mesures/stats_reels.csv"))):
        if r["plateforme"] == "instagram" and r["vues"] and (r["episode"] not in vues or float(r["heures"]) > vues[r["episode"]][0]):
            vues[r["episode"]] = (float(r["heures"]), int(r["vues"]), r["partages"])
    deja = json.load(open(sortie_json)) if os.path.exists(sortie_json) else {}
    for st_ in sorted(glob.glob(os.path.join(RACINE, "episodes/*/statut.json"))):
        e = os.path.basename(os.path.dirname(st_))
        if e not in skip or e in deja:
            continue
        s = json.load(open(st_)); v = s.get("video") or ""
        v = v.split(" (")[0].strip()
        if not v.endswith(".mp4") or not os.path.exists(v):
            print(f"  {e} : vidéo introuvable ({v[:80]})", file=sys.stderr); continue
        print(f"== {e}", file=sys.stderr)
        try:
            R = analyser(v, emo=emo, ev=False, planches=False, bavard=False)
        except Exception as ex:  # un export illisible ne bloque pas le corpus
            print(f"  {e} : {ex}", file=sys.stderr); continue
        voix = trouver_voix(e, v)
        if voix:
            try:
                R["ouverture"].update(ouverture_voix(voix, emo))
            except Exception as ex:
                print(f"  {e} : voix illisible ({ex})", file=sys.stderr)
        deja[e] = {"video": v, "voix": voix, "balayage_3s": skip[e][1], "heures": skip[e][0], "vues": vues.get(e, (0, 0, ""))[1],
                   "ouverture": R["ouverture"], "debit_syll_s": R["debit_syll_s"], "duree_s": R["duree_s"]}
        json.dump(deja, open(sortie_json, "w"), ensure_ascii=False, indent=1)
    rapport_corpus(deja)


def trouver_voix(e, video):
    """Piste voix seule : episodes/<id>/voix.mp3, sinon essais/<dossier de la vidéo>/voix/voix.mp3."""
    c = [os.path.join(RACINE, "episodes", e, "voix.mp3")]
    m = re.search(r"/videos/([^/]+)/", video) or re.search(r"/([^/]+)/[^/]+\.mp4$", video)
    if m:
        c.append(os.path.join(RACINE, "essais", m.group(1), "voix", "voix.mp3"))
    return next((x for x in c if os.path.exists(x)), None)


def ouverture_voix(f, emo=True):
    """Mesures de l'ouverture sur la piste voix seule (sans musique ni bruitages), comptées depuis le début du fichier."""
    x = audio(f); ph = transcrire(x); tp, f0 = hauteur(x); v = f0[f0 > 0]
    ref = float(np.median(v)) if len(v) > 20 else 180.0
    m2 = mots_entre(ph, 0, 2.0)
    return {"v_etendue_0_2s_st": etendue(f0[(tp < 2.0) & (f0 > 0)], ref), "v_syllabes_0_2s": sum(syllabes(m["mot"]) for m in m2),
            "v_eveil_0_2s": (emotion(x[:2 * SR]) or {}).get("eveil") if emo else None,
            "v_etendue_film_st": etendue(v, ref), "v_fin_phrase_1": (fin_de_phrase(tp, f0, ph[0]["t0"], ph[0]["t1"], ref)[1] if ph else None)}


def rapport_corpus(d):
    def val(o, k):
        if k.startswith("lis_"):
            t, m = k[4:].split(":"); return o["lisibilite"][t][m]
        return o.get(k)
    cles = ["premier_mot_s", "mots_0_2s", "syllabes_0_2s", "etendue_0_2s_st", "hauteur_0_2s_st_sur_mediane", "eveil_0_2s",
            "coupes_0_3s", "mouvement_0_3s", "luminance_0s", "lis_0s:aire_objet_pct", "lis_0s:contraste", "lis_0s:elements",
            "lis_1s:aire_objet_pct", "debit_syll_s", "v_etendue_0_2s_st", "v_syllabes_0_2s", "v_eveil_0_2s", "v_etendue_film_st"]
    eps = list(d)
    print(f"\n{len(eps)} Reels (balayage 3 s au relevé le plus proche de H+24). Spearman, p par permutation (5 000). "
          f"Avec {len(cles)} mesures, ≈ {len(cles) * 0.05:.1f} « p < 0,05 » sont attendus par hasard.")
    print(f"{'mesure':34s} {'n':>3s} {'ρ balayage':>11s} {'p':>6s} {'ρ log vues':>11s} {'p':>6s}")
    out = {}
    for k in cles:
        xs, sk, vu = [], [], []
        for e in eps:
            o = dict(d[e]["ouverture"], debit_syll_s=d[e]["debit_syll_s"]); v = val(o, k)
            if v is None:
                continue
            xs.append(float(v)); sk.append(d[e]["balayage_3s"]); vu.append(math.log10(max(1, d[e]["vues"])))
        if len(xs) < 8 or len(set(xs)) < 3:
            continue
        r1, p1 = permutation(xs, sk); r2, p2 = permutation(xs, vu); out[k] = {"n": len(xs), "rho_balayage": r1, "p_balayage": p1, "rho_vues": r2, "p_vues": p2}
        print(f"{k:34s} {len(xs):3d} {r1:+11.2f} {p1:6.3f} {r2:+11.2f} {p2:6.3f}")
    return out


def externe(csv_path, dossier, sortie_json):
    """Shorts d'autres chaînes (corpus commun) : mesures sans émotion ni OCR, puis haut contre bas DANS chaque chaîne."""
    rows = [r for r in csv.DictReader(open(csv_path)) if r.get("classe") in ("haut", "bas")]
    deja = json.load(open(sortie_json)) if os.path.exists(sortie_json) else {}
    for r in rows:
        f = os.path.join(dossier, r["id"] + ".mp4")
        if r["id"] in deja or not os.path.exists(f):
            continue
        print(f"== {r['chaine']} {r['classe']} {r['id']}", file=sys.stderr)
        try:
            R = analyser(f, emo=False, ev=True, planches=False, bavard=False, ocr=False)
        except Exception as ex:
            print(f"  {r['id']} : {ex}", file=sys.stderr); continue
        o = R["ouverture"]; ph = R["phrases"]
        mots = sum(len(p["mots"]) for p in ph)
        deja[r["id"]] = {"chaine": r["chaine"], "classe": r["classe"], "ratio": float(r["ratio"]), "duree_s": R["duree_s"],
                         "premier_mot_s": o["premier_mot_s"], "syllabes_0_2s": o["syllabes_0_2s"], "etendue_0_2s_st": o["etendue_0_2s_st"],
                         "son_avant_voix": int(o["son_avant_voix"]), "coupes_0_3s": o["coupes_0_3s"], "mouvement_0_3s": o["mouvement_0_3s"],
                         "debit_syll_s": R["debit_syll_s"], "mots_par_s": round(mots / max(1, R["duree_s"]), 2),
                         "part_parole": round(sum(p["t1"] - p["t0"] for p in ph) / max(1, R["duree_s"]), 2),
                         "coupes_par_10s": R["montage"]["coupes_par_10s"], "plan_median_s": R["montage"]["plan_median_s"],
                         "part_musique": R["bande_son"]["part_musique"], "sons_hors_parole_par_10s": R["bande_son"]["sons_hors_parole_par_10s"],
                         "plage_niveau_db": R["bande_son"]["plage_niveau_db"], "mouvement_film": o["mouvement_film"],
                         "luminance_film": o["luminance_film"], "aire_objet_0s": o["lisibilite"]["0s"]["aire_objet_pct"],
                         "sons_0_2s": o["sons_0_2s"]}
        json.dump(deja, open(sortie_json, "w"), ensure_ascii=False, indent=1)
    rapport_externe(deja)


def rapport_externe(d):
    from scipy.stats import rankdata
    cles = ["duree_s", "premier_mot_s", "syllabes_0_2s", "etendue_0_2s_st", "son_avant_voix", "coupes_0_3s", "mouvement_0_3s",
            "debit_syll_s", "mots_par_s", "part_parole", "coupes_par_10s", "plan_median_s", "part_musique", "sons_hors_parole_par_10s",
            "plage_niveau_db", "mouvement_film", "luminance_film", "aire_objet_0s"]
    ch = sorted({v["chaine"] for v in d.values()}); rng = np.random.default_rng(1)
    print(f"\n{len(d)} Shorts, {len(ch)} chaînes. Par mesure : chaînes où la médiane « haut » dépasse « bas » (égalités à part), "
          f"écart moyen des rangs dans la chaîne (+ = plus haut chez ceux qui explosent), p par permutation des étiquettes DANS chaque chaîne.")
    out = {}
    for k in cles:
        gr = []
        for c in ch:
            it = [(v[k], v["classe"]) for v in d.values() if v["chaine"] == c and v.get(k) is not None]
            if sum(1 for _, cl in it if cl == "haut") >= 2 and sum(1 for _, cl in it if cl == "bas") >= 2:
                x = np.array([a for a, _ in it], float); y = np.array([cl == "haut" for _, cl in it])
                gr.append((rankdata(x) / len(x), y, x))
        if not gr:
            continue
        stat = lambda G: np.mean([r[y].mean() - r[~y].mean() for r, y, _ in G])
        s0 = stat(gr); perm = [stat([(r, rng.permutation(y), x) for r, y, x in gr]) for _ in range(4000)]
        p = (sum(abs(t) >= abs(s0) for t in perm) + 1) / 4001
        plus = sum(np.median(x[y]) > np.median(x[~y]) for _, y, x in gr); moins = sum(np.median(x[y]) < np.median(x[~y]) for _, y, x in gr)
        mh = np.median([v[k] for v in d.values() if v["classe"] == "haut" and v.get(k) is not None])
        mb = np.median([v[k] for v in d.values() if v["classe"] == "bas" and v.get(k) is not None])
        out[k] = {"chaines_haut_plus": int(plus), "chaines_haut_moins": int(moins), "ecart_rangs": round(float(s0), 3), "p": round(p, 4),
                  "mediane_haut": float(mh), "mediane_bas": float(mb)}
        print(f"{k:26s} haut>bas dans {plus:2d} chaînes, < dans {moins:2d} · écart de rangs {s0:+.2f} · p {p:.3f} · médianes haut {mh:.2f} / bas {mb:.2f}")
    return out


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "externe":
        ap = argparse.ArgumentParser(prog="spectateur.py externe"); ap.add_argument("x"); ap.add_argument("csv"); ap.add_argument("dossier")
        ap.add_argument("--json", default=os.path.join(RACINE, "mesures/spectateur_externe.json")); ap.add_argument("--rapport", action="store_true")
        a = ap.parse_args()
        if a.rapport:
            rapport_externe(json.load(open(a.json))); return
        externe(a.csv, a.dossier, a.json); return
    if len(sys.argv) > 1 and sys.argv[1] == "prises":
        ap = argparse.ArgumentParser(prog="spectateur.py prises"); ap.add_argument("x"); ap.add_argument("fichiers", nargs="+")
        ap.add_argument("--script"); ap.add_argument("--reference"); ap.add_argument("--json"); a = ap.parse_args()
        r = prises(a.fichiers, a.script, a.reference)
        if a.json:
            json.dump(r, open(a.json, "w"), ensure_ascii=False, indent=1)
        return
    if len(sys.argv) > 1 and sys.argv[1] == "corpus":
        ap = argparse.ArgumentParser(prog="spectateur.py corpus"); ap.add_argument("x")
        ap.add_argument("--json", default=os.path.join(RACINE, "mesures/spectateur_corpus.json")); ap.add_argument("--sans-emotion", action="store_true")
        ap.add_argument("--rapport", action="store_true", help="relit le JSON sans rien recalculer"); a = ap.parse_args()
        if a.rapport:
            rapport_corpus(json.load(open(a.json))); return
        corpus(a.json, emo=not a.sans_emotion); return
    ap = argparse.ArgumentParser(); ap.add_argument("film"); ap.add_argument("--voix"); ap.add_argument("--script"); ap.add_argument("--sortie")
    ap.add_argument("--sans-emotion", action="store_true"); ap.add_argument("--sans-evenements", action="store_true"); a = ap.parse_args()
    sortie = a.sortie or os.path.join("/tmp/spectateur", os.path.splitext(os.path.basename(a.film))[0])
    analyser(a.film, a.voix, a.script, sortie, emo=not a.sans_emotion, ev=not a.sans_evenements)
    print(open(os.path.join(sortie, "compte_rendu.md")).read())
    print(f"Planches à lire : {sortie}/planche_0-3s.jpg et {sortie}/planche_film.jpg")


if __name__ == "__main__":
    main()
