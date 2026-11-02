#!/usr/bin/env bash
# Planche de validation d'un épisode flat2d (porte 1 de h) : construit l'épisode, capture 8 images clés à l'échelle 0,5
# et compose UNE image (images + texte + minutage) que h juge seul et que Claude lit pour ≈ 1,5 k tokens.
#   bash tools/planche.sh episodes/<id> [sortie.png] [--times 0,2.6,…]
#   bash tools/planche.sh --video episodes_fr/<id> [video.mp4] [--pas 5]   (vidéo longue : toute la vidéo, en pages)
# Sortie par défaut : /mnt/project-files/videos/<id>/planche.png (ou build/<id>/planche.png si le dossier projet
# est absent), plus les images dans build/<id>/planche/. Enchaîne : lint_episode.py (bloque si ALERTE) →
# build.mjs → studio/holo3d/shoot.mjs (Chromium, générique) → tools/planche.py (PIL).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
# vidéo longue (chaîne FR, checkpoint 7.2) : planche de TOUTE la vidéo rendue, une image toutes les N s, en pages
#   bash tools/planche.sh --video episodes_fr/<id> [video.mp4] [--pas 5]
if [ "${1:-}" = "--video" ]; then shift; exec python3 "$ROOT/tools/planche.py" --video "$@"; fi
EP="$(cd "$1" && pwd)"; shift
OUT=""; TIMES=""
while [ $# -gt 0 ]; do case "$1" in --times) TIMES="$2"; shift 2;; *) OUT="$1"; shift;; esac; done
ID="$(node -p "require('$EP/episode.json').id")"
BUILD="$ROOT/build/$ID"
if [ -z "$OUT" ]; then
  if [ -d /mnt/project-files/videos ]; then mkdir -p "/mnt/project-files/videos/$ID"; OUT="/mnt/project-files/videos/$ID/planche.png"; else OUT="$BUILD/planche.png"; fi
fi
python3 "$ROOT/tools/lint_episode.py" "$EP" || { echo "planche refusée : corriger les ALERTE du lint d'abord"; exit 1; }
[ -d "$ROOT/studio/node_modules" ] || (cd "$ROOT/studio" && npm ci --silent)
node "$ROOT/studio/build.mjs" "$EP" "$BUILD" >/dev/null
[ -n "$TIMES" ] || TIMES="$(python3 "$ROOT/tools/planche.py" "$EP" "$BUILD/planche" "$OUT" --list-times)"
rm -rf "$BUILD/planche"
node "$ROOT/studio/holo3d/shoot.mjs" "$BUILD" "$BUILD/planche" "$TIMES" --scale 0.5 | grep -v "Failed to load resource" || true
python3 "$ROOT/tools/planche.py" "$EP" "$BUILD/planche" "$OUT" --times "$TIMES"
