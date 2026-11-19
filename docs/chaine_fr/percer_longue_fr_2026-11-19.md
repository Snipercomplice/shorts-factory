# Ce qui fait percer une vidéo longue FR (format « objets du quotidien », sans visage)

Recherche du 19/11/2026, demandée par h après la décision de publier l'ép. 1 tel quel : « faisons une recherche
COMPLÈTE sur tous les aspects, pour rendre une 2e vidéo digne des meilleures ». Ce document **complète**
`reference_cheat_codes_2026-11-15.md` (une seule vidéo) et `miniatures.md` (emballage) : il les vérifie sur 16 vidéos
et 684 titres, et **corrige un point** de la référence (le rythme des coupes, §2). Il ne remplace aucune règle de
`docs/video_longue_fr.md` sauf celles nommées au §4.

## 0. En bref

1. **Le premier écart est l'image, pas le rythme des coupes.** Les 16 vidéos qui percent ont toutes au moins
   506 couleurs distinctes par image (médiane 925) ; notre ép. 1 en a 300. Le fond uni couvre 7 % de leur image
   (médiane), 67 à 76 % de la nôtre. Elles montrent un visage qui ressent quelque chose sur 50 à 62 % des plans ; l'ép. 1,
   jamais ; l'ép. 2 v1, sur 24 % des plans. Le nombre de coupes, lui, est proche (le juge en compte ≈ 25 % de plus chez
   elles, pas le double).
2. **Notre miniature promet un film 3D, notre vidéo livre des pictogrammes sur papier.** Le clic est attiré par une
   image riche, puis déçu dès la 1re seconde.
3. **La voix est trop lente là où le spectateur l'entend** : 2,62 mots/s (ép. 1) et 2,85 (ép. 2), blancs compris,
   contre 3,27 en médiane (2,68 à 3,78). Le 3,0 choisi par h le 17/11 est tenu dans chaque paragraphe, puis perdu dans
   les blancs.
4. **Le format qui perce le plus souvent est « Chaque / Tous les X (expliqué en N minutes) »** : 1,7 fois la médiane
   de sa chaîne et 35-37 % de coups (≥ 3x), contre 16 % pour l'ensemble des titres. « Pourquoi / Comment » en tête :
   0,86 fois et 6 %. Le titre de l'ép. 2 est déjà dans le bon moule.
5. **Ces vidéos entrent dans le 1er élément dès la 1re seconde** (« Niveau un : la pauvreté extrême… », « Un : la
   fourchette… »). L'ép. 2 v1 y entre vers 1:25.
6. Le son (bruitages), les pauses et le texte à l'écran **ne sont pas** des écarts mesurables.
7. Contrôles ajoutés à la chaîne (§4) ; plan de l'ép. 2 (§5) ; décision demandée à h : passer l'image au style des
   miniatures (scènes illustrées 3D avec Paul), essai joint (§5.2).

## 1. Méthode et limites

- **Corpus** : 19 vidéos longues FR (8 à 32 min) qui percent dans des formats proches (explication du quotidien, sans
  visage ou presque), dont 16 retenues pour les médianes (3 écartées : 2 retenues pour l'emballage seul, 1 vlog face
  caméra). Liste et étiquettes : `recherche/percer_longue_fr_2026-11-19/ids.txt`. Mesures brutes : `mesures/<id>.json`,
  tableau : `tableau.md`.
- **Mesures par le code** (`tools/reference_longue.py`, même calcul pour elles et pour nous) : vues, multiple de la
  chaîne (vues ÷ médiane des 40 dernières vidéos), débit des sous-titres automatiques, adresse tu/vous, carte des
  moments revus, couleurs et fond uni des vignettes YouTube (160 × 90).
- **Estimations par un juge** (Gemini 3.6 Flash, lecture YouTube native, 3 extraits par vidéo : ouverture, milieu,
  fin) : coupes, part des plans avec visage expressif ou scène humaine, texte à l'écran, bruitages, musique, accroche,
  fin. Même consigne sur notre ép. 1. Instable par nature : seuls les écarts nets et répétés comptent. Le juge s'est
  trompé au moins une fois (voix du Labo « humaine », elle est synthétique).
- **Titres** : les 684 vidéos longues de 8 chaînes du créneau (Labo de la Curiosité, Lama Faché, Dans Ton Corps,
  Science Trash, Dinguerie Histoire, Capsule Mentale, SYMPA, What If FR) ; multiple = vues ÷ médiane de sa chaîne.
  `titres_chaines.json`.
