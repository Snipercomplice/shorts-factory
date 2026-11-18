# Moteur à sujets : conception, calage, test contre Claude (17/11/2026)

Demande de h (17/11 23:37-23:38) : « il nous faut un moteur de sujet, qui fasse mieux que toi » ; « il faut que ce soit un sujet qui fasse partager surtout ».
Outil : `tools/moteur_sujets.py`. Premier lot : [`lot_2026-11-17.md`](lot_2026-11-17.md). Preuves brutes : [`preuves.csv`](preuves.csv).

## 1. Le problème, ramené à ses parties
- Nos sujets sortent de la tête de Claude. Les trois Reels qui ont fait 46 k à 155 k vues (clé morte, garage, pince) ont 5 à 13 ‰ de partages ; presque tous les autres sont sous 2 ‰ (stats IG du 17/11).
- Un sujet qui marche a deux étages : **demande** (les gens regardent : vues) et **envoi** (les gens l'envoient à quelqu'un : partages). Le frein à main à levier a 56 M de vues ailleurs et 0,5 ‰ de partages : regardé, pas envoyé. C'est ce que h veut éviter.
- Donc chaque sujet doit arriver avec une preuve mesurée des deux étages, prise chez d'autres comptes, avant que Claude n'écrive une ligne.

## 2. Ce que fait le moteur
1. **Récolter** (chaque semaine) : Shorts YouTube qui battent leur chaîne (≥ 2,5x la médiane, ≥ 200 k vues ; 10 chaînes dans `config/moteur_chaines.txt`) + saisie semi-automatique Google/YouTube. `python3 tools/moteur_sujets.py recolter` (cloud).
2. **Mesurer l'envoi** : pour chaque sujet candidat, 2 à 5 vidéos TikTok trouvées par une recherche web limitée à tiktok.com, puis vues, partages, enregistrements de chacune lus sur le Mac (`partages`). TikTok est la seule plateforme qui affiche publiquement le nombre de partages.
3. **Filtrer et noter** (`classer`) : note sur 14, partage d'abord.
   - PE partages ailleurs (0-3), DE vues ailleurs (0-3) : mesurés, calculés par l'outil.
   - GE geste de tous les jours (0-2), DS destinataire immédiat à protéger ou dépanner (0-2), NS « je ne savais pas » (0-2), DV gros plan + coupe + nuit éclairée par l'objet (0-2) : jugés, sur des critères tirés de nos 7 Reels qui ont percé.
   - Portes bloquantes : source primaire lue, vrai (pas un canular), pas déjà fait ; surprise (inversion, 18/11) ; universel (h 18/11 02:53 : le geste vaut partout où l'on conduit, sans loi, paiement, marque ni convention propres à un pays ; public touché à 67 % hors des États-Unis).
   - Retiré : la menace pour le corps dès 0 s (réfutée le 17/11).
4. **Sortir** une liste classée : preuves (liens, vues, partages), source primaire, note par critère, risques.

Ce qui reste à Claude : regrouper les vidéos en sujets, juger GE/DS/NS/DV, lire la source primaire, puis le pitch et le film. Le moteur sert à contraindre Claude, pas à le remplacer : il interdit un sujet sans demande prouvée et sans envoi prouvé.

## 3. Sources : ce qui marche gratuitement, sans compte (essayé le 17/11)
| Source | Résultat | Où |
|---|---|---|
| YouTube, onglet Shorts d'une chaîne (yt-dlp) | marche, vues fiables | cloud ou Mac |
| YouTube, recherche par mots-clés | marche mais trop bruitée (comptines, clips) : écartée | — |
| TikTok, une vidéo dont on a l'adresse (yt-dlp) | marche : vues, **partages**, j'aime, enregistrements | **Mac seulement** (IP du cloud bloquée) |
| TikTok, listes (compte, mot-dièse, « discover ») | exige une connexion : écarté (pas de compte, pas de cookies de h) | — |
| Recherche web limitée à tiktok.com | marche, donne des adresses de vidéos (échantillon non représentatif) | cloud |
| Google/YouTube saisie semi-automatique | marche | cloud |
| Reddit (JSON public) | 403 sans compte, cloud comme Mac | — |
| Reddit, archive arctic-shift | répond, mais expire sur les recherches de titres | à réessayer |
| Instagram Reels d'autres comptes | exige une connexion pour les chiffres : écarté | — |

## 4. Calage sur nos propres Reels : le signal « partages ailleurs » ne prédit rien tel quel
Pour 9 sujets que nous avons déjà publiés, j'ai mesuré les partages ‰ des vidéos TikTok trouvées sur le même sujet et je les ai comparés à nos partages ‰ (IG, par portée).

| Sujet | Partages ‰ ailleurs (TikTok) | Nos partages ‰ |
|---|---|---|
| Clé morte | 5,8 (3 vidéos) | **13,0** |
| Pince (câbles) | 5,8 (1) | 5,2 |
| Garage | 0,3 (1) | **8,2** |
| Eau chaude sur le pare-brise | 1,2 (2) | 0,2 |
| Pédale dure | 3,2 (1) | 0,8 |
| Languette du rétro | 1,2 (1) | 5,7 |
| Appui-tête qui casse la vitre | 0,2 (1) | 0,7 |
| Chiffre du flanc du pneu | 7,7 (1) | 0,0 |
| Essuie-glaces levés | 3,2 (2) | 0,3 |

Corrélation de rang ρ = −0,08 (n = 9) : **aucune**. Lecture : avec 1 à 3 vidéos prises au hasard d'une recherche, le partage d'une vidéo dépend surtout de son compte et de sa manière de raconter, pas du sujet. Deux conséquences dans l'outil : (1) une seule vidéo plafonne la note PE à 2 ; (2) viser au moins 5 vidéos ≥ 100 k vues par sujet avant de croire PE. Confiance que PE devienne prédictif avec 5 vidéos ou plus : environ 40 % ; c'est mesurable au prochain lot.
Autre leçon du calage : le partage ne prouve pas la vérité. La plus forte preuve de partage du lot (112 ‰, 1,7 M de vues) est la « vis dans le pistolet de la pompe », un canular selon Snopes. La porte d'exactitude reste bloquante.

## 5. Le test « moteur contre Claude » (écrit avant tout Reel du test)
- **Deux bras.** Moteur : les 5 premiers sujets éligibles du lot. Claude : 5 sujets proposés par un fil neuf qui suit sa méthode habituelle (skill `cerveau-editorial`, recette) **sans lire `sujets/moteur/`**. Le fil qui a construit le moteur ne propose pas les sujets de Claude : il a vu les données.
- **Jugement à l'aveugle.** `python3 tools/moteur_sujets.py aveugle lot.json claude.json --graine <n>` mélange les 10 sujets (A à J) sans origine. h garde ou tue chacun et classe ses gardés. Mesure immédiate : part des sujets gardés par bras.
- **Production.** Même chaîne pour les deux bras (même recette, même studio), en alternant moteur / Claude, au rythme en vigueur (pas plus de 3 Reels par jour). Le fil qui produit ne dit pas le bras dans la fiche du Reel avant le bilan.
- **Critère principal.** Part des Reels au-dessus de 10 000 vues à H+24, sur au moins 10 Reels (5 par bras). **Critère secondaire** (celui de h) : partages ‰ médians à H+24.
- **Base** : depuis le 15/11, environ 1 Reel sur 4 dépasse 10 k à H+24.
- **Règle de décision, posée d'avance.** Le moteur gagne s'il fait au moins 2 Reels de plus au-dessus de 10 k que Claude sur 5 contre 5, ou une médiane de partages ‰ au moins double. À égalité ou moins : on garde la méthode la moins chère en tokens. Sur 10 Reels, un écart d'un Reel est du bruit : c'est un signal pour décider, pas une preuve.
- **Pronostic écrit avant** (Claude, ce fil) : moteur 2 sur 5 au-dessus de 10 k, Claude 1 sur 5 ; confiance que le moteur gagne selon la règle : 45 %. Ce qui ferait changer ce chiffre : si h garde nettement plus de sujets du moteur à l'aveugle.
- **Confondants connus** : qualité inégale des films (un très bon film sauve un sujet moyen : pneu à 7,7 ‰ ailleurs, 0 chez nous), heure de publication, saison (le givre en novembre).

## 6. Rythme proposé (h décide avant que ça tourne)
Lundi : `recolter` dans le cloud (ou dans la tournée du Mac, avec le radar), recherche des vidéos TikTok par sujet, `partages` sur le Mac, `classer`, lot posté à h. Coût estimé : un fil, environ 40 appels d'outils.
