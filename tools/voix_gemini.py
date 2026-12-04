#!/usr/bin/env python3
"""Voix de la série par Gemini TTS (voix Kore, choisie par h le 28/10/2026 au test à l'aveugle n° 5).

Usage :
  python3 tools/voix_gemini.py episodes/<id>             # → episodes/<id>/voix.mp3 (montage YouTube)
  python3 tools/voix_gemini.py episodes/<id> --tiktok    # → episodes/<id>/voix_tiktok.mp3 (lignes TikTok insérées)
  python3 tools/voix_gemini.py --long episodes_fr/<id>   # vidéo longue FR : voix Algieba par paragraphe (tools/voix_long.py)
Script du moteur (tools/moteur_scripts.py, 18/11) : "direction" dans script.json remplace le profil (intonation et
émotion phrase par phrase, écrites depuis le champ "ton" de chaque ligne).
Dialogue à deux voix (17/11, Reel « ce que papa dit ») : dans script.json, "speakers": {"Narrator": "Kore", "Dad": "Algenib"}
et "speaker" sur chaque ligne ; "voice_style": "dialogue" ; une seule requête multiSpeakerVoiceConfig (même API, même licence).

Deux voix en deux requêtes (20/11, Reel jauge d'huile) : gemini-3.8-flash-tts refuse désormais le mode multiSpeaker sans
speech_metadata.speaker par partie (400) ; on génère chaque voix à part (VOIX_NOM=Charon python3 tools/voix_gemini.py dossier)
et on monte (essais/jauge/voix/montage.py).

Style court (23/11, doc Gemini 3.8 TTS « Prompting guide ») : si script.json porte "style" (chaîne, même vide ""),
le script passe par l'API Interactions : texte = transcription mot pour mot (balises en chevrons <short pause>, <breath>,
<chuckle> et MAJUSCULES d'accent permises), style d'une ligne dans speech_metadata.style, plus aucun bloc PROFILE ni
"direction" (la doc les donne comme première cause de dérive de voix). Comparatif : recherche/2026-11-23_manques_voix_humour_recit.md.

La clé n'est jamais dans le code : depuis le cloud, le proxy injecte l'en-tête x-goog-api-key.
Ailleurs, définir GEMINI_API_KEY. Pas de graine : chaque appel varie un peu, ne relancer que si la prise
est mauvaise (contrôle : tools/qa_voice.py puis écoute). Quota gratuit capricieux (429/502).

Registre des prises (4/12, h refuse la voix payante : ≈ 10 prises gratuites par jour et par modèle, partagées entre fils) :
chaque requête est notée dans /mnt/project-files/voix_quota.jsonl (build/voix_quota.jsonl hors projet), jour du quota
= jour à Los Angeles (remise à zéro à minuit, heure du Pacifique). Lecture : python3 tools/quota_voix.py.
"""
import base64, datetime, io, json, os, subprocess, sys, tempfile, urllib.error, urllib.request, wave

