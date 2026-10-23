#!/usr/bin/env bash
# Lancé toutes les 15 min par launchd (tools/com.underthehood.instagram.plist) : publie ce qui arrive à son créneau,
# sur les plateformes qui ne savent pas programmer elles-mêmes. Chaque script ne touche qu'aux épisodes validés.
cd "$(dirname "$0")/.."
C="$HOME/.config/shorts-factory"
[ -f "$C/instagram_token.json" ] && python3 tools/instagram_publish.py
# TikTok désactivé : en sandbox, les brouillons ne s'affichent jamais dans l'appli (23/10). TikTok = tiktok.com/upload.
# [ -f "$C/tiktok_token.json" ] && python3 tools/tiktok_upload.py
# Facebook programme lui-même ; la tournée rattrape un épisode validé que mac_quotidien.sh n'a pas encore envoyé.
[ -f "$C/facebook_token.json" ] && python3 tools/facebook_publish.py
exit 0
