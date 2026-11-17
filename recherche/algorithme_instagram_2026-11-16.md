# Comment Instagram pousse un Reel, et où on perd les gens (16/11/2026)

Demande de h (16/11 18:09 Bruxelles) : « on a pas assez recherché l'algorithme, comment il pousse les choses, et les grilles
de rétention ; l'effet psychologique est le plus important ». Fil « Comprendre comment Instagram pousse les Reels ».
Statut : sources classées par niveau ; nos chiffres = **observations** (cadre #121), aucune règle changée (gel, règle 13).

## En bref
1. Instagram fait passer chaque Reel par une **audition** auprès de quelques non-abonnés, puis relance si le Reel fait
   **mieux que prévu**. Ce qu'il mesure pendant l'audition : regarder, regarder jusqu'au bout, envoyer, aimer, commenter.
2. Chez nous, la mesure qui sépare le mieux les succès des flops est **le taux de balayage à 3 s** (part des vues
   quittées avant 3 s). L'API le relève toutes les heures depuis le 2/11 (`mesures/accroche_ig.csv`, 3 882 lignes).
   Jusqu'à aujourd'hui il n'était lu que par le panneau vue d'ensemble, pour le bloc A7-A9 (critère skip < 27 %) ; ni
   les bilans, ni le tableau épinglé, ni l'analyste ne l'affichaient, et l'en-tête des bilans disait qu'il n'existait pas.
3. Pour passer de ~10 k à > 30 k, il a fallu en plus des **envois** : nos 3 Reels > 30 k ont tous ≥ 4,8 ‰ de partages,
   les deux Reels à ~10 k s'arrêtent à 0,2-0,6 ‰.

## Correction de la prémisse
- **Les grilles de rétention n'ont pas été négligées** : il y en a eu trois en 48 h (grille approfondie, méthode 10 points,
  ingénierie de l'attention), remplacées le 16/11 par le règlement parce qu'elles venaient de 1 à 3 Reels et se
  contredisaient. Le règlement garde l'essentiel de la psychologie (règles 4-6 : objet à 0 s, question sans réponse,
  jamais sans question ouverte ; A7-A9 : débat et chute qui fait envoyer). Les refaire n'apporterait rien.
- **Ce qui s'est vraiment relâché, c'est la boucle de mesure.** Le seuil « balayage ≤ 25 % » de la grille du 15/11 est
  parti avec « aucun seuil en % » ; il n'est revenu aujourd'hui que comme critère de bilan du bloc A7-A9 (< 27 %),
  sans preuve qu'il prédise quoi que ce soit. On a jugé nos ouvertures à l'œil alors que la plateforme nous donne leur
  note chaque heure. Ce doc apporte la preuve sur 41 Reels et la courbe de rétention qui manque.

## Ce que l'algorithme récompense : sources classées

