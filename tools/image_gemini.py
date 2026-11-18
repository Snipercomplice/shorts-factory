#!/usr/bin/env python3
"""Image générée par Gemini (API, proxy du cloud) pour une miniature de vidéo longue FR (17/11).

Usage :
  python3 tools/image_gemini.py <sortie.png> "<consigne>" [image_de_reference.png …] [--modele gemini-3-pro-image] [--format 16:9]

Règles (h, 17/11 : nos miniatures en aplats étaient « à des années-lumière ») : illustration riche, style film 3D
stylisé (jamais photoréaliste : pas de faux vrais gens, pas de divulgation « contenu réaliste » à faire), un seul point
focal lisible en petit, AUCUN texte dans l\x27image (le texte se pose après, police Anton, studio/fonts/anton/). Un appel =
une image payante : ne pas relancer en boucle, garder les essais. Licence : contenu généré par l\x27API Gemini, usage
commercial permis par les conditions de l\x27API (Google ne revendique pas les sorties) ; filigrane SynthID invisible.
Contrôle ensuite : tools/miniature_fil.py."""
import base64
import json
import sys
import urllib.request


def main(argv):
    model = argv[argv.index("--modele") + 1] if "--modele" in argv else "gemini-3-pro-image"
    fmt = argv[argv.index("--format") + 1] if "--format" in argv else "16:9"
    pos = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] not in ("--modele", "--format"))]
    out, prompt, refs = pos[0], pos[1], pos[2:]
    parts = [{"text": prompt}] + [{"inline_data": {"mime_type": "image/png", "data": base64.b64encode(open(r, "rb").read()).decode()}} for r in refs]
    body = {"contents": [{"parts": parts}], "generationConfig": {"responseModalities": ["IMAGE", "TEXT"], "imageConfig": {"aspectRatio": fmt}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": "x"})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=300))
    except urllib.error.HTTPError as e:
        raise SystemExit(f"Gemini {e.code} : {e.read()[:400]}")
    for p in d["candidates"][0]["content"]["parts"]:
        if "inlineData" in p:
            open(out, "wb").write(base64.b64decode(p["inlineData"]["data"]))
            print("ok", out)
            return 0
    raise SystemExit("pas d'image dans la réponse")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
