#!/usr/bin/env bash
# Tournée de publication du Mac, lancée toutes les 15 min par launchd (tools/com.underthehood.instagram.plist).
# Elle publie seule ce qui arrive à son créneau : aucune commande de publication ne passe par Claude (le mode auto
# de Claude sur le Mac refuse de publier, 29/10). Le « ok vidéo ép. N » de h, écrit dans statut.json sur main, suffit.
#   bash tools/publier_au_creneau.sh            # une tournée (ce que fait launchd)
#   SANS_SYNC=1 bash tools/publier_au_creneau.sh   # sans git : publie ce qui est déjà dans ce dossier
# Installation (une fois, dans un clone dédié sur main) : docs/instagram_api.md, étape 6.
#
# Déroulé :
#   1. synchro : commit local des statut.json modifiés par la tournée précédente, rebase sur origin/main, push sur main
#      (avance rapide seulement ; refusé = réessai à la tournée suivante) ;
#   2. exports : pour chaque épisode validé sans exports/<id>/ ici, récupère la branche tmp/export-<id>
#      (git archive : rien n'entre dans l'index, exports/ reste hors git) ;
#      puis supprime les branches tmp/*-<id> des épisodes publiés sur les trois plateformes ;
#   3. reprogrammer.py (publish_at changé sur main → déplace YouTube, refait Facebook), puis
#      YouTube (Upload-Post, programme lui-même), Facebook (programme lui-même), Instagram (publie à l'heure).
#   3 bis. tools/stats_reels.py : vues, portée, durée regardée, partages de chaque Reel → mesures/stats_reels.csv ;
#   3 ter. tools/maj_descriptions.py : description Facebook / YouTube remise à jour si publication.json a changé ;
#   4. le lundi (ou 7 jours après le dernier rapport) : tools/radar.py écrit recherche/radar/<date>.md et le pousse sur main.
#   5. calage : chaque branche tmp/align-<id> poussée par le cloud (voix.mp3 + script.json + calage.json sans « fait »)
#      est calée par faster-whisper (tools/calage.sh executer, dans un worktree) et repoussée avec words.json/timeline.json.
# Garde-fous dans chaque script : épisode au-delà de « video_validee » avec publish_at, jamais deux fois
# (identifiant noté dans statut.json), créneau raté de plus de 6 h = rien.
cd "$(dirname "$0")/.."
C="$HOME/.config/shorts-factory"
echo "== tournée $(date -u +%FT%TZ)"
# épisodes validés dont le créneau n'est pas passé depuis plus de 6 h (les autres ne sont jamais publiés)
a_traiter() { python3 - <<'PY'
import glob, json, os
from datetime import datetime, timedelta, timezone
for f in sorted(glob.glob("episodes/*/statut.json")):
    s = json.load(open(f, encoding="utf-8"))
    if s.get("etape") in ("video_validee", "programme") and s.get("publish_at"):
        if datetime.now(timezone.utc) - datetime.fromisoformat(s["publish_at"].replace("Z", "+00:00")) < timedelta(hours=6):
            print(os.path.dirname(f))
PY
}

