# Tenir ce dépôt

Ce dépôt doit pouvoir être repris (ou vendu) tel quel : `main` = état réel de la chaîne, à jour.

- Travailler sur une branche, puis fusionner dans `main` dès qu'une avancée est validée par h (texte, vidéo, outil qui marche). Pas de branche qui traîne plus d'une journée. Chaque fil fusionne ou ferme sa PR avant de se clore : des brouillons empilés = un dépôt qui n'est plus à jour.
- À chaque fusion : une ligne en haut de `CHANGELOG.md` ; mettre à jour `README.md` si une étape, un outil ou une licence change.
- Un document nouveau (recherche, plan, mode d'emploi) = une ligne dans sa catégorie de `bibliotheque/` ; `python3 tools/bibliotheque.py` doit sortir 0 non classé, puis `--publier`.
- Un outil nouveau = un script dans `tools/` avec son usage en tête de fichier, et sa ligne dans le tableau du README. Pas de script qui ne vit que sur le Mac ou dans un fil.
- Jamais de secret dans le dépôt (jetons, clés, mots de passe) : `~/.config/shorts-factory/` sur le Mac, proxy dans le cloud.
- Vérifier la licence d'usage commercial avant d'ajouter une brique ; la noter dans le tableau du README.
- Gros fichiers (vidéos, images de travail) hors du dépôt, sauf `voix.mp3` et les images retenues d'un épisode (`episodes/<id>/images/`).
- Avant de travailler : lire `/mnt/project-files/lecons_actives.md` (règles en vigueur, ≤ 8 Ko ; s'il est absent, par exemple hors de ce projet, sa copie versionnée `docs/lecons_actives.md`, qui porte les mêmes règles de droits, publication, exactitude et validation humaine) et la fin de `/mnt/project-files/journal.md` (tail). L'historique `lecons_archive.md` ne se lit jamais en entier : `grep` quand on retouche un outil ou un format. Nouvelle leçon : fin de l'archive ; dans les actives seulement si elle vaut pour tous les fils, en disant ce qu'elle remplace, puis recopier les actives dans `docs/lecons_actives.md` à la PR suivante.
- Écrire un Reel : `editorial/recette.md` lue en fonctions (h 19/11 : chaque Reel a son niveau de flexibilité, gabarit second frein levé) et échantillons pince (`recherche/2026-11-18_methode_pince.md`) en tête de la recette (une règle nouvelle en remplace une ligne ou n'entre pas). Réaliser un film d'animation (Canvas) : skill `film-canvas`. Shorts EN à voix (format en réserve) : `plans/brief_episode_complet.md` et skill `script-short`.
- Quand un fil attend h (validation, geste à la main), il l'écrit en une puce dans `episodes/A_FAIRE_H.md` sur main et l'enlève une fois fait : c'est ce que lit le panneau `mods/vue-ensemble`.
- Tableau des Reels (page épinglée de h) : `tools/vue_reels.py`. Une décision de h qui change la recette (`editorial/recette.md`), le rythme, l'hypothèse ou l'objectif se recopie dans `editorial/en_vigueur.json` dans la même PR. Après la publication d'un Reel, le fil lance `python3 tools/vue_reels.py` (ajoute la durée de la vidéo à `mesures/durees_reels.csv`, à committer) et un nom court dans `en_vigueur.json` → `noms`.
