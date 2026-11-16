#!/usr/bin/env python3
"""Lecture à l'aveugle du Reel « « In a mirror, your eyes never move » (expérience hors niche) » : Gemini reçoit la planche SANS textes ni son (film.html --set MUET=1) et dit ce qu'il comprend.
  python3 essais/yeux/lecture_aveugle.py planche_muette.png [--sortie verdict.json]
Même appel que essais/moustique/lecture_aveugle.py ; avis de lecture, pas un oracle (leçon A10)."""
import base64, json, os, sys, urllib.request
MODELS = os.environ.get("JUGE_MODELES", "gemini-3.6-flash,gemini-3.5-flash,gemini-3-flash-preview,gemini-3.8-flash,gemini-2.5-flash").split(",")
PROMPT = """You are watching 35 frames (one per second), in reading order, from a 35-second vertical animated video. You have NO script, NO sound, NO on-screen text.
Answer in JSON only:
{"story": "what happens, in order, in 3-6 sentences",
 "problem": "what surprising fact or idea the video is about, if you can tell",
 "fix": "what the viewer is invited to do at the end, if you can tell",
 "first_frame": "what you understand from the first frame alone, and whether it makes you want to see the next one",
 "unclear": ["anything you could not read or misunderstood, each as one short item"],
 "readable_on_phone": 1-10,
 "one_fix": "the single change that would most improve readability"}"""
def part(p): return {"inline_data": {"mime_type": "image/png", "data": base64.b64encode(open(p, "rb").read()).decode()}}
def main():
    out = sys.argv[sys.argv.index("--sortie") + 1] if "--sortie" in sys.argv else None
    args = [a for a in sys.argv[1:] if not a.startswith("--") and a != out]
    body = json.dumps({"contents": [{"parts": [{"text": PROMPT}] + [part(p) for p in args]}], "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"}}).encode()
    for model in MODELS:
        try:
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=body, headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
            r = json.load(urllib.request.urlopen(req, timeout=240))
            txt = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"] if not p.get("thought"))
            v = json.loads(txt[txt.find("{"):txt.rfind("}") + 1]); v["_modele"] = model; v["_usage"] = r.get("usageMetadata", {})
            print(json.dumps(v, ensure_ascii=False, indent=1))
            if out: json.dump(v, open(out, "w"), ensure_ascii=False, indent=1)
            return 0
        except Exception as e: print(model, "→", str(e)[:120], file=sys.stderr)
    return 1
if __name__ == "__main__": sys.exit(main())
