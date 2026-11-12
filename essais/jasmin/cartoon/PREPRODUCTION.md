# Jasmin, dossier de préproduction (12/11)

Un seul livrable à valider : **GO** ou **À CORRIGER** (telle séquence). Aucun rendu final n'a été lancé pour ce dossier.
Format : skill `film-canvas`. Fichiers : `preprod/` (images), animatic `videos/jasmin/preprod/Jasmin_animatic.mp4`.

## 0. D'où l'on part

Le dossier part de la version livrée à 11:27 (PR #180), pas du fichier `Jasmin_Instagram(1).mp4` analysé avec GPT, qui
est plus ancien. Trois des quatre points y sont déjà traités ; un reste ouvert, et la relecture en ajoute deux.

| Point demandé | État dans la version de 11:27 | Ce que la préproduction change |
|---|---|---|
| 1. Hook qui révèle la réponse | Réglé. Le texte à l'écran est « Why won't this flower open? » (0 à 2,6 s). « Some flowers wait for night » n'a jamais existé dans `film.html` ni dans aucun export de ce fil. | Rien. |
| 2. Discontinuité entre les plans | Réglé pour les coupes 1→2, 2→3, 3→4 (un seul jardin, la caméra finit dans le cadrage du plan suivant). **Pas réglé pour 4→5** : la poussée vers l'arche suivie d'un fondu laisse une grande fleur fantôme pendant 0,3 s. | Coupe 4→5 refaite (voir storyboard). |
| 3. Jasmin vedette du final | Réglé en partie : un nuage couvre la lune à la fin ; mesuré à 18,8 s, la zone du jasmin (134) est plus lumineuse que celle de la lune (122). | Rien de structurel ; à contrôler de nouveau après production. |
| 4. Rythme | **Pas réglé** : le plan 1 dure 3,9 s dont 1,4 s de coups de tête et d'étourdissement ; la seconde 9-10 s est mesurée presque immobile. | Plan 1 ramené à 2,9 s ; fin du plan 3 animée. |
| Ton (h, 10:58 : émerveiller, pas faire rire un enfant de 5 ans) | Le son est refait, mais l'image garde les coups de tête, les yeux en spirale, les étoiles et les « zzz ». | Retirés. Le sourire vient de l'obstination puis de la moue. |

## 1. Concept créatif

- **Pour qui** : quelqu'un qui fait défiler Instagram, aime les fleurs, les jardins, les belles images, et ne connaît pas la chaîne.
- **Émotion** : curiosité tendre (0-3 s), attente (3-6 s), émerveillement (6-17 s). Un sourire, pas un gag.
- **Ce qui arrête le défilement** : dès la première image, un papillon de nuit, grand, qui déroule sa trompe vers un bouton fermé, avec la question « Why won't this flower open? ».
- **Mécanisme du hook** : mystère. Canaux : image (le bouton résiste) et texte (la question). Pas de son nécessaire.
- **Question du spectateur** : pourquoi elle ne s'ouvre pas, et est-ce qu'il y arrivera ?
- **Ce qui fait rester** : il renonce, et c'est dans son dos, quand le soleil disparaît, que le bouton bouge.
- **Révélation** : la fleur attendait le soir. Elle s'ouvre pétale par pétale ; il revient, boit ; tout le jardin s'ouvre.
- **Raison de partager** : « Worth the wait. Send this to someone worth waiting for. » L'attente récompensée est un message qu'on adresse à quelqu'un.
- **Fait affirmé** : *Jasminum sambac* s'ouvre le soir, vers 18-20 h, et se referme le matin (Sanchez Jr., Santiago & Khe, 2010, J. ISSAAS, cité par Wikipédia « Jasminum sambac »). Licences de conte, à écrire en description : la pleine lune se lève ici là où le soleil s'est couché ; le papillon n'est pas une espèce précise.

## 2. Carte spatiale

![carte](preprod/carte_jardin.jpg)

Un seul jardin, en coordonnées du monde (`garden()`, `view()` dans `film.html`). La caméra regarde toujours dans le même
sens : notre jasmin au premier plan, pelouse, massifs, chemin, arche, ligne d'arbres. Le soleil se couche au bout du
chemin ; la lune se lève au même endroit, dans la trouée des arbres, et c'est elle qu'on retrouve dans l'arche au final.

## 3. Identité graphique

- **Langage** : conte illustré. Formes peintes légèrement irrégulières, grain de papier et lavis sur toute l'image, flou d'arrière-plan en gros plan.
- **Lumière** : une seule source à la fois, toujours au bout du chemin. Or de fin d'après-midi → orange et rose au coucher → violet au crépuscule → bleu nuit sous la lune. La lueur des zones claires et l'assombrissement des bords suivent le temps du film, pas le plan.
- **Jasmin** : d'après *Jasminum sambac*. Bouton torsadé teinté de rose, calice à lobes fins ; fleur à sept lobes blancs inégaux et un second rang plus court. Le même modèle (`hero()`) du bouton à la fleur ouverte, la même tige et les mêmes deux feuilles dans tous les plans.
- **Papillon** : corps crème, grandes ailes rondes, antennes plumeuses, grands yeux. Il joue avec le regard, les paupières, l'inclinaison de la tête et le battement. Plus d'yeux en spirale ni d'étoiles.
- **Décor** : feuilles sombres en amorce (les mêmes à chaque plan), massifs à liseré de lumière, ligne d'arbres en silhouette, arche fine. Nuit : étoiles qui s'allument une à une, Voie lactée, nuages bordés de lune (`nuit.js`).
- **Hiérarchie** : le blanc pur est réservé au jasmin. La lune est crème et se voile à la fin.

## 4. Storyboard (cinq plans, 17,6 s)

Cinq plans parce que l'histoire a cinq temps : il veut, il renonce et le monde change, elle s'ouvre, il est récompensé, le
jardin entier répond. Planche des images clés : `preprod/images_cles.jpg`. Raccords : `preprod/raccords.jpg`.

| | P1 — Il veut | P2 — Il renonce, le soleil se couche | P3 — Elle s'ouvre | P4 — Il boit | P5 — Le jardin |
|---|---|---|---|---|---|
| Temps | 0 – 2,9 s | 2,9 – 5,9 s | 5,9 – 9,0 s | 9,0 – 12,1 s | 12,1 – 17,6 s |
| Fonction | Poser le désir et l'obstacle | Donner la cause : le soir | La récompense du sujet | La récompense du personnage | L'émerveillement, plus fort que tout le reste |
| Cadrage | Gros plan : bouton aux 2/3 de la hauteur, papillon à sa droite | Même cadrage au départ, la caméra recule d'un pas, puis s'approche du bouton | Plan rapproché, fleur au centre | Même cadrage au départ, puis un pas en arrière | Plan large fixe du même axe, légère poussée à la fin |
| Avant-plan | Feuilles en amorce, bouton, papillon | Feuilles, bouton | Feuilles, fleur | Feuilles, fleur, papillon | Feuilles sombres, notre jasmin en bas à gauche, bouquets |
| Arrière-plan | Jardin flou, soleil haut à droite, rayons | Jardin net : pelouse, massifs, chemin, arche, arbres | Jardin flou au crépuscule, lune basse | Jardin de nuit, étoiles, lune | Arche, chemin, lune dans l'arche, arbres |
| Action animée | La trompe se déroule, tâte deux fois, pousse, se replie d'un coup ; moue ; il recule | Il baisse les ailes, se retourne, s'éloigne vers le couchant en rapetissant. Le soleil descend derrière les arbres, les ombres s'allongent. Soleil disparu : le bouton frémit, se redresse, la lune se lève au même endroit | Sept pétales s'ouvrent un par un, la base d'abord, avec dépassement et retour ; la tige monte ; en fin de plan le papillon revient au loin, en silhouette | Il arrive, déroule sa trompe, boit les yeux fermés, soupire ; il lève la tête : une 2e, une 3e, une 4e fleur s'ouvrent en profondeur | Il s'envole de notre fleur vers l'arche ; les bouquets puis l'arche fleurissent en cascade ; il passe devant la lune ; un nuage la voile ; carton |
| Lumière | Or, fin d'après-midi | Or → orange → rose → violet | Violet, premières étoiles | Bleu nuit, Voie lactée atténuée pendant qu'il boit | Bleu nuit, le jasmin est le point le plus clair |
| Raccord vers le suivant | Coupe dans le même cadrage : seul le fond devient net | Coupe dans le même cadrage, même bouton | Coupe dans le même cadrage, même fleur, silhouette à la même place | **Coupe franche vers le plan large**, motivée par son regard : on voit ce qu'il voit. Notre fleur et lui restent à gauche | Fin |
| Ce qu'on a compris | Il veut le nectar, c'est fermé | Il abandonne ; c'est le coucher du soleil qui réveille la fleur | Elle s'ouvre le soir | Il a bien fait de revenir | Tout le jardin attendait la nuit |

### Ce qui change par rapport à la version de 11:27 (et seulement cela)

1. **P1, 3,9 s → 2,9 s.** Les deux coups de tête, l'étourdissement, les étoiles et les « zzz » disparaissent. Après la moue, il recule jusqu'à la place exacte qu'il occupe au début du plan 2. Raison : rythme (point 4) et ton (h, 10:58).
2. **Coupe 4→5.** La poussée vers l'arche et le fondu sont remplacés par une coupe franche du plan rapproché au plan large, sur son regard. Raison : fleur fantôme pendant le fondu (point 2). Le plan 4 perd 0,4 s.
3. **Fin du plan 3 (production).** Pendant la seconde presque immobile (8-9 s de l'animatic), la silhouette du papillon qui revient sera plus grande et entrera plus tôt, et la fleur gardera un léger mouvement. Non fait dans l'animatic.
4. **Son (production).** Les repères sont décalés avec les plans ; les deux notes graves des contacts disparaissent.

Tout le reste est verrouillé tel qu'il est : histoire, personnages, jardin, lumière, plans 2, 3 et 5, carton final.

## 5. Prévisualisation

- **Animatic** : `Jasmin_animatic.mp4`, 540×960, 12 i/s, 17,6 s, piste son temporaire. Il sort du vrai fichier avec la variante de préproduction (`--set PREPROD=1`), donc le dessin est déjà celui du film ; ce qu'il faut y juger : l'histoire, les quatre coupes et le rythme.
- **Images clés** : `preprod/images_cles.jpg` (ouverture, moue, coucher, lever de lune, éclosion, il boit, plan large, dernier cadre).
- **Raccords** : `preprod/raccords.jpg` (avant / après chaque coupe, extraits de l'animatic).

### Mesures sur l'animatic (`tools/controle_film.py`)

```
coupe 2.9 s : saut 9.70 = ×2.1 le mouvement médian
coupe 5.9 s : saut 9.39 = ×2.1 le mouvement médian
coupe 9 s : saut 2.90 = ×0.6 le mouvement médian
coupe 12.1 s : saut 42.33 = ×9.4 le mouvement médian
sauts hors coupes : aucun
images figées > 0,5 s : aucune
secondes presque immobiles (< 35 % du mouvement médian) : aucune
luminosité à 17.4 s, lune : 122 (max 254)
luminosité à 17.4 s, jasmin : 134 (max 255)
```

Lecture :
- Coupes 1→2, 2→3, 3→4 : saut de ×0,6 à ×2,1 le mouvement normal, c'est-à-dire à peine plus qu'entre deux images d'un même plan. Elles se font dans le même cadrage.
- Coupe 4→5 : ×9,4, c'est une vraie coupe (rapproché → large), voulue. Notre fleur reste en bas à gauche, le papillon au-dessus à droite d'elle.
- Aucun saut hors coupe, aucune image figée, aucune seconde presque immobile.
- Dernier cadre : zone du jasmin 134, zone de la lune 122.

Défauts vus sur la planche des raccords, à corriger en production (dans leur plan) :
- coupe 1→2 : l'inclinaison du bouton et la pose des ailes changent légèrement ;
- coupe 4→5 : son expression passe d'un coup de l'étonnement au sourire yeux fermés ; garder l'étonnement 0,4 s au début du plan 5.

Non vérifié : la lecture continue (fluidité) et la musique. Je ne peux ni voir ni entendre le MP4 en continu ; c'est à h.

Pour comparaison, version de 11:27 : coupes ×3,1 / ×2,8 / ×0,8 / ×0,3 ; aucune image figée ; seconde 9-10 s presque immobile.

## 6. Critères d'acceptation et budget

Le film sera livrable quand, sur le fichier exporté :
1. à 0,5 s, le bouton et le papillon occupent plus de la moitié de la largeur et la question est lisible ;
2. sans son ni texte, on comprend : il veut, c'est fermé, le soir tombe, elle s'ouvre, il boit, le jardin s'ouvre ;
3. aucune seconde mesurée presque immobile hors du carton final ;
4. aux quatre coupes, même sujet, même côté de l'image, même lumière avant et après ; aucun saut hors coupe ;
5. au dernier cadre, la zone du jasmin est plus lumineuse que celle de la lune ;
6. son à −14 LUFS, crête ≤ −1 dBTP, sans bruitage comique ;
7. la fluidité en lecture continue et la musique restent **à vérifier par h** : je ne peux ni voir ni entendre le MP4 en continu.

Production après GO : P1 et la coupe 4→5 sont déjà codés dans la variante ; restent la fin du plan 3, le son décalé, un
rendu final (≈ 18 min), la fiche de contrôle. Un seul rendu final prévu, un second seulement si un défaut est observé.
Hypothèse avant publication (inchangée) : ≥ 55 % regardé en moyenne à H+72 et ≥ 1 ‰ de partages ; échec si < 45 % ou 0 partage.
