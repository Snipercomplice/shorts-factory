#!/bin/bash
# usage : export.sh muet.mp4 mix.wav Nom_de_sortie dossier dossier_du_film
#   dossier_du_film (essais/<nom>) : tools/verrou_regles.py doit y trouver CONTROLE.md complet et comparaison_gagnants.jpg,
#   sinon rien n'est encodé (h 22/11 : les règles établies ne se sautent pas). Format hors Reels : SANS_VERROU="raison".
#   Puis tools/attention.py (R26, h 25/11) : aucun passage sans voix ni son net > 1,2 s, aucune image figée > 1 s.
#   SANS_VERROU et ATTENTION_OK sont notés tout seuls dans mesures/passages_outre.csv (tools/passages_outre.py) :
#   committer cette ligne avec le film, et la compléter des mots de h (--accord) quand le passage outre vient de lui.
#   Après l'encodage, tools/relecteur.py (h 23/11) prépare /mnt/project-files/relectures/<nom>/ (film, planches, son,
#   BRIEF.md) pour un fil Claude neuf demandé au coordinateur ; pas de feu vert demandé à h sans son RELECTURE.md.
# Sorties : Nom_YouTube_60fps.mp4 (12 Mbit/s), Nom_Instagram.mp4 = Nom_Snapchat.mp4 (30 i/s, 8 Mbit/s),
#           Nom_TikTok.mp4 (30 i/s, 2 passes, ≤ 9,8 Mo : l'import web TikTok depuis le Mac bloque au-delà de 10 Mo,
#           leçon du 23/10 ; TikTok recompresse de toute façon vers ~2 Mbit/s).
set -e
V="$1"; A="$2"; N="$3"; OUT="$4"; FILM="$5"
if [ -n "$SANS_VERROU" ]; then echo "export sans verrou : $SANS_VERROU"
  # tout passage outre est écrit, daté, nommé, compté (mesures/passages_outre.csv, à committer avec le film)
  python3 "$(dirname "$0")/passages_outre.py" noter verrou "${FILM:-$N}" "$SANS_VERROU" || echo "AVERTISSEMENT : passage outre non noté"
elif [ -z "$FILM" ]; then echo "VERROU : donner le dossier du film en 5e argument (ou SANS_VERROU=\"raison\")"; exit 1
else python3 "$(dirname "$0")/verrou_regles.py" "$FILM" || exit 1; fi
# R26 (h 25/11) : quelque chose à entendre ou à voir à chaque instant ; pause voulue = ATTENTION_OK="raison"
if [ -z "$SANS_VERROU" ]; then
  if ! python3 "$(dirname "$0")/attention.py" "$V" --son "$A"; then
    if [ -n "$ATTENTION_OK" ]; then echo "attention : passé outre ($ATTENTION_OK)"
      python3 "$(dirname "$0")/passages_outre.py" noter attention "$FILM" "$ATTENTION_OK" || echo "AVERTISSEMENT : passage outre non noté"
    else exit 1; fi
  fi
fi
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
enc 30 Instagram 8M
cp "$OUT/${N}_Instagram.mp4" "$OUT/${N}_Snapchat.mp4"

# TikTok ≤ 9,8 Mo : débit vidéo calculé sur la durée (9,4 Mo moins l'audio à 128 kbit/s), 2 passes ;
# si la taille dépasse quand même, on resserre le débit et on recommence (3 essais max)
TK_MAX=9800000
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
KB=$(python3 -c "print(max(600, int(9.4e6 * 8 / 1000 / $DUR) - 128))")
tk_pass() {  # $1 = numéro de passe
  ffmpeg -v error -y -i "$V" -i "$OUT/_a.wav" -map 0:v -map 1:a -vf "fps=30,hqdn3d=3:3:4:4" \
    -c:v libx264 -profile:v high -pix_fmt yuv420p -preset slow \
    -b:v "${KB}k" -maxrate "$(( KB * 13 / 10 ))k" -bufsize "$(( KB * 2 ))k" -g 60 \
    -pass "$1" -passlogfile "$OUT/_tk" -shortest "${@:2}"
}
for essai in 1 2 3; do
  tk_pass 1 -an -f null /dev/null
  tk_pass 2 -c:a aac -b:a 128k -movflags +faststart "$OUT/${N}_TikTok.mp4"
  SZ=$(( $(wc -c < "$OUT/${N}_TikTok.mp4") ))
  echo "TikTok essai $essai : ${KB} kbit/s -> $SZ octets"
  [ "$SZ" -le "$TK_MAX" ] && break
  KB=$(( KB * TK_MAX / SZ * 95 / 100 ))
done
rm -f "$OUT/_a.wav" "$OUT"/_tk*
ls -la "$OUT"

# Relecteur séparé (h 23/11) : matière pour un fil Claude neuf, qui n'a vu ni le pitch ni CONTROLE.md.
if [ -z "$SANS_VERROU" ]; then
  python3 "$(dirname "$0")/relecteur.py" "$OUT/${N}_Instagram.mp4" "$FILM" || echo "AVERTISSEMENT : matière de relecture non préparée"
fi
