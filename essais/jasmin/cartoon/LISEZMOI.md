# Jasmin, séquence muette en animation 2D originale (11/11/2026)

Demande de h du 11/11 : arrêter les médias réels, réaliser un dessin animé 2D original avec le Canvas et les outils de
rendu du dépôt. Première preuve : une séquence muette de 8 s où une action est animée par déformation vectorielle
contrôlée, avec poses clés, trajectoires et mouvements secondaires montrables. Rien n'est publié.

## L'histoire (lisible sans son ni texte)

Un papillon de nuit donne un coup de tête à un bouton de jasmin endormi : rien. Il repart déçu. La nuit tombe, la tige
se redresse, il se retourne. Le bouton s'écrase, frémit, puis s'ouvre pétale par pétale ; la bouffée fait culbuter le
papillon, qui revient ravi dans le parfum pendant que d'autres fleurs s'ouvrent au loin.

## Fichiers

| Fichier | Rôle |
|---|---|
| `scene.html` | Scène autonome (`window.draw(t)`, `window.DUR = 8`). Tout est dessiné en vectoriel, sans image ni police. `const DEBUG = true` trace les trajectoires. |

```bash
node tools/rendu_html.mjs essais/jasmin/cartoon/scene.html build/jasmin/cartoon/jasmin_cartoon_muet.mp4     # 78 s de rendu
node tools/rendu_html.mjs scene_debug.html x.mp4 --frames 0.6,1.62,1.76,1.98,3.3,4.3,4.6,5.25,5.42,5.78,6.6,7.6 --out images/   # poses clés (copie avec DEBUG = true)
```

Sorties : `/mnt/project-files/videos/jasmin/cartoon/` (`jasmin_cartoon_muet.mp4`, `planche_poses.png`).

## Où sont les principes d'animation dans le code

