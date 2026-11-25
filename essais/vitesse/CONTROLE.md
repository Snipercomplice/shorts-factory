# Contrôle · « 20 ou 30 » (en_ep103_twentythirty) · 25/11/2026

Demande de h (25/11 08:13) : « avec ce que tu sais, fais-moi un nouveau Reel ultime » ; 08:28, sur le Reel @ultra.skills (hameçon) : animer en fonction de la parole, chaque phrase a son image. Pitch (PITCH.md) validé par h à 09:55 (« Go production »). Rien n'est programmé : feu vert écrit avec l'heure attendu.

Film : `film.html` (27,75 s, 30 i/s, 1080×1920) · voix `voix/voix_montee.wav` (prise B, Gemini TTS style vide, montée par `voix/montage.py`) · son `son.py` · `timeline.json` · images clés `img/` (rendues sans texte).

Procédés : devine-dabord-mesure, comparaison-cochee, compteur-vers-evenement, creux-puis-pic, silence-avant-choc, partition-a-la-seconde, raccord-par-transformation, camera-sans-arret, gros-plan-objet-0s, nuit-eclairee-par-objet, orange-objet-cle, enjeu-corps-panne-argent, prompt-voix-minimal

## Partition (chaque phrase, son image, et de quelle image elle naît)
| t (s) | voix | image | naît de |
|---|---|---|---|
| 0-1,6 | « Same street. » | gros plan : l'enfant debout (vu de trois quarts) en ciré jaune, le ballon au pied, au bord d'une rue de nuit | — (objet éclairé à 0 s) |
| 1,6-2,8 | « Same kid. » | la caméra recule : la même rue apparaît deux fois côte à côte, le même enfant | le gros plan s'ouvre |
| 2,8-4,0 | « She drives twenty. » | son compteur s'allume et pulse : 20 mph / 32 km/h | les phares qui montent dans sa rue |
| 4,0-6,0 | « I drive thirty. » | mon compteur pulse : 30 / 48 ; ma voiture plus haut que la sienne | même geste, l'autre rue |
| 4,3 | — | le ballon file sur la chaussée, tout ralentit | le ballon qui rebondissait depuis 0 s |
| 6,0-7,6 | « When she stops… how fast am I still going? » | mon compteur pulse et passe à « ? » (mph et km/h cachés) | le 30 qui vient d'être dit |
| 7,6-9,6 | (silence de voix : tic-tac et grave tenu, moyenne −38 dB) | ralenti visible : les voitures rampent, l'enfant descend du trottoir, la caméra pousse lentement | le spectateur parie |
| 9,6-12,3 | « We see the ball at the same moment. » | relecture : éclat sur le ballon, traces au sol qui se dessinent | le ballon du pari |
| 12,3-14,4 | « We brake at the same moment. » | les feux stop s'allument des deux côtés au mot « brake » | les traces de réaction (pointillés) deviennent rouges |
| 14,46 | « Twenty-seven. » | l'image gèle, éclair bref, anneau orange sur l'enfant ; le 27 quitte mon compteur et se pose sur la route à côté de l'enfant (15,41) | mon compteur |
| 15,5-17,0 | « She hasn't even stopped yet. » | la caméra glisse vers sa rue : elle roule encore à 15 | mon panneau gelé |
| 18,0-19,2 | « She stops… right there. » | elle s'arrête ; sa ligne d'arrêt orange naît de son pare-chocs et file jusque dans ma voie | sa voiture |
| 19,2-24,6 | « Before my foot even touched the brake, I'd already used nine of her twelve meters. » | ma trace de réaction s'allume (« touched »), étiquette « 9 m » sur « nine » ; sa barre de 12 m glisse dans ma voie sur « twelve » | sa ligne d'arrêt, posée dans ma voie |
| 24,6-27,75 | « I used to think twenty was ridiculous. » | recul : ma voiture gelée devient fantôme ; mes traces de freinage filent à travers l'enfant jusqu'à 23 m, où ma vraie voiture est arrêtée, feux stop allumés ; les cases de vitesse s'effacent, étiquettes « HER · 12 m » et « ME · 23 m » ; dans sa rue, l'enfant revient sur le trottoir | ma voiture gelée sur l'enfant |

