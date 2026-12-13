# Contrôle · « le tête-à-queue rejoué dans la farine » (en_ep148_flourskid) · v3 du 13/12/2026

Fil fabricant : Produire trois Reels faits main captivants

Fait main (h 10/12 19:04 : trois Reels faits main, un seul filtre : le récit, le dessin, la voix et les sons servent ensemble ce sujet ; les règles R01-R31 ne sont plus que des alertes). Film 3 sur 3. Demande de h du 13/12 : 12:00 « dans le dernier reel tu as fait un effet temps arreté avec vraiment une belle idée que je ne t'avais pas dite , et c'est ca que je cherche » ; 12:38 « go tester avec un reel :) ».

Historique : ouverture de 8,5 s, script et deux images envoyés à h le 13/12 à 13:13 ; film v1 à 13:27, v2 à 13:38 (première image plus claire, vue du dessus resserrée de 27 à 29 s) ; h 13:38 « on peut essayer go publier mtn merci ». v3 à 13:59, après le juge séparé (0 grave sur la v2, deux passages peu clairs) : le doigt tape la route dès « road's », phares et calandre sur le capot pour reconnaître l'avant, la voiture tournée d'un côté puis de l'autre sur « Into what? », second écart et braquage plus francs.

- Film : `film.html` (32,2 s, 30 i/s, 1080×1920). La neige de la première image est de la farine : la voiture plantée dans la congère la nuit, phares et warnings sous les flocons, est la petite voiture du gamin sur la table de la cuisine. Un interrupteur claque, la lumière s'allume, la caméra remonte : le tamis, la route bordée de pépites de chocolat, le gamin au bout de la table. Le père rejoue le dérapage dans la farine (les traces de roues se creusent), ressaupoudre, recommence : l'arrière part à gauche, son doigt tape la route devant à gauche, les roues braquent, la voiture repart de l'autre côté puis se remet droite. Fin à hauteur de jouet, face au gamin qui tend la patte.
- Script : 95 mots, 7 répliques (`episodes/en_ep148_flourskid/script.json`). Hors repère de longueur (65 à 80 mots) et de durée (27 à 30 s) : alertes assumées.
- Voix : Kore, prise B du 13/12 (36,0 s brute), remontée à 32,2 s par `voix/montage.py`, sans accélération. Deux prises (A sur le script v1, B sur le script v2), une seule sur le texte final.
- Son : `son.py`, enregistrements Mixkit seulement (`episodes/en_ep148_flourskid/sons.json`), aucun son de synthèse, pas de musique. −14,2 LUFS, crête vraie −2,8 dBTP ; `tools/ecoute_mix.py` : 0 bloquant, 0 point à revoir.
- Sources : `sources.md` (notices Chevrolet, DMV du Rhode Island, North Dakota Vision Zero, AAA Northeast, lues le 13/12).
- Aperçus : `/mnt/project-files/videos/farine_derapage/Farine_v1.mp4` (SHA-256 c61f13aadac0…), `Farine_v2.mp4` (SHA-256 8368e8160377…), `Farine_v3.mp4` (v3, envoyée à h le 13/12 à 13:59).

Procédés : geste du quotidien qui rate, au « je », dès la première phrase ; révélation d'échelle (la scène de nuit est un jouet sur une table) ; un seul lieu, caméra qui voyage dedans ; l'erreur rejouée puis le bon geste, dans la même matière ; fin en retour (hauteur de jouet, le gamin).

## Limites connues
- Le film montre un arrière qui part (survirage). « Feet off the pedals » suit la notice Chevrolet et le DMV du Rhode Island ; la nuance de l'ABS (AAA) et le cas des roues avant (North Dakota) sont en description.
- « That second skid is the one that gets you » est la formule du père ; la notice dit « Always be ready for a second skid if it occurs. »
- Aucun juge séparé des images ni de la voix (mode fait main). Le film est jugé par un fil séparé avant la sortie (`verdict_film.json`).
- Juge séparé (fil « Juger le texte et la planche des phares ternis », 13/12 13:45, `/mnt/project-files/relectures/en_ep148/juge_film_v2.json`) : sur la v2, aucun défaut grave, geste conforme aux sources, R02 et R29 au niveau ; six mineurs, dont deux de compréhension (13,5 à 18 s et 18 à 21,5 s) repris dans la v3.
- Dessin : les pattes du père restent sommaires ; le braquage des roues avant reste petit à l'image.
- Le film ne porte pas le repère de série dessiné.
- Claude n'entend pas le mix : l'oreille de h juge la voix et les sons.
