# Contrôle : le passager arrière sans ceinture (en_ep96_backseat), v2 du 22/11

v1 (10:45) jugée par h de moins bonne qualité de dessin (« les détails dans les plans, les fonds du tableau de bord ») : la v1 avait sauté la planche côte à côte avec les gagnants. v2 = passe de détail sur les trois décors, timing et voix inchangés. Export : `exports/en_ep96_backseat/PassagerArriere_Instagram.mp4` (26,5 s).
Contrôle exigé par `tools/verrou_regles.py` (règles `editorial/regles_film.json`).

| Règle | Ce qu'elle demande | Statut et observation sur l'export |
|---|---|---|
| R01 | plans tirés de l'histoire | fait : le danger est derrière elle → rétroviseur (0-10,6 s) ; preuve → vue de côté serrée sur son dossier, seul angle qui montre lui, le dossier et elle (10,6-20 s) ; geste → retour au même rétroviseur (20-26,5 s) |
| R02 | dessin comparé à 2-3 gagnants | fait : `comparaison_gagnants.jpg` (pince, garage, volant v2, buée contre 0,5 / 8 / 14,6 / 24,8 s). Reste en dessous : sous le rétroviseur en gros plan (8 s, 24,8 s), le tiers bas est de la route sombre sans objet |
| R03 | lisible à 0,5 s, question ouverte | fait : à 0,5 s, question « Find what kills the driver. » + barre de 3 s en haut, rétroviseur à 87 % de la largeur, deux visages ; la réponse (ceinture pendue) est visible mais pas désignée ; rien d'important dans le cinquième bas |
| R04 | orange sur l'objet clé seulement | fait : sangle pendue orange de 6,1 s jusqu'au clic (25,2 s), mots clés « Him », « folds », « double », « click » ; fond nuit |
| R05 | deux textes au plus | fait : 0-3,5 s question seule (sous-titres coupés) ; ensuite sous-titre + au plus un repère (× 2.3 de 18,8 à 20 s) |
| R06 | chiffre sourcé | fait : voix « more than double », écran « × 2.3 odds » + « US fatal head-on crashes · Acad Emerg Med 2005 » (Mayrose 2005, PMID 15692133 ; Bose 2013 confirme) ; ×5 Lancet 2002 écarté (jugé exagéré, UMTRI) |
| R07 | aucune consigne d'envoi | fait : aucune phrase ni texte d'envoi, de partage ou d'abonnement |
| R08 | voix | fait : narratrice en « je » (Kore), tempo 1,0, coupes aux souffles ; répétition de fin de Gemini retirée |
| R09 | voyants réels, °C | fait : combiné à deux cadrans gradués, aiguille rouge, rapport D/P ; navigation sur téléphone type GPS réel ; aucune température dans ce film |
| R10 | animation adulte, objets en gros plan | fait : pas de mascotte ; gros plans rétroviseur, dossier et charnière d'acier ; sons métal/verre réels (Mixkit), pas de bruitage enfantin |
| R11 | regardé en mouvement | fait : planche 10 i/s autour des 4 coupes (`/tmp`, recopiée dans le fil) : A→B coupe franche sur « Him » (café → visage dans le miroir) ; B→C phares en face qui blanchissent puis vue de côté ; C→D image figée sans coupe ; D→E retour au rétroviseur garé. Fluidité en lecture continue : à vérifier par h |
| R12 | son mesuré, licences | fait : `tools/ecoute_mix.py` sur l'export : −14,3 LUFS, crête vraie −4,2 dBTP, 0 écrêtage ; fond −12,0 dB sous la voix en moyenne (cible ≈ −20) à cause des sons nets voulus sous la voix : trois tics de la barre (0-2 s), choc sous « Head-on crash » (10,9 s), coup dans le dossier sous « seat » (13,6 s), clic sous « click » (25,2 s) ; route et parking baissés de 10 dB, musique Vastness à −24 dB. Gardé, à l'oreille de h. Sons Mixkit (licence sans crédit lue le 12/11) |
| R13 | récompense finale | fait : 24-25,2 s il tire la sangle en travers, clic seul dans le silence du parking, l'orange s'éteint, moteur qui démarre : répond à la question du début sur le même objet |
| R14 | six étapes de la recette | fait : 1 sujet « la ceinture de celui de derrière te protège toi » (0-6 s) ; 2 moment : nuit, autoroute, 3 s pour trouver (0-3 s) ; 3 croyance « his body, his choice » (6,7-10 s) ; 4 preuve : choc, il frappe le dossier qui cède (10,7-16 s) + chiffre (18,8 s) ; 5 geste : rétroviseur avant de démarrer, clic (20-25,2 s) ; 6 peau : lampadaires qui balaient l'habitacle, orange sur une seule sangle, 26,5 s |
| R15 | montré avant programmation | fait : envoyé à h dans le fil le 22/11 ; aucun statut de publication créé |

Défauts connus : tiers bas vide sous le rétroviseur en gros plan (8 s, 24,8 s) ; au pliage du dossier (13,6-15,2 s) les deux corps se superposent, lisible mais chargé.
