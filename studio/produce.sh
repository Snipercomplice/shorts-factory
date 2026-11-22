#!/usr/bin/env bash
# Produit un épisode de bout en bout, sans code propre à l'épisode :
#   episode.json + words.json/timeline.json (+ voix.mp3) → 4 exports dans exports/<id>/
#   bash studio/produce.sh episodes/fr_ep03_vitesse
# Sans voix.mp3 (minutage estimé), le son contient seulement musique et bruitages : c'est un aperçu.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
EP="$(cd "$1" && pwd)"
ID="$(node -p "require('$EP/episode.json').id")"
BUILD="$ROOT/build/$ID"; OUT="$ROOT/exports/$ID"
PY="${PYTHON:-python3}"   # sound.py et mix.py ont besoin de numpy : sur le Mac, le Python du venv chatterbox
export SOUND_PACK="${SOUND_PACK:-}"   # pack son libre (défaut : /mnt/project-files/son/pack_v1/norm s'il existe, sinon synthèse)
mkdir -p "$OUT"
bash "$ROOT/studio/render.sh" "$EP" "$BUILD/muet.mp4"
"$PY" "$ROOT/studio/sound.py" "$BUILD/sound.json" "$BUILD/musique.wav" "$BUILD/sfx.wav"
if [ -f "$EP/voix.mp3" ]; then
  (cd "$BUILD" && "$PY" "$ROOT/tools/mix.py" "$EP/voix.mp3" musique.wav sfx.wav mix.wav)
else
  echo "pas de voix.mp3 : aperçu avec musique et bruitages seulement"
  ffmpeg -v error -y -i "$BUILD/musique.wav" -i "$BUILD/sfx.wav" \
    -filter_complex "[0:a]volume=-12dB[m];[1:a]volume=-9dB[s];[m][s]amix=inputs=2:normalize=0" "$BUILD/mix.wav"
fi
SANS_VERROU="Shorts EN à voix, format en réserve (studio)" bash "$ROOT/tools/export.sh" "$BUILD/muet.mp4" "$BUILD/mix.wav" "$ID" "$OUT"
[ -f "$BUILD/credits.txt" ] && { cp "$BUILD/credits.txt" "$OUT/credits.txt"; echo "crédits à mettre en description : $OUT/credits.txt"; } || true
