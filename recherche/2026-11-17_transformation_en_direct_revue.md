# « Transformation en direct » : le frein noté, la recherche revue, une recette proposée

17/11/2026, fil « Améliorer la recette transformation en direct ». **Proposition, pas une règle en vigueur : h décide.**
Ne touche pas au test d'ouverture É/N en cours. Source revue : la recherche « Recette narrative des Reels : la
transformation en direct » collée par h dans le chat du projet le 17/11 à 17:58Z (16 Shorts « process », 5 traits).
Niveaux : **F** = mesuré ou lu ; **O** = observation sur peu de cas ; **H** = hypothèse, confiance chiffrée.

## 1. Le frein de parking électrique (en_ep67 v2) noté sur les 5 critères

Film relu à 2 i/s (export publié, branche `tmp/export-en_ep67_epbbrake`, 28,48 s). Stats API (F,
`mesures/stats_reels.csv`) : H+3,2 : 12 342 vues, 24 partages pour 8 976 comptes touchés (**2,7 ‰**), balayage 3 s 25 % ;
H+4,2 : 17 130 vues, 24 partages (1,7 ‰), 156 ♥, durée moyenne **14,6 s, soit 51 % regardé**, balayage 26,7 %. Au même âge,
la pince avait 0,9 ‰ de partages et 78 % regardé. (h a vu 35 partages vers 18:00Z dans l'app ; l'API en donnait 24 à 17:53Z.)

| Fenêtre | Image | Changement d'état ? |
|---|---|---|
| 0-3,5 s | Pédale au plancher (botte), compteur à 50 mph, feux de la voiture devant qui grossissent | oui : la pédale tombe, la distance fond |
| 3,5-8 s | Console de nuit, un reflet balaie, le bouton P reste éteint ; « There's a second brake. You touch it every day. » | faible : rien ne change jusqu'au bouton qui s'allume à 8,0 s |
| 8-11 s | Le bouton P ; encart « WHAT MOST EXPECT » : roues arrière bloquées, la voiture part en tête-à-queue | oui : la fausse croyance jouée |
| 11-15 s | Coupe de l'étrier : une étincelle suit le câble, l'étrier rougit « EMERGENCY BRAKING » | oui |
| 15-20 s | Page du manuel ; surlignage à 18 s | **non** : page fixe, l'autorité est dite |
| 20-24,3 s | Retour au plan du début : main gantée qui tient le bouton, 50 → 0 mph, les feux devant se rapprochent puis s'arrêtent | oui, fort : la jauge descend à vue |
| 24,3-28,5 s | Carton « PEDAL GONE? PULL. HOLD. » + « Now send this to someone who just started driving. » | **non** : 4,2 s après le résultat |

| Critère de la recherche | Frein | Détail |
|---|---|---|
| 1. Objet dans son état « avant » à 0 s | ✓ | pédale, compteur, feux devant, avec la menace déjà en cours |
| 2. Un changement d'état visible toutes les ~5 s | ◐ (4 fenêtres sur 6) | creux à 3,5-8 s et 15-20 s ; et la menace (voiture devant) **disparaît de 3,5 à 20 s** |
| 3. 3 à 5 micro-révélations | ✓ (4) | bouton caché qui s'allume ; tête-à-queue attendu ; étrier qui serre ; « only while you hold » |
| 4. Révélation finale dans les 15 derniers % | ✓ (limite) | 0 mph à 24,0-24,3 s = 84-85 % |
| 5. Fin < 2 s après | ✗ | 4,2 s de carton et de phrase d'envoi, écrite avant la règle du 17/11 16:30 |

**Lecture (O, confiance 55 %, sans la courbe de rétention)** : le point faible du frein, c'est sa rétention (51 % regardé
contre 78 % pour la pince), et elle tombe exactement là où il rate les critères : la page du manuel (15-20 s), la fin de
4,2 s, et 16 s sans voir la menace. La courbe de rétention dans l'app Instagram confirmerait ou démentirait ça : si elle
décroche à 15-20 s et après 24 s, la lecture tient ; si elle décroche avant 8 s, c'est l'ouverture.

