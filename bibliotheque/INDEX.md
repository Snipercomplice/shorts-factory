# Bibliothèque : toute la documentation du projet, triée par catégorie

Point d'entrée unique pour retrouver un document. Les fichiers **ne bougent pas** : la routine, le journal, la mémoire et les PR citent leurs chemins actuels ; la bibliothèque les **référence**.

- Lien `../…` = fichier du dépôt `shorts-factory`.
- Lien `/mnt/project-files/…` = dossier partagé du projet (recherches, plans, son, marque). Il n'est pas dans le dépôt.
- Copie lisible dans l'app : `/mnt/project-files/bibliotheque/` (liens du dépôt réécrits vers GitHub), mise à jour par `python3 tools/bibliotheque.py --publier`.

## Les catégories

| Catégorie | Ce qu'on y trouve |
|---|---|
| [Ce qui fait foi](00_reference.md) | brief de production, consigne de la routine, leçons, journal, catalogue, recueil d'astuces |
| [Cerveau éditorial](editorial.md) | skill `cerveau-editorial`, bibliothèque créative des mécanismes, historique de nos expériences, fiches de sélection |
| [Sujets](sujets.md) | réserve de sujets, grille de partage, radar des tendances, outliers |
| [Écriture et accroches (hooks)](ecriture_accroches.md) | écrire pour l'oreille, envie de partager, science des accroches, skill `script-short` |
| [Viralité et psychologie](viralite.md) | pourquoi on partage, études des Shorts viraux, analyses de nos chiffres |
| [Montage et mise en scène](montage_mise_en_scene.md) | scènes flat2d, charte 2D, découpage, recette des explicatifs, références visuelles |
| [Son](son.md) | packs son, licences, musiques Mixkit |
| [Voix](voix.md) | Gemini TTS Kore, élocution, alternatives libres |
| [Automatisation](automatisation.md) | chaîne fixe, juges automatiques, routine quotidienne, coûts en tokens |
| [Publication](publication.md) | GitHub Actions, API Instagram/Facebook/TikTok, Upload-Post, cadence, audit YouTube |
| [Analyse et stats](analyse_stats.md) | relevés automatiques, rafale, bilans, skills d'analyse |
| [Outils évalués](outils_evalues.md) | outils, dépôts et guides tiers jugés (retenus ou écartés), licences |
| [Marque, comptes et stratégie](marque_strategie.md) | identité visuelle, comptes, réglages, croissance, audits externes |
| [Archives](archives.md) | documents remplacés (3D hologramme, FLUX, anciennes procédures), gardés pour l'historique |

## Règles

1. Un document neuf (recherche, plan, mode d'emploi) reçoit **une ligne** dans la catégorie qui lui va, dans le même commit ou le même fil. Un document peut apparaître dans deux catégories si on le cherche des deux côtés.
2. Avant de clore un fil qui a écrit un document : `python3 tools/bibliotheque.py` (liste les documents non classés et les liens morts ; code 1 s'il y en a), puis `--publier`.
3. Un document remplacé passe dans [Archives](archives.md) ; on ne le supprime pas.
4. Le brief (`plans/brief_episode_complet.md` = `studio/holo3d/BRIEF.md`) gagne sur tout autre document en cas de conflit.
