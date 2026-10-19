#!/bin/bash
# usage : export.sh muet.mp4 mix.wav Nom_de_sortie dossier
set -e
V="$1"; A="$2"; N="$3"; OUT="$4"
mkdir -p "$OUT"
ffmpeg -v error -y -i "$A" -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -ac 2 "$OUT/_a.wav"
enc() {  # $1 = fps, $2 = suffixe
  ffmpeg -v error -y -i "$V" -i "$OUT/_a.wav" -map 0:v -map 1:a \
    -vf "fps=$1,hqdn3d=3:3:4:4" -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 22 -preset veryfast \
    -g $(( $1 * 2 )) -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT/${N}_$2.mp4"
}
enc 60 YouTube_60fps
enc 30 TikTok
cp "$OUT/${N}_TikTok.mp4" "$OUT/${N}_Instagram.mp4"
cp "$OUT/${N}_TikTok.mp4" "$OUT/${N}_Snapchat.mp4"
rm "$OUT/_a.wav"
ls -la "$OUT"