**Ce que le frein fait bien et que la recherche ne mesure pas** :
- **L'enjeu est le corps du spectateur, tout de suite.** Pédale au plancher à 50 mph, une voiture devant : tout conducteur se
  sent concerné en une seconde. La recherche mesure la forme sur des sujets « satisfaisants » (tapis, rouille) ; aucun de
  ses 16 Shorts n'a de menace pour celui qui regarde, sauf les points de suture. Les partages précoces (2,7 ‰ à H+3, trois
  fois la pince au même âge) viennent probablement de là (O, n = 1).
- **Sa transformation est une menace qui avance puis recule** : la distance fond (0-3 s), puis le geste fait tomber la
  vitesse à 0 et la voiture devant s'arrête à temps. C'est la version de notre niche du « sale → propre » : l'état qui
  change est le danger, pas la propreté. Le garage (le CO envahit, la voiture sort) et la pince (le gaz, l'étincelle)
  marchaient pareil.
- **L'objet est chez lui.** « You touch it every day » : le spectateur peut vérifier dans sa voiture demain, et il pense à
  quelqu'un qui a ce bouton. C'est l'envie d'envoyer sans consigne, dès 4 s.
- **Le geste est la cause visible du résultat** (tenir le bouton → l'aiguille descend), avec un plan de retour qui reprend le
  cadre du début. La recherche le recommande ; le frein le fait déjà.
- Look adulte (nuit, matières, main gantée, étiquettes fines) et un sujet que presque personne ne connaît (R1).

## 2. Ce qu'on peut améliorer dans la recherche

Vérifié et complété (les points du coordinateur sont tous exacts) :

1. **Elle date d'avant les décisions de h du 17/11 après-midi.** Sa structure finit par « Send this to someone who… » et son
   script aussi : interdit depuis 16:30 (PR #348). Son temps 13-18 s utilise « ce que la plupart des gens font » : remplacé
   par la narratrice en « je » qui avoue (R3, 17:29). Ses durées (28-32 s, 65-80 mots) précèdent la recette à 24-27 s et
   55-72 mots. Son volant v2 fait 76 mots, 66 sans la phrase d'envoi : il rentre.
2. **Le script parle en formules** (« Pin out. Key turns. Engine on. »). h l'a rejeté sur le capot : personne ne parle comme
   ça, la voix parle à un ami. À réécrire en phrases parlées, par exemple « And there it goes. It starts. ».
3. **Le volant est un mauvais sujet pour tester une structure.** Elle lui donne elle-même 20 % de chances de dépasser 10 k :
   s'il rate, on ne saura pas si c'est le sujet ou la structure. Et « someone who still has a real key » reconnaît que le
   sujet ne parle pas à tout le monde (critère de h, 17:26). Il faut tester la structure sur des sujets qui passent déjà
   le filtre de la recette (R1, enjeu, parle à tout le monde).
4. **Le son contredit le mix de h.** Le découpage du volant met un son net dans 7 plans sur 9 (clac, grincement, claquement,
   grave sourd, craquement, démarreur…). La règle de h : une ambiance de fond, et des sons nets sur 2 ou 3 moments clés
   seulement.
5. **La jauge « de 0 à 7 sans unité »** reste un chiffre inventé, que l'adulte lit comme une fausse donnée. Couleur et
   épaisseur suffisent ; un chiffre seulement s'il est vrai (mph, °F, distance).
6. **La preuve est plus faible qu'annoncée.** n = 16 tiré parmi les plus vus (biais du survivant, déjà dit) ; 11 succès
   contre 5 contre-exemples, d'autres chaînes, du vrai film. Les traits ont été codés par quelqu'un qui connaissait les vues
   (codage pas à l'aveugle). Buell & Norton parlent d'attente devant un service, pas de vidéo, et d'un **vrai travail** :
   dans une animation Canvas, l'effort est dessiné, et rien ne dit que la « labor illusion » marche encore. À garder comme
   piste, pas comme raison.
7. **Le cas le plus proche est absent.** Le frein, publié 4 h avant la recherche, est notre meilleur départ depuis la pince et
   coche 3,5 critères sur 5 (§ 1). C'est le premier Reel à confronter, et il dit déjà où la recherche a raison (creux et
   fin longue = rétention basse) et ce qui lui manque (l'enjeu).
8. **La « réplique citable » doit venir d'un personnage.** Les commentaires les plus likés qu'elle relève citent des
   personnes (« Warm and dry »). Chez nous, ce personnage existe depuis 17:29 : la narratrice qui avoue. Sa phrase
   (« I yanked that wheel for ten minutes. ») est la candidate, plutôt qu'une personnification de la voiture.
9. **Elle part de la technique** (une coupe toutes les 5 s, 85 %). h demande l'inverse : l'effet ressenti d'abord (peur,
   soulagement, « je ne savais pas »), la technique ensuite. La règle doit se dire en ressenti (« la menace ne quitte
   jamais l'écran ») et se contrôler en technique.
10. **Le test proposé est confondu.** Comparer 4 Reels « transformation » aux 4 Reels récents mélange la structure, le sujet
    et la date (compte qui grandit). Mieux : alterner les deux formats par paires tirées au sort, comme le test d'ouverture ;
    et à 200 abonnés, les Reels d'essai d'Instagram permettront le même sujet en deux structures. Mettre les **partages ‰**
    à côté du % regardé : ce sont eux qui séparent nos trois succès des autres.
11. **L'autorité ne doit pas partir seulement dans la légende.** Retirer la phrase « Car manuals say… » est juste (c'est la
    fenêtre la plus plate du frein), mais l'adulte doit voir que c'est sourcé : une étiquette fine dans le plan
    (« KIA OWNER'S MANUAL »), 0 mot de voix.

## 3. La recette proposée : chaque règle remplace une ligne de `editorial/recette.md`

Une seule idée ajoutée : **une jauge de menace visible du début au résultat, que le geste fait redescendre**. Le reste
reprend des lignes existantes.

| # | Ligne actuelle remplacée | Nouvelle ligne proposée | D'où ça vient |
|---|---|---|---|
| T1 | § 1 « Un seul geste contre-intuitif règle le problème. Ni débat, ni mise en garde sans solution, ni curiosité sans enjeu. » | **Un seul geste contre-intuitif fait changer d'état un objet qu'on voit** : la menace avance, le geste la fait reculer jusqu'à l'état sûr. Pas d'objet qui change d'état (quiz, « attendre », « ne rien faire ») = sujet refusé. Ni débat ni curiosité sans enjeu. | recherche § 1 et § 4 (radiateur, quiz) ; frein, garage, pince |
| T2 | § 2, image 0-4 s : « L'objet du geste en gros plan, sous la main, le problème déjà en cours… » | L'objet en gros plan, sous une main qui agit, le problème déjà en cours, **et une jauge de menace vraie** (distance qui fond, aiguille, gaz qui monte, chaleur) **qui reste à l'écran, même en incrustation, jusqu'au résultat**. Ambiance dès 0,0 s, un son net si 0 s est un moment clé. Rien ne donne la réponse. | frein (la voiture devant disparaît 16 s) ; recherche règle 5 |
| T3 | § 2, temps 10-17 s « But + le danger caché » **et** 17-21 s « Une autorité en une ligne » | **10-20 s : « But » + deux changements d'état dans l'objet** : la fausse solution jouée (tête-à-queue attendu), puis le vrai mécanisme (l'étrier serre), chacun fermé par une image. L'autorité devient une étiquette fine dans le plan (« KIA OWNER'S MANUAL ») et la source va en légende ; 0 mot de voix. | frein 15-20 s = fenêtre la plus plate ; recherche § 3 |
| T4 | § 2, fin 2-3 s : « Carton centré de ≤ 5 mots qui répète le geste » | **Le résultat tombe après 82-88 % de la durée ; la vidéo finit 1,5 s au plus après**, carton de ≤ 5 mots posé sur l'image finale, pas un plan à part. La voix s'arrête sur le résultat. Aucune consigne d'envoi (inchangé). | frein : 4,2 s après le résultat ; recherche critères 4-5 |
| T5 | § 2, fixe : « un seul lieu, 5-6 plans » | Un seul lieu, **aucune fenêtre de 5 s sans changement d'état**. Contrôle son coupé sur la planche : chaque fenêtre se décrit par un verbe d'état (« tombe », « monte », « serre », « s'arrête ») ; une fenêtre sans verbe se refait. | recherche règle 2 ; à ajouter aux six questions de film-canvas, en remplaçant la question la moins utile |
| T6 | § 2, R3 « la croyance, avouée par la narratrice en « je » » | Inchangée, avec une précision : **sa phrase est la réplique citable** du Reel, une phrase de personne (« I yanked that wheel for ten minutes. »), jamais un slogan ni une formule nominale. | recherche § 1.3 et règle 4 ; h 17:03 et 17:29 |
| T7 | § 5 pitch : « Le danger caché, montré : … » | « **L'objet qui change d'état, sa jauge de menace et ses 3-4 états visibles** : … » | recherche § 4 |

**Écarté de la recherche** : 28-32 s et 65-80 mots (on garde 24-27 s, 55-72 mots) ; la phrase d'envoi ; les formules
nominales ; un son net par plan ; la jauge chiffrée sans unité ; la « labor illusion » comme argument ; le volant comme
sujet de test.

**Le frein noté avec cette recette** : T1 ✓, T2 ✗ (menace absente 3,5-20 s), T3 ✗ (manuel dit), T4 ✗ (4,2 s), T5 ✗ (deux
fenêtres sans verbe), T6 sans objet (pas de « je »). Il a fait le meilleur départ depuis la pince avec ces quatre défauts :
c'est l'argument pour (le sujet porte) et la marge à gagner (la rétention).

## 4. Comment le tester (décision de h)

- **Recommandé** : finir le test d'ouverture É/N (10 Reels). Ensuite, 4 Reels où T1-T7 s'appliquent, alternés avec 4 Reels de
  la recette actuelle, ordre tiré au sort par paire, sujets qui passent déjà R1 et « parle à tout le monde ». Mesures
  écrites d'avance : % regardé à H+24 et partages ‰ à H+24 ; signal si l'écart moyen dépasse 10 points de % regardé.
- **À 200 abonnés** (122 le 17/11) : un même sujet en deux structures via les Reels d'essai, ce qui retire le bruit du sujet.
- **Pronostic (H)** : T1-T7 font passer le % regardé de ~50 % à 60 % ou plus sur des sujets à fort enjeu (confiance 50 %).
  Ce qui la ferait baisser : la courbe du frein qui décroche avant 8 s (le problème serait l'ouverture, pas les creux).

## 5. Actions

1. h ouvre la courbe de rétention du frein dans l'app Instagram (Reel → Statistiques → Rétention) et l'envoie en capture :
   elle dit si les creux de 15-20 s et la fin longue coûtent ce que je pense.
2. h dit oui, non ou « à modifier » pour chaque ligne T1-T7. Rien n'entre dans `editorial/recette.md` avant.
3. Si oui : les lignes retenues entrent dans la recette et `en_vigueur.json` **après** le 10e Reel du test d'ouverture, et le
   pitch du premier Reel « transformation » passe par cerveau-editorial sur un sujet fort, pas le volant.
