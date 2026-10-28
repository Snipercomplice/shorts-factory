#!/bin/bash
# usage : export.sh muet.mp4 mix.wav Nom_de_sortie dossier
set -e
V="$1"; A="$2"; N="$3"; OUT="$4"
mkdir -p "$OUT"
ffmpeg -v error -y -i "$A" -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -ac 2 "$OUT/_a.wav"
# débit visé (recommandations d'envoi YouTube : ~12 Mbit/s en 60 i/s, ~8 en 30 i/s) : à 1,3 Mbit/s
# (ancien -crf 22), on donnait trop peu de matière à la recompression des plateformes
enc() {  # $1 = fps, $2 = suffixe, $3 = débit vidéo
  ffmpeg -v error -y -i "$V" -i "$OUT/_a.wav" -map 0:v -map 1:a \
    -vf "fps=$1,hqdn3d=3:3:4:4" -c:v libx264 -profile:v high -pix_fmt yuv420p -preset medium \
    -b:v "$3" -maxrate "$(( ${3%M} * 3 / 2 ))M" -bufsize "$(( ${3%M} * 2 ))M" \
    -g $(( $1 * 2 )) -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT/${N}_$2.mp4"
}
enc 60 YouTube_60fps 12M
enc 30 TikTok 8M
cp "$OUT/${N}_TikTok.mp4" "$OUT/${N}_Instagram.mp4"
cp "$OUT/${N}_TikTok.mp4" "$OUT/${N}_Snapchat.mp4"
rm "$OUT/_a.wav"
ls -la "$OUT"