| Affirmation | Source | Niveau | Confiance |
|---|---|---|---|
| Pour les Reels, Instagram prédit la probabilité de **renvoyer, regarder jusqu'au bout, aimer**, et d'ouvrir la page audio | Mosseri, « Instagram Ranking Explained », 31/05/2023 | Officiel | Haute |
| Il prédit la probabilité d'aimer, commenter, **envoyer à un ami, regarder, regarder jusqu'au bout**, en fait un score par Reel et trie par score | Mosseri, série vidéo, 03/09/2026 (relais UNILAD, Bazzaal) | Officiel (relayé) | Haute |
| Les 3 signaux les plus importants : **temps regardé, j'aime ÷ portée, envois ÷ portée** ; les envois comptent plus pour les non-abonnés, les j'aime pour les abonnés | Mosseri, vidéo du 22/01/2025 (relais Social Media Today) | Officiel (relayé) | Haute |
| Un Reel d'un compte public est **montré à un petit lot de non-abonnés**, puis à un lot plus grand s'il fait **mieux que prévu** ; le test se répète | Instagram 30/04/2024 ; Mosseri 09/09/2026 | Officiel | Haute |
| La part des vues du jour qui va à des posts de **moins de 24 h** augmente : les premières heures décident | Mosseri 09/09/2026 (relais) | Officiel (relayé) | Moyenne-haute |
| **Originalité** jugée au niveau du compte sur environ un mois ; un compte qui republie surtout le contenu d'autrui n'est plus recommandé | Instagram 30/04/2024, Mosseri 30/04/2026 (PetaPixel) | Officiel (relayé) | Haute |
| Moins visibles : Reels **basse résolution, filigrane, muets, avec bordures, surtout du texte, déjà publiés sur Instagram** | Mosseri 31/05/2023 | Officiel | Haute |
| **Balayage** = part des vues quittées dans les 3 premières secondes ; courbe de rétention : « plus la ligne est plate, plus le public est engagé » | Instagram, 24/08/2025 ; doc API `reels_skip_rate` | Officiel | Haute |
| Regarder les **taux** (j'aime, envois, durée moyenne), pas les nombres bruts | Mosseri 25/09/2026 (relais) | Officiel (relayé) | Moyenne |
| **Reels d'essai** : montrés seulement à des non-abonnés, partagés aux abonnés à la main ou automatiquement s'ils marchent ; publiables par l'API (`trial_params`, `MANUAL` ou `SS_PERFORMANCE`) | Doc Graph API IG User Media ; Mosseri 25/09/2026 | Officiel | Haute |
| Reels d'essai réservés aux comptes pro **≥ 200 abonnés** | Planoly 23/10/2026 citant l'aide Instagram | Relais | Moyenne (≈ 65 %) : à vérifier dans l'appli |
| Le score final est une **somme pondérée** de probabilités, avec des termes négatifs (« voir moins ») ; les poids sont réglés en continu | Meta Engineering, Explore, 09/08/2023 | Étude d'ingénierie (Explore, pas Reels) | Moyenne |
| Les systèmes industriels corrigent le temps regardé par la **durée de la vidéo** (une vidéo longue ne gagne pas d'office) | Zhan et al., KDD 2022 (Kuaishou) | Étude sérieuse, autre plateforme | Moyenne pour Instagram |
| « Les envois pèsent 3 à 5 fois les j'aime » | Guides Buffer/Later, aucune source Meta | Folklore | Faible |
| « Viser 60 % de rétention à 3 s », « ouvrir en 1,7 s » | Blogs sans source | Folklore | Faible |
| « Les Reels > 90 s ne sont pas recommandés » | Règle de 2022, périmée (Reels à 3 min depuis 01/2025) | Folklore périmé | Faible |
| Heure magique de publication, 3-5 hashtags, « l'IA est pénalisée dans le classement » | Aucune source officielle | Folklore | Faible |

**Ce qu'on ne sait pas** : les poids exacts, ce que « mieux que prévu » compare (probablement ce que le modèle attendait de
ce Reel et de ce compte : interprétation, ≈ 50 %), et la taille des lots.

## Ce que nos chiffres disent (41 Reels IG âgés de plus de 15 h, relevé du 16/11 16:51 UTC)

| Balayage à 3 s (dernier relevé) | Reels | > 10 k vues | Médiane des vues |
|---|---|---|---|
| < 27 % | 7 | **4** (pince 154 k, fil 11 k, pare-brise 11 k, pédale 10 k) | 10 058 |
| 27-30 % | 10 | 1 (garage 78 k) | 2 870 |
| > 30 % | 24 | 1 (clé morte 34 k) | 2 089 |

- Corrélation de rang balayage ↔ vues : **−0,61** (n = 41) ; **−0,54** sur les seuls Reels Canvas (n = 15) ; **−0,51**
  avec le balayage relevé à H+3 (n = 17), donc lisible tôt. À titre de comparaison : partages ‰ ↔ vues +0,44 ; durée
  moyenne ↔ vues +0,50 ; le % regardé seul ne sépare pas (`motif_reels_percent`).
- Le taux de base est 6/41 (15 %). Sous 27 %, 4/7 ; au-dessus de 30 %, 1/24.
- **Contre-exemples** : clé morte (33 %) a percé par les envois (6,9 ‰) ; rétroviseur (76 % regardé, record) reste à
  2,2 k avec 38 % de balayage ; pression des pneus (25,9 %) reste à 2,2 k. Le balayage est un filtre d'entrée, pas une
  garantie.
- Le balayage **monte quand le Reel sort de son premier public** (essuie-glaces 25 % à H+3, 35 % à H+5) : comparer les
  Reels au même âge.
- Envois : pince, garage, clé morte = 5,0 / 4,8 / 6,9 ‰ ; pare-brise et pédale, passés à 10 k sans envois (0,2 / 0,6 ‰),
  se sont arrêtés là. Les partages montent pendant la diffusion (pince 0,9 ‰ à H+3, 4,9 ‰ à H+24) : ils ne peuvent pas
  expliquer l'audition, ils expliquent l'élargissement.

Confiance : relation balayage ↔ vues **≈ 70 %** qu'elle tienne sur les 10 prochains Reels (n petit, époques de style
mélangées, sens de causalité incertain). Ce qui la ferait tomber : 2 Reels sous 27 % à H+3 qui finissent sous 3 k.