- **Poses clés et trajectoires** : tableau `K` (temps, position, interpolation, flèche de l'arc). Aucun trajet en ligne droite.
- **Anticipation, action, conséquence, repos** : recul du papillon avant le coup (1,62 s) ; écrasement du bouton avant
  l'éclosion (5,0 à 5,3 s) ; ressorts amortis `spr` / `sprc` après chaque choc.
- **Déformation** : `petal()` déforme une courbe de Bézier par pétale ; l'ouverture `o` et l'enroulement de la pointe
  `cu` sont décalés (la pointe suit en retard) et dépassent avant de se poser (`back`). Pétales décalés de 0,085 s.
- **Cause et effet** : coup de tête → oscillation du bouton ; nuit → redressement ; éclosion → bouffée (`burst`) → culbute.
- **Jeu d'acteur** : yeux (regard vers la fleur, surprise, paupières, joie), antennes, fréquence des ailes.
- **Animation secondaire** : feuilles de la tige et feuillage qui réagissent, lucioles, étoiles, volutes.
- **Caméra** : couches en parallaxe, poussée avant l'éclosion, secousse à l'impact, recul final (`cam`).

## Limites dites à h

Timing contrôlé sur images fixes, pas en lecture continue. Fleur stylisée de profil (11 pétales), pas un sambac fidèle.
Le parfum en volutes est une convention graphique. Ouverture du jasmin d'Arabie au crépuscule : à revérifier sur une
source avant tout texte ou voix.

## Suite du 11/11 : direction artistique avant rendu (`scene2.html`)

h (11:56 Paris) : le moteur marche, il manque le réalisateur. Méthode en trois étages pour toute l'usine : direction
créative (émotion, mécanisme du hook, question, payoff, raison de partager), direction artistique (cadre d'ouverture et
cadre final montrés AVANT tout rendu, avec la preuve que la scène peut les relier), puis exécution Canvas.

- Fiche jasmin : hook = conflit comique (le papillon cogne le bouton dès 0,3 s) ; question = pourquoi la fleur ne
  réagit-elle pas ; payoff = elle s'ouvre quand il a renoncé, tout le jardin suit, il finit en silhouette devant la lune.
- `scene2.html` (17 s) : UN décor dessiné en vue large (ciel, arbres, sol et chemin, massifs à trois profondeurs, premier
  plan), où la caméra zoome (×2,3 → ×1). Trois curseurs continus : lumière (`night`), pétales (`flower`), recul
  (`camState`). Arrière-plan dessiné hors écran puis flouté selon le zoom. La vague d'éclosion part de la fleur héroïne
  (`f.tw`). État : monde, palette, caméra et fleur posés ; jeu du papillon de 6 à 17 s à affiner ; aucune vidéo rendue.
- Cadres : `node tools/rendu_html.mjs essais/jasmin/cartoon/scene2.html x.mp4 --frames 0.36,1.5,4.7,6.6,12.4,16.7 --out images/`
  Sorties : `/mnt/project-files/videos/jasmin/cartoon/` (`cadres_ouverture_final.png`, `cadre_ouverture.png`, `cadre_final.png`).
- Réserves dites à h : tiers haut du cadre d'ouverture vide, aplats moins peints que les références, bouton banal,
  chemin lu comme un ruisseau.

## Film muet de 17 s (11/11, feu vert de h à 12:10 Paris)

h valide la direction (jardin nocturne, bleu profond, jasmins blancs, lune, papillon) mais refuse l'argument « un seul
décor où la caméra zoome » : le décor doit vivre, pas seulement changer de taille. Deux conditions ajoutées : un hook
physiquement lisible dès 0,3 s, et un payoff qui ne soit pas un dézoom. Contraste à préserver : petite scène presque
ridicule au départ, jardin magnifique à la fin.

Ce que `scene2.html` fait maintenant :

- **Hook** : deux coups de tête (0,33 et 1,10 s) ; le bouton plie, vibre, s'écrase et renvoie le papillon, qui finit
  sonné (yeux en spirale, étoiles) pendant que le bouton ronfle toujours (`zzz`).
- **Révélation** (9,6 → 15 s) : deux nuages voilent la lune puis s'écartent (`part`) ; la lumière gagne les plans du
  plus proche au plus lointain (`LIT`, couleurs « nuit sombre → nuit éclairée » de `P()`) ; les fleurs de chaque massif
  s'ouvrent l'une après l'autre, côté lune d'abord (`f.tw`) ; rayons de lune ; brise qui couche les feuillages à des
  vitesses différentes selon la profondeur (`sway`, `gust`) ; caméra en deux temps avec glissement latéral ; l'arbre du
  premier plan fleurit en dernier ; le papillon regarde à gauche, à droite, puis monte en silhouette devant la lune.
- **Matière** : nuages flous préparés une fois, lune texturée, deux rangs d'arbres avec brume, pas japonais, feuillages
  en trois tons (ombre, demi-ton, liseré de lune), lavande, grain de papier en `soft-light`, arrière-plan flouté selon
  le zoom.

```bash
node tools/rendu_html.mjs essais/jasmin/cartoon/scene2.html build/jasmin/cartoon/jasmin_conte_17s_muet.mp4   # 510 images, 9 min environ
```

Sortie : `/mnt/project-files/videos/jasmin/cartoon/jasmin_conte_17s_muet.mp4`. Ni voix ni musique à ce stade : h juge
d'abord le mouvement et le rythme en lecture continue.

## Film en cinq plans montés (`film.html`, brief de réalisation de h du 11/11 17:33)

h après le film de 17 s : progrès technique, pas encore l'émotion. Personnages trop petits au hook, une seule
composition regardée de plus en plus loin, éclosion sans mise en scène, final = recul de caméra. Consigne : penser en
plans et en compositions, monter par coupes franches. `film.html` remplace donc `scene2.html` : `draw(t)` aiguille vers
`shot1` … `shot5` selon `window.SHOTS = [0, 2.6, 4.6, 8.6, 11.6, 17]`. Chaque plan a son décor, son échelle, son cadre.

| Plan | Temps | Cadre | Ce qui s'y joue |
|---|---|---|---|
| 1 | 0 à 2,6 s | gros plan, bouton et papillon occupent l'image | deux coups de tête, le bouton plie et revient, papillon sonné, le bouton ronfle toujours |
| 2 | 2,6 à 4,6 s | papillon en amorce au premier plan, bouton derrière lui | il renonce et sort vers nous ; dans son dos le bouton se redresse et frémit ; le jour tombe pendant l'action |
| 3 | 4,6 à 8,6 s | plan rapproché de la fleur, lune floue derrière | frémissement, tassement, pétales en spirale un à un (base, puis largeur, puis pointe, avec dépassement), premières volutes de parfum |
| 4 | 8,6 à 11,6 s | contrechamp : la fleur en amorce à gauche, le papillon, la profondeur | il revient, ébahi ; une 2e, une 3e, une 4e fleur s'éveillent de plus en plus loin ; son regard les suit ; élan et départ |
| 5 | 11,6 à 17 s | plan d'ensemble composé : arche de jasmin, chemin de pierres, lune dans l'arche, feuillages sombres en cadre | les bouquets s'ouvrent par profondeur au passage du papillon, l'arche fleurit des pieds à la clef, le voile quitte la lune, silhouette ailes étalées devant la lune, immobile |

Raccords : 1→2 dans le mouvement (il recule, on le retrouve de dos) ; 2→3 sur le frémissement du bouton (on coupe
plus près de ce qui vient de bouger) ; 3→4 champ-contrechamp (la fleur ouverte reste en amorce) ; 4→5 sur le regard
et l'élan vers le fond (on coupe sur ce qu'il part voir).

