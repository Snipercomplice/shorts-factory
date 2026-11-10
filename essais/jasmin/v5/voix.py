#!/usr/bin/env python3
"""Voix Kore (Gemini TTS, clé injectée par le proxy) du film jasmin V5 : une prise par phrase, pour les poser
librement sur les plans. Profil calme et émerveillé, à l'opposé du ton « explication auto ».

  python3 essais/jasmin/v5/voix.py DOSSIER_SORTIE      # → phrase1.wav, phrase2.wav, phrase3.wav (24 kHz mono)"""
import base64, io, json, os, sys, urllib.request, wave

PHRASES = ["It stays closed all day.",
           "At dusk, Arabian jasmine opens…",
           "…and fills the first hours of the night with its scent."]
PROFIL = """# AUDIO PROFILE
A soft-spoken American narrator for a short, quiet nature film about a single flower.
## THE SCENE
Late evening in a garden. Speaking close to one listener, almost a whisper, full of quiet wonder.
### DIRECTOR'S NOTES
Style: intimate, warm, unhurried, gentle smile in the voice. No announcer tone, no excitement, no sales voice.
Pace: slow, with air between words; let the last word of the line linger and fall softly.
#### TRANSCRIPT
"""
sortie = sys.argv[1]
os.makedirs(sortie, exist_ok=True)
for i, phrase in enumerate(PHRASES, 1):
    body = {"contents": [{"parts": [{"text": PROFIL + phrase}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Kore"}}}}}
    req = urllib.request.Request(
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash-tts:generateContent",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
    r = json.load(urllib.request.urlopen(req, timeout=180))
    pcm = base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    if pcm[:4] == b"RIFF":   # WAV + bloc C2PA : relire les seules trames
        w = wave.open(io.BytesIO(pcm)); pcm = w.readframes(w.getnframes())
    w = wave.open(os.path.join(sortie, "phrase%d.wav" % i), "wb")
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close()
    print("phrase%d.wav" % i, round(len(pcm) / 48000, 2), "s")
