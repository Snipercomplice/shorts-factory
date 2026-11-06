#!/usr/bin/env python3
"""Voix du Reel jasmin : une prise par voix Gemini TTS, texte entier avec silences voulus, profil intime.
  python3 essais/jasmin/voix.py Kore build/jasmin/voix/kore.wav   [Sulafat | Despina | Aoede …]
Clé injectée par le proxy (cloud). Décodage selon le type renvoyé (WAV RIFF ou PCM brut, leçon du 2/11)."""
import base64, io, json, os, subprocess, sys, urllib.request, wave
TEXTE = """Why do they remove the jasmine… from jasmine tea?

Jasmine sambac only opens at dusk… when its scent is strongest.

So the fresh flowers are laid with the tea leaves… all night.

By morning… the flowers have given everything.

The flowers leave.  Their fragrance stays."""
PROFIL = """# AUDIO PROFILE
A warm, intimate narrator for a 20-second poetic short film about jasmine tea. Close to the microphone, soft, unhurried.
## THE SCENE
Night. Speaking quietly to one person, as if sharing something tender and a little secret. Not a documentary voice, not a sales voice.
### DIRECTOR'S NOTES
Style: gentle wonder. The first line is a genuine, curious question, light, slightly puzzled. Then slow down and soften.
Leave real silences where the ellipses are (about one second each) and a longer breath between paragraphs.
The last two sentences are the heart: say "The flowers leave." with quiet restraint, a small pause, then "Their fragrance stays."
even softer, almost a smile, no emphasis, no drama. Never rushed, never theatrical, never sad.
Pace: slow, about 2.3 words per second, with the silences above.
#### TRANSCRIPT
"""
voice, out = sys.argv[1], sys.argv[2]
body = {"contents": [{"parts": [{"text": PROFIL + TEXTE}]}],
        "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash-tts:generateContent",
    data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
r = json.load(urllib.request.urlopen(req, timeout=180))
part = r["candidates"][0]["content"]["parts"][0]["inlineData"]; pcm = base64.b64decode(part["data"])
if pcm[:4] == b"RIFF": w = wave.open(io.BytesIO(pcm)); pcm = w.readframes(w.getnframes())
w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close()
print(out, part.get("mimeType"), round(len(pcm) / 48000, 2), "s")
