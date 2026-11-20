# La recette des Reels, écrite en fonctions (version du 20/11/2026, en attente de l'accord de h)

> **Comment lire cette page** (h 19/11 15:45-15:49Z : « toi tu copies des formules, moi je parle en FONCTIONS » ;
> « chaque Reel doit avoir son niveau de flexibilité »). Chaque ligne dit **ce qu'un moment du film doit faire au
> spectateur**. Les tournures citées sont des exemples parmi d'autres. Un Reel prend les fonctions dont sa situation a
> besoin, avec la tournure qui lui va (la même que le Reel d'avant si elle sert). Ce n'est pas une liste à cocher :
> une fonction se juge par son effet, et chacune a un moyen de vérification (§ 6).
>
> **Un adulte doit être pris pour un adulte** (h 17/11 11:20) : ton, formulation, image.
>
> **Ce qui ne bouge pas** (hors écriture) : pitch accepté par h avant tout dessin ; pronostic de h avant publication ;
> sources primaires ; droits ; feu vert écrit de h ; jugement à H+24, jamais avant ; trois Reels par jour au plus.
> Ancienne version (cinq temps R1-R5 / T1-T7 du 17/11, avec ses données) : `archive/recette_2026-11-17.md`.
> Gabarit second frein levé (h 19/11 15:49Z) ; ancienne forme et méthode pince en pause (h 19/11 18:15Z, « focus sur les
> nouveaux »). Ce qui reste ouvert entre l'ancienne forme et la nouvelle (P, ceinture) est écrit en variantes au § 5 et
> se tranche aux H+24 du 20/11.

## 1. Le sujet : ce qu'il doit faire au spectateur (c'est lui qui décide le plus)
| Fonction | Ce que ça veut dire | Comment on le vérifie |
|---|---|---|
| **Il se trompe sans le savoir** (R1, h 17/11) | Un adulte qui conduit depuis dix ans fait ou croit l'inverse, parce que ça marche tous les jours. La réponse ne se devine ni par le bon sens ni à l'image. | Si on connaît la réponse au bout de 2 s, le sujet est refusé. Pas un message de prévention connu (texto, alcool, voyant rouge). |
| **Ça lui coûte, tout de suite** | Corps, panne sur place, centaines de $. L'enjeu vient en plus de l'erreur, jamais à la place. | Le pitch nomme le coût en une ligne. |
| **Ça se joue dans ses mains, dans un objet qu'on voit** (T1) | Un geste fait changer d'état un objet visible : la menace avance, le geste la fait reculer. | Pas d'objet qui change d'état (quiz, « attendre », « ne rien faire ») = refusé. |
| **Ça le concerne où qu'il conduise** (porte UNIVERSEL, h 18/11) | Ni loi, ni code de la route, ni marque, ni convention d'un seul pays. De saison quand le sujet s'y prête, sans que la météo choisisse le sujet. | Porte du moteur à sujets ; `tools/meteo_public.py` pour la condition de sortie. |
| **On peut le prouver** | Une source primaire le dit (manuel du constructeur, NHTSA, CDC). | Lien et citation dans le pitch. |
| Indice fort, pas une porte | Un sujet qui a déjà percé ailleurs (≥ 100 k chez un autre compte) a une demande prouvée. Un ancien sujet raté chez nous peut se refaire dans une autre forme (volant v2 : ×31 sur le même sujet ; P : test en cours). | Récolteur `tools/outliers_ig.py`. |

## 2. Le film : les fonctions, dans l'ordre où le spectateur les vit
Chaque fonction a des exemples **qui ne sont pas des modèles**. Les durées indiquées sont des repères tirés de nos
courbes, à juger sur chaque Reel.

### F0. L'image dit tout, sans le son, dès 0,3 s
- **Ce que ça fait** : le spectateur comprend l'objet et ce qui lui arrive avant d'avoir entendu un mot, donc avant de
  décider de rester.
- **Ce qu'on montre** : l'objet du geste et **son état** : le problème déjà en cours (pince ouverte au-dessus de la
  borne, levier bloqué sur P, porte qui monte sur un pot qui fume) **ou l'état d'après** (la voiture sauvée, la barre à
  zéro), puis retiré pour ouvrir la question. Un vrai son à 0,0 s si 0 s est un moment clé.
- **L'image avant la voix** : rien n'est dit qui ne soit déjà dessiné, l'image arrive 0,25 à 1,2 s avant le mot qui la
  nomme (@danishmoosaa ; nos fins de phrase qui décrivent une image encore absente).
- **D'où ça vient** : pince (0 s), @robin_linkerpro (objet promis étiqueté et lisible muet dès 0,3 s : 102 k et 359 k ;
  ses remakes à image décorative : 1,2 k et 4,5 k), carrousel @personalbrandlaunch (les gagnants montrent l'état d'après
  avant la méthode), Jenny Hoyos (« on mute and still know what it's about »), Galloway (« treat your intro like a
  thumbnail »).