- **Ce qu'on ne voit pas** : la courbe de rétention et le taux de clic (réservés au propriétaire), les vidéos qui ont
  échoué hors de ces chaînes (biais du survivant : on compare des succès entre eux et à nous). Les sites de conseils
  YouTube (vidIQ, Spotter, Outlier…) sont des vendeurs ; cités seulement quand rien d'autre n'existe.

## 2. Mesures : les références contre nos épisodes

| | 16 références (médiane, plage) | Ép. 1 | Ép. 2 v1 |
|---|---|---|---|
| Durée | 13,0 min (8-17) | 14,2 | 13,9 |
| Débit entendu (mots/s, blancs compris) | **3,27** (2,68-3,78) | **2,62** | **2,85** |
| Débit des 60 premières s | 3,17 | 3,0 | 2,9 |
| Couleurs distinctes par image (160 × 90, 5 bits) | **925** (506-2 140) | **300** | non mesuré (vidéo hors des fichiers) ; mêmes scènes papier |
| Fond uni (part de la couleur la plus fréquente) | **0,07** (0,03-0,75 ; 13/16 ≤ 0,44) | **0,67-0,76** | idem |
| Plans avec visage expressif (juge) | **50-62 %** selon l'extrait | **0 %** | 24 % des plans (Paul) |
| Plans de scène humaine (juge) | 50-74 % | 30-50 % | non jugé |
| Coupes par minute (juge, même consigne) | 11-12 | 9 | 167 plans / 13:56 = un plan toutes les 4,9 s |
| Texte à l'écran (juge) | 35-45 % du temps | 35-80 % | non jugé |
| Bruitages par minute (juge) | 2-4 | 2-3 | non jugé |
| Pause de voix > 1 s (juge) | 0 | 1-2 par extrait | non jugé |
| Personnage récurrent | 10/16 | silhouettes | Paul |
| « Bonjour / bienvenue » dans les 30 premières s | 2/16 | oui | oui |
| Fin sur écran de fin (vidéos suggérées) | 9/16 | non | non (2 s après le dernier mot) |
| Chapitres YouTube | 7/16 | oui | oui |
| Likes / commentaires pour 1 000 vues | 19,6 / 0,62 | — | — |

**Correction de la référence du 15/11** : « une image toutes les 3-4 s chez eux, 5 s chez nous » venait d'une seule
vidéo. Sur 16, au même juge, l'écart de coupes est d'environ 25 %. Ce qui sépare vraiment les deux planches, c'est **ce
qu'il y a dans l'image** : une situation riche avec quelqu'un qui réagit, contre une icône sur un fond vide. Confiance :
élevée sur les couleurs et le fond (mesure exacte, écart de 1,7 à 3 fois sans recouvrement pour les couleurs), moyenne sur
les visages (juge).

Les trois références à fond très uni (Labo « niveaux de richesse », Capsule Mentale, Deux gouttes de culture : 0,68-0,75)
ont quand même 550 à 750 couleurs : un fond simple passe si ce qui est posé dessus est riche (personnages détaillés,
décors générés). D'où un contrôle bloquant sur les couleurs, et seulement une attention sur le fond.

## 3. Règles par aspect

Chaque règle : ce qu'on fait, la preuve, la confiance, le contrôle (§4). « h » = décision déjà prise par h, gardée.

### 3.1 Sujet et angle
- **Un sujet que tout le monde a chez soi ou sur soi, traité en inventaire complet** (« chaque appareil », « chaque
  objet de ton quotidien »). Preuve : Dinguerie Histoire, « L'Histoire Cachée de Chaque Objet de ton Quotidien », 17x sa
  médiane ; Capsule Mentale (5 vidéos, chaîne neuve) à 140x avec le même moule ; le Labo échoue avec ce moule sur des
  sujets étroits (« Tous les documentaires controversés », 0,07x ; café, 0,12x). Le moule est nécessaire, pas suffisant.
  Confiance : moyenne-haute.
- Peur, danger, toxique dans le titre : 0,79x en médiane mais 27 % de coups (n = 30) : un pari à forte variance. Le CO
  (ép. 1) est dans ce cas ; l'ép. 2 (argent) dans le cas « argent, coût » (1,76x, n = 10, faible).

### 3.2 Titre et miniature
- Titre : moule « Chaque / Tous les … » ou « Ton / Ta … » avec un retournement ; majuscule à chaque mot important ;
  40-60 caractères ; jamais « Pourquoi / Comment » en tête (0,86x, 6 % de coups, n = 47). Confiance moyenne
  (corrélation sur 684 titres, 8 chaînes ; What If pèse lourd dans les coups). Contrôle : ATTENTION de `miniature_fil.py`.
