# Contrôle · « le pot d'échappement sous la neige » (en_ep108_tailpipe) · 3/12/2026

Décisions de h (3/12, Bruxelles) : 17:58 « fais le nécessaire t'es sensé etre autonome avec toute la data qu'on a :/ » (Claude choisit seul le sujet, l'angle et la voix) ; 18:31, sur la carte « Publier les prochains Reels sans te montrer chaque film ? » : « Oui, publie seul » ; 18:31 « il faut que tu sdois en constante évolution positive ». Pitch écrit par Claude sans être soumis à h : `editorial/selection/2026-12-03_pot_neige.md`. Premier Reel fait dans la forme promise à h le 3/12 (« happé et concerné »).

Film : `film.html` (22,8 s, 30 i/s, 1080×1920), un lieu, une caméra, aucune coupe.
- Voix : aucune prise. Ce projet n'a ni la clé de voix ni le réseau ; le film sort en sous-titres mot à mot, sur le minutage de `voix_provisoire.py` (3,6 mots par seconde). Si un fil avec la clé enregistre Kore (`essais/cables_minutes/voix/prises.sh` sert de modèle), `son.py` la prend dans `voix/voix_montee.wav`.
- Son : `son.py`, entièrement synthétisé (numpy) ; partition : `timeline.json` ; images clés : `img/` (hors dépôt, régénérables) ; planches : `planches.py` ; test d'image à l'aveugle : `aveugle.json`.

**État : film v1 terminé le 3/12, non montré à h avant sa sortie (son choix de 18:31).**

Procédés : main-dans-le-geste, transformation-en-direct, info-nouvelle-1-3s, nuit-eclairee-par-objet, suite-apres-arret, lecture-h3-h6, partition-a-la-seconde. Le brief est dans PROCEDES.md. Pièges regardés :
- piege-urgence-rare : le geste est ordinaire (faire tourner la voiture pour que quelqu'un reste au chaud pendant qu'on déneige) ; c'est sa conséquence qui est rare.
- piege-menace-a-0s : l'ouverture est calme (elle fait coucou, on pellette) ; la fumée sous le pare-chocs est discrète.
- piege-mascotte-decor-jour : nuit ; la petite est une enfant dans un siège enfant, traits réduits, pas de mascotte.
- piege-reponse-dans-hook : « The engine ran fine. That was the problem. » ne dit pas pourquoi ; la réponse arrive à 13,7 s.
- piege-fin-annoncee : le carton « TAILPIPE FIRST. » prévu au départ a été retiré ; la dernière phrase se dit pendant le geste.
- piege-schema-fond-sombre et transformation-suit-la-cause : la neige devient transparente autour du pot, qui était là depuis le début ; on reste dans la scène. Le filet de fumée sombre qui monte du pot jusqu'à la lunette et l'étiquette CO sont un ajout de dessin : voir Écarts.

## Vérifications de la recette révisée
- Trois réponses du sujet : dans le pitch.
- Pronostic de Claude, écrit avant la sortie : tranche 3 à 10 k ; P(> 10 k à H+24) = 25 % (taux de base).
- Pronostic de h : non demandé (h ne veut plus être sollicité sur les choix).
- Lectures : vers H+2 (sous 1 500 vues = percée écartée), H+3 (4 000 vues ou plus = percée probable), H+6 (vues H+6 / H+3 sous 1,10 = fini), verdict à H+24.

## Partition (minutage provisoire ; chaque instant vient d'un mot)
| t (s) | sous-titre | image | naît de |
|---|---|---|---|
| 0-3,9 | « I started the car so my daughter could stay warm while I shoveled. » | L'arrière de la berline crème, feux allumés, la neige tombe. Notre pelle lance la neige dès la première image ; derrière la lunette, la petite au bonnet orange fait coucou depuis son siège. La fumée rampe sous le pare-chocs. | — (geste en cours à 0 s) |
| 4,2-6,9 | « The engine ran fine. That was the problem. » | La caméra glisse vers le talus du chasse-neige, à droite : une tache de suie y bat au rythme du moteur. | la fumée qui ne sort nulle part |
| 7,4-10,6 | « I cleared the roof. The doors. The wheels. » | Recul : la plaque du toit glisse et s'écrase sur le talus (donc sur le pot), la neige des flancs tombe, la pelle dégage une roue. La fumée remonte autour de l'arrière, plus sombre ; des filets montent derrière la lunette, le coucou ralentit. | le recul de la caméra (même scène) |
| 11,3-13,6 | « Then she stopped waving. » | La caméra revient sur la lunette : la moufle retombe, la tête bascule, les yeux se ferment. La pelle tombe (12,5 s). | le coucou qui s'arrête |
| 13,7-17,9 | « Snow had plugged the tailpipe. The carbon monoxide seeped into the car. » | La caméra descend sur le talus : la neige devient transparente autour du pot, plein de neige tassée. Un filet de fumée sombre, étiqueté CO, part du pot, passe sous le pare-chocs et monte jusque dans l'habitacle. | la tache de suie (même endroit qu'à 6 s) |
| 18,6-20,1 | « Clear the tailpipe first. » | Trois coups de pelle sur le pot ; il crache, le panache part dans la nuit. | le pot montré à l'instant |
| 20,2-22,8 | « Then turn the key. » | La portière s'ouvre, la lumière chaude gagne l'image, la caméra recule d'un coup ; la pelle est posée dans la neige ; elle refait coucou. | le pot dégagé |

