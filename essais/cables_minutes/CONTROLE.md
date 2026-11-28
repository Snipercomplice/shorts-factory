# Contrôle · « les câbles, cinq minutes trop tôt » (en_ep107_jumpwait) · 28/11/2026

Demande de h (28/11 13:06 Bruxelles) : « Je te fais confiance pour concocter la meilleure recette , et applique tes vvérifications sur le prochain reel , pour vérifier. » Pitch `editorial/selection/2026-11-28_cables_quelques_minutes.md`, accepté sur la carte de 13:45 (« Les deux : levier puis câbles »). Premier Reel de la recette révisée (`editorial/recette.md`, révision du 28/11).

Film : `film.html` (26,5 s sur le minutage provisoire, 30 i/s, 1080×1920), un lieu (la rue de la pince), une coupe vers la page du manuel et son retour.
- Voix : **pas encore enregistrée.** Ce projet n'a pas la clé Gemini ; les trois prises se font depuis l'autre projet (`voix/prises.sh`), puis `voix/montage.py <prise>` écrit `voix.js`. En attendant, `voix.js` vient de `voix_provisoire.py` (durées estimées mot par mot). Tous les instants du film sont lus dans `voix.js` : le film se recale seul sur la vraie prise.
- Son : `son.py`, entièrement synthétisé (les packs Mixkit de `/mnt/project-files/son/` n'existent pas dans ce projet) ; partition : `timeline.json` ; images clés : `img/`, rendues sans texte ; planches : `planches.py`.

**État : film dessiné et rendu sur le minutage provisoire, son sans voix. Reste : voix, recalage, mesures du son (R12, R26), relecteur séparé, puis envoi à h. Rien n'est programmé.**

Procédés : trois-reponses-du-sujet, geste-de-la-semaine, accroche-trois-fonctions, gros-plan-objet-0s, relance-mi-film. Le brief est dans PROCEDES.md. Pièges regardés :
- piege-schema-fond-sombre : la jauge, le filet de charge et le démarreur sont des ajouts de schéma, posés dans le lieu (compartiment moteur, neige, lampadaire, patte qui tient la lampe) et pas sur un fond neutre. Le risque reste : voir R25.
- piege-reponse-dans-hook : la première phrase et le contre-pied ne disent pas pourquoi ; la réponse arrive à la relance (9,2 s) et le geste à la page du manuel (12 s).
- piege-titre-ecrit-0s : aucun texte avant la page du manuel.

## Vérifications de la recette révisée
- Trois réponses du sujet : dans le pitch (qui le vit cette semaine, ce qu'il perd, à qui il l'envoie).
- Pari de h : question posée le 28/11 (« savais-tu qu'il faut laisser tourner l'autre voiture environ cinq minutes ? »), réponse à noter ici. S'il le savait, l'angle change avant la voix.
- Pronostic de Claude, écrit avant la sortie : tranche 3 à 10 k ; P(> 10 k à H+24) = 30 %.
- Pronostic de h : à écrire avant la sortie.
- Lectures : H+3 (4 000 vues ou plus = percée probable), H+6 (vues H+6 / H+3 sous 1,10 = fini), verdict à H+24.

## Partition (minutage provisoire ; chaque instant vient d'un mot)
| t (s) | voix | image | naît de |
|---|---|---|---|
| 0-2,4 | « Cables on. I turn the key. Click. » | Gros plan vu de dessus : la batterie à plat, la pince rouge sur sa borne, la jauge à un seul cran orange, le démarreur dessous (pignon contre la couronne). Une patte tient une lampe de poche sur la jauge. À 1,96 s, entre « key. » et « Click. » : la charge part d'un coup de la jauge vers le démarreur, le pignon tressaute et retombe, la jauge se vide et son cadre clignote rouge, tout s'assombrit. | — (objet en gros plan à 0 s) |
| 3,2-5,6 | « I figured the battery was dead. It wasn't. » | La lampe descend vers le démarreur qui vient de claquer, puis remonte sur la jauge. Sur « It wasn't » : la jauge reprend un cran, les points orange qui glissent le long du câble rouge deviennent nets. | le clac (la lampe suit le regard) |
| 6,1-8,4 | « So I tried again. And again. » | Deux essais (7,2 et 8,2 s) : à chaque fois le cran gagné repart vers le démarreur, clac, noir. | la jauge qui venait de remonter |
| 8,6-11,5 | « Every try took back the little charge it just got. » | La caméra recule : les deux voitures, tout le câble, la batterie de secours pleine. Les points arrivent un à un ; sur « took », un quatrième essai reprend tout d'un coup. | le câble rouge suivi vers le haut (glissé continu) |
| 12,0-16,8 | « Toyota's manual says: run the other car about five minutes first, to recharge yours. » | Coupe : la page du manuel sous la lampe, étiquette TOYOTA OWNER'S MANUAL, la phrase mot pour mot ; le surligneur passe sur « approximately 5 minutes to » puis « recharge the battery » à « five ». | la question (alors comment ?) |
| 17,1-19,9 | « So we waited. » | Retour au plan large d'avant la page. Accéléré : la neige file, les points se pressent, le compteur passe de 0:00 à 5:00 et la jauge se remplit jusqu'à quatre crans pendant que la caméra revient sur la batterie. | le plan large de la relance (même cadre) |
| 20,0-25,0 | « Jumper cables refill your battery first. Give them five minutes. Then turn the key. » | Le gros plan du début, jauge à moitié, compteur à 5:00, la patte et la lampe de retour. | le cadre de l'ouverture (comparaison directe) |
| 25,1-26,5 | — | La clé : le courant passe en continu, le pignon et la couronne tournent, le bloc vibre, les phares s'allument, la lumière inonde le cadre qui s'ouvre. Coupe 1,3 s après. | la jauge enfin assez pleine |

## Écarts au pitch (R16, à signaler à h dans le message d'envoi)
- **« Five minutes » au lieu de « a few minutes ».** Le pitch citait Mazda et Ram (« a few minutes »). Toyota, relu après l'accord, donne un chiffre (« approximately 5 minutes to recharge the battery of your vehicle ») et la raison. Le film cite Toyota ; Buick (« at least four minutes ») va dans la légende.
- **Contre-pied raccourci.** Pitch : « The battery wasn't finished. And my cables were fine. » Film : « I figured the battery was dead. It wasn't. » Le contre-pied et la croyance tiennent en une ligne ; « my cables were fine » sort (rien ne le montre).
- **Dernière phrase.** Pitch : « Jumper cables don't start your car. They refill your battery. Give them a few minutes. » Film : « Jumper cables refill your battery first. Give them five minutes. Then turn the key. » Forme affirmative (recette, étape 5), et le geste est dit en entier.
- **Relance à 33-43 % de la durée** (8,6-11,5 s sur 26,5), sous la fenêtre de 40 à 55 % de la recette : la preuve du manuel occupe 45-63 %. À relire sur la vraie voix.
- **La phrase de relance est une déduction.** « Every try took back the little charge it just got » : aucun manuel ne le dit mot pour mot. Appui : Toyota dit que l'attente sert à recharger la batterie, et un démarreur tire son courant de cette batterie. Niveau de preuve : déduction physique, à signaler à h.
- **Schéma.** La jauge sur la batterie, les points orange dans le câble et le démarreur visible sous la batterie n'existent pas ainsi sur une vraie voiture (un vrai démarreur est plus bas sur le bloc, une batterie n'a pas de jauge). La jauge monte à quatre crans en « cinq minutes » : c'est une image, aucun manuel ne donne de pourcentage, la voix n'en dit aucun.
- **Texte.** Deux textes hors sous-titres, jamais ensemble : l'étiquette et la phrase du manuel, puis le compteur.