- Miniature : méthode `miniatures.md` inchangée (fond 3D riche, 2-4 mots, visage qui ressent). **Nouvelle exigence :
  la vidéo doit tenir la promesse visuelle de la miniature** (même univers, même personnage, dès la 1re seconde).
- Test A/B natif de YouTube (« Tester et comparer ») : 3 titres × miniatures, gagnant à la part de durée regardée, sur
  2 semaines au plus (aide YouTube, answer 16391400). Déjà prévu dans `publication.json` → `titres`.

### 3.3 Accroche (0-30 s)
- **Format liste : le 1er élément commence avant 35 s**, sans préambule ; le titre fait la promesse. 12 références sur 16
  entrent dans le sujet dès la 1re phrase. Contrôle 2.16 (ALERTE).
- Le rituel « Bonjour à tous » (h, 2/11) reste, mais après l'entrée dans le 1er élément, en une phrase.
- Débit des 60 premières secondes ≥ 3,0 (références 3,17).

### 3.4 Structure et rétention
- Liste numérotée **affichée** (« 7 », « 6 »… ou « 3/8 » permanent dans un coin) : la moitié des références, dont les
  4 « Chaque X ». Contrôle 2.16 (repère dit dans les 2 premières phrases de chaque module, ATTENTION) ; l'affichage
  du rang est à faire au montage.
- Grande boucle (le n° 1 caché) + micro-boucle par module : inchangé (`retention.md`).
- **Le spectateur agit au moins 3 fois et jamais plus de 5 min sans** (« regarde », « compte », « devine »).
  Références : 4,2 adresses par vidéo dans 3 min d'extraits (juge). Ép. 2 v1 : 4 moments, mais un trou de 9,6 min
  (c2 → c6). Contrôle 2.15.

### 3.5 Image et animation
- **Scènes riches avec quelqu'un qui réagit** : visage expressif ≥ 30 % du temps (visé 40 %), pictogrammes ≤ 35 %
  (visé 25 %), couleurs médianes ≥ 500 (visé 700). Contrôles B4 (après rendu) et B5 (découpage).
- Plan moyen visé ≤ 4 s (ATTENTION). Aucun couple scène + décor sur plus de 10 % du temps.
- Ce qui ne se transpose pas : photos de personnes réelles (droits), images photoréalistes (divulgation « contenu
  réaliste » de YouTube), stock filmé sans lien direct avec la phrase.

### 3.6 Voix et rythme
- **Débit entendu ≥ 3,0 mots/s, visé 3,2**, mesuré sur la vidéo finie (SRT), blancs compris. Moyens dans l'ordre :
  raccourcir les blancs entre paragraphes et chapitres (`tools/shorten_pauses.py`), puis `atempo` ≤ 10 % (règle du
  17/11). Contrôle B4 (ALERTE).
- Voix de synthèse : 2 références sur 16 l'ont (Labo, Ça Sert à Quoi) et percent quand même. Pas un frein mesuré ;
  règle 2.14 (pas de persona « expert ») inchangée.

### 3.7 Son
- Bruitages : pas d'écart (2-4 par minute chez eux, 2-3 chez nous).
- Musique : « présente » dans 29 extraits de références sur 46, « discrète » dans les nôtres (−32 dB, choix de h).
  Observation, pas règle : à tester un jour à −26 dB sur une seule variable.

### 3.8 Fin et abonnement
- Ligne clé, deux questions précises en commentaire, « abonne-toi » (h) : inchangé.
- **10 à 20 s d'image après le dernier mot** pour l'écran de fin YouTube (la vidéo suivante + abonnement) : 9 références
  sur 16 finissent ainsi ; l'ép. 2 v1 finit 2 s après le dernier mot. Contrôle B4 (ALERTE). À l'ép. 2, l'écran de fin pointe vers l'ép. 1
  et inversement (h le règle à la mise en ligne).