# VOIX_MODELE=gemini-2.5-flash-preview-tts : repli quand le quota gratuit du jour (10 requêtes/modèle) est épuisé (14/11)
VOICE, MODEL = os.environ.get("VOIX_NOM", "Kore"), os.environ.get("VOIX_MODELE", "gemini-3.8-flash-tts")
PROFILE = """# AUDIO PROFILE
A warm, confident American narrator for a viral car-explainer YouTube Short.
## THE SCENE
Talking straight to one curious viewer, like a friend sharing a surprising fact.
### DIRECTOR'S NOTES
Style: natural, conversational, genuine curiosity, emphasis on the numbers, slight smile. Never robotic, never announcer-like.
Pace: brisk and energetic, short natural pauses between sentences.
#### TRANSCRIPT
"""
# « conteur » (h, 30/10 : « une intonation comme les vidéos » virales, recette Zack D Films) : on raconte une scène
# que vit le spectateur, avec du suspense ; choisi par "voice_style": "conteur" dans script.json
PROFILES = {"conteur": """# AUDIO PROFILE
A captivating American storyteller narrating a viral animated explainer Short, in the style of the most popular
"what would happen if you…" animation channels.
## THE SCENE
Telling one viewer a tense little story that happens to THEM, as if it were unfolding right now.
### DIRECTOR'S NOTES
Style: immersive storytelling. Start gripping and slightly urgent, build tension on the problem, let a tiny pause
land before the twist that starts with "But", then deliver the reveal with a confident, satisfied tone. Emphasise the
key word at the end of each sentence. Warm, expressive, varied pitch, never flat, never robotic, never a sales voice.
Pace: lively, quick on the set-up, a touch slower on the reveal and the advice, short natural pauses between sentences.
#### TRANSCRIPT
""",
# « confidence » (17/11, Reels siège couché et galette) : la narratrice parle en « je » à un ami et avoue une erreur
# qu'elle faisait (touche perso, h 17/11 17:29). Voix de FEMME dite en toutes lettres : le profil « urgence » (vétéran
# pompier, voix grave) a fait sonner Kore comme un homme sur le capot (h 17/11 17:01 « la voix c'est devenu un homme »).
            "confidence": """# AUDIO PROFILE
A young American woman, late twenties, with a bright, clear, light female voice and a lively, expressive pitch,
telling a close friend something she learned the hard way. Keep her voice light and feminine throughout: never deep,
never husky, never low, never whispered.
## THE SCENE
Daytime, chatting with one friend. Not a presenter, not an ad: a real person talking, slightly amused at herself.
### DIRECTOR'S NOTES
Style: conversational and intimate, like a voice note to a friend. The first sentence pulls the listener in with quiet
intrigue. The "I" sentence is a small honest confession, with a hint of a self-aware smile. The sentence starting with
"But" turns serious and plain, no drama. The last sentence is relaxed and friendly. Never a sales voice, never a lecture.
Pace: natural speaking speed, small breaths between sentences, a short beat before "But".
#### TRANSCRIPT
""",
# « nature » (12/11, Reel explicatif jasmin) : film d'animation poétique et botanique, la voix émerveille sans vendre
            "nature": """# AUDIO PROFILE
A warm, gentle American narrator for a beautiful animated nature Short about a flower, close to a calm documentary storyteller.
## THE SCENE
Late evening in a quiet garden. Sharing a small secret of nature with one viewer, softly amazed by it.
### DIRECTOR'S NOTES
Style: intimate, warm, quietly amazed, a hint of a smile. Let the question land with real curiosity. Never a sales voice, never childish, never dramatic.
Pace: natural and flowing, like a good short-video narrator: never slow, never rushed, only brief breaths between sentences, a short pause after the question.
#### TRANSCRIPT
""",
# « urgence » (17/11, Reel capot qui fume) : narratrice qui prévient une amie, parlé naturel (v2 : la v1 « pompier vétéran » sonnait comme un homme)
            "urgence": """# AUDIO PROFILE
A woman in her thirties, the series narrator: warm, low-pitched but clearly female, American, close to the microphone.
She talks like a real person warning a friend she cares about, not like a trailer, a firefighter or an announcer.
## THE SCENE
Night, roadside. Smoke is coming out of the hood and the listener's hand is already on the latch.
### DIRECTOR'S NOTES
Style: natural, conversational, quietly urgent; contractions sound relaxed ("Smoke's", "hand's", "can't"). Never shouting,
never dramatic, never a sales voice. "Don't." is a calm, firm word on its own after a short pause. "I know. You just want a
look." is understanding, almost gentle. The pan-fire image is said as something everyone already knows. The last line is
plain and sincere, not a slogan.
Pace: normal conversation, natural breaths between sentences. Read only the transcript, word for word, nothing added.
#### TRANSCRIPT
""",
# « confidence_nuit » (17/11, Reel 5 « jusqu'ici », voiture tombée à l'eau) : même narratrice que « confidence », voix
# féminine claire, mais situation grave de nuit : ni sourire ni amusement, calme et proche ; la phrase du creux plus basse
            "confidence_nuit": """# AUDIO PROFILE
A young American woman, late twenties, with a clear, light female voice, telling a close friend something that could
save her life. Keep her voice clearly feminine throughout: never deep, never husky, never a man's voice.
## THE SCENE
Night. She is quietly walking her friend through a car going into dark water, as if it were happening right now.
### DIRECTOR'S NOTES
Style: natural, conversational, calm and close, like a real person talking, never a trailer, never an announcer, never
a sales voice, no smile. First sentence: plain and steady, with a small pause before "You've got until it gets up to
here." The "I" sentence is a small honest confession. The sentence starting with "But" is plain and serious. The
sentence starting with "What actually" is quieter, slower and closer, almost confidential. The last sentence is firm
and warm, like telling a friend exactly what to do.
Pace: normal speaking speed, small breaths between sentences, a short beat before "But" and before "What actually".
Read only the transcript, word for word, nothing added.
#### TRANSCRIPT
""",
# « secret_pompe » (18/11, Reel 6 lecteur de carte de la pompe ; h 18/11 01:18 « il faut aussi l'intonation, l'émotion ») :
# même narratrice ; 0-2 s plus bas et tendu (un secret), le « je » avec un vrai regret, la fin posée comme un mécanicien
            "secret_pompe": """# AUDIO PROFILE
A young American woman, late twenties, with a clear, light female voice, telling a close friend something she wishes
someone had told her. Keep her voice clearly feminine throughout: never deep, never husky, never a man's voice.
## THE SCENE
Night, an empty gas station, only the pump screen glowing. She leans in close to her friend, standing right at the pump.
### DIRECTOR'S NOTES
Style: a real person talking, never a trailer, never an announcer, never a sales voice, no smile.
First sentence: quieter and tense, close, as if sharing a secret she does not want anyone else at the station to hear;
a little slower on "fake", a small held beat before "and you'd never know by looking", which drops lower.
The "I" sentences: genuine regret, a small breath before them, a bit annoyed at herself; slower and heavier on
"and never the thing I stuck my card in", like she still can't believe it.
"It clips right over the real one": plain and matter-of-fact, a touch of quiet disbelief on "copies your card".
Last sentence: calm, grounded and unhurried, like a mechanic who has seen this a hundred times telling a friend exactly
what to do; falling, settled intonation on "pull" and on "go pay inside".
Pace: normal speaking speed, small natural breaths between sentences.
Read only the transcript, word for word, nothing added.
#### TRANSCRIPT
""",
# « dialogue » (17/11, Reel « ce que papa dit ») : narratrice Kore + papa (voix d'homme) ; humour pince-sans-rire
            "dialogue": """# AUDIO PROFILE
Two voices for a funny animated car Short.
Narrator: a warm, witty American female storyteller with dry humor and a slight smile, brisk and expressive.
Dad: a gravelly American dad in the passenger seat, deadpan, unimpressed and completely sure of himself, saying each
line flat and slow, like he has said it a thousand times.
## DIRECTOR'S NOTES
Sharp comedic timing, short natural pauses between speakers. The narrator confirms each dad line like a fact-checker
who is slightly annoyed that he is right. "Annoying? Yes." playful, tiny pause, "Wrong? Never." Dad says "Told you."
quietly and smug. Never robotic, never a sales voice. Read only the transcript, word for word, nothing added.
#### TRANSCRIPT
"""}