## Écarts au pitch (R16, à signaler à h)
- Ouverture : le pitch dessinait les deux rues à 0 s ; le film ouvre sur un gros plan de l'enfant et du ballon, puis recule sur « Same kid » (objet éclairé à 0 s, codage aveugle 11/12 ; « Same kid » montre enfin les deux rues).
- Première phrase : « Same street. Same kid. She drives twenty. I drive thirty. » (pitch : « My friend drives 20 ») ; « my friend » retiré pour tenir la seconde.
- Durée 27,75 s au lieu des ~20 s du brouillon : silence du pari tenu 2 s et relecture complète.
- Pas de bulle « pari » à l'écran : la voix et les sous-titres portent la question (la bulle cachait l'enfant).
- Phrase finale du brouillon « I used to think 20 was ridiculous » gardée telle quelle.

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : vue du dessus parce que l'histoire est une distance (où chacune s'arrête par rapport au même enfant) ; deux rues côte à côte parce que le spectateur compare deux issues du même instant (le lien est l'info : pas de coupe, caméra qui glisse) ; gros plan sur l'enfant à 0 s parce que c'est lui l'enjeu ; glissement vers sa rue sur « She hasn't even stopped » parce que l'info est chez elle |
| R02 | fait : comparaison_gagnants.jpg (pince 155 k, garage 103 k, rétro 48 k à côté de 0,2 s, 7,5 s, 14,9 s). Ouverture : objet éclairé en gros plan (enfant + ballon) comme la pince et le rétro ; course : décor de nuit voulu (cônes de phares, lampadaires, voitures garées en retrait), compteurs nets et lisibles au téléphone ; moins de matière et de modelé que la pince et le garage, assumé par la forme vue du dessus (les géants de cette forme, jeetlo, neuronvisuals, sont plus nus encore). verdict : au niveau, avec cette réserve signalée à h |
| R03 | fait : à 0,5 s un enfant et un ballon au bord d'une rue de nuit, au centre de l'écran ; question ouverte sur « how fast am I still going? » (6,0 s), réponse à 14,46 s |
| R04 | fait : fond nuit #0E1621 ; orange seulement sur mon compteur au gel, le 27, l'anneau sur l'enfant, sa ligne d'arrêt et la barre de 12 m, et les mots clés des sous-titres |
| R05 | fait : sous-titres mot à mot + au plus un repère (27 posé, « 9 m » ou « 12 m ») ; les compteurs sont des objets du décor (tableau de bord), pas un texte incrusté |
| R06 | fait : The Highway Code, Rule 126 (gov.uk), lu le 25/11 : 20 mph = 6 + 6 = 12 m ; 30 mph = 9 + 14 = 23 m ; 27 mph = calcul (réaction 0,67 s, décélération constante tirée des 14 m) : 26,6 mph = 42,8 km/h à 12 m ; « 9 of her 12 m » = 9 m de réaction à 30 mph ; « general guide » dans la légende |
| R07 | fait : aucune consigne d'envoi, de partage ni d'abonnement, aucun destinataire nommé (« she » = la conductrice du récit) |
| R08 | fait : narratrice en « je » qui avoue rouler à 30 et avoir trouvé 20 ridicule ; Gemini TTS style vide, aucune accélération, coupes du montage entre phrases seulement (voix/montage.py) |
| R09 | fait : compteurs de tableau de bord en mph avec km/h dessous ; feux stop rouges au freinage ; aucune température |
| R10 | fait : aucun bruitage enfantin (ballon : rebonds réels Mixkit ; coup du gel sec et brillant, sans fracas) ; enfant stylisé debout de trois quarts (comme un personnage vu du dessus), sans pantin articulé : seules les jambes alternent au pas (h 24/11) ; gros plan d'objet à l'ouverture |
| R11 | fait : planches 10 i/s autour de 0-2 s (recul), 4,3 s (ballon), 12,3 s (feux stop), 14,4-15,5 s (gel + 27), 18-19 s (ligne d'arrêt), 23,3 s (barre 12 m) ; aucune coupe (un seul plan continu) |
| R12 | fait : tools/ecoute_mix.py : 0 bloquant ; coup du gel −10 ms, 27 posé ±0 ms ; pari 7,6-9,6 s sans voix ni musique : tic-tac à −32 dB et grave tenu à −40 dB sous la voix, moyenne −37,7 dB, crête −27,4 dB (relecture 2 : le quasi-silence à −61 dB se lisait comme un son qui saute) ; −14,1 LUFS, crête −2,0 dBFS, plage p95−p10 31,9 dB ; musique « Kodama Night Town » (Mixkit, licence Mixkit gratuite commerciale) à −20 dB sous la voix, retirée pendant le pari et le gel ; reste 1 « à revoir » déclaré : fond à moins de 6 dB de la voix à 14 s (c'est le coup du gel lui-même, 60 ms avant « Twenty-seven ») |
| R13 | fait : la fin montre le prix du chiffre (l'enfant toujours dans l'anneau dans ma rue, rentré sur le trottoir dans la sienne) et l'aveu ; plus fort que l'ouverture (qui ne posait qu'un enfant et un ballon) et sur le sujet même |
| R14 | fait : (six étapes, notées sur le film) 1 sujet : vitesse en ville, vécu par tout conducteur, réflexe faux « 30 au lieu de 20, ça change rien », vérifiable (Highway Code) ; 2 moment : enfant au bord de la rue à 0 s ; 3 croyance : le pari « combien je roule encore ? » 6,0-9,6 s ; 4 preuve : 27 à 14,46 s, elle pas encore arrêtée ; 5 résultat : sa ligne d'arrêt et mes 9 m de réaction posés dans ma voie 18-24 s ; 6 peau : voix « je », sous-titres, son mesuré |
| R15 | fait : rien de programmé ; film envoyé à h avec les trois prises et le pronostic, feu vert écrit avec l'heure attendu |
| R16 | fait : écarts écrits ci-dessus (ouverture en gros plan, « my friend » retiré, durée, pas de bulle) et signalés à h dans le message d'envoi |
| R17 | sans objet : le sujet est une distance entre deux voitures et un enfant, pas un geste de la main sur un objet ; le geste visible est le freinage (feux stop au mot « brake ») |
| R18 | fait : les deux compteurs (20, 30, « ? », puis 27 contre 15) ; puis les traces au sol qui s'allongent, la ligne d'arrêt et la barre de 12 m |
| R19 | fait : étiquettes HER / ME sur les compteurs, « 9 m » et « 12 m » sur les traces |
| R20 | sans objet : rien de caché à l'intérieur d'un objet ; l'« intérieur » montré est la décomposition réaction + freinage (traces pointillées crème puis rouges) |
| R21 | fait : tools/contraste_pic.py hit (14,46 s) : luminance ×1,54, mouvement ×16,7, 0 point à revoir ; tools/oeil.py : à-coups 0,7/10 s (le gel à 14,4 s et l'arrivée du 27, voulus), sauts de regard 11,2/10 s, au-dessus du repère 4 : la caméra ne s'arrête plus (poussées pendant le pari, l'explication et la fin, demandées par la relecture contre les images figées), plus les feux stop 12,5-12,9 s et le glissement vers sa rue 15,7-16,9 s ; freezedetect (n = 0,01, 1 s) : aucune image figée ; tools/spectateur.py film non lancé en entier (torch absent du conteneur pour l'émotion) |
| R22 | fait : couverture images/couverture.jpg (ouverture sans texte + « SHE DRIVES 20. / I DRIVE 30. ») ; repère de série sans objet : hors série WHAT YOUR CAR HIDES (sujet de conduite, pas un objet caché), à confirmer par h |
| R23 | fait : trois prises (voix/prise_A 28,6 s, prise_B 27,0 s, prise_C 23,8 s), comparées par tools/spectateur.py prises (émotion indisponible sans torch) : B en tête (étendue 12,7 demi-tons, 10,7 sur 0-2 s ; C plus rapide 4,6 syll/s ; A plus plate au début) ; montage sur B, envoyées à h : son oreille tranche |
| R24 | fait : images_cles.jpg (0,2 s ouverture, 7,5 s pari, 14,9 s gel + 27, 27,5 s fin à 23 m) à côté de pince et garage ; décor neuf (rue de nuit vue du dessus) refait trois fois (enfant agrandi ×2,7 puis redessiné en enfant, ballon lu comme parapluie remplacé par un ballon de foot, km/h cachés au pari). verdict : au niveau |
| R25 | fait : aveugle.json "ok": true (3/3 : 7,5 s pari, 14,9 s gel, 27,5 s fin « HER · 12 m / ME · 23 m » ; sur 4 lectures de la fin seule à ce stade : 3 « higher speeds require a longer stopping distance », 1 hors sujet) ; ouverture seule (aveugle_ouverture.json) ok : « a child in a yellow raincoat ». Avant l'enfant redessiné debout, le juge ne voyait pas d'enfant sur 4 lectures sur 6 |

## Relecture séparée
Première relecture : /mnt/project-files/relectures/vitesse/RELECTURE_precedente.md (fil Claude neuf), 2 graves, 8 mineurs. Prise choisie par h : B (25/11 11:20 Bruxelles).
1. Grave, 5,1-9,7 s : image quasi immobile 4,5 s et silence numérique de 2,2 s sur le pari. Cause : trois images clés de caméra avalées par un commentaire (la caméra ne bougeait pas) et un ralenti réglé presque à l'arrêt. Corrigé : poussée lente et continue de la caméra pendant le pari, ralenti visible (temps réel 0,07 → 0,30 s : les voitures rampent, l'enfant descend du trottoir), ambiance gardée vers −60 dB sous le silence de voix. freezedetect : plus rien entre 5 et 10 s.
2. Grave, 18,5-27,75 s : fin tenue 9 s, les deux voitures nez sur la même ligne, la mienne affichant 27 ; sans le son, « 9 m » plus court que « 12 m » se lisait « je m'arrête plus court ». Corrigé : traits de vitesse derrière ma voiture gelée ; sur l'aveu, mes traces de freinage filent à travers l'enfant jusqu'à 23 m où ma voiture réapparaît arrêtée (« 23 m »), le 27 et les étiquettes 9 m / 12 m s'effacent (un seul repère) ; poussée puis recul de caméra pendant l'explication. Test à l'aveugle de cette fin : « driving slower significantly reduces stopping distance ».
Mineurs corrigés : enfant « C jaune de 20 px » redessiné debout de trois quarts (lu « a child in a yellow raincoat ») ; voitures quasi fixes au pari (elles rampent) ; « 27 » du compteur gelé trop sombre (voile 0,75 → 0,25) ; km/h arrondis de travers (tirés désormais des mph affichés : 19 → 31, 7 → 11). Mineurs gardés : mètres pour un public US (les distances de la source sont en mètres, mph à l'écran) ; sous-titres près du cinquième bas (règle de la chaîne y ≈ 1460-1490) ; ma voiture hors champ 15-18 s (l'info est chez elle) ; ballon de gauche caché par l'enfant à la fin. Logo de série : hors série (R22).
Seconde relecture (/mnt/project-files/relectures/vitesse/, 25/11 10:22) : 2 graves à moitié corrigés. 1) Pari inaudible (−61 dB) : tic-tac remonté (−56 → −32) et grave tenu à −40 dB ajouté, moyenne −37,7 dB. 2) Fin : ma voiture restait pleine sur sa ligne, la fantôme à 23 m translucide et sous ma case de vitesse ; inversé (ma voiture gelée devient fantôme, la vraie pleine à 23 m), cases de vitesse effacées sur l'aveu, étiquettes « HER · 12 m » / « ME · 23 m » à la place des barres 9 m / 12 m (un seul repère, une paire).
