#!/usr/bin/env python3
"""Voix d'une vidéo longue (chaîne FR) par morceaux : appelé par `voix_gemini.py --long` (checkpoints 3.1-3.3, 3.6, B4).
  python3 tools/voix_gemini.py --long episodes_fr/<id>              # génère les morceaux manquants, assemble voix.mp3
  python3 tools/voix_gemini.py --long episodes_fr/<id> --sec        # n'appelle pas Gemini : montre les consignes envoyées
  python3 tools/voix_gemini.py --long episodes_fr/<id> --refaire c3p2   # régénère ce paragraphe seul (payant)
  python3 tools/voix_gemini.py --long episodes_fr/<id> --assembler  # réassemble sans rien générer

Règles (guide docs/video_longue_fr.md §4, mesures du 1/11) :
- voix Gemini `Algieba`, modèle `gemini-3.8-flash-tts` SEUL (le modèle de secours change le timbre), gabarit
  AUDIO PROFILE / THE SCENE / DIRECTOR'S NOTES / TRANSCRIPT (sans lui, Gemini lit les consignes à voix haute) ;
- un appel par paragraphe (0 morceau > 70 s : refusé AVANT de payer si l'estimation dépasse), la phrase d'avant donnée
  en contexte (« ne pas la lire »), profil par type de passage (récit plus vif, explication posée, révélation plus
  basse et plus lente), la ligne « à retenir » plus lente ;
- prononciation (B4) : `episodes_fr/prononciation_commune.json` puis `episodes_fr/<id>/prononciation.json`
  ({"remplacements": {"CO": "cé-o", …}}), mot entier, avant l'envoi ; les chiffres restants sont écrits en lettres ;
- mesures par morceau : débit (mots ÷ durée sans les silences de bord) 2,5-3,0 mots/s (2,2-3,0 si le paragraphe porte la
  ligne à retenir), F0 médiane à ≤ 1 demi-ton de la médiane des morceaux ; hors bornes = nouvelle prise, 3 au plus
  (`--essais`), on garde la meilleure, puis `atempo` dans ±6 % si le débit reste hors bornes ;
- assemblage : chaque morceau normalisé à −16 LUFS, 0,4 s entre phrases (dans le morceau, laissé à Gemini),
  1,0 s entre paragraphes, 1,8 s entre chapitres ; chaque morceau y est ralenti à 2,7 mots/s au plus,
  sauf le 1er chapitre, accéléré jusqu'à 3,0 (atempo total ≤ 6 %, le morceau en cache ne change pas ; h, 2/11) ;
  avec `debit_cible` dans script.json (h, 17/11 : version « B » du duel de débit, défaut des nouveaux épisodes à 3,0),
  chaque morceau est amené à cette cible (atempo total ≤ 10 %), prises refaites sous cible − 0,25, consigne inchangée
  (la consigne « plus vive », version C du duel, sonnait plus synthétique) ; ALERTE si le débit médian reste sous la cible ; sorties `voix.mp3` (dans le dossier de l'épisode, à garder dans
  git : la régénérer coûte) et `voix_morceaux.json` (début, fin, débit, F0, essais de chaque morceau).
Les morceaux sont gardés dans /mnt/project-files/voix/<id>/morceaux/ (sinon build/<id>_long/voix/), avec l'empreinte du
texte envoyé : relancer ne repaie jamais un morceau inchangé. Une prise ratée ne se relance pas en boucle : 3 essais,
puis le rapport dit quoi écouter. Contrôle suivant : `qa_voice.py --long` (Whisper, mots à risque)."""
import base64
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio_lib as A
import long_lib as L
import nombres_fr as N

