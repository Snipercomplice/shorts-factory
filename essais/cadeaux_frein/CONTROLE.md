# Contrôle · « les cadeaux sur la banquette » (en_ep147_giftsbrake) · v3 du 13/12/2026

Fil fabricant : Produire trois Reels faits main captivants

Fait main (h 10/12 19:04 : trois Reels faits main, un seul filtre : le récit, le dessin, la voix et les sons servent ensemble ce sujet ; les règles R01-R31 ne sont plus que des alertes). Film 2 sur 3. Demande de h du 12/12 09:05 : « trouve un sujet hyper fort parlant et fais une œuvre d'art stppp » (le sapin n'est pas un modèle à recopier).

Historique : sujet, script, image d'ouverture, image d'arrivée et ouverture de 5,8 s envoyés à h le 12/12 à 09:32 ; h 09:44 « Vas-y pour voir ». Film v1 envoyé à 10:23 ; h 17:11 « Good il manque un tt petit peu de compréhensibilité sinon j'adore la manière dont c'est expliqué !!! ». v2 envoyée à 17:30 (scène du calcul refaite) ; h 13/12 10:44 « Ok publie ». v3 du 13/12 : le dernier plan corrigé après le juge séparé (coffre chargé bas, sous un filet), dit à h à 10:52 avant la sortie.

- Film : `film.html` (32,7 s, 30 i/s, 1080×1920). Le temps s'arrête à l'instant du coup de frein : l'habitacle vu de la plage arrière, toit vitré, les cadeaux, les clémentines, l'écharpe et la boîte de cake en l'air. Caméra en vraie perspective (objets en volume, flou de profondeur, mise au point qui passe d'un plan à l'autre). Six temps calés sur les mots : le tableau arrêté et l'avancée jusqu'à l'oreille → retour arrière sur la pile de la plage arrière, le frein, l'écharpe, les clémentines sur le bonnet → la boîte de cake suivie de près, arrêtée à un pouce de l'oreille (« 1 in ») → le calcul : tout remonte, trois étiquettes (¼ lb, 6 lb, 8 lb) qui se retournent en « × 20 » (5, 120, 160 lb), source à l'image → la boîte, « 2 lb × 20 », « 40 lb » → dehors : le coffre chargé bas sous la ligne du dossier, un filet par-dessus, les clémentines dans leur filet, la boîte de cake calée ; le hayon, la voiture qui repart, le chat.
- Script : 81 mots, aucune phrase sans verbe (`episodes/en_ep147_giftsbrake/script.json`). Hors repère de longueur (65 à 80 mots) d'un mot, et de durée (27 à 30 s) : alertes assumées.
- Voix : Kore, prise A du 12/12 (36,9 s brute), remontée à 32,7 s par `voix/montage.py`, sans accélération. Une seule prise.
- Son : `son.py`, enregistrements Mixkit seulement (`episodes/en_ep147_giftsbrake/sons.json`), aucun son de synthèse, pas de musique. −14,1 LUFS, crête vraie −2,9 dBTP ; `tools/ecoute_mix.py` : 0 bloquant, 0 point à revoir.
- Sources : `sources.md` (notice SEAT Alhambra, lue le 12/12).
- Aperçus : `/mnt/project-files/videos/cadeaux_frein/Cadeaux_v2.mp4` (SHA-256 ba668e4fddeb0522…, vue par h), `Cadeaux_v3.mp4` (dernier plan corrigé).

Procédés : geste du quotidien qui rate, au « je », dès la première phrase ; temps arrêté (l'instant du freinage devient le décor) ; un seul lieu, caméra qui voyage dedans ; le chiffre porté par un objet de la scène (étiquettes-cadeaux) ; source à l'écran ; fin en retour (le chat de la première phrase).

## Limites connues
- Le « 20 fois son poids » vaut pour un choc frontal à 50 km/h (notice SEAT Alhambra), pas pour un freinage : le script sépare les deux (« And that was only braking. »). C'est l'ordre de grandeur de la notice, pas une mesure.
- Les poids des étiquettes sont des illustrations ; la légende le dit.
- Aucun juge séparé des images ni de la voix (mode fait main). Le film est jugé par un fil séparé avant la sortie (`verdict_film.json`).
- Juge séparé (fil « Juger le texte et la planche des phares ternis », 13/12 10:48, `/mnt/project-files/relectures/en_ep147/juge_film_v2.json`) : un défaut grave sur la v2, le coffre du dernier plan chargé en vrac jusqu'aux appuie-têtes, sans sangle ni filet, alors que la même page de la notice SEAT dit « Loose luggage and other objects in the luggage compartment can cause serious injuries » et « always use appropriate retaining cords ». Corrigé dans la v3 : tout sous la ligne du dossier, les plus gros contre le dossier, filet de coffre, clémentines dans leur filet. Mineurs repris : source agrandie et remontée hors de la zone couverte par Instagram, « 1 in » agrandi, dernier sous-titre hors de la plaque. Mineurs laissés : étiquettes de poids loin de leurs objets, ouverture chargée, le chat du hook rattrapé à la fin.
- h n'a pas dit à quel moment de la v1 la compréhension manquait : la v2 corrige la scène du calcul, sur une hypothèse de Claude.
- Le film ne porte pas le repère de série dessiné.
- Claude n'entend pas le mix : l'oreille de h juge la voix et les sons.