Dessin : `hero()` = un seul modèle de jasmin du bouton torsadé à la fleur ouverte (huit pétales inégaux, vue de trois
quarts) ; `moth()` de profil pour le jeu, `mothSil()` ailes étalées pour l'ombre chinoise ; `closeBG()` masses floues
des plans rapprochés ; `mass()` massif éclairé du côté de la lune ; `soft()` rend en quart de taille puis agrandit
(flou de fond bon marché) ; `finish()` grain de papier et vignette.

```bash
node tools/rendu_html.mjs essais/jasmin/cartoon/film.html x.mp4 --frames 0.34,6.25,16.7 --out build/jasmin/cartoon/abc   # cadres A, B, C
node tools/rendu_html.mjs essais/jasmin/cartoon/film.html build/jasmin/cartoon/animatic.mp4                              # 510 images, 9 min environ
```

Sorties : `/mnt/project-files/videos/jasmin/cartoon/planche_ABC.png`, `cadre_A.png`, `cadre_B.png`, `cadre_C.png`,
`jasmin_animatic_5plans.mp4`. Présentés à h pour validation de la direction visuelle avant le rendu définitif.

### Corrections après l'animatic (retour de h du 11/11 18:11)

h valide la direction générale et les cinq compositions, pas encore le film. Corrigé dans `film.html` :

- **Le jasmin** redessiné d'après des descriptions botaniques de *Jasminum sambac* ([botanybrisbane.com](https://www.botanybrisbane.com/plants/oleaceae/jasminum-sambac/), PROSEA) :
  calice à lobes linéaires, tube de corolle court, sept lobes oblongs à bout arrondi et inégaux, une rangée intérieure
  de trois lobes plus dressés, étamines cachées dans le tube (gorge jaune-vert discrète), bouton teinté de rose.
- **L'éclosion** : `bloomE` (montée douce, dépassement de 6 %, stabilisation) ; chaque pétale part 0,17 s après le
  précédent, sa largeur et son bout suivent avec 0,24 s de retard, la rangée intérieure s'ouvre en dernier ; chaque
  pétale qui se libère fait vibrer la fleur (`kick`). Le plan passe de 4 s à 3,4 s.
- **Le hook** : `bud1()`, `contact1()`, `mothAt1()` calculent le point du flanc du bouton et y collent la tête du
  papillon pendant le contact ; le bouton s'écrase, la tige plie (`bend1`), puis tout rebondit.
- **Le plan 2** : le papillon sort du champ vers nous et devient flou ; la caméra s'approche du bouton, qui se redresse
  avec un dépassement, frissonne et décolle un premier pétale.
- **Le plan 4** : trois fleurs complètes (`hero`) s'ouvrent l'une après l'autre au lieu de petites étoiles.
- **Le final** : trois bouquets (`BQ1`, `BQ2`, `BQ3`, fonction `bouquet`) s'éveillent au passage du papillon ; arche en
  tiges fines enroulées avec feuilles par paires et trous ; lune plus petite et moins lumineuse ; le plan dure 4,8 s.
- **Durée totale** : 15,4 s (`window.SHOTS = [0, 2.6, 4.6, 8.0, 10.6, 15.4]`).
- **Matière des plans rapprochés** : `drawStem` (tige effilée, ombre et reflet), `stemLeaf` (base sombre, reflet,
  nervures irrégulières), feuilles floues dans `closeBG`.

