#!/bin/bash
# Le débruitage de tools/export.sh (DEBRUIT=1, hqdn3d=3:3:4:4) rapproche-t-il ou éloigne-t-il l'export de l'original ?
# usage : tools/essai_debruit.sh essais/<nom> [secondes=12] [dossier_de_travail]
#   Rend les premières secondes de essais/<nom>/film.html presque sans perte (tools/rendu_html.mjs, crf 4), encode
#   comme l'export Instagram (30 i/s, 8 Mbit/s) avec et sans débruitage, recompresse chaque variante à 2 Mbit/s (ce que
#   fait une plateforme), puis mesure la ressemblance à l'original (SSIM, 1 = identique). La variante la plus proche
#   de l'original est celle à garder. Mesure du 8/12/2026 (refonte V2), 12 premières secondes :
#     canette_gel : export 0,9972 sans, 0,9956 avec ; après 2 Mbit/s 0,9929 sans, 0,9925 avec
#     pot_pelle   : export 0,9973 sans, 0,9961 avec ; après 2 Mbit/s 0,9925 sans, 0,9920 avec
#   Sans débruitage, l'image reste plus proche de l'original dans les quatre cas : il est coupé par défaut.
#   À relancer avant de poser DEBRUIT=1 sur un film (source bruitée, grain), et noter le résultat dans CONTROLE.md.
# Dépendances : node + Playwright (rendu), ffmpeg.
set -e
FILM="${1:?usage : tools/essai_debruit.sh essais/<nom> [secondes] [dossier]}"; S="${2:-12}"
D="${3:-$(mktemp -d)}"; N="$(basename "$FILM")"; T="$(dirname "$0")"
[ -f "$FILM/film.html" ] || { echo "$FILM/film.html absent"; exit 1; }
node "$T/rendu_html.mjs" "$FILM/film.html" "$D/${N}_orig.mp4" --fps 30 --from 0 --to "$S" --crf 4 > "$D/${N}_rendu.log" 2>&1
for v in sans avec; do
  F="fps=30"; [ "$v" = avec ] && F="fps=30,hqdn3d=3:3:4:4"
  ffmpeg -v error -y -i "$D/${N}_orig.mp4" -vf "$F" -c:v libx264 -profile:v high -pix_fmt yuv420p -preset medium \
    -b:v 8M -maxrate 12M -bufsize 16M -g 60 -an "$D/${N}_$v.mp4"
  ffmpeg -v error -y -i "$D/${N}_$v.mp4" -c:v libx264 -pix_fmt yuv420p -preset medium -b:v 2M -maxrate 3M -bufsize 4M \
    -g 60 -an "$D/${N}_${v}_2M.mp4"
  for cible in "$v" "${v}_2M"; do
    R=$(ffmpeg -v info -i "$D/${N}_$cible.mp4" -i "$D/${N}_orig.mp4" -lavfi "[0:v][1:v]ssim" -f null - 2>&1 | grep -o "All:[0-9.]*" | tail -1)
    echo "$N $cible : SSIM ${R#All:}"
  done
done
echo "fichiers de travail : $D"
