#!/usr/bin/env python3
"""Fait ÉCOUTER une bande-son par Gemini (Claude n'entend pas) : description horodatée de ce qui s'entend, et réponse à
des questions précises sur des repères. Avis CONSULTATIF : l'oreille de h reste le seul contrôle qui décide.

Usage :
  python3 tools/ecoute_mix.py film.mp4|son.wav --reperes "3.9-5.0:souffle de clim qui démarre" "9.1-14.0:turbine + air" \
          [--question "Le souffle de la clim est-il reconnaissable et assez fort ?"] [--modele gemini-3.5-flash]

Envoie l'audio en MP3 mono 96 kb/s (inline_data) à generateContent ; la clé n'est jamais dans le code (proxy cloud :
en-tête x-goog-api-key injecté ; ailleurs GEMINI_API_KEY). Réessaie sur 429/500/502/503. Sortie : texte sur stdout.
"""
import argparse, base64, json, os, subprocess, sys, time, urllib.error, urllib.request

CONSIGNE = """You are a professional film sound mixer reviewing the soundtrack of a 30-second animated Instagram Reel, listened to on a phone.
Listen to the whole audio carefully, then answer in French, concisely and concretely:
1. A timeline: every ~2 seconds, what you actually hear (voice, music, ambience, mechanical or air sounds) and which element dominates.
2. For each cue below, say whether the intended sound is clearly audible, how loud it is compared with the voice (inaudible / far below / below / equal / above), and whether a listener would recognize what it is.
3. Problems: anything masked, too loud, unnatural, cartoonish, clicks, abrupt cuts. Do not invent sounds you do not hear; say "je n'entends pas" when unsure.
Cues (seconds: intended sound):
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("media"); ap.add_argument("--reperes", nargs="*", default=[]); ap.add_argument("--question", default="")
    ap.add_argument("--modele", default="gemini-3.5-flash")
    a = ap.parse_args()
    mp3 = subprocess.run(["ffmpeg", "-v", "error", "-i", a.media, "-vn", "-ac", "1", "-b:a", "96k", "-f", "mp3", "-"], capture_output=True, check=True).stdout
    texte = CONSIGNE + "\n".join(f"- {r}" for r in a.reperes) + (f"\nExtra question: {a.question}" if a.question else "")
    body = {"contents": [{"parts": [{"text": texte}, {"inline_data": {"mime_type": "audio/mp3", "data": base64.b64encode(mp3).decode()}}]}]}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{a.modele}:generateContent"
    for essai in range(5):
        try:
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
            r = json.load(urllib.request.urlopen(req, timeout=120))
            print("".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"]))
            return
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and essai < 4:
                time.sleep(5 * (essai + 1)); continue
            sys.exit(f"Gemini {e.code} : {e.read()[:300]!r}")


if __name__ == "__main__":
    main()
