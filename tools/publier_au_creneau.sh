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
#      puis supprime tmp/export-<id> des épisodes publiés sur les trois plateformes ;
#   3. YouTube (Upload-Post, programme lui-même), Facebook (programme lui-même), Instagram (publie à l'heure).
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
  # nettoyage : la branche d'exports d'un épisode publié partout (YouTube, Facebook, Instagram) est supprimée
  for st in episodes/*/statut.json; do
    eid=$(basename "$(dirname "$st")")
    grep -q '"instagram_id"' "$st" && grep -q '"facebook_id"' "$st" && grep -Eq '"youtube_(url|request)"' "$st" || continue
    git ls-remote --exit-code -q origin "refs/heads/tmp/export-$eid" >/dev/null 2>&1 || continue
    git push -q origin --delete "tmp/export-$eid" && echo "$eid : publié partout, branche tmp/export-$eid supprimée"
  done
fi

if [ -f "$C/uploadpost_key.txt" ] || [ -n "$UPLOADPOST_API_KEY" ]; then
  for ep in $(a_traiter); do
    python3 tools/youtube_uploadpost.py "$ep"   # un épisode à la fois : un échec n'arrête pas les autres
  done
fi
# Facebook programme lui-même ; Instagram publie quand le créneau est passé.
[ -f "$C/facebook_token.json" ] && python3 tools/facebook_publish.py
[ -f "$C/instagram_token.json" ] && python3 tools/instagram_publish.py
# TikTok désactivé : en sandbox, les brouillons ne s'affichent jamais dans l'appli (23/10). TikTok = tiktok.com/upload.
# [ -f "$C/tiktok_token.json" ] && python3 tools/tiktok_upload.py
exit 0