def registre(ep, issue):
    """Une ligne par requête TTS dans le registre partagé (lu par tools/quota_voix.py et tools/usine.py)."""
    try:
        from zoneinfo import ZoneInfo
        now = datetime.datetime.now(datetime.timezone.utc)
        d = "/mnt/project-files" if os.path.isdir("/mnt/project-files") else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "voix_quota.jsonl"), "a") as f:
            f.write(json.dumps({"t": now.isoformat(timespec="seconds"), "jour": now.astimezone(ZoneInfo("America/Los_Angeles")).date().isoformat(),
                                "modele": MODEL, "voix": VOICE, "dossier": ep, "issue": issue}) + "\n")
    except Exception as e:   # le registre ne doit jamais casser une prise
        print("registre des prises : " + str(e), file=sys.stderr)


def appel(req, ep):
    try:
        r = json.load(urllib.request.urlopen(req, timeout=180))
    except urllib.error.HTTPError as e:
        registre(ep, str(e.code)); raise
    registre(ep, "ok"); return r


def lignes(script, tiktok):
    # Lignes TikTok : [{"after": key, "text": …}] (ép. 7-10) ou "lines_tiktok_apres_<key>": [texte, …] (ép. 6)
    ajouts = {}
    for k, v in script.items():
        if k == "lines_tiktok":
            for x in v:
                ajouts.setdefault(x["after"], []).append(x["text"])
        elif k.startswith("lines_tiktok_apres_"):
            ajouts.setdefault(k.removeprefix("lines_tiktok_apres_"), []).extend(v)
    out = []
    for l in script["lines"]:
        out.append(f'{l["speaker"]}: {l["text"]}' if script.get("speakers") else l["text"])
        if tiktok:
            out += ajouts.get(l["key"], [])
    return out


