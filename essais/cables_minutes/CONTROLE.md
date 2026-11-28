# Contrôle · « les câbles, cinq minutes trop tôt » (en_ep107_jumpwait) · 28/11/2026

Demande de h (28/11 13:06 Bruxelles) : « Je te fais confiance pour concocter la meilleure recette , et applique tes vvérifications sur le prochain reel , pour vérifier. » Pitch `editorial/selection/2026-11-28_cables_quelques_minutes.md`, accepté sur la carte de 13:45 (« Les deux : levier puis câbles »). Premier Reel de la recette révisée (`editorial/recette.md`, révision du 28/11).

Film : `film.html` (25,5 s, 30 i/s, 1080×1920), un lieu (la rue de la pince), une coupe vers la page du manuel et son retour.
- Voix : `voix/voix_montee.wav`, prise B (Kore, Gemini TTS), montée par `voix/montage.py B`. Seuls les silences sont resserrés, sans accélération. Les trois prises ont été enregistrées depuis l'autre projet (`voix/prises.sh`, commit d89a434) : celui-ci n'a pas la clé Gemini. Tous les instants du film sont lus dans `voix.js`.
- Son : `son.py`, entièrement synthétisé (les packs Mixkit de `/mnt/project-files/son/` n'existent pas dans ce projet) ; partition : `timeline.json` ; images clés : `img/`, rendues sans texte ; planches : `planches.py`.

**État : film v1 accepté par h (28/11 14:40 « ok j'aime bien! »). Rien n'est programmé : il manque son heure et son pronostic, que le projet qui publie inscrit dans `statut.json`.**

Procédés : trois-reponses-du-sujet, geste-de-la-semaine, accroche-trois-fonctions, gros-plan-objet-0s, relance-mi-film. Le brief est dans PROCEDES.md. Pièges regardés :
- piege-schema-fond-sombre : la jauge, le filet de charge et le démarreur sont des ajouts de schéma, posés dans le lieu (compartiment moteur, neige, lampadaire, patte qui tient la lampe) et pas sur un fond neutre. Le risque reste : voir R25.
- piege-reponse-dans-hook : la première phrase et le contre-pied ne disent pas pourquoi ; la réponse arrive à la relance (8,2 s) et le geste à la page du manuel (11 s).
- piege-titre-ecrit-0s : aucun texte avant la page du manuel.

## Vérifications de la recette révisée
- Trois réponses du sujet : dans le pitch (qui le vit cette semaine, ce qu'il perd, à qui il l'envoie).
- Pari de h : question posée le 28/11 (« savais-tu qu'il faut laisser tourner l'autre voiture environ cinq minutes ? »), réponse à noter ici. S'il le savait, l'angle change avant la voix.
- Pronostic de Claude, écrit avant la sortie : tranche 3 à 10 k ; P(> 10 k à H+24) = 30 %.
- Pronostic de h : à écrire avant la sortie.
- Lectures : H+3 (4 000 vues ou plus = percée probable), H+6 (vues H+6 / H+3 sous 1,10 = fini), verdict à H+24.

## Partition (prise B ; chaque instant vient d'un mot)
| t (s) | voix | image | naît de |
|---|---|---|---|
| 0-2,5 | « Cables on. I turn the key. Click. » | Gros plan vu de dessus : la batterie à plat, la pince rouge sur sa borne, la jauge à un seul cran orange, le démarreur dessous (pignon contre la couronne). Une patte tient une lampe de poche sur la jauge. À 1,98 s, entre « key. » et « Click. » : la charge part d'un coup de la jauge vers le démarreur, le pignon tressaute et retombe, la jauge se vide et son cadre clignote rouge, tout s'assombrit. | — (objet en gros plan à 0 s) |
| 3,1-5,0 | « I figured the battery was dead. It wasn't. » | La lampe descend vers le démarreur qui vient de claquer, puis remonte sur la jauge. Sur « It wasn't » (4,6 s) : la jauge reprend un cran, les points orange qui glissent le long du câble rouge deviennent nets. | le clac (la lampe suit le regard) |
| 5,5-7,3 | « So I tried again. And again. » | Deux essais (6,3 et 7,2 s) : à chaque fois le cran gagné repart vers le démarreur, clac, noir. | la jauge qui venait de remonter |
| 7,5-10,5 | « Every try took back the little charge it just got. » | La caméra recule : les deux voitures, tout le câble, la batterie de secours pleine. Les points arrivent un à un ; sur « took » (8,2 s), un quatrième essai reprend tout d'un coup. | le câble rouge suivi vers le haut (glissé continu) |
| 11,0-16,3 | « Toyota's manual says: run the other car about five minutes first, to recharge yours. » | Coupe : la page du manuel sous la lampe, étiquette TOYOTA OWNER'S MANUAL, la phrase mot pour mot. La caméra entre dans la page ; le surligneur passe sur « approximately 5 minutes to » à « five », puis sur « recharge the battery » à « recharge ». | la question (alors comment ?) |
| 16,6-19,2 | « So we waited. » | Retour au plan large d'avant la page. Accéléré : la neige file, les points se pressent, le compteur passe de 0:00 à 5:00 et la jauge se remplit jusqu'à quatre crans pendant que la caméra revient sur la batterie. | le plan large de la relance (même cadre) |
| 19,3-23,9 | « Jumper cables refill your battery first. Give them five minutes. Then turn the key. » | Le gros plan du début, jauge à quatre crans, compteur à 5:00, la patte et la lampe de retour. | le cadre de l'ouverture (comparaison directe) |
| 24,0-25,5 | — | La clé : le courant passe en continu, le pignon et la couronne tournent, le bloc vibre, les phares s'allument, la lumière inonde le cadre qui s'ouvre. Coupe 1,5 s après. | la jauge enfin assez pleine |

## Écarts au pitch (R16, à signaler à h dans le message d'envoi)
- **« Five minutes » au lieu de « a few minutes ».** Le pitch citait Mazda et Ram (« a few minutes »). Toyota, relu après l'accord, donne un chiffre (« approximately 5 minutes to recharge the battery of your vehicle ») et la raison. Le film cite Toyota ; Buick (« at least four minutes ») va dans la légende.
- **Contre-pied raccourci.** Pitch : « The battery wasn't finished. And my cables were fine. » Film : « I figured the battery was dead. It wasn't. » Le contre-pied et la croyance tiennent en une ligne ; « my cables were fine » sort (rien ne le montre).
- **Dernière phrase.** Pitch : « Jumper cables don't start your car. They refill your battery. Give them a few minutes. » Film : « Jumper cables refill your battery first. Give them five minutes. Then turn the key. » Forme affirmative (recette, étape 5), et le geste est dit en entier.
- **Relance à 30-41 % de la durée** (7,5-10,5 s sur 25,5), sous la fenêtre de 40 à 55 % de la recette : la page du manuel occupe 43-64 %. Non corrigé : déplacer la relance demanderait de retarder la réponse par du remplissage.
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
| R02 | fait : `comparaison_gagnants.jpg` met la pince (158 k), le garage (103 k) et le rétro dégivrage (57 k) à côté de 0,5 / 2,05 / 8,2 / 14,3 / 25,3 s. Même monde et même niveau de détail que la pince (décor repris), lumière d'objet (jauge, lampe). Une réserve : la présence vivante se réduit à une patte et une manche au bord du cadre, là où la pince et le rétro montrent une main qui agit. verdict : au niveau, avec cette réserve. |
| R03 | fait : À 0,5 s la batterie, la pince rouge et la jauge orange occupent le milieu du cadre, au-dessus du cinquième bas ; le clac tombe à 1,98 s. La question (pourquoi ne part-elle pas ?) reste ouverte jusqu'à 8,2 s. |
| R04 | fait : Orange sur la jauge, le filet de charge, le compteur à 5:00 et les mots clés des sous-titres. Le rouge de la pince, du câble et du cadre « vide » n'est pas de l'orange. Fond de nuit. |
| R05 | fait : Sous-titres mot à mot, plus un repère à la fois (l'étiquette du manuel, puis le compteur). |
| R06 | fait : sources lues, un écart dit à h. Toyota (RAV4, Tundra, Prius, Highlander 2009), Buick Encore 2013, Mazda CX-5 2017, Ram 2500/3500 2022 lus mot pour mot le 28/11, citations dans `episodes/en_ep107_jumpwait/publication.json`. La phrase de relance est une déduction de Claude (voir Écarts), dite à h dans le message d'envoi avant son accord (« ok j'aime bien! », 28/11 14:40). |
| R07 | fait : Aucune consigne d'envoi ni d'abonnement dans le film. |
| R08 | fait : narratrice en « je », Kore, prise B (62 mots entendus sur 62), 3,6 mots par seconde sans accélération ; `montage.py` ne coupe que dans les silences. |
| R09 | fait : pièces d'après les vraies, un écart dit à h. batterie, bornes, pinces, démarreur à solénoïde et couronne dessinés d'après les vrais ; la jauge de charge et la place du démarreur sont un schéma (voir Écarts), dit à h dans le message d'envoi. Aucune température. |
| R10 | fait : Pas de visage ni de mascotte, une patte et une manche au bord du cadre. Sons secs : clac du solénoïde, démarreur, moteur qui prend. |
| R11 | fait : `tools/controle_film.py` : aucune image figée de plus de 0,5 s, aucune seconde presque immobile (après le zoom dans la page du manuel : la seconde 14-15 était presque immobile au premier rendu). `tools/oeil.py` : 0,8 à-coup pour 10 s (les deux coupes de la page), 7,1 sauts de regard pour 10 s (repère 4, dépassé) et vitesse p95 3,7 (repère 3,5, dépassé) ; sans les sous-titres : 0 saut et p95 1,2 (mesuré sur le minutage provisoire). Tous les sauts viennent de l'aller-retour entre la jauge (milieu du cadre) et les sous-titres (bas), à 0,4-0,6 largeur d'écran l'un de l'autre ; le film de la vitre, avec les mêmes sous-titres, mesurait 4,8. Point à revoir, non corrigé. Planches regardées autour du premier clac, du recul, de la page, de l'attente et du démarrage. |
| R12 | fait : `tools/ecoute_mix.py` : 0 bloquant, 0 point à revoir. −14,2 LUFS, crête vraie −3,0 dBTP, LRA 5,0 LU. Aucune musique du commerce, aucun enregistrement : nappe de deux accords et bruitages synthétisés dans `son.py`. |
| R13 | fait : La fin rejoue le geste de l'ouverture dans le même cadre, et cette fois le démarreur tourne, les phares s'allument, le cadre s'ouvre. `tools/contraste_pic.py` au démarrage (23,97 s) : luminance ×1,71 sur la médiane (repère ×1,4 : atteint), son +6,7 dB, mouvement ×12,4 sur la médiane et ×16,8 sur les 5 s d'avant (repère ×15 sur la médiane : non atteint, 1 point à revoir ; pince ×36). |
| R14 | fait : 1) sujet : trois réponses écrites au pitch, note 60 % ; 2) moment : contexte à 0 s (batterie, pince, jauge à un cran), raison de rester dans la première phrase (0,1-2,5 s), contre-pied à 4,6 s (repère : avant 5 s, tenu) ; 3) croyance : « I figured the battery was dead », jouée par deux essais (6,3 et 7,2 s) ; 4) preuve : réponse retenue jusqu'à 8,2 s, relance à 7,5-10,5 s (30-41 %, sous la fenêtre de 40-55 %) ; 5) geste : attendre (16,6-19,2 s) puis la clé (24,0 s, 94 % du film), coupe 1,5 s après, dernière phrase affirmative ; 6) peau : rue de nuit, lumière de la jauge et de la lampe, une coupe aller et retour, aucun titre à 0 s, deux textes. |
| R15 | fait : film envoyé à h le 28/11 14:27 avec les trois prises ; h 14:40 : « ok j'aime bien! si on le publie mtn ca aura pas d'incident avec le reel du park? car je préfere celui ci au reel P ». Rien n'est programmé : il manque son heure et son pronostic. |
| R16 | fait : première phrase du pitch mot pour mot (« Cables on. I turn the key. Click. »), image d'ouverture du pitch enrichie (démarreur, lampe). Écarts écrits ci-dessus. |
| R17 | fait : une patte en gros plan, un écart dit à h. la patte tient la lampe en gros plan et suit le démarreur puis la jauge (0-7,5 s et 19,5-24 s). Le geste utile du film est une attente, puis une clé qu'on ne voit pas tourner (vue de dessus du compartiment) : réserve dite à h (« le bon geste est d'attendre »). |
| R18 | fait : la jauge est le repère du film (un cran, vide, un cran, vide, quatre crans) ; le compteur double l'attente. |
| R19 | fait : étiquette TOYOTA OWNER'S MANUAL sur la page ; « + », « − » et « 12V » sur la batterie. Le démarreur n'est pas nommé (aucun texte avant la réponse). |
| R20 | sans objet : rien à ouvrir ; ce qui est caché (la charge) est montré par la jauge et les points. |
| R21 | fait : `tools/contraste_pic.py` : voir R13. `tools/attention.py` : 0 bloquant (un passage calme de 1,5 s pendant l'attente au premier mix, corrigé : tic plus fort, ralenti plus présent). `tools/spectateur.py` non lancé : son modèle de transcription ne se télécharge pas dans ce projet. |
| R22 | fait : couverture réglée dans publication.json (image à 1,3 s, « CABLES ON. / *JUST A CLICK?* ») ; hors série, donc pas de repère UH #N. L'image couverture.jpg se fabrique à l'export officiel. |
| R23 | fait : trois prises, 62 mots entendus sur 62 dans chacune : prise_B (Kore, 25,1 s brute), prise_C (Kore, 26,2 s), prise_D (Callirrhoe, 28,4 s). Montage sur B : voix de la chaîne, la plus vive, et la seule qui pose le contre-pied avant 5 s (4,6 s ; C : 4,9 s). Les trois sont envoyées à h, qui choisit à l'oreille ; Claude n'entend pas l'intonation. |
| R24 | fait : `images_cles.jpg` pose l'ouverture (0,5 s), le temps fort (18,6 s, l'attente) et la fin (25,6 s) à côté de la pince et du rétro dégivrage. Après la première comparaison, la patte et la lampe de poche ont été ajoutées : sans elles le cadre n'avait aucune présence vivante, là où les trois gagnants en ont une dès la première image. verdict : au niveau, avec la réserve de R02. |
| R25 | fait : accord de h : « ok j'aime bien! […] je préfere celui ci au reel P » (28/11 14:40 Bruxelles), après la réserve dite dans le message d'envoi (le sujet passe par un schéma, une jauge et des points orange dessinés sur la batterie, et le bon geste est d'attendre). Juge aveugle (`tools/lisibilite_aveugle.py`) non lancé : pas de clé Gemini ici. Pas de relecteur séparé (h 27/11 14:42 sur celui de la vitre : « c'est peut-être tes freins qui font que tu ne fais pas de super bons reels »). |
| R26 | fait : `tools/attention.py` : 0 bloquant. Entre « So we waited. » et « Jumper » (2,3 s sans voix), le tic accéléré, le ralenti qui monte et les deux notes à 5:00 portent le son. |