- **Le texte dit la voix** : entre 0 et 3 s, tout texte visible dit exactement les mots prononcés à cet instant, et rien
  d'autre (pas de titre fixe au-dessus de sous-titres différents : deux lectures en même temps font décrocher ;
  remakes @robin_linkerpro, `../recherche/reel_DeUiqn1gO29/`).
- **Ce qui la casse** : un décor sans l'objet, un visage de mascotte, une image qui donne la réponse (étiquette NEVER
  OPEN sur le bouchon), une image qui n'arrive qu'après la phrase.

### F1. Le spectateur entre dans la situation et penche d'un côté (0-3 s)
- **Ce que ça fait** : il se reconnaît et prend position dans sa tête ; le retournement aura quelque chose à renverser.
- **Façons de faire pencher** (Kallaway, quatre familles, plus la nôtre) : une **preuve** ou un chiffre (« A GM manual
  warns: your car may need a push, just to get out of Park. ») ; une **douleur reconnue** (le claquement du matin) ;
  un **bénéfice** (« Your key fob just died? Don't call a tow truck yet. ») ; une **surprise** (« There's a second brake.
  You touch it every day. ») ; **sa croyance posée puis validée** (« Ever jump-started a car? Think about where your last
  clamp went. », « …right? ») ; **la narratrice qui avoue l'avoir fait** (R3 : « I slept like that on every road trip
  for years. »).
- **R2 reste** : une énigme ou un gain, **jamais une faute prêtée** au spectateur (« your hand goes for the cap »), ni un
  ordre, ni un quiz scolaire, ni une question débat (« Should you…? »).

### F2. Le retournement, visible (au plus tard vers 4-5 s)
- **Ce que ça fait** : la position qu'il vient de prendre tombe ; il doit rester pour comprendre pourquoi.
- **À l'image** : la croyance éclate au moment du mot (@danishmoosaa : les croyances qui se brisent sur « but » ; notre
  T3 : la fausse solution jouée puis le vrai mécanisme).
- **Tournures possibles** : but, actually, turns out, instead, except… ou aucune, si l'image contredit seule.

### F3. Des questions en chaîne : une attente précise toujours ouverte, jusqu'à ~70 % du film
- **Ce que ça fait** : à chaque instant, le spectateur a une question précise en tête et sait que la réponse arrive.
  Une phrase qui ferme une question ouvre la suivante ; la solution arrive **pendant qu'une question est encore
  ouverte**, jamais après qu'elles sont toutes refermées (défaut trouvé sur P et sur la ceinture le 20/11 : le
  spectateur part dans le trou avant le geste). C'est notre plus
  grosse perte : **−20 à −34 points entre 3 et 10 s** sur 7 courbes ; la pince, seule à tenir sa question jusqu'à 74 %,
  garde 68 % à 10 s et 55 % à la fin (`../recherche/2026-11-19_fonctions_corps_fin_reel.md`).
- **Formes possibles** : une question sur un souvenir du spectateur ; une jauge de menace vraie qui doit bouger (T2 :
  distance qui fond, aiguille, chiffre seulement s'il est vrai) ; une liste annoncée en flou (« GM'S ORDER: 3 MOVES ») ;
  un compte à rebours ; l'état d'après montré à 0 s puis retiré.
- **Ce qui la casse** : la réponse donnée avant 10 s ; une promesse vague (« here's a trick ») ; un trou de plus de 5 s
  sans question ouverte ; une question qui s'entend sans se voir à l'image.

### F4. Le corps : chaque phrase change la situation
- **Ce que ça fait** : la phrase suivante est causée par la précédente ou la contredit, jamais « et puis ». Chaque
  marche monte l'enjeu (pince : croyance → hydrogène → étincelle → explosion → geste).
- **Repères** : deux à quatre marches ; le mécanisme montré **dans l'objet** (coupe) ; deux détails au plus (Hoyos :
  au-delà, le spectateur oublie le début) ; l'autorité **visible** (étiquette fine « KIA OWNER'S MANUAL » ou dite, voir
  § 5) ; aucune fenêtre de 5 s sans changement d'état (T5), sauf un creux bref qui prépare le pic.
