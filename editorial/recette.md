# La recette des Reels : dix règles (en vigueur à l'accord de h, proposée le 23/11/2026)

Demande de h (23/11 16:35 Bruxelles) : « il faut de vrais bons reels, on a recueilli assez de données, on passe à la recette ».
Elle remplace la chaîne en six étapes du 21/11 (`archive/recette_2026-11-21.md`), dont elle garde l'ordre et retire tout
ce qui n'a ni preuve dans nos chiffres ni décision de h. Une règle nouvelle en remplace une, ou n'entre pas.
Réalisation : skill `film-canvas` ; verrou d'export : `regles_film.json` (inchangé).

## La phrase
**Le spectateur reconnaît en une seconde un moment de voiture qu'il a vécu ou redoute ; il parie sur la bonne réponse ;
l'objet lui montre sous ses yeux qu'il avait tort ; un geste règle tout ; on coupe.**

## Ce que disent nos chiffres (IG, vues max, 72 Reels, relevé du 23/11)
Six Reels au-dessus de 30 k : pince 158 k, garage 103 k, volant bloqué v2 79 k, clé morte 64 k, buée 55 k, second frein 36 k.
Tous les six : un moment que presque tout conducteur a vécu ou redoute (batterie à plat, clé morte, volant bloqué, buée,
frein qui lâche, voiture qui chauffe), un réflexe faux ou une sortie cachée, un geste qu'on peut refaire sur sa voiture.
Ce n'est pas un geste « de chaque semaine » : clé morte (17 ‰ de partages, notre record), pince et volant bloqué arrivent
quelques fois par an. Le critère qui tient est **reconnu et redouté**, pas fréquent.
Limite : beaucoup de flops ont la même structure (portière gelée 3,8 k, enlisé 2,9 k) ; 4 des 6 gagnants datent des 14-16/11.
Ces règles sont nécessaires, pas suffisantes ; neuf sur dix ont une preuve chez nous ou une décision de h, la règle 8 (musique) est un essai. Base : 2 Reels sur 72 au-dessus de 100 k, soit 3 %.

