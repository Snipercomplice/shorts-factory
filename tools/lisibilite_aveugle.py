#!/usr/bin/env python3
"""Test de compréhension à l'aveugle des images clés d'un Reel (filtre de h, 22/11 soir).

Règle : chaque image clé, SEULE, sans voix ni texte, doit dire en 1 s qui, quoi et où. Claude ne juge pas lui-même
(son auto-jugement mesurait le niveau de dessin, pas la lisibilité : airbag v2 abandonné). Deux appels séparés :
  1) Gemini voit l'image réduite à la taille d'un téléphone tenu en main (360×640), SANS AUCUN contexte, et décrit
     qui / quoi / où + ce qu'il croit que l'image veut faire comprendre ;
  2) un second appel, qui NE VOIT PAS l'image, compare cette description à l'intention écrite par Claude
     (--attendu) et rend « ok » seulement si qui, quoi et où correspondent sur le fond.
Une image ratée = on refait l'image ou on change de sujet (pas de discussion avec le juge).

Usage :
  python3 tools/lisibilite_aveugle.py img1.png "qui | quoi | où" [img2.png "qui | quoi | où" ...] [--out verdict.json]
Exemple :
  python3 tools/lisibilite_aveugle.py essais/levier/img/t0.png "un conducteur | force sur le levier de vitesses bloqué sur P, \
une dépanneuse attend | dans sa voiture, parking souterrain"
Sortie : JSON (stdout, et --out si donné) ; code 0 = toutes les images comprises, 1 = au moins une ratée, 2 = erreur.
Clé : en-tête x-goog-api-key injecté par le proxy dans le cloud (GEMINI_API_KEY ailleurs). Coût Claude ≈ 0 (on lit le verdict).
Modèles : JUGE_MODELES (liste, premier qui répond), comme tools/critique_planche.py.
"""
import base64, io, json, os, re, subprocess, sys, tempfile, time, urllib.request, urllib.error

MODELS = os.environ.get("JUGE_MODELES", "gemini-3.6-flash,gemini-3.5-flash,gemini-3-flash-preview,gemini-flash-latest,"
                        "gemini-3.5-flash-lite,gemini-flash-lite-latest").split(",")

DECRIRE = ("You see one still image for about one second, on a phone, with no sound and no caption. "
           "Answer as a first-time viewer, without guessing beyond what is visible. Return JSON with keys: "
           "\"who\" (who is in the image), \"what\" (what is happening, in one short sentence), \"where\" (where it is), "
           "\"focus\" (the single object or detail your eye goes to first), "
           "\"meaning\" (what you think the image wants you to understand, one sentence), "
           "\"unclear\" (anything you could not identify; empty string if none).")

COMPARER = ("A blind viewer described an image (they had no context). The author wrote what the image is meant to show "
            "(who | what | where). Decide, for each of who, what and where, whether the viewer understood the same thing "
            "on substance (synonyms are fine; a wrong object, a wrong action or a missing key element is not). "
            "'what' only passes if the viewer saw the key action or problem, not just the objects. Return JSON: "
            "{\"who\": true/false, \"what\": true/false, \"where\": true/false, \"why\": \"one short sentence\"}.\n\n"
            "AUTHOR INTENT: %s\n\nVIEWER DESCRIPTION: %s")


def _json(txt):
    txt = re.sub(r"^```(?:json)?|```$", "", txt.strip(), flags=re.M).strip()
    return json.loads(txt[txt.find("{"):txt.rfind("}") + 1])


def _appel(parts):
    err = ""
    for model in MODELS:
        for essai in range(2):
            body = json.dumps({"contents": [{"parts": parts}],
                               "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"}}).encode()
            req = urllib.request.Request(
                f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=body,
                headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
            try:
                r = json.load(urllib.request.urlopen(req, timeout=180))
                txt = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"] if not p.get("thought"))
                return model, _json(txt)
            except urllib.error.HTTPError as e:
                err = f"{model}: {e.code}"
                if e.code == 503 and essai == 0:
                    time.sleep(8); continue
                break
            except Exception as e:  # réponse illisible : modèle suivant
                err = f"{model}: {e}"[:160]; break
    raise RuntimeError("aucun modèle n'a répondu (" + err + ")")


def _telephone(path):
    """Réduit l'image à 360×640 (téléphone en main, regard d'une seconde) ; JPEG pour l'envoi."""
    out = tempfile.NamedTemporaryFile(suffix=".jpg", delete=False).name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-vf", "scale=360:-2", "-q:v", "3", out], check=True)
    with open(out, "rb") as f:
        return base64.b64encode(f.read()).decode()


def main(argv):
    out = None
    if "--out" in argv:
        i = argv.index("--out"); out = argv[i + 1]; argv = argv[:i] + argv[i + 2:]
    if not argv or len(argv) % 2:
        print(__doc__); return 2
    res, tout_ok = [], True
    for img, attendu in zip(argv[::2], argv[1::2]):
        m1, vu = _appel([{"inline_data": {"mime_type": "image/jpeg", "data": _telephone(img)}}, {"text": DECRIRE}])
        m2, v = _appel([{"text": COMPARER % (attendu, json.dumps(vu, ensure_ascii=False))}])
        ok = bool(v.get("who") and v.get("what") and v.get("where"))
        tout_ok &= ok
        res.append({"image": img, "attendu": attendu, "vu": vu, "verdict": v, "ok": ok, "modeles": [m1, m2]})
    s = json.dumps({"ok": tout_ok, "images": res}, ensure_ascii=False, indent=1)
    print(s)
    if out:
        with open(out, "w") as f:
            f.write(s + "\n")
    return 0 if tout_ok else 1


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except RuntimeError as e:
        print(e, file=sys.stderr); sys.exit(2)