if [ -z "$SANS_SYNC" ]; then
  if [ "$(git rev-parse --abbrev-ref HEAD)" != main ]; then
    echo "synchro sautée : ce dossier n'est pas sur main"
  else
    git add episodes/*/statut.json 2>/dev/null
    [ -f mesures/stats_reels.csv ] && git add mesures/stats_reels.csv
    git diff --cached --quiet || git commit -q -m "Tournée Mac : identifiants de publication"
    if git fetch -q origin main && git rebase -q origin/main; then
      git push -q origin HEAD:main || echo "push refusé, réessai à la tournée suivante"
    else
      git rebase --abort 2>/dev/null; echo "synchro impossible (conflit ?), on publie avec l'état local"
    fi
  fi
  for ep in $(a_traiter); do
    eid=$(basename "$ep")
    ls exports/"$eid"/*.mp4 >/dev/null 2>&1 && continue
    if git fetch -q origin "tmp/export-$eid" 2>/dev/null; then
      git archive FETCH_HEAD "exports/$eid" | tar -x && echo "$eid : exports récupérés de tmp/export-$eid"
    else
      echo "$eid : validé mais pas d'exports (branche tmp/export-$eid absente)"
    fi
  done
  # nettoyage : les branches temporaires d'un épisode publié partout (YouTube, Facebook, Instagram) sont supprimées :
  # tmp/<étape>-<id> ou tmp/<étape>-<id court> (ex. tmp/muet-en_ep08, tmp/export-en_ep08_differential, suffixe -v2…)
  tmps=$(git ls-remote origin 'refs/heads/tmp/*' 2>/dev/null | sed 's#.*refs/heads/##')
  for st in episodes/*/statut.json; do
    eid=$(basename "$(dirname "$st")"); court=$(echo "$eid" | cut -d_ -f1-2)
    grep -q '"instagram_id"' "$st" && grep -q '"facebook_id"' "$st" && grep -Eq '"youtube_(url|request)"' "$st" || continue
    for b in $(echo "$tmps" | grep -E -- "^tmp/[a-z]+-($eid|$court)(-v[0-9]+)?$"); do
      git push -q origin --delete "$b" && echo "$eid : publié partout, branche $b supprimée"
    done
  done
fi

# Calage mot à mot demandé par le cloud (plan chaîne fixe, étape 5) : 0 session Claude sur le Mac.
[ -z "$SANS_SYNC" ] && bash tools/calage.sh executer

# Créneau avancé ou reculé sur main après programmation : déplacer YouTube, refaire Facebook (Instagram suit seul).
python3 tools/reprogrammer.py

if [ -f "$C/uploadpost_key.txt" ] || [ -n "$UPLOADPOST_API_KEY" ]; then
  for ep in $(a_traiter); do
    python3 tools/youtube_uploadpost.py "$ep"   # un épisode à la fois : un échec n'arrête pas les autres
  done
fi
# Facebook programme lui-même ; Instagram publie quand le créneau est passé.
[ -f "$C/facebook_token.json" ] && python3 tools/facebook_publish.py
[ -f "$C/instagram_token.json" ] && python3 tools/instagram_publish.py
# publication.json corrigé sur main après l'envoi (ex. exceptions ajoutées) : description Facebook/YouTube remise à jour.
python3 tools/maj_descriptions.py || echo "descriptions : échec, réessai à la tournée suivante"
# Stats de chaque Reel publié (1 h à 8 jours), au plus une fois par heure ; poussées par la synchro suivante.
python3 tools/stats_reels.py || echo "stats : échec, réessai à la tournée suivante"
# TikTok désactivé : en sandbox, les brouillons ne s'affichent jamais dans l'appli (23/10). TikTok = tiktok.com/upload.
# [ -f "$C/tiktok_token.json" ] && python3 tools/tiktok_upload.py

# Radar des tendances (tools/radar.py, ~4 min) : le lundi dès 7 h, ou 7 jours après le dernier rapport si le Mac
# était éteint ce lundi-là. Le rapport part sur main ; un push refusé repart avec la synchro de la tournée suivante.
if [ -z "$SANS_SYNC" ] && [ "$(git rev-parse --abbrev-ref HEAD)" = main ] && command -v yt-dlp >/dev/null \
   && [ "$(date +%H)" -ge 7 ] && [ ! -f "recherche/radar/$(date +%F).md" ]; then
  last=$(ls recherche/radar/20*.md 2>/dev/null | tail -1 | xargs basename 2>/dev/null | cut -c1-10)
  age=$(( ($(date +%s) - $(date -j -f %F "${last:-2000-01-01}" +%s 2>/dev/null || echo 0)) / 86400 ))
  if [ "$(date +%u)" = 1 ] || [ "$age" -ge 7 ]; then
    python3 tools/radar.py && git add recherche/radar && git commit -q -m "Radar des tendances $(date +%F)" \
      && { git pull -q --rebase origin main && git push -q origin HEAD:main || echo "radar : push refusé, réessai à la tournée suivante"; }
  fi
fi
exit 0
