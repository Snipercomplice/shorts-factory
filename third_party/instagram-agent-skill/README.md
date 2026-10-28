# instagram-agent-skill (extrait)

Copie de 6 fichiers de https://github.com/Jakeschincariol/instagram-agent-skill, commit d03c56b (13/09/2026), licence MIT (voir `LICENSE`, à garder avec les fichiers). Non modifiés.

| Fichier | Rôle chez nous |
|---|---|
| `hookscore.py`, `hooks.json` | Note d'accroche (5 critères, rédhibitoires) ; les 26 formules servent aussi à `tools/outliers.py`. |
| `detect.py`, `humanize.py`, `slop.json` | Score « écrit par une IA » et nettoyage : caractères invisibles, tirets longs, 154 expressions toutes faites. |
| `caption.py` | Contrôle d'une légende Instagram : fenêtre visible avant « … plus », hashtags, une seule demande. |

Anglais seulement. Appelés par `tools/check_script.py` ; utilisables seuls (`--help`). Bibliothèque standard Python uniquement, aucun accès réseau.
