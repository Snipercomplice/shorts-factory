#!/usr/bin/env bash
# Produit un épisode de bout en bout, sans code propre à l'épisode :
#   episode.json + words.json/timeline.json (+ voix.mp3) → 4 exports dans exports/<id>/
#   bash studio/produce.sh episodes/fr_ep03_vitesse
# Deux modes (refonte V2, 9/12/2026 ; la chaîne fixe est en réserve) :
#   Reel : l'épisode est nommé dans config/publication.json → verrou_sortie.chaine_fixe et il a sa voix.mp3. Musique
#     du pack coupée après le hook, aucun son de synthèse (studio/sound.py refuse), export par tools/export.sh
#     CHAINE_FIXE=1, matière de relecture pour un fil séparé ; le verrou de sortie le reprend avant de partir.
#   Aperçu : HORS_REEL=1 bash studio/produce.sh episodes/<id>, ou pas de voix.mp3 (minutage estimé, musique et
#     bruitages seulement). Synthèse admise, pas de relecture, et rien ne sort comme Reel.
# Un épisode non nommé dans la config, lancé sans HORS_REEL=1, est refusé avant le rendu.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
EP="$(cd "$1" && pwd)"
ID="$(node -p "require('$EP/episode.json').id")"
BUILD="$ROOT/build/$ID"; OUT="$ROOT/exports/$ID"
PY="${PYTHON:-python3}"   # sound.py et mix.py ont besoin de numpy : sur le Mac, le Python du venv chatterbox
export SOUND_PACK="${SOUND_PACK:-}"   # pack son libre (défaut : /mnt/project-files/son/pack_v1/norm s'il existe, sinon synthèse)
if [ "${HORS_REEL:-}" != "1" ] && [ ! -f "$EP/voix.mp3" ]; then
  echo "pas de voix.mp3 : aperçu avec musique et bruitages seulement (HORS_REEL=1, rien ne sort comme Reel)"
  export HORS_REEL=1
fi
if [ "${HORS_REEL:-}" = "1" ]; then export HORS_REEL
else "$PY" "$ROOT/tools/verrou_regles.py" --chaine-fixe "$(basename "$EP")"; fi
mkdir -p "$OUT"
bash "$ROOT/studio/render.sh" "$EP" "$BUILD/muet.mp4"
"$PY" "$ROOT/studio/sound.py" "$BUILD/sound.json" "$BUILD/musique.wav" "$BUILD/sfx.wav"
if [ -f "$EP/voix.mp3" ]; then
  (cd "$BUILD" && "$PY" "$ROOT/tools/mix.py" "$EP/voix.mp3" musique.wav sfx.wav mix.wav)
else
  ffmpeg -v error -y -i "$BUILD/musique.wav" -i "$BUILD/sfx.wav" \
    -filter_complex "[0:a]volume=-12dB[m];[1:a]volume=-9dB[s];[m][s]amix=inputs=2:normalize=0" "$BUILD/mix.wav"
fi
if [ "${HORS_REEL:-}" = "1" ]; then
  SANS_VERROU="${SANS_VERROU:-aperçu de la chaîne fixe (studio/produce.sh)}" bash "$ROOT/tools/export.sh" "$BUILD/muet.mp4" "$BUILD/mix.wav" "$ID" "$OUT"
else
  CHAINE_FIXE=1 bash "$ROOT/tools/export.sh" "$BUILD/muet.mp4" "$BUILD/mix.wav" "$ID" "$OUT" "$EP"
fi
[ -f "$BUILD/credits.txt" ] && { cp "$BUILD/credits.txt" "$OUT/credits.txt"; echo "crédits à mettre en description : $OUT/credits.txt"; } || true