## Les dix règles
| # | Règle | Preuve | Contrôle |
|---|---|---|---|
| 1 | **Sujet, trois oui** : (a) la majorité des conducteurs a vécu ou redoute ce moment, reconnu en 1 s ; (b) son réflexe est faux, ou la sortie est cachée ; (c) il peut le vérifier sur sa voiture aujourd'hui. Un non = le sujet ne vise pas 100 k, il ne part pas | 6/6 Reels > 30 k ; (c) suit les partages : clé morte 17 ‰, garage 8,7 ‰, passager arrière 5,9 ‰ (médiane 1 ‰) | pitch, h |
| 2 | **Source primaire lue avant le pitch** (loi, manuel, organisme public, étude) ; un cas rare n'est pas présenté comme la règle | décision de h (exactitude) | R06 |
| 3 | **Geste visible** : une main, un bouton, un objet ; jamais un mécanisme invisible qu'il faut schématiser | siège passager v1-v2 abandonnés (h 22/11) | R25 |
| 4 | **À 0 s, un objet en gros plan, éclairé dans une scène sombre** ; aucun titre écrit à 0 s | codage aveugle : gros plan 10/31 > 10 k contre 1/39 sans ; nuit éclairée par l'objet 9/34 contre 2/36 ; titre à 0 s 3/37 contre 8/33 | R03 |
| 5 | **Pari dans les 3 premières secondes**, réponse intuitive fausse, corrigée par l'objet dans la seconde qui suit ; orange interdit sur la réponse pendant le pari. La question est posée par l'image (deux éléments qui convergent vers un point au centre ; la main s'arrête 0,4-0,6 s avant le geste) plus que par le texte | passager arrière (fond trouvé, h 23/11) ; recherche du 23/11 (PR #601) | R14 |
| 6 | **Croyance en « je »** : la narratrice avoue l'erreur, personne ne prête une faute au spectateur ; elle peut nommer ce que le spectateur vient de faire (chercher, parier), jamais une faute ; jamais « check your manual » à l'écran ; aucune consigne d'envoi | décisions de h (17, 20, 23/11) | R08 |
| 7 | **Preuve en deux changements d'état, lisible son coupé, puis le geste et son résultat, et coupe en moins de 1,5 s** ; chaque image clé seule dit qui, quoi, où en 1 s (test sans texte des 3 images avant montage) ; la révélation se fait dans le cadre de l'attente (gel, pièce cachée tracée en orange dans l'objet même), pas par une coupe vers un schéma neuf ; la question de l'ouverture se ferme au geste et pas avant | siège passager (h 22/11) ; volant v2 79 k contre v1 2,4 k, même sujet ; pince, garage, buée | R14, test des 3 images |
| 8 | **Une musique pour laquelle on reste** (h 23/11 16:40-16:41 : « une chose qu'on n'exploite absolument pas, la musique » ; « il y a des musiques où tu restes juste parce qu'elle est là ») : (a) test seul : 5 s de la piste sans image, est-ce que je reste ? Une accroche mélodique audible dès 0 s, pas une nappe de fond ; (b) choisie pour CE Reel, plus la même piste sur tous les films ; (c) le son en quatre temps : montée, quasi-silence pendant toute l'attente (voix comprise), coup brillant à la réponse, clics calés sur les gestes ; puis résolution au geste et arrêt avec la coupe. Repères mesurés (non bloquants, à juger sur les 8 Reels) : écart p95−p10 ≥ 30 dB, ≥ 2 s sous −40 dB avant la réponse, +20 dB en 0,25 s à la réponse (rétro 23 dB, passager 25, point mort 8 : sous le repère) ; (d) signature de série : le même motif de 1-2 s sous le logo UH #N ; (e) source : bibliothèque musicale d'Instagram par l'API (voir plus bas) ou Mixkit / CC0, jamais CC BY | **aucune dans nos chiffres** : seule règle en essai, jugée sur les 8 Reels (une seule piste, Vastness ≈ −20 dB, depuis des semaines : rien à comparer) | R15, `ecoute_mix.py` |
| 9 | **Peau** : voix Gemini en style vide (Kore ou Callirrhoe) ; l'orange suit la chaîne cause → effet ; humour = l'image contredit calmement la narratrice, après le fait ; 2 textes au plus, aucun avant la réponse sauf le logo UH #N, puis mot à mot ; ambiance + 2-3 sons nets (Mixkit) ; animation vivante : question de direction artistique en cours d'analyse (h 23/11 17:52 : « ce n'est pas le rebond qui manque, c'est la direction artistique qui rend vivante l'animation pendant la création »), pas de formule de mouvement ici | test aveugle de h 23/11 ; Boucheix 2013 ; décisions de h | R08, R15 |
| 10 | **Un tout, jugé par son maillon le plus faible** (h 23/11 16:41 : « si il y a des bonnes choses mais une chose qui déconne, la vision globale du reel est ternie ») : avant de montrer le film, nommer la pire des cinq couches (image, voix, musique, texte, rythme) et la relever ; on ne fait pas la moyenne des bons points. Rien ne se saute : 3 images clés au niveau final à côté de 2-3 gagnants de formes différentes avant d'animer ; relecteur séparé (fil neuf), qui nomme lui aussi le maillon faible ; partition à la seconde (image, voix, musique, texte) dans CONTROLE.md, vérifiée sur l'export ; h voit le film ; 2 films en fabrication au plus | régression du 21-22/11 ; décisions de h 22-23/11 ; précisions des règles 5-10 : crayon/aiguille 485 k et tutoriel « animation looks cheap » (`../recherche/reel_DeTlbu_tH5Y/analyse.md`, PR #604, confiance 40-60 %) | verrou export, RELECTURE.md (« Maillon le plus faible : … ») |

## Musique d'Instagram : possible en automatique, avec un changement d'outil
- **Doc Meta lue le 23/11** (Instagram Audio API, developers.facebook.com/documentation/instagram-platform/content-publishing/audio-api) : `GET /ig_audio?audio_type=music` cherche dans la musique « authorized for third party use » ; sans mot-clé, elle rend **les sons tendance**. On l'accroche à la publication : `audio_configuration={"audio_id", "audio_volume", "video_volume"}` dans `POST /{ig-user-id}/media`. La sélection peut différer de l'appli ; pas d'aperçu avant publication.
- **Obstacle** : elle marche avec l'« Instagram API with Facebook Login » ou « Unified Login », **pas** avec l'« Instagram API with Instagram Login » qu'utilise `tools/instagram_publish.py` (graph.instagram.com). Il faut publier IG par graph.facebook.com avec le jeton de la Page reliée (comme `tools/facebook_publish.py`) : un outil à modifier et à essayer sur un Reel, pas une décision éditoriale.
- **Conséquence** : la musique d'Instagram vit sur Instagram seulement ; le fichier garde voix et sons, Facebook et YouTube reçoivent la version Mixkit. Licence : celle de Meta pour ses plateformes, rien à créditer.
- Effet d'un son tendance sur la distribution : affirmé partout, mesuré nulle part de façon fiable à notre connaissance (confiance 50 %). Un essai le dira : 4 Reels avec un son de la bibliothèque, 4 avec Mixkit, à H+24.

## Ce qui sort (archivé, `archive/recette_2026-11-21.md`)
- Note « sujet fort / moyen » qui laissait passer un sujet moyen bien raconté : remplacée par la règle 1 (trois oui). Un sujet moyen ne vise pas 100 k.
- Repère de 65-80 mots, 27-30 s : la durée suit l'histoire.
- Tableau « où sont passés les ingrédients » et lecture Kallaway : déjà contenus dans les règles 5, 7, 8.
- « Seconde révélation » (essai d'un Reel, h 21/11) : sort de la recette, reprise seulement si un sujet porte naturellement deux faits.

## Essai encore en cours, hors recette
Série « WHAT YOUR CAR HIDES #N » (h 22/11, 8 Reels, logo UH + #N, mesuré en abonnés pour 1 000 vues) : règles dans
`archive/recette_2026-11-21.md`, section « la série », et `tools/repere_serie.mjs`.

## Mesure
Les 8 prochains Reels faits avec ces dix règles. Confirme : 3 sur 8 au-dessus de 10 k à H+24 et au moins un au-dessus de
30 k. Réfute : 1 ou moins au-dessus de 10 k. Pronostic de Claude, calibré (mes pronostics étaient 3 à 4 fois trop hauts) :
P(un Reel du lot > 100 k) ≈ 5 % chacun, P(> 10 k) ≈ 25 % chacun. Ce qui me ferait remonter : deux Reels du lot > 30 k.
