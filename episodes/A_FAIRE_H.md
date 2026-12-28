# Ce qui attend h

Lu par le panneau « vue d'ensemble » (`mods/vue-ensemble`) : une puce = une action de h, la plus urgente en haut, 6 au plus.
Chaque fil ajoute la sienne quand il attend h et l'enlève dès que c'est fait (sur main, comme `statut.json`).

- Instagram bloque l'accès de l'app depuis le 28/12 01:16 Bruxelles (« You cannot access the app till you log in to www.instagram.com and follow the instructions given ») : te connecter sur instagram.com (ordinateur) avec @underthehood1.cars et suivre ce qu'il demande ; sans ça, plus de stats IG ni de publication IG (routine du 28/12)
- Se connecter à www.instagram.com avec le compte de la page et suivre la consigne affichée : l'API refuse l'accès depuis le 28/12 00:16Z, rien ne peut sortir sur Instagram avant (à faire avant la puce du jeton)
- Recopier le jeton Instagram du Mac dans GitHub (secret INSTAGRAM_TOKEN_JSON, docs/publication_cloud.md) : celui de GitHub expire le 29/12
- Instagram : 3 Reels illisibles par l'API (« n'existe pas ») : canette (ép. 118, depuis 6/12 12:21Z), manteau sous le harnais et siège trop près du volant (ép. 124 et 125, depuis 7/12 ~22:20 Bruxelles). Regarder dans l'application s'ils sont encore en ligne et si Instagram a envoyé une notification (retrait, restriction) ; dire ce que tu vois (routine du 8/12)
- Reel « point mort : N ou D ? » (devine d'abord, sans voix, `videos/point_mort/PointMort_Instagram.mp4`, couverture prête, relu sans défaut grave) : dire « go » avec une heure (proposé mar. 24/11 18 h Bruxelles) ; rien n'est programmé ; fil « Essai Devine d'abord »
- Reels d'essai (montrés d'abord à des non-abonnés) : à ta prochaine publication dans l'appli, regarder si l'option « Reel d'essai » apparaît, et dire si un essai compte dans les 3 Reels/jour ; fil « Vérifier le conseil sur Reels consécutifs et couverture »
- Reel ABS « la pédale qui grogne » (`videos/abs/ABS_Instagram.mp4`, 30,1 s, prêt le 20/11) : répondre à la carte du fil (le garder pour tester les relances, le mettre de côté, ou refaire l'ouverture) ; rien ne sort sans ton pronostic et ton feu vert écrits ; fil « Produire des Reels dans la forme de la buée »
- Reel 1 du gabarit « second frein » (air recyclé, publié 18/11 vers 22:35 Bruxelles) : écrire ton pronostic (< 3 k, 3-10 k, > 10 k à H+24) avant de voir les chiffres ; fil « Reproduire la recette du second frein »
- Ligne T4 de la recette à trancher : « résultat à 82-88 % » et « fin ≤ 1,5 s après » ne tiennent pas ensemble sur 25 s (le radiateur a gardé la fin courte : résultat à 85-91 %) ; fil « Produire le Reel 4 second radiateur »
- Reel « capot qui fume » (en ligne 17/11 22:47 Bruxelles) : écrire ton pronostic (< 3 k, 3-10 k, > 10 k à H+24) avant de voir les chiffres (fil « Produire le Reel capot qui fume »)
- Reel « siège couché » (publié 17/11 19:02) : écrire ton pronostic (< 3 k, 3-10 k, > 10 k à H+24) avant de voir les chiffres. Reel « galette » v2 (publié 17/11 23:10) : pronostic aussi, avant les chiffres (fil « Pitcher le prochain Reel du test »)
- Reel frein de secours : envoyer la capture de la courbe de rétention (Reel → Statistiques), pour vérifier le décrochage vers 15-20 s (fil « Améliorer la recette transformation en direct »)
- Mini-guide « comment GUIDE » : 1) refaire l'essai depuis un compte qui n'a encore rien reçu (commentaire GUIDE → réponse « Check your DMs » + message privé → GO → texte + PDF) ; 2) liker les commentaires GUIDE à la main (impossible par l'API) (fil « Décortiquer le Reel Instagram envoyé »)
- Reel « portière gelée » (2 k vues) : envoyer les 3 captures IG du Reel (résumé, « ce qui influe » avec le taux d'abandon, courbe de rétention), comme pour la pince, pour trancher le diagnostic (fil « Comprendre l'échec du Reel portière gelée »)
- Reel « flèche de la jauge » (14/11, `videos/jauge/Jauge_voix_v1.mp4`) : écouter et dire « GO » pour le créneau 15/11 13 h Paris (fil « Produire le prochain Reel auto en automatique »)
- Jasmin (12/11) : film de 17,6 s prêt avec la bande-son B (`videos/jasmin/final/Jasmin_Instagram.mp4`, fiche `PUBLICATION.md`, fichiers du projet) : donner ou non le feu vert de publication et le créneau (fil jasmin)
- Vidéo longue FR ép. 1 monoxyde, version corrigée pour la rétention (14:19, 1440p) : la regarder (`videos/fr_long_01_monoxyde/fr_long_01_monoxyde_v2_retention.mp4` dans les fichiers du projet), écouter surtout les phrases recollées (0:43, 1:08, 3:13, 5:05, 5:13, 10:18, 14:11) et dire « ok vidéo » ou ce qui cloche (fil « Appliquer la rétention à la chaîne FR longue »)
- Vidéo longue FR : créer la chaîne YouTube française (nom au choix, par ex. « Le Vrai Prix des choses ») puis donner son @ (fil « Préparer une vidéo longue de 15-20 min »)
- Clé Gemini en payant (fin des 429 du juge) : AI Studio → projet de la clé → Set up billing → Prepay 10 $ → plafond du projet 15 $/mois, puis dire « fait » (fil « Analyser le doc et la chaîne techhacks_ai »)
- YouTube bloqué jusqu'au 28/11 (quota gratuit Upload-Post épuisé) : choisir Basic 24 $/mois sur app.upload-post.com, ou mettre chaque Short en ligne à la main dans Studio
- Audit YouTube (publier sans Upload-Post) : créer le client OAuth « Application de bureau » avec Claude dans Chrome, puis taper nom et adresse et appuyer sur Envoyer (fil « Faire valider l'API YouTube par Google »)
- Stats Facebook : refaire le jeton de Page avec read_insights en plus (Explorateur de l'API Graph), puis `python3 tools/facebook_publish.py --jeton` dans ~/shorts-voix-test/tournee
- Répondre « ok #30 » (partage + fin « send it to someone »), fil « Rendre les épisodes partageables »
- Verdict sur l'hologramme ép. 6 v3 (remplacer l'ép. 6 partout si ok)
- Retirer les lignes « 3D car model » et « Road background » des descriptions de l'ép. 9 (YouTube Studio, Instagram) ; garder la ligne musique (licence)
- 19/11 · Ceinture : regarder les deux versions côte à côte (`/mnt/project-files/videos/ceinture_enfant/Ceinture_cote_a_cote_son_*.mp4`) et dire laquelle sort, ou quoi changer ; pronostic avant publication — fil « Produire la ceinture en mode siège enfant »
- Passager arrière (sortie 22/11 18:44 Bruxelles) : écrire ton pronostic (vues H+24, partages ‰) avant H+3 si tu veux qu'il compte
