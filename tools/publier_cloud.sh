#!/usr/bin/env bash
# Tournée de publication SANS le Mac : lancée par GitHub Actions (.github/workflows/publier.yml) toutes les 30 min
# de 9 h à 23 h UTC, et dès qu'un statut.json change sur main (validation d'un épisode, créneau déplacé).
#   bash tools/publier_cloud.sh      # dans le runner GitHub ; les jetons viennent des secrets du dépôt (variables ci-dessous)
# Secrets GitHub (Settings > Secrets and variables > Actions), recopiés une fois du Mac par h, jamais dans git :
#   UPLOADPOST_API_KEY    contenu de ~/.config/shorts-factory/uploadpost_key.txt
#   FACEBOOK_TOKEN_JSON   contenu de ~/.config/shorts-factory/facebook_token.json   (jeton de Page, sans expiration)
#   INSTAGRAM_TOKEN_JSON  contenu de ~/.config/shorts-factory/instagram_token.json  (60 jours : rappel dans A_FAIRE_H.md)
# Un secret absent = cette plateforme est laissée à la tournée du Mac.
#
# Même travail que tools/publier_au_creneau.sh (Mac), sans calage, stats ni radar :
#   1. exports des épisodes à traiter récupérés de tmp/export-<id> ;
#   2. reprogrammer.py, youtube_uploadpost.py, facebook_publish.py, instagram_publish.py (tunnel cloudflared) ;
#      chaque envoi prend d'abord le verrou verrou/<id>/<plateforme> (tools/verrou.py) : si le Mac est passé avant, rien ;
#   3. statut.json poussés sur main (fusion clé par clé si le Mac a poussé entre-temps, tools/fusion_statut.py) ;
#   4. branches tmp/ et verrous des épisodes publiés partout supprimés (tools/nettoyer_branches.sh).
# Code de retour 1 si une plateforme a échoué : l'exécution apparaît en rouge dans l'onglet Actions (et GitHub prévient h).
set -u
cd "$(dirname "$0")/.."
C="$HOME/.config/shorts-factory"
mkdir -p "$C" && chmod 700 "$C"
git config user.name "Tournée GitHub"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git config merge.statut.driver "python3 tools/fusion_statut.py %O %A %B"
export PUBLIEUR=github INSTAGRAM_SANS_RENOUVELLEMENT=1
( umask 077
  [ -n "${FACEBOOK_TOKEN_JSON:-}" ] && printf '%s' "$FACEBOOK_TOKEN_JSON" > "$C/facebook_token.json"
  [ -n "${INSTAGRAM_TOKEN_JSON:-}" ] && printf '%s' "$INSTAGRAM_TOKEN_JSON" > "$C/instagram_token.json"
  true )
echo "== tournée GitHub $(date -u +%FT%TZ)"
echec=0

a_traiter() { python3 - <<'PY'
import glob, json, os
from datetime import datetime, timedelta, timezone
for f in sorted(glob.glob("episodes/*/statut.json")):
    s = json.load(open(f, encoding="utf-8"))
    if s.get("etape") in ("video_validee", "programme") and s.get("publish_at"):
        if datetime.now(timezone.utc) - datetime.fromisoformat(s["publish_at"].replace("Z", "+00:00")) < timedelta(hours=6):
            # h 1/11 18:39Z « faut pas sortir s'il est pas nickel » : un épisode suivi par les juges (bord.jsonl) ne part
            # que si planche, vidéo et publication sont tous ok
            b = os.path.join(os.path.dirname(f), "bord.jsonl")
            if os.path.exists(b) and not s.get("feu_vert_h"):   # feu_vert_h = h a vu la vidéo et dit de publier
                der = {}
                for l in open(b, encoding="utf-8"):
                    if l.strip():
                        v = json.loads(l); der[v["etape"]] = v["ok"]
                rouges = [e for e in ("planche", "video", "publication") if not der.get(e)]
                if rouges:
                    import sys
                    print(f"{os.path.dirname(f)} : BLOQUÉ, juges pas ok ({', '.join(rouges)})", file=sys.stderr)
                    continue
            print(os.path.dirname(f))
PY
}
eps=$(a_traiter)
for ep in $eps; do
  eid=$(basename "$ep")
  ls exports/"$eid"/*.mp4 >/dev/null 2>&1 && continue
  if git fetch -q origin "tmp/export-$eid" 2>/dev/null; then
    git archive FETCH_HEAD "exports/$eid" | tar -x && echo "$eid : exports récupérés de tmp/export-$eid"
  else
    echo "$eid : validé mais pas d'exports (branche tmp/export-$eid absente)"
  fi
done

python3 tools/reprogrammer.py || echec=1
# YouTube : Upload-Post, ou notre API une fois l'audit validé (variable YOUTUBE_API_AUDITE=1 + secret YOUTUBE_TOKEN_JSON)
if [ -n "${UPLOADPOST_API_KEY:-}" ] || { [ "${YOUTUBE_API_AUDITE:-}" = 1 ] && [ -n "${YOUTUBE_TOKEN_JSON:-}" ]; }; then
  for ep in $eps; do python3 tools/youtube_uploadpost.py "$ep" || echec=1; done
fi
[ -f "$C/facebook_token.json" ] && { python3 tools/facebook_publish.py || echec=1; }
# --attendre-min 20 : GitHub ne lance qu'une petite partie des crons (3 sur ~30 le 15/11) ; un créneau Instagram à moins de
# 30 min est donc attendu dans ce passage plutôt que laissé à un cron qui risque de sauter. À moins de 10 min : publié tout de suite.
[ -f "$C/instagram_token.json" ] && { python3 tools/instagram_publish.py --attendre-min 20 || echec=1; }

# Jeton Instagram : ici il n'est jamais renouvelé (secret figé) ; il meurt 60 jours après « renouvele ». Rappel à h 10 jours avant.
[ -f "$C/instagram_token.json" ] && python3 - "$C/instagram_token.json" <<'PY'
import json, sys
from datetime import datetime, timedelta, timezone
fin = datetime.fromisoformat(json.load(open(sys.argv[1]))["renouvele"]) + timedelta(days=60)
if fin - datetime.now(timezone.utc) < timedelta(days=10):
    f, puce = "episodes/A_FAIRE_H.md", "- Recopier le jeton Instagram du Mac dans GitHub (secret INSTAGRAM_TOKEN_JSON, docs/publication_cloud.md)"
    t = open(f, encoding="utf-8").read()
    if puce not in t:
        i = t.index("\n- ") + 1 if "\n- " in t else len(t)
        open(f, "w", encoding="utf-8").write(t[:i] + f"{puce} : celui de GitHub expire le {fin:%d/%m}\n" + t[i:])
    print(f"::warning::jeton Instagram de GitHub expire le {fin:%d/%m %H:%M}Z")
PY

# Synchro : identifiants de publication sur main (le Mac peut avoir poussé entre-temps : rebase + fusion des statut.json).
git add episodes/*/statut.json episodes/A_FAIRE_H.md 2>/dev/null
if ! git diff --cached --quiet; then
  git commit -q -m "Tournée GitHub : identifiants de publication"
  for i in 1 2 3 4; do
    if git pull -q --rebase origin main && git push -q origin HEAD:main; then echo "statut.json poussés sur main"; break; fi
    git rebase --abort 2>/dev/null; echo "push refusé (essai $i)"; sleep $((i * 5))
    [ "$i" = 4 ] && { echo "::error::statut.json non poussés : les verrous évitent quand même un doublon"; echec=1; }
  done
fi
bash tools/nettoyer_branches.sh
exit $echec