VOICE, MODEL, SR = "Algieba", "gemini-3.8-flash-tts", 24000
DEBIT = (2.5, 3.0)
DEBIT_CLE = (2.2, 3.0)
DEBIT_C1 = (2.8, 3.3)  # 1er chapitre : prises plus vives acceptées (h, 2/11 : « le début trop lent »)
F0_TOL = 1.0
MAX_S = 70
ATEMPO_MAX = 0.06
DEBIT_POSE = 2.7       # à l'assemblage, un morceau plus rapide est ralenti jusqu'ici (atempo total ≤ 6 %) ;
DEBIT_OUVERTURE = 3.0  # … sauf le 1er chapitre, accéléré jusqu'ici. h, 2/11 : « j'aime vraiment bien la manière de
                       # parler, l'intonation […] juste le début je trouve ça trop lent » (Algieba seul : ~2,8 mots/s)
# Mode « cible » (script.json `debit_cible`, h 17/11 : « 1 B » sur le duel voix/_duel_debit) : même consigne, même
# prise, amenée à la cible à l'assemblage. ≤ 10 % d'atempo (B = +3 %) : au-delà la prise est refaite.
ATEMPO_MAX_CIBLE = 0.10
PAUSE_PARA, PAUSE_CHAP = L.PAUSE_PARAGRAPHE, L.PAUSE_CHAPITRE


def bornes(p, cible):
    """Bornes de débit d'une prise (avant assemblage)."""
    if cible:
        return (cible - 0.45, cible) if p["cle"] else (cible - 0.25, cible + 0.2)
    return DEBIT_CLE if p["cle"] else DEBIT_C1 if p["ci"] == 0 else DEBIT


def facteur_assemblage(p, m, cible):
    """Atempo appliqué à l'assemblage (le morceau en cache ne change pas)."""
    if cible:
        want = cible - 0.2 if p["cle"] else cible
        tot = max(1 - ATEMPO_MAX_CIBLE, min(1 + ATEMPO_MAX_CIBLE, m["atempo"] * want / m["debit"]))
        return tot / m["atempo"]
    if p["ci"] == 0 and m["debit"] < DEBIT_OUVERTURE:
        return min((1 + ATEMPO_MAX) / m["atempo"], DEBIT_OUVERTURE / m["debit"])
    if p["ci"] > 0 and m["debit"] > DEBIT_POSE:
        return max((1 - ATEMPO_MAX) / m["atempo"], DEBIT_POSE / m["debit"])
    return 1.0
TARGET_LUFS = -16.0

BASE = """# AUDIO PROFILE
A calm, grounded French male narrator (native speaker from France, standard Parisian accent) for a high-quality
French documentary YouTube channel about how everyday objects work and what they cost or risk.
## THE SCENE
A quiet room. He explains to one attentive viewer, sitting close, like the best French science documentaries:
trustworthy, warm, never selling anything.
### DIRECTOR'S NOTES
Language: French from France. Correct liaisons, numbers read in full, no anglicised vowels.
Style: posed, clear and natural; never robotic, never an announcer, never a sales voice. Light stress on the last
word of each group of words, as French prosody does.
Pace: slow and posed, about two and a half words per second, natural pauses of about half a second between sentences.
{profil}
{contexte}
#### TRANSCRIPT
"""
PROFILS = {
    "recit": "Passage type: STORY. A little more alive and concrete, as if the scene were happening now; still calm.",
    "explication": "Passage type: EXPLANATION. Even, patient and precise; let each idea land before the next.",
    "outro": "Passage type: SIGN-OFF. Warm and friendly, a light smile in the voice, like saying goodbye to a regular viewer.",
    "revelation": "Passage type: REVEAL. A touch lower and slower; a short breath before the key point, then say it plainly.",
}


def morceaux_dir(s):
    base = "/mnt/project-files/voix" if os.path.isdir("/mnt/project-files") and not s["id"].startswith("_") else os.path.join(L.ROOT, "build", f"{s['id']}_long", "voix")
    d = os.path.join(base, s["id"], "morceaux") if base.startswith("/mnt") else base
    os.makedirs(d, exist_ok=True)
    return d