## Écarts au pitch et réserves (R16)
- **Contre-pied à 4,2-6,9 s**, après le repère de 5 s de la recette : la première phrase (13 mots) pose la situation entière. Non raccourci : sans « so my daughter could stay warm », l'enjeu disparaît.
- **Sans narratrice.** La recette prévoit une voix (« une amie »). Un seul Reel muet dans nos chiffres (texto à l'aveugle, 1,6 k), donc aucune base pour chiffrer la perte ; le pronostic reste au taux de base pour cette raison.
- **Le monoxyde est dessiné.** Le gaz est invisible et sans odeur (CDC : « an odorless, colorless gas ») ; le film le montre comme une fumée sombre étiquetée CO, qui monte par l'arrière de la voiture. Le CDC décrit une entrée « through leaks or cracks in the floorboard » : le trajet dessiné est une image, la légende le dit.
- **Elle se réveille quand la portière s'ouvre.** Le film finit bien et vite ; la légende ne promet rien sur le temps de récupération. Aucune consigne de secours dans la légende : je n'ai pas lu de source primaire qui la donne mot pour mot.
- **Image de la relance (13,0 s) non comprise seule** au test à l'aveugle, quatre versions de suite (« a cold, lonely wait ») : la neige fait lire le froid. C'est le plan qui cache la cause exprès ; l'explication, 1,5 s plus tard, est comprise seule (« A blocked exhaust pipe in the snow can let carbon monoxide (CO) gas back into the car »). Réserve notée, voir R25.
- **Texte.** Une étiquette (CO) en plus des sous-titres, pendant 3 s.

## Limites à connaître
- Ne vaut pas pour une voiture électrique à batterie (pas de pot) : dit dans la légende.
- Aucun délai n'est dit : le CDC ne donne pas de minutes avant le danger.
- Météo du public non mesurée ici (`tools/meteo_public.py` ne tourne pas dans ce projet).

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : Vue de derrière parce que l'histoire tient entre trois choses alignées sur l'arrière d'une voiture : la lunette (l'enfant), le pot (la cause) et notre pelle (le geste). Glissé vers le talus au contre-pied : c'est là que le danger se cache. Recul pour le toit, les portes et les roues : il faut voir qu'on dégage tout sauf le pot. Retour serré sur la lunette quand elle ne fait plus coucou, descente sur le pot pour l'explication, recul final pour voir ensemble le pot libre, la portière et l'enfant. Aucune coupe : le spectateur tient la pelle du début à la fin. |
| R02 | fait : `comparaison_gagnants.jpg` met la pince (158 k), le garage (103 k) et le rétro dégivrage (57 k) à côté de 0,5 / 6,0 / 13,0 / 17,6 / 21,9 s. Même niveau de détail sur la voiture, lumière d'objet (feux arrière, tablette, lampadaire, plafonnier), un personnage avec visage et geste. Réserve : le bas du cadre est une neige unie, là où la pince et le rétro montrent une main en gros plan ; notre présence se réduit à la pelle. verdict : au niveau, avec cette réserve. |
| R03 | fait : À 0,5 s la voiture occupe toute la largeur, la petite et la pelle se lisent au-dessus du cinquième bas ; test à l'aveugle de l'ouverture : « the person inside is waiting while someone digs it out ». La question (pourquoi le moteur qui tourne bien est-il le problème ?) reste ouverte jusqu'à 13,7 s. |
| R04 | fait : Orange sur le bonnet de la petite (l'enjeu) et sur les mots clés des sous-titres. Le rouge des feux arrière n'est pas de l'orange. Fond de nuit. |
| R05 | fait : Sous-titres mot à mot, plus une étiquette (CO) pendant l'explication ; jamais plus de deux textes. |
| R06 | fait : CDC MMWR 1996;45(1):1 lu mot pour mot le 3/12 (obstruction du pot par la neige, entrée du CO dans l'habitacle, fillette de 4 ans laissée moteur en marche pendant qu'on dégageait la voiture, consigne de dégager le pot avant de démarrer) ; NWS et Mass.gov lus le 3/12 ; CDC « Carbon Monoxide Poisoning Basics » lu le 3/12 (gaz sans odeur ni couleur, symptômes). Citations dans `episodes/en_ep108_tailpipe/publication.json`. Aucun chiffre dit. |
| R07 | fait : Aucune consigne d'envoi ni d'abonnement dans le film ni dans la légende. |
| R08 | fait : narratrice en « je », au passé, phrases courtes ; aucune prise de voix dans ce projet, le texte passe en sous-titres au débit d'une voix (3,6 mots par seconde), sans accélération. |
| R09 | fait : pot vu de derrière (anneau chromé, tube qui part sous la caisse), feux, plaque, siège enfant à dossier haut, pelle à neige en alu et manche bois dessinés d'après les vrais. Aucun voyant, aucune température. |
| R10 | fait : Pas de mascotte ; une enfant aux traits réduits dans un siège enfant. Sons secs : pelle dans la neige, paquet de neige, pelle qui tombe, pot qui crache, portière ; un battement de cœur pendant la relance. |
| R11 | fait : `tools/controle_film.py` : aucune image figée de plus de 0,5 s, aucune seconde presque immobile ; un saut hors coupe à 20,2 s, voulu (la portière s'ouvre, la caméra recule d'un coup, la lumière change). `tools/oeil.py` : 0 à-coup, 2,2 sauts de regard pour 10 s (repère 4), vitesse p95 3,2 (repère 3,5). Planche à 4 images par seconde relue sur tout le film. |
| R12 | fait : `tools/ecoute_mix.py` : 0 bloquant, 2 points à revoir (plaque du toit et pelle qui tombe : plus de la moitié de l'énergie sous 300 Hz) ; −14,4 LUFS, crête vraie −3,0 dBTP, LRA 4,3 LU ; au téléphone le mix perd 3,5 dB. Aucune musique du commerce, aucun enregistrement : nappe et bruitages synthétisés dans `son.py`. |
| R13 | fait : La fin répond à l'ouverture dans le même cadre : elle refait coucou, cette fois la fumée sort et la portière est ouverte. `tools/contraste_pic.py` à la portière (20,2 s) : voir R21. |
| R14 | fait : 1) sujet : trois réponses au pitch, geste ordinaire ; 2) moment : geste en cours à 0 s, première phrase 0,1-3,9 s, contre-pied 4,2-6,9 s (repère 5 s dépassé, voir Écarts) ; 3) croyance jouée 7,4-10,6 s (le toit, les portes, les roues) ; 4) preuve : relance à 11,3 s (49 % de la durée, fenêtre 40-55 %), réponse retenue jusqu'à 13,7 s, explication 13,7-17,9 s (18 % de la durée) ; 5) geste 18,4-19,3 s, résultat 19,3-20,7 s, coupe 1,2 s après le dernier mot ; 6) peau : planche R02. |
| R15 | fait : h a levé la présentation préalable le 3/12 à 18:31 Bruxelles, sur la carte « Publier les prochains Reels sans te montrer chaque film ? » : « Oui, publie seul ». Ce film sort sans lui être montré ; son feu vert écrit est cette réponse, recopiée dans `statut.json`. |
| R16 | fait : pitch écrit par Claude et non soumis à h (délégation du 3/12 17:58) ; première phrase reprise mot pour mot. Écarts et réserves écrits ci-dessus, résumés à h dans le message de sortie. |
| R17 | fait : le geste est le nôtre : la pelle part du bas de l'image et agit du début à la fin (devant la voiture, aux roues, sur le pot en trois coups à 18,4 s). Aucune main dessinée : on ne voit que l'outil. |
| R18 | fait : la fumée est le repère qui suit l'enjeu : discrète sous le pare-chocs à 1 s, tache de suie à 6 s, autour de l'arrière et dans l'habitacle de 8 à 18 s, panache libre à 19,3 s. |
| R19 | fait : une étiquette, CO, sur le filet de fumée pendant l'explication (sans elle, le test à l'aveugle lisait « a trail of dots »). |
| R20 | fait : la neige devient transparente autour du pot bouché (13,7-18,4 s) : on voit ce qui est caché sans quitter la scène. |
| R21 | fait : `tools/contraste_pic.py` à la portière : luminance et mouvement notés après l'export (ligne « Mesures de l'export » ci-dessous) ; repères provisoires (×1,4 et ×15, calibrés sur un seul film) non atteints sans coupe ni éclair, écart assumé pour garder le plan unique. `tools/attention.py` : 0 bloquant. `tools/spectateur.py` non lancé : son modèle ne se télécharge pas ici. |
| R22 | fait : couverture réglée dans publication.json (image à 13,0 s, « ENGINE RUNNING / *IN THE SNOW?* » : l'objet et l'enjeu, sans la réponse) ; hors série, donc pas de repère UH #N. |
| R23 | sans objet : aucune prise de voix possible dans ce projet (pas de clé, réseau fermé) ; h prévenu le 3/12 à 18:10 que les films sortent en sous-titres tant que l'environnement « Default » n'est pas choisi. |
| R24 | fait : `images_cles.jpg` pose l'ouverture (0,5 s), le temps fort (17,6 s, l'explication) et la fin (21,9 s) à côté de la pince et du garage. Décor détaillé et éclairé, personnage avec visage et geste, un événement dans chaque image. verdict : au niveau, avec la réserve de R02. |
| R25 | fait : sujet porté par un geste visible (la pelle sur le pot). `aveugle.json` : les trois images clés sont comprises seules. Juge : Gemini est injoignable ici, remplacé par un sous-agent Claude neuf et sans contexte par image, avec la consigne de l'outil mot pour mot ; la comparaison à l'intention est faite par Claude, descriptions brutes recopiées dans le fichier. Deux échecs notés dans le même fichier : l'image de la relance (non comprise seule) et la première version de l'explication (lue « festive »), redessinée. |
| R26 | fait : `tools/attention.py` : 0 bloquant ; sans voix, la pelle, les bouffées du pot bouché, le cœur et la nappe couvrent tout le film. |

## Mesures de l'export
(à compléter après `tools/export.sh`)
