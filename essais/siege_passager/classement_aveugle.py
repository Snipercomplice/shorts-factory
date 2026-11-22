#!/usr/bin/env python3
"""Classement à l'aveugle du niveau de dessin : Gemini reçoit une planche de cases mélangées (lettres A, B, ...), sans savoir
lesquelles viennent de Reels qui ont percé, et note chaque case. Sert au verdict R24 (images clés), en plus du jugement de Claude.
  python3 essais/siege_passager/classement_aveugle.py planche.jpg [--sortie verdict.json]"""
import base64, json, os, sys, urllib.request
MODELS = os.environ.get("JUGE_MODELES", "gemini-3.6-flash,gemini-3.5-flash,gemini-3-flash-preview").split(",")
PROMPT = """These are single frames (lettered A, B, C...) from different vertical animated short videos about cars, seen on a phone.
Judge each frame ONLY as an illustration: drawing quality, lighting, how clearly the main object reads at a glance,
how premium/adult it looks. Ignore subtitles. Answer JSON only:
{"scores": {"A": 1-10, ...}, "ranking": ["best letter", ..., "worst"], "weakest_reason": {"letter": "why it looks weaker, one line"},
 "same_production_quality": "do all frames look like the same production level? which ones stand out as lower, and why"}"""
def main():
    out = sys.argv[sys.argv.index("--sortie") + 1] if "--sortie" in sys.argv else None
    img = [a for a in sys.argv[1:] if not a.startswith("--") and a != out][0]
    parts = [{"text": PROMPT}, {"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(open(img, "rb").read()).decode()}}]
    body = json.dumps({"contents": [{"parts": parts}], "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"}}).encode()
    for m in MODELS:
        try:
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", data=body,
                                         headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
            r = json.load(urllib.request.urlopen(req, timeout=240))
            txt = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"] if not p.get("thought"))
            v = json.loads(txt[txt.find("{"):txt.rfind("}") + 1]); v["_modele"] = m
            print(json.dumps(v, ensure_ascii=False, indent=1))
            if out: json.dump(v, open(out, "w"), ensure_ascii=False, indent=1)
            return 0
        except Exception as e: print(m, "échec :", e, file=sys.stderr)
    return 1
if __name__ == "__main__": sys.exit(main())
