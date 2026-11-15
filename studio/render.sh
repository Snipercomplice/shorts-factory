#!/usr/bin/env bash
# Rend un épisode en vidéo muette 60 i/s, à passer ensuite à tools/export.sh avec mix.wav.
#   bash studio/render.sh episodes/fr_ep03_vitesse muet.mp4 [--quality draft]
set -euo pipefail
STUDIO="$(cd "$(dirname "$0")" && pwd)"
EP="$(cd "$1" && pwd)"; OUT="$(mkdir -p "$(dirname "$2")" && cd "$(dirname "$2")" && pwd)/$(basename "$2")"; shift 2  # sans realpath -m (absent de macOS)
ID="$(node -p "require('$EP/episode.json').id")"
BUILD="$STUDIO/../build/$ID"
[ -d "$STUDIO/node_modules" ] || (cd "$STUDIO" && npm install --silent)
node "$STUDIO/build.mjs" "$EP" "$BUILD"
cd "$BUILD"
HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_SKIP_SKILLS=1 "$STUDIO/node_modules/.bin/hyperframes" render --fps ${FPS:-60} --crf 17 $([ -n "${RESOLUTION:-}" ] && [ "$RESOLUTION" != 1440p ] && echo --resolution "$RESOLUTION") --output "$OUT" "$@"
