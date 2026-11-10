#!/usr/bin/env python3
"""Image botanique par Gemini (clé injectée par le proxy cloud).
Usage : python3 essais/jasmin/image_gemini.py sortie.png "prompt" [--ref image.png ...] [--modele gemini-3-pro-image]
Avec --ref : édition / variation qui garde le cadrage de l'image de référence.
"""
import sys, json, base64, urllib.request, os
a = sys.argv[1:]
out, prompt = a[0], a[1]
refs, modele = [], "gemini-3-pro-image"
i = 2
while i < len(a):
    if a[i] == "--ref": refs.append(a[i+1]); i += 2
    elif a[i] == "--modele": modele = a[i+1]; i += 2
    else: i += 1
parts = []
for r in refs:
    mt = "image/png" if r.endswith(".png") else "image/jpeg"
    parts.append({"inlineData": {"mimeType": mt, "data": base64.b64encode(open(r, "rb").read()).decode()}})
parts.append({"text": prompt})
body = {"contents": [{"parts": parts}],
        "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "9:16", "imageSize": "2K"}}}
req = urllib.request.Request(
    f"https://generativelanguage.googleapis.com/v1beta/models/{modele}:generateContent",
    data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "proxy")})
try:
    r = json.load(urllib.request.urlopen(req, timeout=300))
except urllib.error.HTTPError as e:
    sys.exit(f"HTTP {e.code}: {e.read().decode()[:600]}")
for p in r["candidates"][0]["content"]["parts"]:
    if "inlineData" in p:
        open(out, "wb").write(base64.b64decode(p["inlineData"]["data"]))
        print(out, p["inlineData"]["mimeType"], r.get("usageMetadata", {}).get("totalTokenCount"))
        break
else:
    sys.exit("pas d'image : " + json.dumps(r)[:600])