## Limites à connaître
- La durée varie selon le manuel (Toyota environ 5 minutes, Buick au moins 4, Mazda et Ram « a few minutes ») ; une batterie hors d'usage ne repart pas. À dire dans la légende.
- Le film ne dit pas qu'il faut monter un peu le régime de l'autre voiture (Toyota : « Increase the engine speed slightly ») : la phrase est à l'écran, pas dans la voix.
- Météo du public non mesurée ici (`tools/meteo_public.py` ne tourne pas dans ce projet).

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : Gros plan vu de dessus parce que toute l'histoire se joue entre une jauge et un démarreur, à 20 cm l'un de l'autre. Recul à la relance : il faut voir d'où vient la charge (l'autre voiture, tout le câble) pour comprendre qu'elle arrive en filet. Page du manuel : la seule preuve écrite. Retour au plan large pour l'attente (c'est l'autre voiture qui travaille), puis au cadre exact de l'ouverture pour que la jauge pleine se compare à la jauge vide. Ouverture du cadre au démarrage : les phares s'allument hors du gros plan. |
| R02 | À REFAIRE sur la vraie voix. État au 28/11 : `comparaison_gagnants.jpg` met la pince (158 k), le garage (103 k) et le rétro dégivrage (57 k) à côté de 0,5 / 2,05 / 9,25 / 14,9 / 26,3 s. Même monde et même niveau de détail que la pince (décor repris), lumière d'objet (jauge, lampe). En dessous de la pince et du rétro sur un point : la présence vivante se réduit à une patte au bord du cadre. verdict provisoire : au niveau de la pince pour le décor, avec cette réserve. |
| R03 | fait : À 0,5 s la batterie, la pince rouge et la jauge orange occupent le milieu du cadre, au-dessus du cinquième bas ; le clac tombe à 1,96 s. La question (pourquoi ne part-elle pas ?) reste ouverte jusqu'à 9,2 s. |
| R04 | fait : Orange sur la jauge, le filet de charge, le compteur à 5:00 et les mots clés des sous-titres. Le rouge de la pince, du câble et du cadre « vide » n'est pas de l'orange. Fond de nuit. |
| R05 | fait : Sous-titres mot à mot, plus un repère à la fois (l'étiquette du manuel, puis le compteur). |
| R06 | fait, une réserve : Toyota (RAV4, Tundra, Prius, Highlander 2009), Buick Encore 2013, Mazda CX-5 2017, Ram 2500/3500 2022 lus mot pour mot le 28/11, citations dans `episodes/en_ep107_jumpwait/script.json`. La phrase de relance est une déduction (voir Écarts). |
| R07 | fait : Aucune consigne d'envoi ni d'abonnement dans le film. |
| R08 | à faire : voix non enregistrée. Texte en « je », 62 mots. |
| R09 | réserve : batterie, bornes, pinces, démarreur à solénoïde et couronne dessinés d'après les vrais ; la jauge de charge et la place du démarreur sont un schéma (voir Écarts). Aucune température. |
| R10 | fait : Pas de visage ni de mascotte, une patte et une manche au bord du cadre. Sons secs : clac du solénoïde, démarreur, moteur qui prend. |
| R11 | fait sur le minutage provisoire : `tools/controle_film.py` : aucune image figée de plus de 0,5 s, aucune seconde presque immobile. `tools/oeil.py` : 0,8 à-coup pour 10 s (les deux coupes de la page), 7,9 sauts de regard pour 10 s (repère 4, dépassé) et vitesse p95 4,0 (repère 3,5, dépassé) ; sans les sous-titres : 0 saut et p95 1,2. Tous les sauts viennent donc de l'aller-retour entre la jauge (milieu du cadre) et les sous-titres (bas), à 0,4-0,6 largeur d'écran l'un de l'autre ; le film de la vitre, avec les mêmes sous-titres, mesurait 4,8. Point à revoir, non corrigé. Planches regardées autour du premier clac, du recul, de l'attente et du démarrage. |
| R12 | à faire : `tools/ecoute_mix.py` demande la voix. Mix sans voix mesuré : le clac sort de 6 dB du fond, le démarrage de 12 dB. Aucune musique du commerce, aucun enregistrement. |
| R13 | fait : La fin rejoue le geste de l'ouverture dans le même cadre, et cette fois le démarreur tourne, les phares s'allument, le cadre s'ouvre. `tools/contraste_pic.py` au démarrage : luminance ×1,71 sur la médiane (repère ×1,4 : atteint), son +12,1 dB, mouvement ×12,6 sur la médiane (repère ×15 : non atteint, 1 point à revoir ; pince ×36). |
| R14 | fait sur le minutage provisoire : 1) sujet : trois réponses écrites au pitch, note 60 % ; 2) moment : contexte à 0 s (batterie, pince, jauge vide), raison de rester dans la première phrase (0,1-2,4 s), contre-pied à 5,1 s (repère : avant 5 s, à tenir sur la vraie voix) ; 3) croyance : « I figured the battery was dead », jouée par deux essais (7,2 et 8,2 s) ; 4) preuve : réponse retenue jusqu'à 9,2 s, relance à 8,6-11,5 s (33-43 %, sous la fenêtre) ; 5) geste : attendre (17,1-19,9 s) puis la clé (25,1 s), coupe 1,3 s après, dernière phrase affirmative ; 6) peau : rue de nuit, lumière de la jauge et de la lampe, une coupe, aucun titre à 0 s, deux textes. |
| R15 | à faire : aperçu à envoyer à h ; rien n'est programmé. |
| R16 | fait : première phrase du pitch mot pour mot (« Cables on. I turn the key. Click. »), image d'ouverture du pitch enrichie (démarreur, lampe). Écarts écrits ci-dessus. |
| R17 | réserve : le geste du film est une attente, puis une clé qu'on ne voit pas tourner (vue de dessus du compartiment). La main visible tient la lampe. |
| R18 | fait : la jauge est le repère du film (un cran, vide, un cran, vide, quatre crans) ; le compteur double l'attente. |
| R19 | fait : étiquette TOYOTA OWNER'S MANUAL sur la page ; « + », « − » et « 12V » sur la batterie. Le démarreur n'est pas nommé (aucun texte avant la réponse). |
| R20 | sans objet : rien à ouvrir ; ce qui est caché (la charge) est montré par la jauge et les points. |
| R21 | partiel : `tools/contraste_pic.py` : voir R13. `tools/spectateur.py` et `tools/attention.py` demandent la voix. |
| R22 | à faire après l'accord de h sur le film (couverture, légende, série). |
| R23 | à faire : trois prises (B Kore, C Kore, D Callirrhoe) par `voix/prises.sh`, depuis l'autre projet. |
| R24 | fait : `images_cles.jpg` pose l'ouverture (0,5 s), le temps fort (18,6 s, l'attente) et la fin (25,6 s) à côté de la pince et du rétro dégivrage. Après la première comparaison, la patte et la lampe de poche ont été ajoutées : sans elles le cadre n'avait aucune présence vivante, là où les trois gagnants en ont une dès la première image. verdict : au niveau, avec la réserve de R02. |
| R25 | réserve principale : le sujet est porté par un mécanisme invisible (la charge) rendu par un schéma, et le geste utile est de ne rien faire pendant cinq minutes. Juge aveugle (`tools/lisibilite_aveugle.py`) non lancé : pas de clé Gemini ici. À faire relire par un relecteur séparé avant l'envoi. |
| R26 | à faire : `tools/attention.py` demande la voix. Entre « So we waited. » et « Jumper » (2 s sans voix), le tic accéléré et les deux notes à 5:00 portent le son. |
