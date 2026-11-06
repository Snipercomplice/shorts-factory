#!/usr/bin/env python3
"""Lecture à l'aveugle d'une comédie muette : Gemini reçoit les planches (sans script, sans son) et raconte ce qu'il voit.
  python3 essais/moustique/lecture_aveugle.py planche_1ips.png [planche_detail.png ...] [--sortie verdict.json]
Même appel que tools/critique_planche.py (clé injectée par le proxy, modèles de repli identiques). Le verdict est un avis
de lecture, pas un oracle : il sert à repérer un gag illisible ou un contresens avant de montrer la vidéo à h."""
import base64, json, os, sys, urllib.request

MODELS = os.environ.get("JUGE_MODELES", "gemini-3.6-flash,gemini-3.5-flash,gemini-3-flash-preview,gemini-3.8-flash").split(",")
PROMPT = """You are watching frames from a short SILENT animated video (it is NOT meant to be funny: judge beauty and clarity instead) (vertical, 7.5 seconds). The first image shows one frame per
second, in reading order (left to right, top to bottom). Any further image shows a detail at 10 frames per second.
You have no script, no sound and no title. Answer in JSON only:
{"story": "what happens, in order, in 3-6 sentences",
 "process": "what physical process do you think is shown, and what is the relation between the two shots",
 "unclear": ["anything you could not read or misunderstood, each as one short item"],
 "readable_on_phone": 1-10,
 "beautiful": 1-10,
 "loop": "does the last frame connect back to the first? yes/no + why",
 "one_fix": "the single change that would most improve readability or beauty"}"""


def part(path):
    mime = "image/png" if path.lower().endswith(".png") else "image/jpeg"
    return {"inline_data": {"mime_type": mime, "data": base64.b64encode(open(path, "rb").read()).decode()}}


def main():
    out = sys.argv[sys.argv.index("--sortie") + 1] if "--sortie" in sys.argv else None
    args = [a for a in sys.argv[1:] if not a.startswith("--") and a != out]
    parts = [{"text": PROMPT}] + [part(p) for p in args]
    body = json.dumps({"contents": [{"parts": parts}], "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"}}).encode()
    for model in MODELS:
        try:
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=body,
                                         headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
            r = json.load(urllib.request.urlopen(req, timeout=240))
            txt = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"] if not p.get("thought"))
            verdict = json.loads(txt[txt.find("{"):txt.rfind("}") + 1]); verdict["_modele"] = model; verdict["_usage"] = r.get("usageMetadata", {})
            print(json.dumps(verdict, ensure_ascii=False, indent=1))
            if out: json.dump(verdict, open(out, "w"), ensure_ascii=False, indent=1)
            return 0
        except Exception as e:  # noqa: BLE001 — modèle suivant
            print(f"{model} : {str(e)[:160]}", file=sys.stderr)
    return 3


if __name__ == "__main__":
    sys.exit(main())
