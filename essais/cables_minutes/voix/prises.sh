#!/bin/bash
# Trois prises de voix du Reel « les câbles, quelques minutes trop tôt » (B Kore, C Kore, D Callirrhoe) et le minutage de leurs mots.
# À lancer là où la clé Gemini est injectée (environnement cloud qui porte le secret generativelanguage.googleapis.com,
# ou GEMINI_API_KEY définie) ET où le modèle faster-whisper se télécharge : le projet où le film est fait n'a ni l'un
# ni l'autre (28/11). Gratuit (quota Gemini TTS) ; une prise déjà présente n'est jamais refaite.
#   bash essais/cables_minutes/voix/prises.sh     → voix/prise_{B,C,D}.mp3 + voix/mots_{B,C,D}.json, puis commit et push à la main
# Quota du jour épuisé (429) : relancer avec VOIX_MODELE=gemini-2.5-flash-preview-tts (modèle de repli).
set -u
cd "$(dirname "$0")/../../.." || exit 1
EP=episodes/en_ep107_jumpwait; V=essais/cables_minutes/voix
for p in "B Kore" "C Kore" "D Callirrhoe"; do
  set -- $p
  [ -s "$V/prise_$1.mp3" ] && { echo "prise $1 déjà là"; continue; }
  for essai in 1 2 3; do
    if VOIX_NOM=$2 python3 tools/voix_gemini.py "$EP"; then mv "$EP/voix.mp3" "$V/prise_$1.mp3"; echo "prise $1 ($2) faite"; break; fi
    echo "prise $1 : échec $essai, nouvelle tentative dans 20 s" >&2; sleep 20
  done
done
python3 - <<'PY'
import json, os, subprocess
import numpy as np
from faster_whisper import WhisperModel
V = "essais/cables_minutes/voix"; s = json.load(open("episodes/en_ep107_jumpwait/script.json"))
texte = " ".join(l["text"] for l in s["lines"]); m = WhisperModel("small", device="cpu", compute_type="int8")
for p in "BCD":
    f = f"{V}/prise_{p}.mp3"
    if not os.path.exists(f): print("ABSENTE", f); continue
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    seg, _ = m.transcribe(a, language="en", word_timestamps=True, initial_prompt=texte)
    W = [[round(x.start, 2), round(x.end, 2), x.word.strip()] for sg in seg for x in sg.words]
    json.dump(W, open(f"{V}/mots_{p}.json", "w"), ensure_ascii=False)
    print(p, f"{len(a) / 16000:.1f} s", len(W), "mots entendus pour", len(texte.split()), "écrits :", " ".join(w[2] for w in W))
PY
