# Contrôle : le passager arrière sans ceinture (en_ep96_backseat), v3 du 22/11

- v1 (10:45) : jugée par h de moins bonne qualité de dessin. Elle avait sauté la planche côte à côte avec les gagnants.
- v2 (11:35) : passe de détail sur les décors. h lui a reproché d'avoir retiré des éléments des Reels qui ont percé, et d'avoir changé la première phrase du pitch.
- v3 : voix refaite avec la phrase du pitch mot pour mot, et quatre ajouts d'image (gros plan de la boucle, jauge, étiquette, coupe du dossier).
- Export : `exports/en_ep96_backseat/PassagerArriere_Instagram.mp4`, 27,4 s.

Ce contrôle est exigé par `tools/verrou_regles.py` (règles `editorial/regles_film.json`).

| Règle | Ce qu'elle demande | Statut et observation sur l'export |
|---|---|---|
| R01 | plans tirés de l'histoire | fait : le danger est derrière elle, donc rétroviseur (0-11,8 s). La preuve passe par une vue de côté serrée sur son dossier, seul angle qui montre lui, le dossier et elle (11,8-21,8 s). Le geste revient au même rétroviseur garé (21,8-25 s), puis au gros plan de la boucle, où se fait le geste (25-27,4 s) |
| R02 | dessin comparé à 2-3 gagnants | fait : `comparaison_gagnants.jpg` (pince, garage, volant v2 et buée contre 0,5, 8, 15,5 et 26 s de la v3). Ce qui reste en dessous : à 8 s, le tiers bas sous le rétroviseur est une route sombre sans objet. Les gagnants n'ont pas de zone morte |
| R03 | lisible à 0,5 s, question ouverte | fait : à 0,5 s, la question « Find what kills the driver. » et une barre de 3 s en haut, le rétroviseur sur 87 % de la largeur, deux visages. La réponse (la ceinture pendue) est visible mais pas désignée avant 6,4 s. Rien d'important dans le cinquième bas |
| R04 | orange sur l'objet clé seulement | fait : la sangle pendue est orange de 6,4 s jusqu'au clic (25,9 s), puis redevient grise dans le gros plan. Mots clés en orange : « Him », « folds », « double », « click ». Fond de nuit |
| R05 | deux textes au plus | fait : de 0 à 3,5 s, la question seule (sous-titres coupés). Ensuite, un sous-titre plus au plus un repère : « NO BELT » (6,5-10 s), jauge (13-17,5 s), « × 2.3 » (19,9-21,8 s) |
| R06 | chiffre sourcé | fait : la voix dit « more than double », l'écran montre « × 2.3 » et « US fatal head-on crashes · Acad Emerg Med 2005 » (Mayrose 2005, PMID 15692133 ; Bose 2013 confirme à +137 %). Le ×5 du Lancet 2002 est écarté (jugé exagéré par l'UMTRI). La jauge ne porte aucun chiffre |
| R07 | aucune consigne d'envoi | fait : aucune phrase ni texte d'envoi, de partage ou d'abonnement |
| R08 | voix | fait : narratrice en « je » (Kore), tempo 1,0, coupes aux souffles. Les notes de direction lues par Gemini après « click » ont été retirées. « folds » coupé en v3-brouillon (0,12 s) a été rendu entier : 16,36-17,2 s |
| R09 | voyants réels, °C | fait : combiné à deux cadrans gradués, aiguille rouge, rapport D/P ; navigation sur téléphone type GPS réel ; boucle réelle avec bouton rouge PRESS. Aucune température dans ce film |
| R10 | animation adulte, objets en gros plan | fait : pas de mascotte. Gros plans du rétroviseur, du dossier avec son armature, de la boucle. Sons métal et verre réels (Mixkit), pas de bruitage enfantin |
| R11 | regardé en mouvement | fait : planche de `tools/spectateur.py` à 1 i/s et images autour des coupes. A→B : coupe franche sur « Him » (café, puis visage dans le miroir). B→C : les phares d'en face blanchissent, puis vue de côté. C→D : image figée sans coupe. D→E : retour au rétroviseur garé. E→F : gros plan de la boucle sur « wait ». La fluidité en lecture continue reste à vérifier par h |
| R12 | son mesuré, licences | fait : `tools/ecoute_mix.py`, bilan 0 bloquant, 0 à revoir. −15,3 LUFS, crête vraie −5,8 dBTP, 0 écrêtage. Fond à −13,3 dB sous la voix. Le choc sous « Head-on crash » a été raccourci (de 1,4 à 0,8 s, −3 dB) parce qu'il masquait les mots à 12 s. Sons Mixkit (licence sans crédit, lue le 12/11), musique Vastness à −24 dB |
| R13 | récompense finale | fait : 25-26 s, sa main enfonce le pêne dans la boucle. Le clic sonne seul dans le silence, la sangle passe de l'orange au gris, puis le moteur démarre et une lueur chaude monte. Cela répond à la question du début, sur le même objet |
| R14 | six étapes de la recette | fait : 1. sujet : la ceinture de celui de derrière te protège toi (0-6,5 s). 2. moment : nuit, autoroute, 3 s pour trouver (0-3 s). 3. croyance : « his body, his choice » (7-11,5 s). 4. preuve : choc, il frappe le dossier qui cède (12,3-17,2 s), puis le chiffre (19,9 s). 5. geste : rétroviseur avant de démarrer, clic (22,3-26 s). 6. peau : lampadaires qui balaient l'habitacle, orange sur une seule sangle, 27,4 s |
| R15 | montré avant programmation | fait : envoyé à h dans le fil le 22/11 ; aucun statut de publication créé |
| R16 | pitch tel quel, écarts signalés | fait : première phrase mot pour mot, « Three seconds. Something in this car is about to kill the driver. » (0-3,9 s). Écarts signalés à h dans le message d'envoi : (1) image d'ouverture en vue conductrice avec rétroviseur, au lieu de vue de dessus (décidé avec h à 10:30, plans tirés de l'histoire) ; (2) chiffre « more than double » / × 2,3 au lieu de « presque cinq fois » (le ×5 est jugé exagéré, signalé le 22/11) |
| R17 | geste en gros plan | fait : de 25 à 27,4 s, gros plan de la boucle. Sa main enfonce le pêne au bout de la sangle orange jusqu'au clic (25,9 s) |
| R18 | repère visuel qui évolue | fait : la jauge « HIS WEIGHT ON YOUR SEAT » (12 cases, en haut, 12,9-17,5 s) se remplit pendant qu'il vole et passe au rouge quand il frappe le dossier (14,9 s). Elle ne porte aucun chiffre, pour ne rien inventer |
| R19 | étiquettes sur les pièces | fait : « NO BELT » pointe la sangle pendue dans le rétroviseur (6,5-10 s) ; « PRESS » sur la boucle (25-27,4 s). Il n'y a pas d'autre pièce à nommer |
| R20 | coupe de l'objet | fait : à partir de 13 s, la housse du dossier devient transparente et montre l'armature en tube d'acier et les ressorts, qui plient sous son poids (15,3-17 s). C'est ce qui explique que le siège cède |
| R21 | contraste_pic et spectateur | fait : `contraste_pic.py` (pic = coup dans le dossier, 14,9 s) : luminance ×2,55 sur la médiane, mouvement ×28,8, son +5,1 dB, 0 à revoir. `spectateur.py` (sans les modèles d'émotion et de sons, faute de torch dans le cloud) : 6 répliques entendues ; seul « folds » est entendu « fold » (s final doux), débit 5,1 syll/s, texte à l'écran conforme |
| R22 | couverture et série | fait : `episodes/en_ep96_backseat/images/couverture.jpg` (« HIS MISSING BELT / CAN KILL YOU », image à 7 s) et `publication.json` → `serie` {WHAT YOUR CAR HIDES, n 1}. L'aperçu du repère a été regardé ; le repère reste à poser sur l'export au feu vert de h. Pas de « suite » : aucun sujet suivant n'est accepté et en production |

Défauts connus :
- Le tiers bas reste vide sous le rétroviseur en gros plan (7-10 s, 24 s).
- Au pliage du dossier (15-17 s), les deux corps se superposent : c'est lisible mais chargé.