### 3.9 Données de la chaîne et publication
- Chaîne neuve : les premières vues viennent surtout de la recherche et des Shorts ; YouTube teste chaque vidéo sur un
  petit public puis élargit selon le clic et la durée regardée (sources : vendeurs, concordants ; confiance moyenne).
  Conséquence pratique : titre qui contient ce que les gens tapent (« facture d'électricité », « consommation »),
  description qui reprend la question.
- Lire à J+2 et J+7 dans YouTube Studio : clic des impressions, « vues après 30 s » (intro), durée moyenne, part des
  sources (recherche, suggestions, Shorts). Seuils de `retention.md` §4 inchangés (≥ 65 % à 1 min).
- Politique « contenu inauthentique » (renommée le 15/7/2025, précisée en juillet 2026) : le risque est le gabarit
  répété en masse, pas la voix IA. Une vidéo de 14 min sourcée, publiée à faible cadence, est hors du cas visé ; la règle
  2.14 couvre le cas « persona IA santé/argent ».

### 3.10 Shorts remontés
- 3 Shorts verticaux par vidéo longue, chacun un module complet (45-59 s, le « je ne savais pas » d'abord), lien
  « vidéo associée » vers la longue, publiés à J0, J+2, J+4. Preuve faible et contradictoire : de moins de 1 % à
  ≈ 10 % des spectateurs du Short cliquent (Outlier, Subscribr, un test isolé) ; Spotter mesure +10 % de vues à 30 jours
  sur les chaînes qui en reçoivent. Coût faible (montage existant recadré). Critère d'arrêt : moins de 1 % de clics sur
  le lien après 3 vidéos.

## 4. Contrôles ajoutés (ils s'appliquent dès l'ép. 2)

| N° | Où | Règle | Niveau |
|---|---|---|---|
| 2.15 | `check_long.py` (texte) | ≥ 3 moments où le spectateur agit ; ≤ 5 min sans | ALERTE / ATTENTION |
| 2.16 | `check_long.py` | `"structure": "liste"` : 1er élément (`ouverture.premier_element`) avant 35 s ; repère de rang en tête de module | ALERTE / ATTENTION |
| B5 | `lint_long.py` (découpage) | visage ≥ 30 % du temps (visé 40) ; pictos ≤ 35 % (visé 25) ; plan moyen ≤ 4 s ; couple scène + décor ≤ 10 % | ALERTE / ATTENTION |
| B4 | `qa_video_long.py` (vidéo finie) | couleurs visé ≥ 700 (ALERTE sous `couleurs_min`, null depuis le choix du papier) ; fond uni ≤ 45 % ; débit entendu ≥ 3,0 (visé 3,2) ; 10-20 s après le dernier mot | ALERTE / ATTENTION |
| titre | `miniature_fil.py` | pas de « Pourquoi / Comment » en tête ; majuscule aux mots importants | ATTENTION |
| — | `tools/reference_longue.py` | mesurer toute nouvelle référence ou notre vidéo avec le même calcul | outil |

Seuils dans `episodes_fr/seuils.json`. Sur l'ép. 1 (figé, publié), B4 sort 2 ALERTE (300 couleurs, 2,62 mots/s) et 2.15
une ALERTE : c'est le diagnostic, pas une raison de le refaire. `tools/test_long.py` couvre 2.15, 2.16 et B4.

**Ce que ces règles remplacent** : `reference_cheat_codes` §5.4 « image toutes les 3-5 s » devient « plan moyen ≤ 4 s +
richesse d'image » ; `retention.md` §1 « fin ≤ 8 s après la phrase à retenir » vaut pour la **voix** ; l'image continue
10-20 s pour l'écran de fin.

## 5. Plan de l'ép. 2 (appareils de la maison)

On garde : les sources et les chiffres, la liste de 8 modules, la grande boucle (le ballon, n° 1), la voix Algieba et
la plupart des prises, la règle des deux lois (« ce qui chauffe, ce qui ne s'arrête jamais »).

### 5.1 Texte (≈ 10 phrases ; ok texte de h sur ces phrases seulement)
1. **Ouverture** : entrer dans le 1er module avant 0:35. Garder c1p1 (la lumière qu'on éteint, les voyants, la
   promesse, 4-5 phrases), la boucle (« le numéro un, presque personne ne le soupçonne »), puis « Bonjour à tous » en une
   phrase, et enchaîner sur la veille. Couper le paragraphe ADEME (une demi-phrase suffit : « chiffres de l'ADEME,
   convertis au prix d'aujourd'hui » ; le détail va en description) et la phrase « le chauffage, on le garde pour la fin ».
   Le test « compte les appareils de ta pièce » reste, déplacé juste après le bonjour. `script.json` : `"structure":
   "liste"`, `ouverture.premier_element`.
2. **Deux moments où le spectateur agit** dans le trou c3-c5, faits sourcés déjà dans `sources.md` : c4 « regarde la
   diagonale de ta télé : si elle est deux fois plus grande que l'ancienne, elle éclaire quatre fois plus de surface » ;
   c5 « devine ce qui coûte le plus dans un lavage : le moteur ou la chaleur ? ».
3. Repère de rang en tête de chaque module (« numéro sept », « on a passé la moitié »).

### 5.2 Image

**Choix de h (19/11) : papier actuel enrichi.** On garde Paul et le style papier ; les scènes 3D restent en réserve
(essais conservés). Ce que « enrichi » doit tenir, contrôlé par B5 (bloquant) : Paul ou une personne en situation
≥ 40 % du temps (ép. 2 v1 : 24 % des plans), pictogrammes ≤ 25 % (v1 : 35 %), plan moyen ≤ 4 s, aucun décor sur plus de
10 % du temps. Pour la richesse : décors pleins au lieu du fond papier nu (pièce, meubles, lumière du moment de la
journée), ombres et dégradés, Paul qui fait l'action de la phrase (il éteint, il compte, il pose le couvercle) plutôt
qu'un buste à côté d'une icône. Le seuil de couleurs de B4 passe en ATTENTION seule (`couleurs_min` null) : le style
papier ne l'atteindra peut-être pas, et c'est un choix assumé ; on mesure quand même où l'ép. 2 arrive (ép. 1 : 300).

Options présentées à h :
- **Recommandé** : scènes illustrées dans le style des miniatures (3D stylisé, jamais photoréaliste), avec **Paul en 3D**
  (même mèche brune, même pull moutarde) qui vit chaque situation, animées par l'élément `photo` existant
  (`studio/runtime/elements/photo.js` : zoom, glissement, à-coup) et des incrustations du moteur (prix, étiquettes,
  flèches, rang). Essai : `/mnt/project-files/recherche/percer_longue_fr/essai_image/` (c1, salon la nuit ; c3, le four),
  532 et 1 223 couleurs, fond uni 7 % et 1 %. Étapes : une planche de référence de Paul 3D (5 expressions) générée une fois et passée
  en référence à chaque image (cohérence du visage), ≈ 60-80 images pour 13 min (une image tient 2-3 plans par recadrage),
  ≈ 10 € d'API (estimation au tarif public de Gemini 3 Pro Image, à vérifier). Licence : sortie de l'API Gemini, usage
  commercial permis (déjà notée pour les miniatures).
- Alternative : garder Paul papier et enrichir les décors flat2d. Plus proche de l'existant, mais le style papier plafonne
  vers 300-400 couleurs (mesure de l'ép. 1) : il ne passe pas B4.
- Dans les deux cas : pictos ≤ 25 % du temps, Paul ou une personne ≥ 40 %, plan moyen ≤ 4 s (165 plans → ≈ 200).

### 5.3 Voix et montage
- Débit entendu 2,85 → ≥ 3,1 : blancs raccourcis, puis `atempo` ≤ 5 % ; durée attendue ≈ 13:00.
- 10-20 s de fin après « abonne-toi » (Paul, musique, place de l'écran de fin).

### 5.4 Emballage et publication
- Titre retenu : « Chaque Appareil de Ta Maison et Ce Qu'il Te Coûte Vraiment » (le moule le plus sûr, majuscules
  ajoutées). Variantes A/B : « L'Appareil le Plus Cher de Ta Maison (Tu Ne le Vois Jamais) » ; « Ce Que Te Coûte Chaque
  Appareil de Ta Maison, Expliqué en 13 Minutes ».
- Miniature : méthode `miniatures.md`, Paul 3D (le même que dans la vidéo).
- 3 Shorts : la box (c2), la télé × 4 (c4), le mitigeur côté froid (c8), avec « vidéo associée ».

### 5.5 Ordre et critère de validation
1. h choisit le style d'image. 2. Le fil de l'ép. 2 refait **un seul module** (c2, ≈ 2 min 30) dans ce style ; il doit
passer B4 et B5 et battre l'actuel aux yeux de h (même extrait, côte à côte). 3. Seulement ensuite les 7 autres modules,
le texte des §5.1, la voix, le mix, et le « ok vidéo » de h.

## 6. Prédictions à vérifier sur l'ép. 2 (YouTube Studio, J+7)
- « Vues après 30 s » ≥ 65 % (l'ép. 1 servira de point de comparaison).
- Aucune marche > 3 points entre 0:00 et 0:35.
- Durée moyenne ≥ 40 % de la vidéo.
- Taux de clic des impressions ≥ 5 % (fourchette courante 2-10 %, faible confiance).
Si l'ép. 2 bat l'ép. 1 sur l'intro et la durée moyenne, les seuils B4/B5 passent de « recherche » à « validés ».

## 7. Non examiné
Courbes de rétention réelles (aucune), vidéos ratées hors des 8 chaînes, effet propre des chapitres YouTube (7/16 en
ont : rien ne tranche), heure de publication (aucune donnée FR fiable), voix humaine contre voix de synthèse à contenu
égal.
