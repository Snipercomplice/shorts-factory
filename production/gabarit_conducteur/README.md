# Gabarit « vue conducteur » et usine à Reels

Décision : h, 3/12/2026 19:13 Bruxelles (« on verra vasy »), sur la proposition de figer un gabarit unique et de l'automatiser
de bout en bout, le tri des sujets restant le seul filtre humain. Base : le Reel des phares (en_ep111_glare, 3/12, vue du
conducteur, plan unique, 20 s). Barre exigée (h 19:12) : chaque film au moins au niveau des câbles et de la pince en image,
son et rythme.

## Ce qui est figé
- **Deux plans** : la place du conducteur (le regard est la caméra), puis un gros plan plein cadre de l'objet du geste
  pendant la règle et le geste (manette et témoin, pédales et compteur, poteau et compte, ligne de rive). Route à deux voies, glissière, poteaux, arbres, panneaux ;
  tableau de bord à deux cadrans et trois témoins dessinés comme les vrais ; mains sur le volant ; grain et vignette.
- **Neuf phrases à rôle fixe** (`menaces.json` → `temps`) : ouverture (la menace est là à 0 s), croyance (le mauvais réflexe
  en « je »), contre-pied, relance, conséquence, règle, geste, détail, fin. Les instants du film sont lus dans la voix,
  phrase par phrase.
- **Un repère orange** sur l'objet du geste (ligne de droite, témoin, loupe de la manette ou des pédales, poteau et compte).
- **Son** : Mixkit seulement (`sons.json`), partition commune dans `tools/son_conducteur.py`. Voix Kore.

## Les menaces (une menace = un dessin dans `conducteur.js`, une partition, une source officielle)
| menace | heure | erreur jouée | geste montré | source primaire (lue mot pour mot par le code) |
|---|---|---|---|---|
| `phares_en_face` | nuit | fixer ses phares, répondre en pleins phares | regarder le bord droit de sa voie | California Driver's Handbook, Darkness |
| `brouillard` | nuit | pleins phares → mur blanc | feux de croisement (loupe sur la manette), ralentir | California Driver's Handbook, Fog or Heavy Smoke |
| `aquaplaning` | crépuscule, pluie | freiner, coup de volant | pied levé sans freiner (loupe sur les pédales), volant tenu | California Driver's Handbook, Hydroplaning |
| `freinage_devant` | jour | coller la voiture de devant | compter quatre secondes depuis un poteau | Pennsylvania Driver's Manual, Managing Space (4-Second Rule) |

Un sujet qui n'entre dans aucune menace est refusé « hors gabarit » par l'usine : il reste à la main (skill `film-canvas`).
Ajouter une menace : son dessin dans `conducteur.js` (etat, monde, voile, evenements, aveugle, instants), sa ligne dans
`menaces.json` (temps, source avec une ancre du passage, mots que le geste doit dire), ses sons dans `son_conducteur.py`.

## Mode d'emploi
```
python3 tools/usine.py tout "brouillard la nuit : allumer ses pleins phares"   # sujet trié par h → brouillon contrôlé
python3 tools/usine.py lot sujets.txt                                          # une ligne = un sujet
python3 tools/usine.py valider <id> --barre "au niveau : …"                    # verdict câbles-pince → export officiel
```
Sorties : `episodes/<id>/` (script, publication, voix.mp3, statut.json), `essais/usine/<id>/` (plan, film.html,
CONTROLE.md, planches, aveugle.json, ecoute.json, rapport.json), vidéos dans `/mnt/project-files/videos/usine/<id>/`.
L'usine ne publie rien : `statut.json` reste en `brouillon_usine`, `pret_publication` après validation, jamais `video_validee`.

## Limites connues (3/12)
- **Quota voix (h 4/12 : pas de voix payante)** : environ 10 prises gratuites par jour et par modèle, partagées entre fils,
  remises à zéro à minuit heure du Pacifique (9 h à Bruxelles). Chaque requête est notée dans
  `/mnt/project-files/voix_quota.jsonl` par `tools/voix_gemini.py` ; `python3 tools/quota_voix.py` donne le tableau du jour.
  Partage : gemini-3.8-flash-tts (voix avec consigne de jeu) reste aux Reels faits main ; l'usine prend au plus 7 prises
  sur 3.1 et 7 sur 2.5, soit 14 prises, environ 8 à 10 films par jour à 1,5 prise par film. `lot` s'arrête seul à cette
  limite et garde les sujets restants dans `sujets.txt.reste`.
- **Écriture** : les modèles Gemini « flash » étaient épuisés le 3/12 ; « flash-lite » écrit, avec un exemple de ton et des
  portes par le code. Le texte reste plus plat que celui écrit à la main.
- **Barre câbles-pince** : jugée à l'œil sur `comparaison_gagnants.jpg` à la validation ; l'usine ne l'écrit pas elle-même.
