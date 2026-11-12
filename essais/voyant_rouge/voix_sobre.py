#!/usr/bin/env python3
"""Voix définitive du film « Le voyant rouge » : Gemini TTS, voix Kore (celle de la chaîne), profil « sobre ».

Usage (depuis essais/voyant_rouge/) :
  python3 voix_sobre.py            # → son/voix/01_hook.wav … 06_geste.wav (une prise par phrase de script.json)
  python3 voix_sobre.py grippe     # refait seulement la phrase « grippe »
puis : node mixer.mjs --voix-dir son/voix

Une prise par phrase : mixer.mjs place chacune à son repère sans calage Whisper, et une phrase ratée se refait seule.
Le profil « sobre » vit ici pour ne pas toucher tools/voix_gemini.py tant que h n'a pas validé le ton
(LISEZMOI.md, étape 1). Même modèle, même voix, même décodage du WAV (C2PA) que l'outil du dépôt.
La clé n'est jamais dans le code : le proxy du cloud injecte x-goog-api-key ; ailleurs, GEMINI_API_KEY.
"""
import base64, io, json, os, subprocess, sys, time, urllib.error, urllib.request, wave

VOICE, MODEL = "Kore", "gemini-3.8-flash-tts"
PROFIL = """# AUDIO PROFILE
A calm, serious American narrator for a short animated car explainer.
## THE SCENE
Talking quietly to one driver, at night.
### DIRECTOR'S NOTES
Style: plain, measured, no hype, no smile, no announcer voice; let the facts carry the weight.
Pace: steady and unhurried, but never slow: about 175 words per minute. Short pauses, a quarter of a second, between sentences.
{extra}#### TRANSCRIPT
"""
VERDICT = ("This line is the verdict the listener must remember. Say it a little slower and lower, "
           "every word distinct. No drama, no whisper.\n")


def prise(texte, extra=""):
    body = {"contents": [{"parts": [{"text": PROFIL.format(extra=extra) + texte}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
    for essai in range(3):   # quota gratuit capricieux : 429/502 ne produisent rien, donc rien de facturé à relancer
        try:
            r = json.load(urllib.request.urlopen(req, timeout=180)); break
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503) or essai == 2:
                raise
            time.sleep(20 * (essai + 1))
    pcm = base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    if pcm[:4] == b"RIFF":   # WAV + bloc C2PA : ne garder que les échantillons (sinon clic en tête, bruit en fin)
        w = wave.open(io.BytesIO(pcm)); pcm = w.readframes(w.getnframes())
    return pcm


def main():
    script = json.load(open("script.json"))
    seules = set(sys.argv[1:])
    os.makedirs("son/voix", exist_ok=True)
    for i, l in enumerate(script["lines"], 1):
        if seules and l["key"] not in seules:
            continue
        extra = VERDICT if l["text"] == script.get("ligne_cle") else ""
        pcm = prise(l["text"], extra)
        brut, out = f"son/voix/{i:02d}_{l['key']}.brut.wav", f"son/voix/{i:02d}_{l['key']}.wav"
        w = wave.open(brut, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close()
        # silences de tête et de queue retirés : la phrase commence pile à son repère « at »
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", brut, "-af",
                        "silenceremove=start_periods=1:start_threshold=-50dB,areverse,"
                        "silenceremove=start_periods=1:start_threshold=-50dB,areverse", out], check=True)
        os.remove(brut)
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out],
                                 capture_output=True, text=True).stdout)
        fin = l["at"] + d
        print(f"{l['key']:8} {d:5.2f} s  fin {fin:5.2f} / limite {l['max_end']}  {'ok' if fin <= l['max_end'] else 'DÉBORDE'}")


if __name__ == "__main__":
    main()