### Correction narrative (retour de h du 11/11 21:08)

Le film ne montrait pas le lien de cause : le papillon arrive trop tôt, le jasmin s'ouvre au crépuscule. Corrigé :

- **Le papillon a une intention** : `moth()` reçoit une trompe (`ps.tongue`, cible `ps.tx`/`ps.ty` en coordonnées du
  monde, enroulée au repos). Au plan 1, il la tend vers la pointe du bouton fermé, tapote, n'obtient rien ; un « ? »
  dessiné apparaît ; alors seulement il cogne.
- **Plan 1 de plein jour** (`dayBG`) : ciel bleu, soleil en disque avec rayons, feuillage éclairé côté soleil, taches de
  lumière, ombres portées du papillon et du bouton (`castShadow`, filtre `blur brightness(0)`).
- **Plan 2 = le coucher du soleil** : le soleil descend derrière une ligne d'arbres ; la couleur du ciel suit sa hauteur
  (or, rose, violet, bleu nuit) ; les ombres des massifs s'allongent ; le papillon part dans le couchant en silhouette ;
  quand le soleil a disparu, le bouton tremble seul pour la première fois, se redresse et décolle un pétale.
- **Plan 3** raccorde au crépuscule par un voile violet-rose qui s'efface pendant l'éclosion (dessiné APRÈS l'appel
  `soft()` de la lune, qui recouvre tout ce qui a été peint avant lui).
- Durée : 16,4 s, `window.SHOTS = [0, 2.9, 5.4, 8.6, 11.6, 16.4]`. Le plan 4 (retour apaisé, nectar bu) reste à faire.

Épreuve : `node tools/rendu_html.mjs essais/jasmin/cartoon/film.html epreuve.mp4 --to 8.6` (258 images).

### Feu vert du plan 4 (retour de h du 11/11 23:43)

h valide le principe jour → coucher → éclosion. Intégré à l'assemblage :

