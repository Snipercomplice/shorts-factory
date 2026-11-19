#!/bin/bash
# Usage : bash tools/installer_guide_rapide.sh            # installe l'agent launchd du mini-guide (passage toutes les 60 s)
#         bash tools/installer_guide_rapide.sh --retirer  # le retire
# À lancer sur le Mac. REPO = clone de la tournée (défaut ~/shorts-voix-test/tournee, ou variable REPO).
# L'agent lance tools/guide_dm.py tourner --rapide toutes les 60 s ; journal : ~/Library/Logs/underthehood-guide.log.
set -euo pipefail
REPO="${REPO:-$HOME/shorts-voix-test/tournee}"
CIBLE="$HOME/Library/LaunchAgents/com.underthehood.guide.plist"
DOMAINE="gui/$(id -u)"
launchctl bootout "$DOMAINE" "$CIBLE" 2>/dev/null || true
if [ "${1:-}" = "--retirer" ] || [ "${1:-}" = "retirer" ]; then rm -f "$CIBLE"; echo "Agent mini-guide retiré."; exit 0; fi
[ -f "$REPO/tools/guide_dm.py" ] || { echo "Clone introuvable : $REPO (git -C \"$REPO\" pull ?)"; exit 1; }
[ -f "$HOME/.config/shorts-factory/instagram_token.json" ] || { echo "Jeton Instagram absent de ~/.config/shorts-factory/"; exit 1; }
mkdir -p "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"
sed -e "s#__REPO__#$REPO#g" -e "s#__HOME__#$HOME#g" "$REPO/tools/com.underthehood.guide.plist" > "$CIBLE"
plutil -lint "$CIBLE"
launchctl bootstrap "$DOMAINE" "$CIBLE"
echo "Agent mini-guide installé (toutes les 60 s). Journal : ~/Library/Logs/underthehood-guide.log"