## Ce que ça change pour nous
Modèle de travail en deux marches (hypothèse, ≈ 55 %) :
1. **Passer l'audition** (~1 500-2 500 touchés) : se joue sur les 3 premières secondes et le temps regardé. C'est là
   qu'est « l'effet psychologique » dont parle h : l'attente créée à 0 s (règles 4-5). Notre outil de mesure : le
   balayage à H+1 et H+3.
2. **Élargir au-delà de ~10 k** : se joue sur les envois (A7-A9, chute qui fait envoyer). Mesure : partages ‰ à H+24.

Conséquence pratique : une ouverture se juge sur son balayage, pas à l'œil ni par un juge IA. Et la courbe de rétention
dira si on perd aussi les gens au milieu (3-15 s), ce que ni l'API ni la durée moyenne ne montrent.

## Procédure : relever les courbes de rétention dans l'appli (h, ≈ 10 min, une fois)
L'API ne donne pas la courbe seconde par seconde ; l'appli l'affiche.
1. Sur le téléphone, Instagram, compte @underthehoodcars : ouvrir le Reel → **Voir les statistiques** → descendre jusqu'à
   la courbe **Rétention** (le taux de balayage est juste en dessous).
2. Une capture d'écran par Reel, courbe et axe du temps entiers (avec le repère « habituel » s'il s'affiche).
3. Les 10 Reels, dans cet ordre. Forts : pince (démarrage à la pince), garage, clé morte, pare-brise eau chaude, pédale
   dure. Faibles : rétroviseur, descente, âge des pneus, portière gelée (couvre aussi la demande du fil « Comprendre
   l'échec du Reel portière gelée »), file voisine (demain, à H+24).
4. Envoyer les 10 captures dans ce fil.

Ce que j'en fais : je lis chaque courbe aux secondes 1, 2, 3, 5, 8, 12, 16, 20 et fin, je la superpose à la timeline du
film (mots de la voix et changements de plan, `essais/<film>/timeline.json` ou `PREPRODUCTION.md`) et je marque chaque
chute de plus de 5 points en une seconde et chaque bosse (revisionnage). Livrable : une « carte des pertes » par Reel et
l'endroit où forts et faibles divergent (0-3 s, 3-8 s ou fin).
Comment savoir si ça marche : si les chutes tombent sur des moments identifiables (plan sans information neuve,
question fermée sans relance), on a un diagnostic actionnable ; si les courbes sont lisses après 3 s, seule l'ouverture
compte et on concentre tout sur elle (changements 3 et 4).
Ensuite : une capture par nouveau Reel à H+24, ajoutée à sa fiche d'expérience (30 s pour h).

## Premières courbes (16/11 18:23, 5 Reels envoyés par h)
Captures de l'appli numérisées par `tools/courbe_retention.py` (±2 points), calées sur les repères de la voix
(`essais/<film>/voix/reperes.json`). Captures et chiffres : `/mnt/project-files/recherche/retention_2026-11-16/`,
`mesures/retention/courbes_2026-11-16.json`. Ce sont 5 Reels moyens (2-11 k) : ils ne comparent pas forts et faibles.

| Reel (vues) | % restant à 3 s | à 12 s | fin de voix | Plus grosse fuite après 3 s |
|---|---|---|---|---|
| Pare-brise (11 k) | 84 (meilleur départ) | 48 | 34 | **−31 entre 3,6 et 9,6 s** : « why can it top $1,500? », « Boiling water stretches the outer glass. The frozen glass below holds still. » |
| Pédale dure (10,5 k) | 79 | 53 | 42 | **−21 entre 3,1 et 12,7 s** : « Behind it sits a big can. The engine sucks the air out… », « …behind a diaphragm… » |
| Statique pompe (4,2 k) | 75 | 51 | 37 | **−21 entre 2,1 et 5,8 s** : « But pump experts have never traced a single fire to one. » |
| Essuie-glaces (8 k) | 70 (pire départ) | 55 | 44 | −9 entre 2,8 et 5,5 s : « But overnight, that rubber froze to the glass. » |
| File voisine (2 k à H+2) | 74 | 56 | 37 | −12 entre 3,3 et 6,6 s : « In one study, student drivers watched real traffic. » |

Ce qu'on voit (observations) :
1. **Entre 3 et 12 s, on perd encore 15 à 36 points**, au rythme de 2 à 6 points par seconde. **Après 12 s, presque
   plus personne ne part** (0,3 à 1,4 point par seconde jusqu'à la fin de la voix) : qui passe 12 s regarde jusqu'au bout.
2. Aux mêmes secondes, la fuite dépend de ce que dit la voix. Entre 5 et 10 s : essuie-glaces perd 0,8 pt/s sur une
   tension (« The motor pulls anyway. The blade can't move… so something has to give »), file voisine 1-2 pt/s sur un
   fait surprenant (« Seventy percent said… It was actually slower »), pédale 3 pt/s et pare-brise 5-6 pt/s quand
   commence l'explication technique (bocal, membrane, verre extérieur). Statique perd 5,7 pt/s sur le démenti d'experts.
3. **Les meilleurs départs fuient le plus ensuite** : pare-brise garde 84 % à 3 s et n'en a plus que 48 % à 12 s.
4. Après la dernière phrase, le carton final coûte 5 à 11 points dans 4 films sur 5 (pas dans la pédale). Ces gens
   ne comptent pas comme « regardé jusqu'au bout », un des signaux cités par Mosseri.

Interprétation (≈ 55 %) : le spectateur reste tant qu'une tension est ouverte et part quand la voix commence à
**expliquer** avec des mots de mécanique. L'autre lecture possible : toute courbe baisse plus vite au début. Elle
n'explique pas les écarts de 1 à 6 aux mêmes secondes. Le règlement dit déjà « jamais sans question ouverte » (règle 6)
et « l'image montre, le mot nomme » (règle 8) : les courbes montrent qu'on ne les tient pas entre 3 et 12 s.

**Comparaison avec nos 3 forts (captures de h, 16/11 18:30)** : elle **dément en grande partie** l'interprétation ci-dessus.

| Reel (vues) | à 3 s | à 12 s | perte 3 → 12 s | fin de voix | partages ‰ |
|---|---|---|---|---|---|
| Pince (154 k) | 82 | 67 | **−15** | 55 | 5,0 |
| Garage (79 k) | 78 | 50 | −28 | ≈ 41 | 4,8 |
| Clé morte (35 k) | 71 | 48 | −23 | ≈ 36, puis −27 sur le carton | 6,9 |
| Les 5 moyens ci-dessus (2-11 k) | 70-84 | 48-56 | −15 à −36 | 34-44 | 0,2-1,5 |

- Le garage et la clé morte fuient entre 3 et 12 s autant que les moyens, et la clé morte perd même un quart de ses
  spectateurs sur sa fin. Leurs courbes sont ordinaires. **Ce qui les sépare, ce sont les envois** (4,8 et 6,9 ‰ contre
  0,2-1,5 ‰).
- Seule la pince a une courbe hors norme : elle ne perd que 15 points entre 3 et 12 s et garde 55 % jusqu'au bout. Son
  texte de 3 à 12 s énonce la croyance du spectateur (« Red, red, black… the last black clamp goes on the dead battery,
  right? ») avant le danger. C'est un seul cas.
- Les trois forts ont le même squelette court : « you », croyance énoncée (« …right? »), « But » + danger pour le corps
  ou la voiture, geste de papa (« Dad's trick »). Les trois ont été publiés avant le règlement du 16/11.

Révision : la fuite entre 3 et 12 s est une perte de temps regardé qu'on peut réduire à bas coût, mais **elle n'explique
pas nos succès** (≈ 30 % qu'elle soit une cause). Ce qui fait passer de 10 k à 35-150 k, sur nos chiffres, c'est le
taux d'envoi, ce qui conforte la priorité donnée aux accents A7-A9 (chute et question qui font envoyer) et le motif
« habitude qui coûte cher » (`motif_reels_percent`). Les courbes des 2 faibles ne sont plus nécessaires.

Hypothèse à écrire avant (#121), testable sur les 5 prochains Reels avec une capture à H+24 : « entre 3 et 12 s, une
phrase de tension, de vécu ou de fait surprenant perd moins de 1,5 point par seconde ; une phrase qui commence
l'explication technique en perd plus de 3 ». Ce qui la ferait tomber : 2 Reels qui mettent l'explication à 4-8 s et
perdent moins de 1,5 pt/s.

## Changements proposés (h décide ; aucun ne touche au règlement gelé)
1. **Afficher le balayage partout.** Fait dans cette PR pour `mesures/bilans_reels.md` (H+3, H+24, H+72, en-tête faux
   corrigé) ; le panneau vue d'ensemble l'affichait déjà pour A7-A9. À ajouter au tableau des Reels épinglé (une colonne « balayage 3 s »), si h veut.
2. **Relever les courbes** (procédure ci-dessus ; 5 faites le 16/11, restent pince, garage, clé morte, rétroviseur,
   descente ; les 3 forts reçus à 18:30 suffisent), puis une par Reel à H+24, numérisée par `tools/courbe_retention.py`.
3. **Hypothèse écrite avant (#121), sans règle** : « Sur les 5 prochains Reels du gel, un balayage < 27 % à H+3 (le seuil déjà choisi pour A7-A9) donne
   > 10 k à H+72 dans au moins 3 cas sur 4 ; un balayage ≥ 30 % ne passe 10 k que si les partages atteignent 4 ‰. »
   Et dans chaque pitch, Claude écrit son pronostic de balayage à H+3 : on saura si on sait juger une ouverture avant de
   publier. Bilan au H+72 du 10e Reel du gel, comme prévu.
4. **Reels d'essai dès 200 abonnés** (91 aujourd’hui, +25 depuis cette nuit) : publier le même film avec deux ouvertures
   différentes, chacune en essai auprès de non-abonnés, et garder celle qui balaie le moins. C'est le seul vrai test A/B
   d'ouverture qu'Instagram permet, et la tournée peut le faire par l'API (`trial_params`). Avant : h regarde si
   l'option « Essai » apparaît à la publication d'un Reel ; décider aussi si un essai compte dans les 3 Reels par jour.

## Sources
- Mosseri, Instagram Ranking Explained (31/05/2023) : https://about.instagram.com/blog/announcements/instagram-ranking-explained/
- Mosseri, signaux 2025 (vidéo du 22/01/2025, relais) : https://www.socialmediatoday.com/news/instagram-shares-algorithm-2025/738034/ ; post d'origine https://www.instagram.com/p/DFFyRp-pINJ/
- Mosseri, série de 4 vidéos (09/2026) : https://www.uniladtech.com/social-media/instagram-boss-explains-how-algorithm-works-getting-content-ranked-034410-20260903 ; https://www.bazzaal.com/blog/instagram-algorithm-2026-mosseri (liens vers les vidéos : https://www.instagram.com/p/Dc1CcoYgZD_/, https://www.instagram.com/p/DdENi2fP59I/, https://www.instagram.com/p/DdbYqrtPDzd/, https://www.instagram.com/p/DdrY25_gNvi/)
- Originalité et lots de non-abonnés (30/04/2024) : https://www.engadget.com/instagrams-algorithm-overhaul-will-reward-original-content-and-penalize-aggregators-130018977.html
- Originalité au niveau du compte (30/04/2026) : https://petapixel.com/2026/04/30/new-instagram-policies-target-reposted-content/
- Balayage et courbe de rétention (24/08/2025) : https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/
- API, métriques des Reels (`reels_skip_rate`, pas de courbe) : https://developers.facebook.com/docs/instagram-platform/reference/instagram-media/insights/
- API, Reels d'essai (`trial_params`) : https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media.md
- Reels d'essai, conditions : https://www.planoly.com/blog/how-to-post-a-trial-reel-on-instagram
- Meta Engineering, Explore (09/08/2023) : https://engineering.fb.com/2023/08/09/ml-applications/scaling-instagram-explore-recommendations-system/
- Zhan et al., Deconfounding Duration Bias in Watch-time Prediction, KDD 2022 (Kuaishou)
- Existant du projet : `grille_retention_approfondie_2026-11-15.md`, `ingenierie_attention_2026-11-15.md`, `motif_reels_percent_2026-11-16.md`, `editorial/reglement.md`
