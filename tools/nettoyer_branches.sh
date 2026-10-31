#!/usr/bin/env bash
# Supprime les branches temporaires d'un épisode publié partout (YouTube, Facebook, Instagram) :
#   tmp/<étape>-<id> ou tmp/<étape>-<id court> (ex. tmp/muet-en_ep08, tmp/export-en_ep08_differential, suffixe -v2…)
#   et les verrous de publication verrou/<id>/<plateforme> (tools/verrou.py).
#   bash tools/nettoyer_branches.sh     # lancé par la tournée du Mac (publier_au_creneau.sh) et par GitHub Actions (publier_cloud.sh)
# « Publié partout » se lit dans les statut.json du dossier courant (instagram_id, facebook_id, youtube_url ou youtube_request).
# Aucune session Claude ne peut supprimer de branche (cloud 403, Mac mode auto) : seules les tournées le font.
cd "$(dirname "$0")/.."
tmps=$(git ls-remote origin 'refs/heads/tmp/*' 'refs/heads/verrou/*' 2>/dev/null | sed 's#.*refs/heads/##')
[ -z "$tmps" ] && exit 0
for st in episodes/*/statut.json; do
  eid=$(basename "$(dirname "$st")"); court=$(echo "$eid" | cut -d_ -f1-2)
  grep -q '"instagram_id"' "$st" && grep -q '"facebook_id"' "$st" && grep -Eq '"youtube_(url|request)"' "$st" || continue
  for b in $(echo "$tmps" | grep -E -- "^tmp/[a-z]+-($eid|$court)(-v[0-9]+)?$|^verrou/$eid/[a-z]+$"); do
    git push -q origin --delete "$b" && echo "$eid : publié partout, branche $b supprimée"
  done
done
exit 0
