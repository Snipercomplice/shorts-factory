#!/bin/bash
# usage : export.sh muet.mp4 mix.wav Nom_de_sortie dossier dossier_du_film
#   dossier_du_film (essais/<nom>) : tools/verrou_regles.py (verrou V2, moment « export ») y lit CONTROLE.md,
#   timeline.json, sources.md, musique.wav, les prises de voix et les verdicts des fils séparés, mesure la vidéo et le
#   mix (R26 par tools/attention.py avec les pauses déclarées, R31 durée et mots), et écrit le reçu
#   essais/<nom>/verrou_export.json. Sans ce reçu, la sortie est refusée (verrou_regles.py --sortie). Rien n'est
#   encodé tant qu'une règle manque (h 22/11 : les règles établies ne se sautent pas).
#   Passer outre, pour un Reel : SANS_VERROU="raison" ACCORD_H="h 9/12 18:02 « ses mots »" (date, heure, mots de h).
#   Sans ACCORD_H, rien n'est encodé. Le passage outre est écrit dans mesures/passages_outre.csv et dans le reçu.
#   Chaîne fixe (Shorts à voix, en réserve) : CHAINE_FIXE=1, avec episodes/<id> en 5e argument (studio/produce.sh le
#   fait). Seul un épisode nommé dans config/publication.json → verrou_sortie.chaine_fixe s'encode ainsi ; pas de reçu
#   d'export (les règles du moment « export » lisent un film Canvas), le verrou de sortie le reprend avant de partir.
#   Format hors Reels (épreuve, test technique, vidéo longue) : HORS_REEL=1 SANS_VERROU="raison" ; pas de reçu, donc
#   pas de sortie comme Reel. ATTENTION_OK n'existe plus : une pause hors des bornes de R26 demande « accord de h »,
#   daté, sur la ligne R26 de CONTROLE.md.
#   Débruitage : coupé par défaut depuis la refonte V2 (il adoucissait toute image ; mesure dans CHANGELOG.md,
#   8/12/2026). DEBRUIT=1 le remet (hqdn3d=3:3:4:4) pour une source bruitée, à justifier dans CONTROLE.md.
#   Après l'encodage : l'empreinte de chaque export part dans le reçu (c'est elle que verdict_film.json doit citer),
#   puis tools/relecteur.py (h 23/11) prépare /mnt/project-files/relectures/<nom>/ (film, planches, son, BRIEF.md)
#   pour un fil Claude neuf demandé au coordinateur ; pas de feu vert demandé à h sans son RELECTURE.md.
# Sorties : Nom_YouTube_60fps.mp4 (12 Mbit/s), Nom_Instagram.mp4 = Nom_Snapchat.mp4 (30 i/s, 8 Mbit/s),
#           Nom_TikTok.mp4 (30 i/s, 2 passes, ≤ 9,8 Mo : l'import web TikTok depuis le Mac bloque au-delà de 10 Mo,
#           leçon du 23/10 ; TikTok recompresse de toute façon vers ~2 Mbit/s).
set -e
V="$1"; A="$2"; N="$3"; OUT="$4"; FILM="$5"
T="$(dirname "$0")"
if [ -n "$ATTENTION_OK" ]; then
  echo "ATTENTION_OK n'existe plus : écrire « accord de h <date> <heure> « ses mots » » sur la ligne R26 de CONTROLE.md"; exit 1
fi
if [ -n "$SANS_VERROU" ] && [ "$HORS_REEL" = "1" ]; then
  echo "export hors Reel, sans verrou : $SANS_VERROU"
  python3 "$T/passages_outre.py" noter verrou "${FILM:-$N}" "hors Reel : $SANS_VERROU" || echo "AVERTISSEMENT : passage outre non noté"
elif [ "$CHAINE_FIXE" = "1" ]; then
  # chaîne fixe, en réserve : l'épisode doit être nommé dans la config ; son dossier sert au relecteur séparé
  if [ ! -d "$FILM" ]; then echo "CHAINE_FIXE=1 : donner episodes/<id> en 5e argument"; exit 1; fi
  python3 "$T/verrou_regles.py" --chaine-fixe "$(basename "$(cd "$FILM" && pwd)")" || exit 1
elif [ -z "$FILM" ]; then echo "VERROU : donner le dossier du film en 5e argument (hors Reels : HORS_REEL=1 SANS_VERROU=\"raison\")"; exit 1
elif [ -n "$SANS_VERROU" ]; then
  # un Reel ne part sans verrou qu'avec l'accord écrit de h ; écrit, daté, nommé, compté, et gardé dans le reçu
  python3 "$T/verrou_regles.py" --sans-verrou "$FILM" "$SANS_VERROU" "$ACCORD_H" || exit 1
else python3 "$T/verrou_regles.py" "$FILM" --video "$V" --son "$A" || exit 1; fi
FILTRE=""; [ "$DEBRUIT" = "1" ] && FILTRE=",hqdn3d=3:3:4:4" && echo "débruitage demandé (DEBRUIT=1)"
mkdir -p "$OUT"
ffmpeg -v error -y -i "$A" -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -ac 2 "$OUT/_a.wav"
# débit visé (recommandations d'envoi YouTube : ~12 Mbit/s en 60 i/s, ~8 en 30 i/s) : à 1,3 Mbit/s
# (ancien -crf 22), on donnait trop peu de matière à la recompression des plateformes
enc() {  # $1 = fps, $2 = suffixe, $3 = débit vidéo
  ffmpeg -v error -y -i "$V" -i "$OUT/_a.wav" -map 0:v -map 1:a \
    -vf "fps=$1$FILTRE" -c:v libx264 -profile:v high -pix_fmt yuv420p -preset medium \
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
  ffmpeg -v error -y -i "$V" -i "$OUT/_a.wav" -map 0:v -map 1:a -vf "fps=30$FILTRE" \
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

# Empreinte des exports dans le reçu (le fil séparé qui juge le film la recopie dans verdict_film.json), puis
# relecteur séparé (h 23/11) : matière pour un fil Claude neuf, qui n'a vu ni le pitch ni CONTROLE.md.
if [ -n "$FILM" ] && [ -f "$FILM/verrou_export.json" ]; then
  python3 "$T/verrou_regles.py" --exports "$FILM" "$OUT/${N}"_*.mp4 || echo "AVERTISSEMENT : empreintes des exports non notées au reçu"
elif [ "$CHAINE_FIXE" = "1" ]; then
  # pas de reçu pour la chaîne fixe : la durée du film se note quand même (part regardée, mesures/durees_reels.csv)
  python3 "$T/verrou_regles.py" --duree "$(basename "$(cd "$FILM" && pwd)")" "$OUT/${N}_Instagram.mp4" || echo "AVERTISSEMENT : durée du film non notée"
fi
if [ -z "$SANS_VERROU" ]; then
  python3 "$T/relecteur.py" "$OUT/${N}_Instagram.mp4" "$FILM" || echo "AVERTISSEMENT : matière de relecture non préparée"
fi