- **P1** (3,9 s) en fin d'après-midi (ciel bleu qui dore, soleil plus bas, lumière chaude) ; la trompe tapote deux fois
  la pointe, puis pousse (le bouton s'écrase un peu, le papillon force, yeux plissés), se replie d'un coup ; il boude ;
  ensuite seulement les deux coups de tête. Le « ? » est supprimé : c'est le visage qui porte l'information.
- **P2** (3 s) : bouton agrandi (S 380) au premier plan, papillon qui s'affaisse puis part, plus petit ; soleil couché
  vers 2 s ; frémissement avec doubles arcs de vibration.
- **P3** (3,1 s) : crépuscule violet persistant, pas de lune (elle arrive au plan 5).
- **P4** (3,5 s) : il revient vers la fleur ouverte, sa trompe entre dans la gorge (`THR`), il boit les yeux fermés,
  petites étincelles de contentement ; une fleur s'ouvre au fond, il se retourne, les suit des yeux, prend son élan et file.
- Film : 17,7 s, `window.SHOTS = [0, 3.9, 6.9, 10.0, 13.5, 17.7]`.

### Géographie de scène (retour de h du 12/11 00:32)

Les cinq plans ressemblaient à cinq illustrations séparées. Désormais un seul jardin, `garden(st)`, en coordonnées du
monde (celles du plan 2 au repos) : soleil à l'ouest derrière la ligne d'arbres, trois massifs, arche lointaine et
son chemin, notre bouton en `BUD`. Chaque plan est une vue de ce lieu, `view(V)` avec `V = [x écran du bouton, y, zoom]` :

- **P1** `V1 = [470, 1440, 1.2]`, fond flou (même ciel, mêmes arbres, même soleil) ; **P2** `[360, 1500, 1]`, net.
  Les grandes feuilles du premier plan du plan 1 se retrouvent au plan 2, au même endroit.
- **P3** `[540, 1250, 1.05]`, fond flou au crépuscule ; à la fin, une petite silhouette revient de là où il était parti.
- **P4** `[330, 1470, 0.78]`, même axe, un pas en arrière : notre fleur (mêmes tige et feuilles), il arrive du fond,
  boit ; les autres fleurs s'ouvrent sur le grand massif, le petit massif, puis en haut de l'arche.
- Plan vu de dessus : `plan_jardin.html` (rendu `--frames 0`). P5 n'est pas encore accordé à ce jardin.

### Version finale (feu vert de h du 12/11 00:47 : « complet, prêt à publier »)

- **P5** accordé au même jardin : notre fleur (même dessin, mêmes feuilles) en amorce à gauche, d'où il s'envole vers
  l'arche ; la nuit du plan 4 s'approfondit jusqu'au bleu du plan 5.
- **Carton final** sur l'image qui continue de respirer (1,3 s) : « Send this to someone who loves jasmine. » et une
  petite fleur dessinée, au milieu de l'écran (hors de la zone couverte par l'interface d'Instagram).
- **Son** : `son.py` (boîte à musique, pizzicati, nappes, bruitages ; tout synthétisé, aucune licence), puis
  `tools/export.sh` (−14 LUFS, fichiers par plateforme).
- Film : 19 s, `window.SHOTS = [0, 3.9, 6.9, 10.0, 13.5, 19.0]`. Sorties : `/mnt/project-files/videos/jasmin/final/`.

### Passe de réalisation finale (retour de h du 12/11 09:51)

Contrôle systématique : l'image juste avant et juste après chaque coupe, côte à côte (`--frames 3.866,3.9,…`).

- **1→2** : le plan 2 commence exactement dans le cadrage du plan 1 (`V1`), avec le même fond flou ; la mise au point
  se fait sur le jardin pendant que la caméra recule (`blurOver`), alors qu'il renonce. Même bouton, même pose.
- **2→3** : le plan 2 finit dans le cadrage du plan 3 (`V3G`), le fond redevient flou ; la tige, les feuilles
  (`ourStem`) et le premier pétale décollé sont les mêmes de part et d'autre.
- **3→4** : le plan 4 part du cadrage du plan 3 et recule ; la silhouette aperçue au fond devient le papillon qui
  approche (même position, même taille, silhouette qui s'éclaire).
- **4→5** : la caméra avance vers l'arche quand il s'élance, fondu enchaîné de 0,35 s sur le plan 5 (l'arche vue de près).
- **Plan 5** : lune réduite (×0,74, halo plus faible), bouquets plus lumineux, notre fleur plus grande ; à la fin la
  caméra s'approche des bouquets.
- **Accroche** (0,1 à 2,6 s) : « Why won't this flower open? ». **Carton** : « Worth the wait. » puis « Send this to
  someone worth waiting for. ».
- Les grandes feuilles du premier plan (`WL`) sont les mêmes objets du monde dans les plans 1 à 4.

## Nuit lumineuse (12/11, validée par h « vraiment qualitatif »)
Le ciel de nuit vient de `essais/style_nuit/nuit.js` (fil style nuit) : `NUIT.ciel` remplace les petites étoiles de `garden()` et du plan 5, `NUIT.bloom` fait rayonner les zones claires à la fin des plans 3, 4 et 5. Le ciel vit dans `garden()` en coordonnées du monde (même `rect`, même graine), donc l'image est identique des deux côtés de chaque coupe. Réglages propres au film : `mw` (intensité de la Voie lactée) passe à 0,25 pendant que le papillon boit au plan 4, puis remonte quand il découvre le jardin ; au plan 5, un nuage revient couvrir la lune après le passage du papillon, pour que le jasmin soit la lumière la plus vive du dernier cadre. Le bloom est appelé sur `g.canvas` (et non sur le canevas principal) pour rester juste pendant le fondu vers le plan 5.

## Soleil → lune, son élégant, film homogène (12/11, retour de h 10:58)
- **Soleil qui descend, lune qui le remplace** : au plan 2, le soleil (net, avec les rayons du plan 1 pour le raccord) tient un instant puis descend franchement derrière les arbres ; la lune (`MOONW`, dessinée dans `garden()` avec `st.moon`) se lève aussitôt au même endroit, dans une trouée de la ligne d'arbres au bout du chemin. C'est la même lune dans les plans 3, 4 et 5 : vue depuis le cadrage `VA` du plan 4, elle tombe exactement sur la lune de l'arche du plan 5 (le voile initial du plan 5 est retiré). Licence de conte : en vrai, la pleine lune se lève à l'opposé du couchant.
- **Un seul traitement d'image** : `finish()` applique le bloom (`NUIT.bloom`) et la vignette selon des courbes du temps réel (`BLOOM`, `VIG`), plus de valeurs par plan, donc rien ne saute aux coupes. La poussée du plan 4 vers l'arche s'achève en douceur (`ss(2.6, 3.2, u)`) avant le fondu, pour que les deux images du fondu se superposent.
- **Son** (`son.py`) : ronflements, « boing », couinements, gazouillis et pizzicati retirés. Cordes, harpe feutrée (une note par pétale à l'éclosion), accord de verre au lever de la lune, vent continu du début à la fin, grillons à partir du soir.

## Préproduction (12/11, méthode en quatre phases)
Dossier : `PREPRODUCTION.md` (+ `preprod/`). La variante d'animatic vit dans `film.html` sous `PP` (`window.PREPROD`) :
```
node tools/rendu_html.mjs essais/jasmin/cartoon/film.html animatic_plein.mp4 --set PREPROD=1 --fps 12
ffmpeg -i animatic_plein.mp4 -i mix_pp.wav -vf scale=540:960 -crf 24 -af loudnorm=I=-14:TP=-1.5 -shortest Jasmin_animatic.mp4
python3 tools/controle_film.py Jasmin_animatic.mp4 --coupes 2.9,5.9,9,12.1 --planche raccords.png
```
Depuis le verdict de h (12/11, 12:37 : GO pour l'histoire), cette variante est le film : `PP` vaut vrai par défaut et
`--set PREPROD=0` redonne l'ancienne version de 19 s.

## Film définitif muet et ambiance sonore (12/11, après le verdict de h)

h a validé l'histoire, les cinq plans et le rythme, et demandé deux corrections seulement.

- **Plan 5** : bouquets du premier plan agrandis (×1,45 et ×1,25), éclat de lumière et étincelles à l'ouverture de chaque
  fleur, lune réduite (échelle 0,64), teinte crème, assombrie d'un ton dès 12,9 s puis voilée à partir de 15,5 s, poussée
  finale vers les jasmins (×1,24). Le papillon garde son étonnement jusqu'à 12,6 s avant de sourire. Plans 1 à 4 inchangés.
- **Son** : `son.py` (cordes, harpe) est supprimé, h a refusé la musique. `ambiance.py` fabrique une ambiance seule, sans
  aucune note : vent, brise dans les feuilles, grillons qui s'éveillent quand la lune monte, ailes du papillon, souffle
  d'éclosion. Sources Mixkit (licence relue le 12/11) dans `/mnt/project-files/son/jasmin/` avec leur MANIFEST, hors git.
  La piste est indépendante de l'image : on ne relance jamais le rendu pour changer le son.

```bash
node tools/rendu_html.mjs essais/jasmin/cartoon/film.html Jasmin_muet.mp4 --fps 30          # image verrouillée
python3 tools/controle_film.py Jasmin_muet.mp4 --coupes 2.9,5.9,9,12.1 --planche raccords.png
python3 essais/jasmin/cartoon/ambiance.py Jasmin_ambiance.wav
ffmpeg -i Jasmin_muet.mp4 -i Jasmin_ambiance.wav -c:v copy -c:a aac -b:a 192k -shortest Jasmin_essai_son.mp4
```

Mise à jour de 13:35 (décision de h) : carton final remonté au centre de l'image (lignes à 940 et 1026 px), fin du plan 5
rendue seule (`--from 12.1 --to 17.6`, 12,1 s étant une image clé) et raccordée au film par copie (`ffmpeg -frames:v 363
-c copy` puis concaténation). `ambiance.py` accepte `--musique morceau.mp3 --debut S --niveau dB` : deux candidates Mixkit
(n° 599 à partir de 16,0 s ; n° 592 à partir de 38,2 s) dont l'ouverture tombe à 6,4 s sur l'éclosion.

Bande-son retenue par h (12/11, 13:33) : version B, `ambiance.py sortie.wav --musique 599.mp3 --debut 16.0`. Exports :
`tools/export.sh` pour l'image, puis le mixage validé reposé tel quel sur chaque fichier (`-c:v copy`), car la
normalisation dynamique de l'outil écrasait le creux avant l'éclosion (écart de niveaux 8,1 → 4,3 LU, −12,3 LUFS).