- **Le pic se voit** : la révélation change le cadre (lumière, mouvement) contre un creux plus calme
  (`tools/contraste_pic.py`).

### F5. Une relance, si le film dépasse ~20 s
- **Ce que ça fait** : quand l'attention baisse au milieu, une phrase ou une image confirme que ce qui précède valait
  le coup et promet plus. Kallaway : toutes les 20-30 s en format court.
- **Exemples** : « And some mornings it won't let go at all » ; « but that's not even the worst part » ; le retour de
  l'image de 0 s.

### F6. Le geste, et son résultat qu'on voit tout de suite
- **Ce que ça fait** : la tension se relâche sur une action que le spectateur peut refaire demain.
- **Repères** : UN geste, dit simplement, comme un mécanicien le dirait (R4) ; une main gantée le fait ; le résultat
  se voit dans la seconde (le moteur part, la barre tombe à zéro) ; le résultat tombe vers 75-88 % de la durée (T4).
  Papa : apparition ponctuelle, au plus un Reel sur trois, jamais le sujet ni l'accroche.

### F7. Une fin qui paie la promesse, puis coupe
- **Ce que ça fait** : on se souvient d'un film par son pic et sa fin ; une seconde morte fait partir les gens avant
  la boucle (nos fins perdent 8 à 31 points ; Hoyos : une seconde coupée, rétention 83 → 88 %).
- **Repères** : la dernière phrase s'écrit en premier : celle qu'on répéterait à quelqu'un, qui peut renvoyer au
  début pour la boucle ; carton court qui redit le geste, posé sur l'image finale ; la vidéo finit vite après (≤ 1,5 s
  après le résultat, ou après la demande de fin si on en garde une, § 5).
- **Ce qui la casse** : une métaphore, « Be honest: do you…? », une queue d'explications.

### F8. L'envie d'envoyer
- **Ce que ça fait** : dès 3 s, le spectateur pense à quelqu'un qui fait exactement ça (rendre service, avoir raison,
  chambrer). Le pitch nomme cette personne.
- **La dire ou non** : variante du § 5.

## 3. La voix, le rythme, l'image et le son
- **Une voix qui parle à un ami** (h 17/11) : pas de slogan ni de phrase nominale ; ton d'adulte.
- **Un rythme vivant** : des phrases de longueurs variées (les nôtres faisaient 5 à 7 mots, presque toutes pareilles ;
  Kallaway : 15 en moyenne, avec de gros écarts) ; aucun blanc qui laisse partir le pouce. Le niveau de silence se juge
  à l'oreille : P avait 4,9 % de silence, nos anciens Reels 19-22 % comme @danishmoosaa, Kallaway 1,6 %.
- **L'objet est le héros** (R5) : matières réelles, la lumière vient de l'objet, gants de mécanicien, étiquettes
  fines ; ni pastilles arrondies, ni rose ou turquoise bonbon ; orange seulement sur le mot clé.
- **Le son** (h 17/11) : une ambiance de fond qui porte le film (Vastness ≈ −20 dB sous la voix) et des sons nets,
  réels, sur 2-3 moments clés seulement ; jamais un bruitage par geste.
- **Quelque chose bouge à chaque seconde** : un plan presque immobile laisse partir le pouce (nos films : 41-69 % de
  secondes presque immobiles, contre 21 % chez Kallaway ; volant v2, le plus calme, a pourtant fait 73 k : à juger, pas
  à cocher).

## 4. Le pitch : une ligne par fonction (h l'accepte ou le tue)
```
Sujet et pourquoi un adulte expérimenté se trompe : …          Ce que ça lui coûte : …
F0 Image à 0,3 s, muette (objet + son état, ou état d'après) et son réel : …
F1 Comment il penche (preuve / douleur / bénéfice / surprise / croyance validée), et la phrase choisie : …
F2 Le retournement, à l'image : …
F3 Les questions en chaîne (une par phrase), et où la dernière se résout (% de la durée) : …
F4 Les marches du corps (2-4) et le mécanisme montré : …        F5 Relance (si > 20 s) : …
F6 Le geste (UN) et le résultat qu'on voit : …
F7 La dernière phrase (écrite en premier) : …                   F8 À qui il pense à 3 s, et pourquoi : …
Durée, fin, autorité, sous-titres : variantes choisies au § 5 : …
Sources primaires ; doublon vérifié ; condition de sortie : …
```

