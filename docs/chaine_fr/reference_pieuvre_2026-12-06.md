# Vidéo de référence « La pieuvre » (La Science Assoupie, 205 k vues) : ce qu'elle dit pour nous (6/12/2026)

Lien partagé par h sans commentaire : https://www.youtube.com/watch?v=fvdScbpt7OI. Lu comme une référence à analyser,
comme celle du 15/11 (`reference_cheat_codes_2026-11-15.md`). Mesures avec `tools/reference_longue.py` (même calcul
que la recherche du 19/11) + juge Gemini sur 3 extraits + liste des 99 vidéos de la chaîne. Pièces (miniature, planches,
transcription, mesures, liste de la chaîne) : `/mnt/project-files/recherche/reference_pieuvre_2026-12-06/`.

## 1. Ce que c'est

| | La pieuvre | Nous (ép. 1 / cible ép. 2) | Référence du créneau (19/11, 16 vidéos) |
|---|---|---|---|
| Durée | 75 min | 14 min / 15 min | 12-20 min |
| Vues, multiple de la médiane de la chaîne | 205 k, **57×** (médiane 3,6 k, 15,8 k abonnés) | — | |
| Débit entendu | **2,57 mots/s**, « vous », 0,1 adresse / 1 000 mots | 2,62 / 3,0 | 3,27 |
| Couleurs par vignette (médiane) | **1 281**, fond dominant 2 % | 300 | 925 |
| Plan moyen (juge, 3 extraits) | ≈ 4-5 s | ≈ 5 s+ | |
| Personnage expressif | 0-5 % des plans | Paul | 50-62 % |
| Bruitages, texte à l'écran | 0, ≈ 0 | oui | |
| Voix | synthétique (juge), calme, « philosophique » | Algieba | |

Le genre : **documentaire « pour s'endormir »** (nom de la chaîne, anciens titres « 💤 Conférence pour dormir 💤 »),
images photoréalistes générées par IA (nouvelle image toutes les 4-5 s, mouvement lent), voix synthétique, musique
discrète, 25 à 190 min. Production de masse : 99 vidéos du 19/12/2025 au 12/11/2026 (≈ 2 par semaine), titres
échappés en allemand et en anglais, donc une usine multilingue.

## 2. Pourquoi ce coup à 57× : le sujet, pas le style

Toutes les vidéos de la chaîne ont le même style. Six dépassent 50 k sur 99 (6 %) : pieuvre 205 k, chat 130 k, Sahara
127 k, fourmis 96 k, diamants 82 k, domestication du chat 69 k. Les animaux n'expliquent pas tout : médiane des 14 vidéos
« animal » ≈ 4,9 k (chien 7 k, requin 2,4 k, tique 1,4 k). Le style fixe un plancher (~3-5 k), le sujet et la miniature
décident de la queue. C'est la même conclusion que le 15/11 (même chaîne, même style : café 12 k contre 1 M).

**Donnée utile pour nous :** leurs sujets « objet ou substance du quotidien » (thé 2,4 k, café/physique 5,9 k, sel 1,8 k,
eau 4,4 k, sucre 9,9 k, caféine 6,3 k, alcool 22 k, nicotine 1,4 k) ont une médiane ≈ 5,2 k, soit 1,4× la chaîne. Ceux
qui montent le plus portent un danger pour le spectateur (« la substance la plus dangereuse de votre cuisine »,
« la menace la plus sous-estimée pour le cerveau »). Ça va dans le sens de notre angle « ce que ça te coûte ou risque ».

Miniature : une seule créature photoréaliste en très gros plan, œil vers la caméra, fond sombre bleu-vert, texte en
deux tailles (« UNE INTELLIGENCE EXTRATERRESTRE » / « qui vit dans nos océans »). L'idée vendue est un renversement de
catégorie (un animal = un extraterrestre), pas un fait.

## 3. Ce qui se transfère (et ce qui ne se transfère pas)

Se transfère :
1. **Richesse d'image** : 1 281 couleurs, aucun fond uni, une image neuve toutes les 4-5 s. Confirme l'écart n° 1 du 19/11
   (image), avec une valeur encore plus haute que la médiane du créneau.
2. **Ouverture en rafale** : en 60 s, six faits étonnants empilés (neuf « cerveaux », sang bleu, deux tiers des neurones
   dans les bras, bras qui décident seuls, ARN réécrit), puis la question (« et si c'était l'intelligence la plus
   étrangère ? »), puis la promesse (« va changer la façon dont vous regardez votre cerveau »), puis l'abonnement à 1:20,
   puis un récit chronologique. Les « moments revus » montrent une bosse à 2:15, juste après la bascule vers le récit.
3. **Fin** : retour à la question du début, puis appel à s'abonner qui décrit la chaîne (« chaque vidéo est un autre coin
   de réalité… »), pas un simple « abonnez-vous ».

Ne se transfère pas (le public veut s'endormir, nous voulons qu'il reste éveillé et agisse) :
- débit 2,57, voix monocorde, aucun bruitage, aucun personnage, aucune adresse au spectateur ;
- 75 min : la durée sert le temps de visionnage d'un public qui laisse tourner, pas la rétention ;
- l'exactitude : « neuf cerveaux » est une simplification (un cerveau central et huit ganglions de bras) ; on ne
  reprend pas ce niveau de rigueur.

## 4. Le risque à ne pas copier

Ce modèle (images IA, voix synthétique, 2 vidéos par semaine, gabarit identique) correspond à ce que YouTube vise sous
« contenu inauthentique / produit en masse » dans le Programme Partenaire (mise à jour du 15/7/2025). On ne sait pas
si cette chaîne est monétisée (confiance faible : rien de visible depuis l'extérieur). Notre défense reste celle des
checkpoints du 1/11 : un sujet par épisode, recherche sourcée, montage propre à chaque vidéo, pas de série au gabarit.

## 5. Actions proposées (aucune appliquée sans accord de h)

1. **Ouverture en rafale** dans le prochain texte : 4-6 faits vérifiés en 45-60 s avant la promesse, puis l'abonnement
   après la promesse. Contrôle : `juge_texte_long.py` compte les faits distincts avant 60 s (seuil ≥ 4).
2. **Seuil couleurs** : cette vidéo et le 19/11 placent le haut du créneau à 900-1 300 couleurs. Le papier enrichi
   (choix de h pour l'ép. 2) reste à « ATTENTION » sur B4. Si l'ép. 2 sort sous 500, la prochaine décision de style
   devra s'appuyer sur ces deux mesures.
3. **Miniature** : ajouter au gabarit de `miniatures.md` la forme « gros plan d'un seul sujet, œil vers la caméra,
   titre en deux tailles » comme variante à tester au fil simulé.
4. **Sujets** : garder l'angle danger/coût ; un sujet « animal ou corps » n'est pas une piste pour notre chaîne (hors
   thème, et leur médiane animal n'est pas meilleure que leur médiane quotidien).