def main():
    if "--long" in sys.argv:   # chaîne FR, vidéos longues (1/11) : morceaux, mesures, assemblage dans voix_long.py
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import voix_long
        sys.exit(voix_long.main([a for a in sys.argv[1:] if a != "--long"]))
    ep = sys.argv[1].rstrip("/")
    tiktok = "--tiktok" in sys.argv
    script = json.load(open(f"{ep}/script.json"))
    # "direction" : consignes écrites par tools/moteur_scripts.py à partir du `ton` de chaque phrase (18/11)
    profil = script.get("direction") or PROFILES.get(script.get("voice_style"), PROFILE)
    if script.get("ligne_cle"):   # brief §2 ter C6 (1/11) : une seule phrase appuyée, respiration avant, plus lente
        profil = profil.replace("#### TRANSCRIPT", (
            f'The ONE sentence the listener must remember is: "{script["ligne_cle"]}". Take a clear half-second breath '
            "right before it, then say it a little slower and lower, every word distinct, like a verdict. Do not stress "
            "the end of every other sentence: keep them light, so this one stands out.\n#### TRANSCRIPT"))
    if "style" in script and not script.get("speakers"):   # style court par l'API Interactions (23/11)
        item = {"type": "text", "text": "\n".join(lignes(script, tiktok))}
        if script["style"]:
            item["annotations"] = [{"type": "speech_metadata", "style": script["style"]}]
        body = {"model": MODEL, "input": [{"type": "user_input", "content": [item]}], "response_format": {"type": "audio"},
                "generation_config": {"speech_config": [{"voice": VOICE}]}}
        req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/interactions", data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
        r = appel(req, ep)
        aud = [c for st in r.get("steps", []) if st.get("type") == "model_output" for c in st.get("content", []) if c.get("type") == "audio"]
        return ecrire(ep, tiktok, base64.b64decode(aud[-1]["data"]))
    speech = {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}
    if script.get("speakers"):
        speech = {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [
            {"speaker": n, "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": v}}} for n, v in script["speakers"].items()]}}
    body = {"contents": [{"parts": [{"text": profil + "\n".join(lignes(script, tiktok))}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": speech}}
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
    r = appel(req, ep)
    return ecrire(ep, tiktok, base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]))


def ecrire(ep, tiktok, pcm):
    if pcm[:4] == b"RIFF":   # gemini-3.8-flash-tts renvoie un WAV + bloc C2PA : lu brut = clic en tête, bruit en fin (2/11/2026)
        w = wave.open(io.BytesIO(pcm))
        pcm = w.readframes(w.getnframes())
    with tempfile.NamedTemporaryFile(suffix=".wav") as tmp:
        w = wave.open(tmp.name, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close()
        out = f"{ep}/voix_tiktok.mp3" if tiktok else f"{ep}/voix.mp3"
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", tmp.name,
                        "-af", "loudnorm=I=-14:TP=-1.5", "-b:a", "160k", out], check=True)
    print(out, round(len(pcm) / 48000, 1), "s")
    # contrôle : plus jamais de rafale de bruit en fin ni de clic en tête (tools/reparer_voix.py, 2/11/2026)
    if subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "reparer_voix.py"),
                       "verifier", out]).returncode:
        sys.exit(f"ALERTE {out} : clic ou bruit trouvé, voix à ne pas utiliser")


if __name__ == "__main__":
    main()