## 5. Variantes à trancher aux H+24 du 20/11
P avant le frein à main (nouvelle forme, H+24 à 18:17 Bruxelles) et la ceinture v3 (H+24 à 20:28 Bruxelles) contre
l'ancienne forme (volant v2 : 73,5 k à H+22,8, 22,5 s). Seuils de P écrits avant : **≥ 15,5 k = la forme fixe le niveau ;
< 6,2 k = non**. Données à 07:55 : P 2 905 vues à H+11,6 (ouverture faible : ~68 % à 3 s, corps plat ensuite) ;
ceinture v3 5 544 à H+9,5, 24,3 s regardées sur 39 s.

| Point | A, ancienne forme (17/11) | B, nouvelle forme (P, ceinture) | Ce qui tranche |
|---|---|---|---|
| Durée | 22-28 s, ~55-75 mots | 36-45 s, ~115-150 mots, mécanisme plus développé | P et ceinture contre leurs seuils ; temps regardé en secondes, pas seulement en % |
| Fin | rien de demandé : la voix s'arrête sur le geste ou son résultat (h 17/11 16:30) | envoi + abonnement dits et montrés (feuille de partage, bouton Follow) ; GUIDE seulement à tester (sources contraires : Kallaway pour, Scott contre, Galloway sans lien engagement-vues) | partages ‰ et abonnés gagnés à H+24 |
| Autorité | étiquette fine dans le plan, source en légende | dite dans la voix (« A GM manual warns… ») | abandon à 3 s quand elle ouvre le film (P) |
| Sous-titres | tiers bas | tiers haut, 2-4 mots | aucun test propre : garder l'un ou l'autre selon l'image |
| Image | nuit, objet isolé, fond sombre | jour, décor, couleur, médaillon sur le geste | à lire avec prudence : volant v2 (nuit) a battu les deux pour l'instant |

Si P ≥ 15,5 k : B devient le réglage par défaut, A reste possible quand la situation du Reel le demande. Si P < 6,2 k
et la ceinture sous la médiane (≈ 3,7 k) : A redevient le défaut, et B garde seulement ce qui a tenu dans les courbes
(F3, F5, F7). Entre les deux : un 2e sujet refait en B. Dans tous les cas, les fonctions des § 1-3 restent.

## 6. Comment on vérifie chaque fonction (une règle sans contrôle n'est pas appliquée)
h, 20/11 : « Il faut le connaître mais surtout que ce soit bien appliqué. » Chaque contrôle se fait **sur l'export**,
avec la seconde notée, au niveau « bien fait » (comparé au même point dans la pince), pas seulement « présent ». Un
« non » se corrige avant l'envoi à h ou s'écrit avec sa raison.
| Fonction | Contrôle |
|---|---|
| Sujet (R1, coût, universel) | porte du moteur à sujets (`tools/moteur_sujets.py`) ; note de h sur le pitch |
| F0 | planche à 0,3 s **son coupé** : un inconnu dit-il l'objet et ce qui lui arrive ? `tools/spectateur.py` (planche 0-3 s avec les mots entendus sous chaque image : texte = voix, image avant le mot) ; skill `film-canvas` phase 4, point 10.1 |
| F1-F2 | portes du moteur à scripts (`tools/moteur_scripts.py`, compréhension en 2 s) ; aucune faute prêtée |
| F3 | **questions en chaîne** (skill `film-canvas` phase 4, point 10.3) : phrase par phrase, la question ouverte à sa fin ; aucun trou de plus de 5 s, la question se voit à l'image, le geste arrive question ouverte ; courbe IG à H+24 : perte entre 3 et 10 s (repère pince : −14 points) |
| F4 | fenêtres de 5 s décrites par un verbe d'état, son coupé ; `tools/contraste_pic.py` pour le pic |
| F7 | dernière seconde de la courbe à H+24 ; durée entre le résultat et la fin |
| Son | `tools/ecoute_mix.py` ; l'oreille de h tranche |
| Export | les six questions de la skill `film-canvas` (phase 4, point 10) |
