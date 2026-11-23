# Contrôle — « La main à midi » (en_ep102_handontop) : Reel test ultime

Demande de h (23/11 21:28 Bruxelles) : « Essaie sur un nouveau reel dans ce fil là, à la pointe de ce qu'on sait faire, le test
ultime pour voir si on a enfin la recette. Je te laisse me livrer le final ! » Recette : dix règles (PR #603, en test) +
direction « rien ne surgit, tout naît d'autre chose » (h 23/11 18:20) + « ce que l'œil accepte » (skill film-canvas, PR #604).
Sujet : lot 03 n° 2 (le n° 1, feux fantômes, était déjà refusé par h le 15/11). Pitch non montré à h avant production :
h a demandé le film fini ; c'est un écart à R16, signalé dans le message de livraison.
Procédés : gros-plan-objet-0s, nuit-eclairee-par-objet, main-dans-le-geste, transformation-suit-la-cause (l'airbag naît de
la couture allumée, la main part parce que le sac la pousse), revelation-relit-image (gel + trajet orange + contour de la
main d'origine), architecture-sonore-quatre-temps, zero-texte-avant-reponse, partition-a-la-seconde, suite-apres-arret
(le sac B se dégonfle après l'arrêt), deux-textes-max, orange-objet-cle. Brief complet : PROCEDES.md.

## Partition à la seconde (vérifiée sur l'export)
| t (s) | spectateur | image | son | texte |
|---|---|---|---|---|
| 0,0-4,7 | reconnaît son propre geste (la main posée en haut), croit « je contrôle » | vue du conducteur, nuit, main gauche à midi, montre au poignet, avant-bras en travers du coussin ; le volant corrige un peu, lumières de rue qui balaient | musique dès 0 s (rythme de « Kodama Night Town »), route grave ; voix « I drove like this for ten years. One hand on top. Total control. » | aucun |
| 4,8-7,8 | pari : qu'y a-t-il sous mon poignet ? | approche lente vers le coussin ; la couture en ∩ s'allume en orange de gauche à droite et passe sous le poignet sur « wrist » | la musique se retire (−80 dB à 6,3 s), la route tombe, grésillement fin qui suit la couture ; voix « Then I learned what's sitting right under my wrist. » | aucun |
| 6,9-8,5 | attente, puis la cause | la voiture de devant freine (feux qui s'allument) et se rapproche ; couture entière allumée, pulsation | quasi-silence (−70 dB, 0,6 s avant le coup) | aucun |
| 8,5-9,35 | la réponse arrive : le choc, l'airbag | le choc secoue l'habitacle (ressort amorti, 0,5 s) ; la couture s'ouvre, le volet bascule, le sac naît de l'ouverture (plein en 0,3 s de film), la poudre sort par ses bords, puis le sac soulève l'avant-bras et renvoie la main vers l'objectif (traînée) | coup brillant : claquement sec + éclat 2,3 kHz + sub + souffle | aucun |
| 9,35-15,25 | voit la phrase se réaliser : « ta propre main dans ton visage » | ralenti extrême : la main continue vers l'objectif en grossissant, contour orange de la main d'origine et trajet orange (9,55-10,45, effacés avant le contact), la main couvre l'objectif sur « face » (14,8 s : noir chaud), puis le rembobinage la retire | sifflement tenu très doux jusqu'au contact, choc sourd et mat à 14,8 s, silence ; voix « It opens in less than a twentieth of a second. And it throws your own hand into your face. » | « < 1/20 s » (10,55-14,7), en haut à droite |
| 15,25-17,1 | soulagement : on rembobine | tout revient en arrière (sac rentré par la couture, main reposée) ; la main gauche glisse sur la jante de midi à 9 h, la droite monte du genou à 3 h | rembobinage, deux prises de jante (clics) ; voix « Nine and three. » à 17,0 | « 9 & 3 » mot à mot dès 17,0 (9 et 3 en orange) |
| 17,0-21,5 | preuve : même choc, mains sur les côtés | la voiture de devant freine de nouveau, le choc secoue un peu ; le sac s'ouvre entre les bras, les mains restent sur la jante, rien ne vient vers l'objectif ; il se dégonfle (19,4-20,6) | musique revenue, second coup plus sourd, souffle du sac qui se vide ; voix « Even ten and two isn't recommended anymore. » ; coupe à 21,5, après la fin du dégonflage, avec la musique | « 9 & 3 » |

## Maillon le plus faible (R26)
Pire couche au départ : l'image des bras et des mains. Relevé : bras « bâton » uniforme, lu « bras de robot » au test aveugle,
main du gel trop petite pour se lire « vers ton visage », airbag non reconnu dans l'image du temps fort. Fait : volume de
l'avant-bras (renflement, arête éclairée par le combiné, ombre propre, plis de manche), montre au poignet, doigts qui
plongent derrière la jante, pouce replié ; bras en diagonale depuis la gauche pour laisser voir le coussin ; sac qui se
gonfle avant que la main parte (comme en vrai : le sac est plein avant que le bras soit projeté) ; main du gel en très
gros plan. État après : les 3 images clés comprises seules (aveugle.json ok) ; reste plus faible que les gagnants sur la
finesse des mains à 9 h et 3 h (petites, peu de détail). Deuxième couche faible : le rythme du gel (6 s d'image presque
fixe, mouvement 0,3) ; relevé par une avancée lente de la caméra et de la main, à juger par h.

| Règle | Statut |
|---|---|
| R01 | fait : vue du conducteur parce que l'histoire est ce que la main fait sur SON volant et que la main part vers SON visage (l'objectif = le visage du spectateur) ; une seule prise parce que le trajet de la main est l'information (raccord continu, h 23/11) ; recul au rembobinage pour voir les deux côtés de la jante |
| R02 | fait : comparaison_gagnants.jpg (garage 103 k, buée 55 k, volant v2 79 k à côté de l'ouverture, du gel et de 9 & 3). Même langage (nuit, lumière d'objet, aplats détaillés) ; combiné et volant au niveau de la buée ; mains à 9 et 3 plus petites et moins fines que les gagnants. verdict : au niveau |
| R03 | fait : à 0,3 s, une main posée en haut d'un volant éclairé par le combiné, lisible au téléphone ; aucune réponse donnée (rien n'indique l'airbag avant 5,4 s) ; rien dans le cinquième bas |
| R04 | fait : orange sur la couture (la cause), le trajet de la main et son contour (la conséquence), puis 9 et 3 (le geste) ; fond de nuit |
| R05 | fait : un texte à la fois (« < 1/20 s » puis « 9 & 3 ») ; aucun texte avant la réponse |
| R06 | fait : sources/nhtsa_steering_techniques.txt. « less than a twentieth of a second » = NHTSA Air Bags mot pour mot ; « ten and two isn't recommended » = NHTSA Steering Techniques « Two and 10 o'clock is not recommended… equipped with air bags » ; « throws your own hand into your face » = même document, « injury to the face, hands or arms induced by your hands or arms… due to an air bag » quand les mains passent sur le volant (dit comme une conséquence possible, la légende dit « can ») ; « Nine and three » = position normale NHTSA (8-4 ou 9-3 selon le volant, 8-4 dans la légende) |
| R07 | fait : aucune consigne d'envoi, de partage ni d'abonnement |
| R08 | fait : narratrice en « je » qui avoue sa propre habitude (« I drove like this for ten years ») ; « your own hand into your face » s'adresse au spectateur comme une conséquence physique, pas une faute ; voix Gemini sans accélération, coupes dans les silences mesurés (voix/mots_A.txt) |
| R09 | fait : combiné à deux cadrans, coussin d'airbag avec couture de déchirure en ∩ et volet qui bascule, sac avec évents et poudre, dessinés comme les vrais ; pas de température |
| R10 | fait : pas de mascotte ; mains humaines (montre, veines, plis) ; sons nets, aucun son enfantin |
| R11 | fait : planches 10 i/s du coup (8,3-9,7 s), 5 i/s du rembobinage et des deux mains (15,2-18 s), 1,5 i/s du film entier ; pas de coupe (une prise) |
| R12 | fait : ecoute_mix sur l'export (voir ligne R21 pour les repères) ; Mixkit SFX (pack_v2 MANIFEST : hard pop 2364, ui_type_soft_click 1125, tech slide 3120, city traffic 369), pack_v1 (impact sub 2902, whoosh_2, maison_rewind = synthèse maison), musique Mixkit « Kodama Night Town » (mk114, Mixkit Stock Music Free License, preuve jasmin/preuves/…2026-11-12.txt) ; aucun CC BY |
| R13 | fait : la fin montre le geste (9 & 3) et sa preuve (le même airbag passe entre les bras), plus forte que l'ouverture et sur le sujet même |
| R14 | fait : (dix règles, notées sur l'export) 1 trois oui (geste de chaque trajet, réflexe faux « en haut je contrôle », vérifiable au prochain trajet) ; 2 source lue avant production ; 3 geste visible (la main) ; 4 objet éclairé à 0 s, aucun titre ; 5 pari à 4,8-8,5 s, question posée par l'image (couture qui converge sous le poignet, image tenue 0,6 s), orange absent de la réponse avant 8,5 s ; 6 « je » ; 7 deux changements d'état (sac, main projetée) lisibles son coupé, geste (9,3) et résultat (sac entre les bras), coupe 1,4 s après la fin du dégonflage ; 8 musique choisie pour ce film (R27) ; 9 voix style vide, 2 textes, humour : sans objet ; 10 maillon le plus faible ci-dessus |
| R15 | fait : film montré à h avant toute programmation ; rien n'est programmé |
| R16 | fait : écart écrit ici et signalé à h dans le message de livraison, avant tout envoi : pas de pitch montré avant production (h a demandé le film fini, 23/11 21:28) ; la phrase et la première phrase viennent du lot 03 n° 2 (« I drove with one hand on top for ten years » devenu « I drove like this for ten years. One hand on top. ») ; le pari « trois mains » du lot est remplacé par une seule main et une couture qui s'allume (vue du conducteur, une prise) |
| R17 | fait : la main en gros plan sur la jante à 0 s, puis les deux mains qui glissent à 9 et 3 |
| R18 | fait : la couture qui s'allume (de gauche à droite jusqu'au poignet) est le repère qui évolue avec l'enjeu pendant l'attente ; au gel, le trajet orange |
| R19 | sans objet : aucune pièce n'a besoin d'étiquette ; « < 1/20 s » nomme la seule grandeur |
| R20 | fait : la couture de déchirure (l'intérieur caché du coussin) est montrée dans l'objet même avant qu'elle s'ouvre |
| R21 | fait : contraste_pic au coup (8,5 s, v2) : luminance ×2,01 sur la médiane, mouvement ×5,3 (repère ×15, à revoir : le coup est en ralenti, le plan ne change pas en entier), son +3,8 dB ; spectateur.py : 0 coupe, aucun texte à 0 s, premier mot à 0,0 s, objet détaché 14 % de l'aire à 0 s, débit 3,8 syll/s ; oeil.py (v2) : 0 à-coup, 1,4 saut de regard / 10 s (rembobinage et glissement vers 9 h), p95 1,7 l/s ; son : quasi-silence 0,6 s à −70 dB avant le coup, +46 dB en 0,25 s au coup, plage p95-p10 25 dB (repère 30, non bloquant) |
| R22 | fait : publication.json → couverture (t 0,4 s, « ONE HAND / *ON TOP?* ») et serie (WHAT YOUR CAR HIDES #3 provisoire, le levier non publié tient #2 ; numéro selon l'ordre de publication choisi par h) ; couverture.jpg rendue après l'export |
| R23 | fait : 3 prises (A et B Kore, gemini-3.8-flash-tts, style vide ; C Callirrhoe, gemini-2.5-flash-preview-tts, le 3.8 étant hors quota), comparées par spectateur.py prises : B 5,0 syll/s, étendue 11,4 dt (14,0 sur 0-2 s) ; A 4,0 syll/s, 11,1 dt (10,2) ; C 3,6 syll/s, 9,6 dt, la plus plate. Montage sur A (silences les plus nets pour caler la partition) ; l'outil classe B devant A sur l'étendue d'ouverture : les trois prises sont envoyées à h, qui tranche à l'oreille (remonter B = changer SEG dans voix/montage.py) |
| R24 | fait : images_cles.jpg (ouverture 0,3 s, le ralenti 13,5 s, 9 & 3 18,6 s) ; décor neuf (vue du conducteur de nuit) ; images refaites trois fois avant le rendu final (bras, gel, airbag). verdict : au niveau |
| R25 | fait : aveugle.json ok (v1, modèles gemini-3.6-flash et suivants) (img/cle1 0,3 s « one hand on the steering wheel at night », img/cle2 8,65 s « an airbag has deployed from the steering wheel », img/cle3 18,6 s « an airbag is deployed », sans texte ni voix) ; essais ratés notés : « robot arm », « fist raised », « tapping gesture » (corrigés). Après la relecture (v2 : voiture de devant ajoutée au loin, choc), le re-test du 23/11 au soir n'a obtenu que les modèles « lite » (les autres hors quota) : ouverture comprise, airbag non vu sur les deux autres alors qu'il occupe le centre de l'image ; les modèles lite n'avaient rien vu non plus au test du relecteur (relecteur.py) ; à refaire quand le quota revient |
| R26 | fait : voir « Maillon le plus faible » |
| R27 | fait : « Kodama Night Town » (Mixkit) prise à 9,0 s, après son entrée de rythme : accroche audible dès 0 s ; silence pendant le pari (−80 dB de 6,3 à 17,1 s) ; reprise au geste (17,1 s) ; arrêt net avec la coupe. Test des 5 s sans image : non fait à l'oreille (je n'entends pas) ; mesure : rythme présent dès la 1re seconde (−13 dB RMS à 9 s de la piste contre −40 avant) ; à juger par h |

## Relecture séparée (fil neuf, 23/11) et corrections
RELECTURE.md : /mnt/project-files/relectures/main_midi/RELECTURE.md, 2 graves.
1. Grave, 9-15 s : « it throws your own hand into your face » sur une main presque immobile ; sans le son, l'enjeu se perd. Corrigé : ralenti extrême au lieu du gel, la main avance jusqu'à couvrir l'objectif sur « face » (14,8 s), choc sourd, puis rembobinage.
2. Grave, 8,2 et 18,0 s : l'airbag part sans accident. Corrigé : la voiture de devant freine (6,9 s et 17,0 s), se rapproche, et le choc secoue l'habitacle à 8,5 et 17,8 s.
Mineurs : « & » sur les feux arrière (texte remonté à y 250) ; fin coupée en plein dégonflage (film allongé à 21,5 s) ; logo UH #N absent (posé par repere_serie.mjs à la publication, numéro choisi par h) ; « it throws » plus affirmatif que la source (« can » dans la légende) : gardé, l'image le montre comme une conséquence possible, à trancher par h ; « under my wrist » quand c'est l'avant-bras : gardé (la couture passe sous le poignet et l'avant-bras) ; main en moufle au gros plan, pouce dans le vide : non corrigé ; 0-6,5 s sans changement visible : la voiture de devant freine désormais dès 6,9 s, le reste est voulu (le pari se pose par la couture).
