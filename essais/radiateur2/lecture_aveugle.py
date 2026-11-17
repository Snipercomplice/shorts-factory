#!/usr/bin/env python3
"""Lecture à l'aveugle du Reel « le second radiateur » (en_ep71_heater) : Gemini reçoit la planche AVEC les sous-titres mais SANS son (comme un téléphone en silencieux ; ce format est porté par les mots) et dit ce qu'il comprend.
  python3 essais/radiateur2/lecture_aveugle.py planche_muette.png [--sortie verdict.json]
Même appel que essais/moustique/lecture_aveugle.py ; avis de lecture, pas un oracle (leçon A10)."""
import base64, json, os, sys, urllib.request
MODELS = os.environ.get("JUGE_MODELES", "gemini-3.6-flash,gemini-3.5-flash,gemini-3-flash-preview,gemini-3.8-flash,gemini-2.5-flash").split(",")
PROMPT = """You are watching 25 frames (one per second, from 0.5 s), in reading order, from a 25-second vertical animated car video, watched with the sound OFF (subtitles visible). You have NO script and NO sound.
Answer in JSON only:
{"story": "what happens, in order, in 3-6 sentences",
 "problem": "what danger or mistake the video is about, if you can tell",
 "button": "which control in the car does the video point to, and what exactly should you do with it, and when?",
 "adult": "does it feel made for adults or for kids? why",
 "facts": "the facts or tips the video teaches, as a list",
 "share": "would you send it to someone? to whom and why",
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
