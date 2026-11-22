# Contrôle : le passager arrière sans ceinture (en_ep96_backseat), v4 du 22/11

## Versions

- **v1 (10:45).** Dessin jugé pauvre par h. La planche côte à côte avec les gagnants avait été sautée.
- **v2 (11:35).** Passe de détail sur les décors.
- **v3 (13:15).** Pitch remis mot pour mot. Ajouts : gros plan de la boucle, jauge, étiquette, coupe du dossier.
- **v4.** Retours de h entre 13:30 et 13:36 :
  - la sangle était coupée au début (hors cadre dans le gros plan, presque invisible dans le rétroviseur) ;
  - le 3-2-1 est maintenant affiché en chiffres et couvre la dernière phrase de la question ;
  - la voix utilise la prise B, choisie par h parmi trois ;
  - un carton d'envoi est ajouté en fin.

Export : `exports/en_ep96_backseat/PassagerArriere_Instagram.mp4` (30,6 s).

Ce contrôle est exigé par `tools/verrou_regles.py` (règles `editorial/regles_film.json`).

## Tableau des règles

| Règle | Ce qu'elle demande | Statut et observation sur l'export |
|---|---|---|
| R01 | plans tirés de l'histoire | fait : le danger est derrière elle, donc rétroviseur (0-11,8 s). Pour la preuve, vue de côté serrée sur son dossier, le seul angle qui montre à la fois lui, le dossier et elle (11,8-22,8 s). Pour le geste, retour au même rétroviseur garé (22,8-26,5 s), puis gros plan de la boucle (26,5-30,6 s) |
| R02 | dessin comparé à 2-3 gagnants, jugé par Claude | fait : accord de h écrit le 22/11 18:29 (« lui il est bien ») sur la v4. Verdict de Claude avant cette règle : un point reste sous les gagnants. `comparaison_gagnants.jpg` compare pince, garage, volant v2 et buée à la v4 à 2,5, 8, 15,6 et 29,5 s. Ce qui reste en dessous : sous le rétroviseur en gros plan (8 s), le tiers bas est une route sombre sans objet |
| R03 | lisible à 0,5 s, question ouverte | fait : à 0,5 s, la question « Find what kills the driver. » et l'anneau du compte (plein, « 3 ») occupent le haut ; le rétroviseur prend 87 % de la largeur, avec deux visages. Sa sangle pend en gris clair contre le montant : on peut la trouver, mais rien ne la désigne avant 6,6 s |
| R04 | orange sur l'objet clé seulement | fait : la sangle pendue est orange de 6,6 s jusqu'au clic (27,4 s), puis redevient grise. Mots clés en orange : « Him », « folds », « double », « click », « without a belt » ; fond nuit |
| R05 | deux textes au plus | fait : de 0 à 4,4 s, la question et son compte seuls (sous-titres coupés). Ensuite un sous-titre plus au plus un repère : NO BELT (6,8-10 s), jauge (13-18 s), × 2.3 (21,1-22,8 s), carton final seul (28,1-30,6 s) |
| R06 | chiffre sourcé | fait : la voix dit « more than double » et l'écran affiche × 2.3 avec « US fatal head-on crashes · Acad Emerg Med 2005 » (Mayrose 2005, PMID 15692133 ; Bose 2013 trouve +137 %). Le ×5 du Lancet 2002 est écarté. La jauge ne porte aucun chiffre |
| R07 | aucune consigne d'envoi | sans objet : h demande le 22/11 à 13:36 une phrase d'envoi en fin (« send this to someone who lets their kids without belt »). Elle est posée en carton écrit à 28,1 s, « Send this to someone whose kids ride without a belt. », comme exception sur ce seul Reel. Mesure : partages pour 1 000 vues à H+24, contre une médiane d'environ 1 ‰. La règle générale reste |
| R08 | voix | fait : prise B, choisie par h (13:36) parmi trois prises Kore. Tempo 1,0 ; les pauses longues de Gemini sont ramenées à 0,35 s, avec des temps voulus avant « Him » (0,4 s), « Head-on » (0,45 s), « Me » (0,55 s) et « So now » (0,9 s). Un souffle isolé à 24,4 s de la prise a été retiré |
| R09 | voyants réels, °C | fait : combiné à deux cadrans gradués, aiguille rouge, rapport D/P, GPS type réel, boucle réelle avec bouton PRESS rouge. Aucune température |
| R10 | animation adulte, objets en gros plan | fait : pas de mascotte. Gros plans du rétroviseur, du dossier avec son armature, de la boucle. Sons réels Mixkit |
| R11 | regardé en mouvement | fait : planche de `spectateur.py` à 1 i/s et images autour des coupes. A→B sur « Him », B→C par les phares qui blanchissent, C→D image figée, D→E retour au rétroviseur garé, E→F gros plan de la boucle sur « wait ». La fluidité en lecture continue reste à vérifier par h |
| R12 | son mesuré, licences | fait : `tools/ecoute_mix.py` donne 0 bloquant, 0 écrêtage et un fond à −12,9 dB sous la voix. Le coup dans le dossier (−12 dB) et le raclement (−20 dB) ont été baissés : ils masquaient « seat » à 15 s. La sonie du brouillon (−15,7 LUFS) est remontée par l'export, valeur notée dans le message d'envoi. Sons Mixkit (licence sans crédit), Vastness à −24 dB |
| R13 | récompense finale | fait : de 26,5 à 27,9 s, sa main enfonce le pêne, le clic sonne seul, la sangle passe de l'orange au gris, le moteur démarre et une lueur chaude monte. C'est la réponse à la question du début, sur le même objet |
| R14 | six étapes de la recette | fait : 1 sujet, la ceinture de celui de derrière te protège toi (0-6,6 s) ; 2 moment, nuit sur autoroute, 3 s pour trouver (1,4-4,4 s) ; 3 croyance « his body, his choice » (7,2-11,2 s) ; 4 preuve, le choc puis le dossier qui cède (11,9-17,6 s), et le chiffre (21,1 s) ; 5 geste, le rétroviseur puis le clic (23,1-27,4 s) ; 6 peau, orange sur une seule sangle, 30,6 s (au-dessus du repère de 27-30 s à cause du carton demandé) |
| R15 | montré avant programmation | fait : envoyé à h dans le fil le 22/11 ; aucun statut de publication créé |
| R16 | pitch tel quel, écarts signalés | fait : la première phrase est dite mot pour mot (0-3,8 s). Écarts déjà signalés à h dans l'envoi de la v3 : ouverture en vue conductrice plutôt que vue de dessus (décidé à 10:30), et « more than double » au lieu de « presque cinq fois ». Nouvel écart, demandé par h : le carton d'envoi final |
| R17 | geste en gros plan | fait : de 26,5 à 30,6 s, gros plan de la boucle ; sa main enfonce le pêne au bout de la sangle orange jusqu'au clic (27,4 s) |
| R18 | repère visuel qui évolue | fait : deux repères. Le 3-2-1 en chiffres dans un anneau qui se vide (1,4-4,4 s), avec un tic par chiffre et le 1 en rouge. Puis la jauge « HIS WEIGHT ON YOUR SEAT » de 12 cases, qui se remplit pendant qu'il vole et passe au rouge au coup dans le dossier (15,4 s) |
| R19 | étiquettes sur les pièces | fait : NO BELT pointe la sangle pendue, désormais entière dans le cadre (6,8-10 s) ; PRESS est sur la boucle (26,5-30,6 s) |
| R20 | coupe de l'objet | fait : la housse du dossier devient transparente à partir de 13 s ; l'armature en tube d'acier et les ressorts plient sous son poids (15,7-17,5 s) |
| R21 | contraste_pic et spectateur | fait : `contraste_pic.py` (pic au coup dans le dossier, 15,4 s) mesure une luminance ×2,26, un mouvement ×26,8 et un son +2,8 dB, 0 point à revoir. `spectateur.py` (complet, avec émotion) : 6 répliques entendues sans mot manquant, éveil 0,44-0,59 |
| R22 | couverture et série | fait : `episodes/en_ep96_backseat/images/couverture.jpg` (« HIS MISSING BELT / CAN KILL YOU », image à 7 s). Le repère de série est sans objet ici : le #1 est le siège passager (en_ep97), et h a remplacé le bandeau par le logo (PR #572). Bloc `serie` retiré de publication.json |
| R24 | images clés jugées avant d'animer | sans objet : film antérieur à la règle (22/11 18:32) ; ses trois décors ont été jugés par h sur quatre versions et validés le 22/11 18:29 |
| R23 | trois prises, choix de h | fait : prises A, B et C comparées avec `spectateur.py prises`, qui ne les départage pas (fins et éveil proches). Les trois ont été envoyées à h, qui a choisi B (13:36) |

## Défauts connus

- Le tiers bas reste vide sous le rétroviseur en gros plan (7-10 s).
- Au pliage du dossier, les deux corps se chevauchent.
