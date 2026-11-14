# Montage et mise en scène

Ce qu'on voit à l'écran : scènes, plans, rythme, style. Règles en vigueur : brief §4 et §6. [← index](INDEX.md)

## Animation Canvas (direction du 11/11)

| Document | Contenu |
|---|---|
| [Skill film-canvas](../.claude/skills/film-canvas/SKILL.md) | méthode de réalisation : fiche de production, hook, direction artistique, storyboard, raccords, animation, contrôle en mouvement, son, validation ; [techniques Canvas](../.claude/skills/film-canvas/techniques_canvas.md) |

## En production (flat2d, motion design 2D)

| Document | Contenu |
|---|---|
| [studio/flat2d/SCENES.md](../studio/flat2d/SCENES.md) | bibliothèque des 15 scènes, format de `decoupage.json`, leviers de variété §4 bis, musiques §3 |
| [studio/flat2d/CHARTE.md](../studio/flat2d/CHARTE.md) | charte visuelle 2D (couleurs, traits, personnages) |
| [studio/README.md](../studio/README.md) | moteur de montage : format `episode.json`, rendu |
| [episodes/scenes_a_faire.md](../episodes/scenes_a_faire.md) | file des scènes à dessiner |
| [essais/jasmin/LISEZMOI.md](../essais/jasmin/LISEZMOI.md) | pilote hors niche « The Flower That Disappears » (6/11) : épreuve muette 7,5 s (bouton de jasmin qui s'ouvre, séparation au tamis), composants réutilisés du moustique, lecture à l'aveugle, limites ; v3 (10/11) : éclosion par images clés photographiques + flot optique |
| [bibliotheque/medias.csv](medias.csv) | index des médias de banques contrôlés (10/11, jasmin) : source exacte, résolution, licence, crédit, identification botanique, statut ; à consulter avant toute génération d'image |
| [docs/montage_medias_reels.md](../docs/montage_medias_reels.md) | monter un film avec des médias réels existants (10/11) : méthode script → recherche → contrôle → index → montage, format du découpage de `tools/montage.py`, garde-fous de droits, règles de mise en scène tirées des preuves jasmin V4, modèle de demande d'autorisation à un auteur |
| [essais/jasmin/v4/LISEZMOI.md](../essais/jasmin/v4/LISEZMOI.md) | preuves jasmin V4 en médias réels (10/11) : version de nuit (présentée) et variante « une seule plante », commandes pour les refaire, ce que le montage ajoute, historique des trois montages et verdicts des critiques à l'aveugle |
| [essais/jasmin/v5/LISEZMOI.md](../essais/jasmin/v5/LISEZMOI.md) | film jasmin V5 de 19 s en prévisualisation privée (11/11) : six plans, voix Kore, plans d'éclosion provisoires et marche à suivre pour les remplacer |
| [essais/jasmin/cartoon/LISEZMOI.md](../essais/jasmin/cartoon/LISEZMOI.md) | animation 2D originale en Canvas (11/11) : séquence muette jasmin de 8 s, où trouver chaque principe d'animation dans le code (poses clés, anticipation, déformation des pétales, cause et effet, jeu, secondaire, caméra), commandes de rendu et de planche ; film en cinq plans montés (`film.html`) : découpage, raccords, fonctions de dessin |
| [essais/jasmin/cartoon/PREPRODUCTION.md](../essais/jasmin/cartoon/PREPRODUCTION.md) | dossier de préproduction du film jasmin (12/11, première application de la méthode en quatre phases de h) : concept, carte du jardin, identité graphique, storyboard des cinq plans, ce qui change, mesures de l'animatic, critères d'acceptation ; copie lisible dans l'app avec l'animatic : [PREPRODUCTION.md](/mnt/project-files/videos/jasmin/preprod/PREPRODUCTION.md) |
| [essais/jasmin/explicatif/PREPRODUCTION.md](../essais/jasmin/explicatif/PREPRODUCTION.md) | dossier de préproduction du Reel explicatif jasmin « Why does jasmine wait for night? » (12/11, premier film neuf fait avec le skill film-canvas) : trois concepts comparés, faits sourcés et niveaux, carte, identité (schémas en trait ivoire sur le monde du Reel narratif), storyboard 6 temps, mesures et défauts corrigés de l'animatic ; copie lisible dans l'app : [PREPRODUCTION.md](/mnt/project-files/videos/jasmin/explicatif/PREPRODUCTION.md) |
| [essais/jasmin/explicatif/CONTROLE.md](../essais/jasmin/explicatif/CONTROLE.md) | fiche de contrôle 8 points du Reel explicatif jasmin (12/11) : observations, mesures (coupes, LUFS, luminosité), limites, défauts corrigés avant livraison ; copie : [CONTROLE.md](/mnt/project-files/videos/jasmin/explicatif/CONTROLE.md) |
| [essais/compteur/PREPRODUCTION.md](../essais/compteur/PREPRODUCTION.md) | dossier (abandonné le 13/11, sujet jugé mauvais par h) du Reel auto « Only one can be true » (13/11, premier film automobile fait avec film-canvas, sujet ép. 34 réécrit ; v3 sur la structure de h) : brief, faits NHTSA revérifiés, identité, storyboard 7 plans (voiture de face + gros plans des indices), voix prévue, hypothèse H+72 ; copie lisible dans l'app : [PREPRODUCTION.md](/mnt/project-files/videos/compteur/PREPRODUCTION.md) ; fiche de contrôle du film muet : [CONTROLE.md](../essais/compteur/CONTROLE.md), copie [CONTROLE.md](/mnt/project-files/videos/compteur/CONTROLE.md) |
| [essais/clim/PREPRODUCTION.md](../essais/clim/PREPRODUCTION.md) | dossier de préproduction du Reel auto « No air freshener can reach this smell » (odeur de clim, 13/11) : premier dossier livré avec le film entier déjà au dessin final (pas d'aplats) ; faits (Simmons 1997, manuel Kia), contrôle de faisabilité, storyboard 8 plans, voix prévue, hypothèse H+72 ; copie : [PREPRODUCTION.md](/mnt/project-files/videos/clim/PREPRODUCTION.md) ; fiche de contrôle de la version voix : [CONTROLE.md](../essais/clim/CONTROLE.md), copie [CONTROLE.md](/mnt/project-files/videos/clim/CONTROLE.md) |
| [essais/ceinture/PREPRODUCTION.md](../essais/ceinture/PREPRODUCTION.md) | dossier du Reel auto « Your seatbelt jams on purpose » (13/11) : quatre sujets comparés, faits FMVSS 209 + brevet US 5 014 926 + manuels Mazda/Hyundai, contrôle de faisabilité, storyboard 7 plans, contrôle 8 points du film muet dessiné au niveau final ; copie : [PREPRODUCTION.md](/mnt/project-files/videos/ceinture/PREPRODUCTION.md) |
| [essais/pneus/PREPRODUCTION.md](../essais/pneus/PREPRODUCTION.md) | dossier du Reel « astuce de papa » « Don't fill your tires to this number » (13/11) : faits NHTSA + manuels Honda/Jeep (flanc = maximum, étiquette de portière, pneus froids), papa = raton à casquette, storyboard 7 plans, contrôle 8 points du film muet dessiné ; copie : [PREPRODUCTION.md](/mnt/project-files/videos/pneus/PREPRODUCTION.md) |
| [Fiche de publication jasmin](/mnt/project-files/videos/jasmin/final/PUBLICATION.md) | film jasmin de 17,6 s validé par h (12/11) : fichiers par plateforme avec la bande-son B, droits des sons, texte proposé, source botanique, hypothèse écrite avant publication, feu vert attendu |
| [Ancienne fiche de publication jasmin (19 s)](/mnt/project-files/videos/jasmin/final/ancien_19s/PUBLICATION.md) | version de 19 s du 12/11 au matin, remplacée par le film de 17,6 s ; gardée pour mémoire |
| [Fiche de contrôle du film jasmin](/mnt/project-files/videos/jasmin/final/CONTROLE.md) | film jasmin définitif muet de 17,6 s (12/11) : changements du plan 5, contrôle en 8 points avec statuts, repères de la bande-son d'ambiance |
| [Sons du film jasmin](/mnt/project-files/son/jasmin/MANIFEST.md) | sources Mixkit de l'ambiance de jardin nocturne (grillons, brise, vent), licence relue le 12/11, usage de chaque fichier |
| [Sons du Reel clim](/mnt/project-files/son/clim/MANIFEST.md) | ventilateurs Mixkit écoutés pour la clim (1833 retenu), licence, usage |
| [Sons du Reel pneus](/mnt/project-files/son/pneus/MANIFEST.md) | enregistrements Mixkit réels du Reel pression des pneus (air comprimé, rue, roulement, chocs, loquet), usage et candidats écartés |
| [Reel pneus : contrôle version voix](../essais/pneus/CONTROLE.md) | voix Kore calée, sous-titres bas, son Mixkit, mesures LUFS et dB par plan, écoute Gemini consultative, points à juger à l'oreille |
| [essais/retro/PREPRODUCTION.md](../essais/retro/PREPRODUCTION.md) | dossier du Reel « la languette du rétroviseur » (14/11, sujet choisi par Claude) : FMVSS 111 S4/S11, brevet US 4 679 906 (prisme 4 % / 90 %), manuel Kia ; storyboard 4 plans (face, contrechamp sur le miroir, coupe du prisme, soulagement) ; copie : [PREPRODUCTION.md](/mnt/project-files/videos/retro/PREPRODUCTION.md) |
| [Reel rétroviseur : contrôle du film muet](../essais/retro/CONTROLE.md) | contrôle 8 points de Retro_muet_v1 (raccords sur le fichier exporté, 10 i/s autour des gestes, défauts connus) ; copie : [CONTROLE.md](/mnt/project-files/videos/retro/CONTROLE.md) |
| [essais/essence/PREPRODUCTION.md](../essais/essence/PREPRODUCTION.md) | dossier du Reel « s'arrêter au déclic de la pompe » (14/11, sujet choisi par Claude) : EPA (cartouches ORVR), GM TechLink (essence liquide dans les conduits EVAP, voyant), manuels Honda/Chevrolet ; 4 plans (pompe, coupe, voyant, pompe + papa) ; copie : [PREPRODUCTION.md](/mnt/project-files/videos/essence/PREPRODUCTION.md) |
| [Reel déclic de la pompe : contrôle](../essais/essence/CONTROLE.md) | contrôle 8 points d'Essence_voix_v1 (raccords, mesures du son, défauts connus) ; copie : [CONTROLE.md](/mnt/project-files/videos/essence/CONTROLE.md) |
| [essais/descente/PREPRODUCTION.md](../essais/descente/PREPRODUCTION.md) | dossier du Reel B « longue descente : passer un rapport plus bas » (14/11, sujet choisi par Claude) : manuels Kia 2027, Mazda CX-3, Chevrolet S-10 (freins qui surchauffent et « fade », frein moteur) ; 5 plans (montagne, roue qui chauffe, compteur, levier D → L, carton) |
| [Reel longue descente : contrôle](../essais/descente/CONTROLE.md) | contrôle 8 points de Descente_voix_v1 (raccords, mesures du son, écoutes Gemini, défauts connus) |
| [Sons du Reel longue descente](/mnt/project-files/son/descente/MANIFEST.md) | moteur Mixkit 1561 (régime qui monte), 1553 écarté (quad), réutilisations vent/route/levier |
| [essais/buee/PREPRODUCTION.md](../essais/buee/PREPRODUCTION.md) | dossier du Reel « pare-brise embué » (14/11, sujet choisi par Claude) : manuels Mazda, Hyundai, Kia (A/C allumée, recyclage coupé, même en hiver) ; 4 plans (face à l'aube givrée, tableau de bord, coupe de la clim, vitre qui se dégage) ; film construit sur la voix dès le départ |
| [Reel pare-brise embué : contrôle](../essais/buee/CONTROLE.md) | contrôle 8 points de Buee_voix_v1 à v3 (raccords, planche, son mesuré, musique coupée sur la fin, appel au partage) |
| [essais/moustique/LISEZMOI.md](../essais/moustique/LISEZMOI.md) | essai hors niche « 3 AM — The Mosquito Boss Fight » (6/11) : comédie muette de 14 s hors moteur (scène canvas, son synthétisé qui suit l'image, lecture à l'aveugle), déroulé, chaîne, limites |
| [Mise en scène des explicatifs](/mnt/project-files/recherche/mise_en_scene_2026-10-29.md) | une idée par plan montrée littéralement ; planche jugée texte caché (29/10) |
| [La recette qui nous manque](/mnt/project-files/recette_ep10_2026-10-30.md) | mouvement continu, décor clair, échec montré sur un humain (30/10) |
| [Référence motion 2D duvetnomade](/mnt/project-files/recherche/2026-10-30_reference_motion2d_duvetnomade.md) | Reel de référence vs notre ép. 11 : notes barrées/entourées, papier, carte de fin (30/10) |
| [Scénario et plans : modèles](/mnt/project-files/recherche/scenarisation_modeles_2026-10-29.md) | découpage plan par plan inspiré des meilleurs modèles |
| [Skills HyperFrames : règles de montage](/mnt/project-files/recherche/hyperframes_skills_montage.md) | règles officielles HyperFrames retenues (23/10) |
| [Prompt « Explainer Motion Studio »](/mnt/project-files/recherche/motion_prompt_0xcarnagee.md) | principes de motion design pour explicatifs (28/10) |
| [Tri /motion, 11 outils, vidéo DBQ](/mnt/project-files/recherche/tri_motion_11outils_DBQ_2026-10-29.md) | ce qui sert pour retenir et expliquer, pas pour « montrer qu'on sait faire » (29/10) ; brut : [gemini_brut.md](/mnt/project-files/recherche/watch_DBQqB8eqpFI/gemini_brut.md) |
| [Vidéo Futurepedia Ge1B-Ok1Pfk](/mnt/project-files/recherche/watch_Ge1B-Ok1Pfk.md) | animation en code « signature riche » (28/10) |
| [Mesures rafale 30/10](../mesures/rafale_2026-10-30.md) | améliorations notées après chaque sortie |

## Découpages d'épisodes (exemples)

- [ép. 7 prétensionneur](../episodes/en_ep07_pretensioner/decoupage.md) (copie [projet](/mnt/project-files/videos/en_ep07_pretensioner/decoupage.md)), [ép. 8 différentiel](../episodes/en_ep08_differential/decoupage.md), [ép. 9 chauffe](../episodes/en_ep09_warmup/decoupage.md). Depuis la chaîne fixe : `episodes/<id>/decoupage.json`.
- [Rapport ép. 32 Parking Clunk](/mnt/project-files/videos/en_ep32_parkclunk/rapport_ep32.md) : rapport de production de l'ép. 32 (5/11).

Contrôles automatiques : `tools/lint_episode.py`, `tools/plans_vus.py`, `tools/planche.sh`, `tools/critique_planche.py`, `tools/qa_video.py` (voir [Automatisation](automatisation.md)). 3D hologramme : [Archives](archives.md).