def prononciation(ep_dir):
    rep = {}
    communs = [os.path.join(L.ROOT, "episodes_fr", "prononciation_commune.json"), os.path.join(os.path.dirname(os.path.abspath(ep_dir)), "prononciation_commune.json")]
    for p in list(dict.fromkeys(communs)) + [os.path.join(ep_dir, "prononciation.json")]:
        if os.path.exists(p):
            rep.update(json.load(open(p, encoding="utf-8")).get("remplacements", {}))
    return rep


def a_dire(text, rep):
    """Texte envoyé à la voix : remplacements de prononciation (mot entier), chiffres restants en lettres."""
    out = L.clean(text)
    for k in sorted(rep, key=len, reverse=True):
        out = re.sub(r"(?<![\w])" + re.escape(k) + r"(?![\w])", rep[k], out)
    out = re.sub(r"\d+", lambda m: N.en_lettres(int(m.group(0))), out)
    return out


def paragraphes(s, rep):
    """[{id, chapitre, ci, profil, texte, mots, cle, contexte}] dans l'ordre."""
    ph = L.phrases(s)
    out = []
    for c in s["chapitres"]:
        for p in c["paragraphes"]:
            items = [x for x in ph if x["paragraphe"] == p["id"]]
            prev = out[-1]["texte_dit"].split(". ")[-1] if out else ""
            out.append({"id": p["id"], "chapitre": c["id"], "ci": items[0]["ci"], "profil": p.get("profil", "explication"),
                        "texte": " ".join(a_dire(x["text"], rep) for x in items),
                        "texte_dit": " ".join(x["dit"] for x in items),
                        "mots": sum(len(L.words(x["dit"])) for x in items),
                        "cle": s.get("ligne_cle") in {x["key"] for x in items},
                        "cle_texte": next((a_dire(x["text"], rep) for x in items if x["key"] == s.get("ligne_cle")), None),
                        "contexte": prev})
    return out


def consigne(p):
    ctx = (f'Context, DO NOT read it aloud: the previous sentence of the film was « {p["contexte"]} ». Continue in exactly '
           "the same voice, pitch and energy, as if there had been no cut.") if p["contexte"] else \
        "This is the very first paragraph of the film: start calm and present, no announcer tone."
    prof = PROFILS.get(p["profil"], PROFILS["explication"])
    if p["cle_texte"]:
        prof += (f' The sentence « {p["cle_texte"]} » is the ONE the viewer must remember: take a clear half-second breath '
                 "before it, then say it slower and a little lower, every word distinct, like a verdict.")
    return BASE.format(profil=prof, contexte=ctx) + p["texte"]


def appel(text):
    body = {"contents": [{"parts": [{"text": text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
    for k in range(4):   # 429/5xx : attendre (lire le corps : « limit: 0 » ou « PerDay » = inutile d'insister)
        try:
            r = json.load(urllib.request.urlopen(req, timeout=300))
            return A.pcm_gemini(base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]), SR)
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:400]
            if e.code == 429 and ("limit: 0" in msg or "PerDay" in msg):
                raise SystemExit(f"quota Gemini épuisé pour aujourd'hui ({MODEL}) : {msg}")
            if e.code in (429, 500, 502, 503) and k < 3:
                time.sleep(10 * 2 ** k)
                continue
            raise SystemExit(f"Gemini {e.code} : {msg}")


def mesure(x, mots):
    y = A.trim(x, SR)
    d = len(y) / SR
    f0, plage = A.f0_stats(y, SR)
    return {"duree": round(d, 2), "debit": round(mots / d, 2) if d else 0, "f0": round(f0, 1), "plage_dt": round(plage, 1)}


def atempo(x, facteur):
    import subprocess
    import tempfile
    import soundfile as sf
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/a.wav", x, SR)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{d}/a.wav", "-af", f"atempo={facteur:.4f}", f"{d}/b.wav"], check=True)
        y, _ = sf.read(f"{d}/b.wav", dtype="float32")
    return y


