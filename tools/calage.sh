#!/usr/bin/env bash
# Calage mot à mot (faster-whisper) SANS session Mac : le cloud demande, la tournée launchd du Mac cale et renvoie.
#   bash tools/calage.sh demander episodes/<id>     # cloud : pousse voix.mp3 + script.json sur la branche tmp/align-<id>
#   bash tools/calage.sh recuperer episodes/<id>    # cloud : rapatrie words.json + timeline.json si la tournée a calé
#   bash tools/calage.sh executer                   # Mac (tournée) : cale toutes les branches tmp/align-* en attente
#
# Protocole (plan chaîne fixe, étape 5) :
#   1. « demander » écrit episodes/<id>/calage.json {voix_md5, demande} et pousse HEAD sur refs/heads/tmp/align-<id>
#      (voix.mp3 et script.json doivent être commités sur la branche courante).
#   2. « executer » (toutes les 15 min dans publier_au_creneau.sh) : pour chaque branche tmp/align-* dont calage.json
#      n'a pas de « fait » pour ce voix_md5, lance tools/align_voice.py dans un worktree, commite words.json,
#      timeline.json et calage.json {fait, whisper} (ou {erreur}) et pousse sur la même branche.
#   3. « recuperer » : fetch de la branche ; si calage.json dit « fait » pour le md5 courant, copie words.json,
#      timeline.json et calage.json dans le dossier (à commiter). Code de retour 2 = pas encore calé (réessayer plus tard),
#      3 = erreur côté Mac (message dans calage.json).
# La branche tmp/align-<id> est supprimée par la tournée une fois l'épisode publié partout (comme tmp/export-<id>).
# Le Mac doit avoir faster-whisper dans $PYTHON (tools/requirements_mac.txt) ; ALIGN_CMD remplace la commande (tests).
set -euo pipefail
cd "$(dirname "$0")/.."
PYTHON="${PYTHON:-$HOME/shorts-voix-test/.venv-chatterbox/bin/python}"
ALIGN_CMD="${ALIGN_CMD:-$PYTHON tools/align_voice.py}"
md5() { if command -v md5sum >/dev/null; then md5sum "$1" | cut -c1-32; else md5 -q "$1"; fi; }
now() { date -u +%FT%TZ; }
calage_lit() { python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print(d.get(sys.argv[2], ''))" "$1" "$2" 2>/dev/null || true; }
calage_pose() { python3 - "$@" <<'PY'
import json, sys
f = sys.argv[1]
try: d = json.load(open(f, encoding="utf-8"))
except Exception: d = {}
for kv in sys.argv[2:]:
    k, _, v = kv.partition("="); d[k] = v
json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
PY
}

cmd="${1:-}"; ep="${2:-}"
case "$cmd" in
  demander)
    [ -d "$ep" ] && [ -f "$ep/voix.mp3" ] && [ -f "$ep/script.json" ] || { echo "usage : calage.sh demander episodes/<id> (voix.mp3 et script.json requis)"; exit 1; }
    eid=$(basename "$ep"); m=$(md5 "$ep/voix.mp3")
    git diff --quiet -- "$ep/voix.mp3" "$ep/script.json" && git ls-files --error-unmatch "$ep/voix.mp3" >/dev/null 2>&1 \
      || { echo "commiter d'abord $ep/voix.mp3 et $ep/script.json sur la branche courante"; exit 1; }
    calage_pose "$ep/calage.json" "voix_md5=$m" "demande=$(now)" "fait=" "erreur="
    git add "$ep/calage.json" && git commit -q -m "$eid : demande de calage (tmp/align-$eid)" || true
    git push -q -f origin "HEAD:refs/heads/tmp/align-$eid"
    echo "$eid : demande poussée sur tmp/align-$eid (md5 $m) ; la tournée Mac cale en ≤ 30 min, puis : bash tools/calage.sh recuperer $ep" ;;
  recuperer)
    [ -d "$ep" ] || { echo "usage : calage.sh recuperer episodes/<id>"; exit 1; }
    eid=$(basename "$ep"); m=$(md5 "$ep/voix.mp3")
    git fetch -q origin "refs/heads/tmp/align-$eid" || { echo "$eid : branche tmp/align-$eid absente (lancer « demander »)"; exit 2; }
    t=$(mktemp -d); git archive FETCH_HEAD "$ep" 2>/dev/null | tar -x -C "$t" || { echo "$eid : $ep absent de la branche"; rm -rf "$t"; exit 2; }
    c="$t/$ep/calage.json"
    if [ "$(calage_lit "$c" erreur)" != "" ]; then echo "$eid : ERREUR côté Mac : $(calage_lit "$c" erreur)"; rm -rf "$t"; exit 3; fi
    if [ "$(calage_lit "$c" fait)" = "" ] || [ "$(calage_lit "$c" voix_md5)" != "$m" ]; then
      echo "$eid : pas encore calé pour cette voix (demande $(calage_lit "$c" demande)) ; réessayer dans 15 min"; rm -rf "$t"; exit 2
    fi
    cp "$t/$ep/words.json" "$t/$ep/timeline.json" "$c" "$ep/"; rm -rf "$t"
    echo "$eid : words.json + timeline.json rapatriés (calé $(calage_lit "$ep/calage.json" fait), modèle $(calage_lit "$ep/calage.json" whisper)) ; à commiter" ;;
  executer)
    # Mac, dans le clone de la tournée (sur main) : aucune modification de la branche courante, tout se passe dans un worktree.
    for b in $(git ls-remote origin 'refs/heads/tmp/align-*' 2>/dev/null | sed 's#.*refs/heads/##'); do
      eid=${b#tmp/align-}; ep="episodes/$eid"
      git fetch -q origin "refs/heads/$b" || continue
      t=$(mktemp -d); git archive FETCH_HEAD "$ep/calage.json" 2>/dev/null | tar -x -C "$t" || { rm -rf "$t"; continue; }
      c="$t/$ep/calage.json"; want=$(calage_lit "$c" voix_md5)
      if [ -z "$want" ] || [ "$(calage_lit "$c" fait)" != "" ] || [ "$(calage_lit "$c" erreur)" != "" ]; then rm -rf "$t"; continue; fi
      rm -rf "$t"
      w=$(mktemp -d)/wt; git worktree add -q -f "$w" FETCH_HEAD 2>/dev/null || { echo "calage $eid : worktree impossible"; continue; }
      (
        cd "$w"
        if [ "$(md5 "$ep/voix.mp3")" != "$want" ]; then calage_pose "$ep/calage.json" "erreur=voix.mp3 sur la branche ne correspond pas à voix_md5"
        elif out=$($ALIGN_CMD "$ep/script.json" "$ep/voix.mp3" 2>&1); then
          calage_pose "$ep/calage.json" "fait=$(now)" "whisper=${WHISPER_MODEL:-small}" "erreur="
          echo "calage $eid : ok ($(echo "$out" | tail -1))"
        else
          calage_pose "$ep/calage.json" "erreur=align_voice.py a échoué : $(echo "$out" | tail -3 | tr '\n' ' ' | cut -c1-300)"
          echo "calage $eid : ÉCHEC ($(echo "$out" | tail -1))"
        fi
        git add "$ep/calage.json" "$ep/words.json" "$ep/timeline.json" 2>/dev/null
        git -c user.name="Tournée Mac" -c user.email="tournee@underthehood.local" commit -q -m "$eid : calage par la tournée Mac" \
          && git push -q origin "HEAD:refs/heads/$b" || echo "calage $eid : push refusé, réessai à la tournée suivante"
      )
      git worktree remove -f "$w" 2>/dev/null; rm -rf "$(dirname "$w")"
    done ;;
  *) sed -n 2,20p "$0"; exit 1 ;;
esac
