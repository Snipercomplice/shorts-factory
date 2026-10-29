#!/usr/bin/env bash
# Lancé toutes les 15 min par launchd (tools/com.underthehood.instagram.plist), dans le dossier de la tournée
# (~/shorts-voix-test/tournee, worktree à lui, voir docs/instagram_api.md étape 6) : récupère les épisodes validés
# déposés par le cloud (tools/tournee_sync.py), puis publie ou programme chacun à son créneau. Aucune commande de
# publication ne passe donc par Claude : « ok vidéo » de l'utilisateur → statut.json + exports sur tmp/export-* → ici.
# Chaque script ne touche qu'aux épisodes validés, jamais deux fois le même, au plus 6 h après le créneau.
cd "$(dirname "$0")/.."
C="$HOME/.config/shorts-factory"
echo "== tournée $(date -u +%FT%TZ)"
python3 tools/tournee_sync.py || echo "tournée : synchronisation en échec, publication avec l'état actuel"
[ -f "$C/instagram_token.json" ] && python3 tools/instagram_publish.py
# TikTok abandonné (h, 29/10 : « tu peux oublier sur tiktok »).
# Facebook et YouTube programment eux-mêmes : la tournée les envoie dès que l'épisode validé arrive.
[ -f "$C/facebook_token.json" ] && python3 tools/facebook_publish.py
[ -f "$C/uploadpost_key.txt" ] && python3 tools/youtube_uploadpost.py
# identifiants écrits par les scripts ci-dessus : commités et poussés tout de suite sur origin/tournee-statut
python3 tools/tournee_sync.py >/dev/null 2>&1 || true
exit 0
