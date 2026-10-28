#!/usr/bin/env bash
# Moitié Mac de la production quotidienne : voix, rendu final, puis envoi programmé des vidéos validées.
#   bash tools/mac_quotidien.sh
# VOIX_CMD reçoit le dossier de l'épisode et y écrit voix.mp3. Par défaut : tools/voix_chatterbox.py
# (Chatterbox Turbo, réglages de l'ép. 3, contrôle Whisper phrase par phrase) avec le venv qui contient chatterbox.
#
# Ne traite que ce que l'utilisateur a validé :
#   texte_valide  → voix + alignement + rendu final + exports → étape "rendu" (attend « ok vidéo ép. N »)
#   video_validee → YouTube et TikTok : par Chrome (docs/programmation_chrome.md) en attendant l'audit YouTube,
#                   puis tools/youtube_upload.py ; Instagram : tools/instagram_publish.py (API, docs/instagram_api.md)
# caffeinate empêche la veille du MacBook Air pendant la génération (elle coupe les tâches longues).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
[ -z "${CAFFEINATED:-}" ] && exec env CAFFEINATED=1 caffeinate -i "$0" "$@"
VOIX_CMD="${VOIX_CMD:-$HOME/shorts-voix-test/.venv-chatterbox/bin/python tools/voix_chatterbox.py}"
# Réglages propres à ce Mac (23/10) : polices Inter hors du chemin Linux, et numpy seulement dans le venv.
export INTER_DIR="${INTER_DIR:-$HOME/shorts-voix-test/fonts/inter}"
export PYTHON="${PYTHON:-$HOME/shorts-voix-test/.venv-chatterbox/bin/python}"

git pull --ff-only
etape() { python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['etape'])" "$1/statut.json"; }
poser() { python3 -c "import json,sys; f=sys.argv[1]; s=json.load(open(f)); s['etape']=sys.argv[2]; json.dump(s, open(f,'w'), ensure_ascii=False, indent=1)" "$1/statut.json" "$2"; }

for st in episodes/*/statut.json; do
  ep="$(dirname "$st")"
  case "$(etape "$ep")" in
    texte_valide)
      if [ ! -f "$ep/voix.mp3" ]; then
        # Une seule génération par épisode : si voix.mp3 existe, on ne la refait jamais ici.
        $VOIX_CMD "$ep"
      fi
      poser "$ep" voix
      "$PYTHON" tools/align_voice.py "$ep/script.json" "$ep/voix.mp3"
      python3 tools/check_script.py "$ep" || echo "ALERTE dans $ep : à relire avant de valider la vidéo"
      bash studio/produce.sh "$ep"
      poser "$ep" rendu
      git add "$ep" && git commit -m "$(basename "$ep") : voix et rendu final" ;;
  esac
done

# Tant que le projet API YouTube n'est pas audité, la programmation se fait par Chrome
# (docs/programmation_chrome.md) : on n'appelle l'API que si son identifiant existe.
if [ -f "${YT_CLIENT_SECRET:-$HOME/.config/shorts-factory/client_secret.json}" ]; then
  python3 tools/youtube_upload.py --tout
  python3 tools/youtube_upload.py --lire-commentaires   # lecture seule, pour le skill commentaires-short
fi
# Instagram : publication par l'API à l'heure du créneau (docs/instagram_api.md). launchd le relance toutes les 15 min ;
# l'appel ici rattrape un créneau passé pendant que le Mac dormait (moins de 6 h).
if [ -f "$HOME/.config/shorts-factory/instagram_token.json" ]; then
  python3 tools/instagram_publish.py || echo "ALERTE : publication Instagram en échec, voir le message ci-dessus"
fi
# Facebook : la Page sait programmer, on envoie dès la validation (docs/instagram_api.md, section Facebook).
if [ -f "$HOME/.config/shorts-factory/facebook_token.json" ]; then
  python3 tools/facebook_publish.py || echo "ALERTE : programmation Facebook en échec, voir le message ci-dessus"
fi
git add episodes production/commentaires && git commit -m "Publication : statuts et commentaires mis à jour" || true
git push
python3 tools/planning.py