def main(argv):
    ep_dir = next(a for a in argv if not a.startswith("--") and a not in ("--long",) and not re.fullmatch(r"c\d+p\d+", a))
    sec = "--sec" in argv
    only_assemble = "--assembler" in argv
    refaire = {a for a in argv if re.fullmatch(r"c\d+p\d+", a)}
    essais = int(argv[argv.index("--essais") + 1]) if "--essais" in argv else 3
    s = L.load(ep_dir)
    cible = s.get("debit_cible")
    rep = prononciation(ep_dir)
    paras = paragraphes(s, rep)
    # 3.1 refus avant de payer : un paragraphe estimé > 70 s se coupe en deux dans le texte
    trop = [p["id"] for p in paras if p["mots"] / 2.6 > MAX_S]
    if trop:
        raise SystemExit(f"ALERTE 3.1 : paragraphes estimés à plus de {MAX_S} s ({', '.join(trop)}) : les couper dans script.json avant la voix")
    if sec:
        for p in paras[:3]:
            print(f"--- {p['id']} ({p['mots']} mots, ~{p['mots'] / 2.6:.0f} s)\n{consigne(p)}\n")
        print(f"{len(paras)} paragraphes, {sum(p['mots'] for p in paras)} mots ; rien n'a été envoyé (--sec)")
        return 0
    md = morceaux_dir(s)
    meta_p = os.path.join(md, "morceaux.json")
    meta = json.load(open(meta_p)) if os.path.exists(meta_p) else {}
    import soundfile as sf
    for p in paras:
        texte = consigne(p)
        h = hashlib.sha256((MODEL + VOICE + texte).encode()).hexdigest()[:16]
        wav = os.path.join(md, f"{p['id']}.wav")
        m = meta.get(p["id"], {})
        if os.path.exists(wav) and m.get("empreinte") == h and p["id"] not in refaire:
            continue
        if only_assemble:
            raise SystemExit(f"{p['id']} : morceau absent ou texte changé, impossible d'assembler sans générer")
        lo, hi = bornes(p, cible)
        ref_f0 = [v["f0"] for k, v in meta.items() if k != p["id"] and v.get("f0") == v.get("f0") and v.get("f0")]
        f0_ref = float(np.median(ref_f0)) if len(ref_f0) >= 2 else None
        best, best_score, tries = None, None, []
        for k in range(essais):
            x = appel(texte)
            mm = mesure(x, p["mots"])
            dt = abs(A.semitones(mm["f0"], f0_ref)) if f0_ref and mm["f0"] == mm["f0"] else 0.0
            ecart = max(0.0, lo - mm["debit"], mm["debit"] - hi) / 0.1 + max(0.0, dt - F0_TOL)
            tries.append({**mm, "ecart_dt": round(dt, 2)})
            print(f"  {p['id']} essai {k + 1} : {mm['debit']} mots/s, F0 {mm['f0']} Hz ({dt:+.2f} demi-ton), {mm['duree']} s", flush=True)
            if best is None or ecart < best_score:
                best, best_score = x, ecart
            if ecart == 0:
                break
        y = A.trim(best, SR)
        mm = mesure(y, p["mots"])
        fac = 1.0
        if not lo <= mm["debit"] <= hi:
            want = lo if mm["debit"] < lo else hi
            fac = max(1 - ATEMPO_MAX, min(1 + ATEMPO_MAX, want / mm["debit"]))
            y = atempo(y, fac)
            mm = mesure(y, p["mots"])
        sf.write(wav, y, SR)
        meta[p["id"]] = {**mm, "empreinte": h, "essais": len(tries), "prises": tries, "atempo": round(fac, 3),
                         "hors_bornes": not lo <= mm["debit"] <= hi}
        json.dump(meta, open(meta_p, "w"), indent=1)
    # ---- assemblage
    parts, out, t = [], [], 0.0
    for i, p in enumerate(paras):
        y, _ = sf.read(os.path.join(md, f"{p['id']}.wav"), dtype="float32")
        m = meta[p["id"]]
        fac2 = facteur_assemblage(p, m, cible)
        if abs(fac2 - 1) > 0.001:
            y = atempo(y, fac2)
        else:
            fac2 = 1.0
        debit = round(m["debit"] * fac2, 2)
        y = A.normalize(y, SR, TARGET_LUFS)
        if i:
            gap = PAUSE_CHAP if p["ci"] != paras[i - 1]["ci"] else PAUSE_PARA
            parts.append(np.zeros(int(gap * SR), np.float32))
            t += gap
        parts.append(y)
        out.append({"paragraphe": p["id"], "chapitre": p["chapitre"], "profil": p["profil"], "debut": round(t, 3),
                    "fin": round(t + len(y) / SR, 3), "mots": p["mots"], "debit": debit, "f0": m["f0"],
                    "plage_dt": m["plage_dt"], "essais": m["essais"], "atempo": round(m["atempo"] * fac2, 3),
                    "hors_bornes": m["hors_bornes"],
                    "bruits": A.bruits(y, SR)})
        t += len(y) / SR
    parts.append(np.zeros(int(0.9 * SR), np.float32))
    voix = np.concatenate(parts)
    peak = np.abs(voix).max()
    if peak > 0.98:
        voix *= 0.98 / peak
    A.write(os.path.join(ep_dir, "voix.mp3"), voix, SR)
    f0s = [o["f0"] for o in out if o["f0"] == o["f0"]]
    med = float(np.median(f0s)) if f0s else float("nan")
    alerts = 0
    for o in out:
        o["ecart_f0_dt"] = round(A.semitones(o["f0"], med), 2) if o["f0"] == o["f0"] else None
        po = next(p for p in paras if p["id"] == o["paragraphe"])
        lo, hi = (cible - 0.65, cible + 0.1) if cible and po["cle"] else (cible - 0.1, cible + 0.1) if cible else \
            DEBIT_CLE if po["cle"] else DEBIT_C1 if po["ci"] == 0 else DEBIT
        flags = []
        if not lo <= o["debit"] <= hi:
            flags.append(f"débit {o['debit']} hors {lo}-{hi}")
        if o["ecart_f0_dt"] is not None and abs(o["ecart_f0_dt"]) > F0_TOL:
            flags.append(f"F0 à {o['ecart_f0_dt']:+.2f} demi-ton de la médiane (couture audible)")
        if o["bruits"]:
            flags.append(f"bruit dans la prise à {', '.join(f'{a:.1f} s' for a, _ in o['bruits'])} (clic, fin de fichier lue comme du son)")
        if o["fin"] - o["debut"] > MAX_S:
            flags.append(f"{o['fin'] - o['debut']:.0f} s (> {MAX_S})")
        if flags:
            alerts += 1
            print(f"  ALERTE    {o['paragraphe']} : {', '.join(flags)} → écouter, puis --refaire {o['paragraphe']}")
    if cible:
        med_debit = float(np.median([o["debit"] for o in out]))
        if med_debit < cible - 0.05:
            alerts += 1
            print(f"  ALERTE    débit médian {med_debit:.2f} mots/s sous la cible {cible} (h, 17/11) : refaire les morceaux lents")
    json.dump({"voix": VOICE, "modele": MODEL, "debit_cible": cible, "f0_mediane": round(med, 1), "total": round(len(voix) / SR, 2), "morceaux": out},
              open(os.path.join(ep_dir, "voix_morceaux.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"voix.mp3 : {L.mmss(len(voix) / SR)}, {len(out)} morceaux, F0 médiane {med:.0f} Hz, {alerts} ALERTE"
          + (" → qa_voice.py --long ensuite" if not alerts else ""))
    return 1 if alerts else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
