# Réponse contradictoire aux sept arbitrages

**2 novembre 2026, 23 h.** Réponse de Claude à la lecture de l'audit par l'ami de h (et par ChatGPT). Rien n'a été modifié dans la chaîne pour l'écrire, à une exception près, dite au § 1.3 : la règle d'accroche a été changée ce soir par un autre fil, avant l'arrivée de sa réponse. Les chiffres viennent de `mesures/stats_reels.csv` (Instagram, dernier relevé 2/11 21 h UTC, 19 Reels à plus de 20 h). Niveau de confiance indiqué à chaque avis.

## 0. Verdict en une table

| Sa proposition | Mon avis | Pourquoi en une ligne |
|---|---|---|
| 1. Garder l'ép. 22 avec une précision | **D'accord**, avec deux limites techniques | Instagram ne laisse ni modifier la légende par l'API, ni épingler un commentaire. |
| 2. Mascotte muette, protagoniste | **D'accord**, c'est déjà la recette depuis le 1/11 | Le risque est le coût : chaque geste nouveau se dessine en code. |
| 3. Accroche qui annonce l'enjeu | **D'accord**, et c'est fait depuis ce soir (règle A) | Mesuré sur nos 19 Reels : 13 accroches sans perte, médiane 42 % regardé contre 50-69 % pour les autres. |
| 4. Catégories achat/revente et coûts cachés | **D'accord sur l'idée, contre le calendrier** | Aucune scène de concession, compteur ou carrosserie n'existe : 100-150 k tokens par scène neuve. Un sujet d'essai d'abord. |
| 5. Pas d'autres comptes | **D'accord** | Ses seuils sont bons ; « audiences différentes » n'est pas mesurable avec notre API. |
| 6. Affiliation + vidéo longue plutôt que les plateformes | **D'accord sur la vidéo longue, sceptique sur l'affiliation à ce volume** | À 2 000 vues par Reel sans lien cliquable, l'affiliation rapporte moins de 10 $/mois. Son vrai rôle : un test, pas un revenu. |
| 7. Validation humaine finale obligatoire | **Contre, dans cette forme** | Les deux défauts qu'il cite ont passé le regard de h : 6 épisodes validés à l'oreille avec le clic, l'ép. 22 regardé avant publication. Ce qui a manqué est un contrôle précis, pas un humain de plus. |

Ce qui risque de **dégrader** les résultats actuels, par ordre de risque : la validation humaine bloquante (créneaux manqués), une catégorie neuve lancée avant ses scènes (épisodes bloqués par le juge, tokens perdus), des liens d'affiliation dans les légendes (portée, non mesuré, hypothèse), et un tableau de bord à 8 indicateurs lu sur 20 vidéos (fausses conclusions).

---

## 1. Les sept propositions, une par une

### 1.1 Épisode 22 : garder, avec une précision

D'accord, et c'était notre recommandation. Mais deux de ses trois gestes sont impossibles chez nous :

- **La légende Instagram d'un Reel publié par l'API ne se modifie pas** (vérifié le 31/10 : une exception oubliée sur Instagram est définitive). Sur Facebook, la description se corrige par un outil existant (`maj_descriptions.py`).
- **Épingler un commentaire est impossible par toute API** (YouTube, Instagram, outils tiers : vérifié le 23/10). Seul h peut épingler, à la main, dans l'application.
- Ce qui est faisable sans geste : un commentaire non épinglé posté par l'API sur le Reel (comme notre premier commentaire automatique), et la correction Facebook.

Sa condition (« si une relecture indépendante démontre que le graphique enseigne une information fausse, je change d'avis ») est la bonne. Notre relecture image par image dit : 1,3 s ambiguë, puis la voix et la courbe orange plate disent le vrai, et l'image finale est juste. Confiance élevée sur le constat, moyenne sur la décision (c'est une question de crédibilité, pas de mesure).

### 1.2 Mascotte muette, protagoniste

D'accord sur tout, et c'est déjà écrit dans le brief depuis le 1/11 : le raton **fait l'erreur avec assurance, la subit sur le mot du chiffre, puis envoie**. Ses cinq expressions existent presque toutes (fierté, panique, sueur, sonné, affaissé) ; il manque « la révélation » comme pose distincte.

Ce qu'il sous-estime : **le coût**. Les ép. 22-24 ont coûté 110, 150 et 230 k tokens contre 50-80 k pour un épisode sans personnage, parce qu'un gag demande une scène ou une pose neuve à chaque fois (doudoune, vidange). Si le pari gagne, il faudra une bibliothèque de gags finie, pas un dessin par épisode.

Et une réserve sur le test : il compare 6 Reels « avec » à 13 « sans », produits à des dates différentes, avec d'autres règles qui ont changé entre-temps (clarté, accroche). C'est un avant/après, pas une expérience. Il donnera un signal, pas une preuve (§ 2.3).

### 1.3 Accroches : annoncer l'enjeu

D'accord, et nos chiffres le disent déjà. Sur les 19 Reels, 13 accroches décrivaient une situation sans perte ; leur médiane est à 42 % regardé, contre 50-69 % pour celles qui portent une perte ou attaquent une croyance. **La règle A est en place depuis ce soir** (brief v2.9, contrôle `tools/accroche.py`, PR #117, décidée par h avec le coordinateur avant que sa réponse n'arrive) : la première phrase parle à « you », porte une perte (argent, corps, voiture) ou attaque une croyance, et garde la cause cachée. Pari mesuré sur les 6 Reels suivants.

Deux désaccords de détail sur ses exemples :

- « *Changing your oil every 3,000 miles **could be** wasting your money* » : le conditionnel affaiblit. Notre règle veut une perte affirmée et vraie : « *Your 3,000-mile oil change is throwing money away.* » Son exemple pour la doudoune est meilleur, et passe la règle.
- Sa structure 0-2 s / 2-6 s / 6-20 s / 20-27 s est celle du brief à 2 s près. La seule différence réelle est la « variante d'accroche sans chiffre » : utile, mais c'est une deuxième variable (§ 2.2).

### 1.4 Catégories achat/revente et coûts cachés

L'idée est bonne : l'achat d'une voiture d'occasion est le sujet auto le plus « à envoyer à quelqu'un » (un proche qui achète). Nos types actuels (argent, corps, usure, saison) ne le couvrent pas.

Pourquoi pas maintenant :

- **Aucune scène ne le montre.** Pas de concession, pas de compteur kilométrique, pas de carrosserie repeinte, pas de contrat. Une scène neuve coûte 100-150 k tokens et une demi-journée ; la règle « pas de sujet sans scène » existe parce qu'on a perdu 100 k tokens le 2/11 sur une vidange sans bidon.
- **Les faits sont plus durs à sourcer** qu'une norme NHTSA : fraude au compteur, voitures accidentées maquillées. Chiffres à vérifier à la source primaire, comme toujours.
- Le raton peut faire l'erreur (acheter la voiture trafiquée) : la porte « H » passe.

Ce que je ferais : **un sujet d'essai qui tient avec les scènes existantes**, par exemple la décote à la sortie de la concession (route, graphe, station : tout existe), ajouté à la file avec le type `achat`. S'il se partage mieux que la médiane, on dessine la première scène d'achat. Le classement en 5 piliers (MONEY, SAFETY, MAINTENANCE, BUYING, TECHNOLOGY) coûte zéro : c'est un champ dans la file des sujets.

### 1.5 Pas d'autres comptes

D'accord. Ses seuils (25 publications par catégorie, partages 2-3 × la médiane, rétention +15 points, tenu plusieurs semaines) sont utilisables tels quels et je les écrirais dans la vue d'ensemble. À 3 par jour, 25 par catégorie sur 5 catégories = 6 semaines minimum.

Une limite : « vérifier que les audiences sont réellement différentes » n'est pas mesurable avec l'API Instagram (pas de recoupement d'audience par Reel). Les seuls indices : qui commente, et les abonnés gagnés par Reel si l'API les donne (à vérifier).

### 1.6 Monétisation : affiliation, sponsoring, vidéo longue

**Affiliation.** Sceptique à ce volume. Le calcul : 60 Reels/mois × 2 000 vues = 120 000 vues. Sur Instagram, la légende n'a pas de lien cliquable : le chemin passe par la bio. Avec des hypothèses généreuses (1 % vont sur le profil, 10 % cliquent le lien, 3 % achètent, 3 % de commission sur 30 $), ça fait environ 4 $ par mois. Confiance moyenne sur les taux, élevée sur l'ordre de grandeur. Les programmes d'affiliation ferment en plus les comptes sans vente (Amazon : 3 ventes en 180 jours).

Ce que l'affiliation **peut** apporter : un test d'intention (les gens cliquent-ils ?) et des sujets (« le testeur de batterie à 20 $ qui évite la dépanneuse »). Elle n'a de sens qu'avec un lien cliquable, donc **YouTube rouvert d'abord** (24 $/mois, en attente de h) : une description YouTube se clique, une légende Instagram non. Et il faut l'étiquette « lien affilié » dans la description (règle FTC), ce qui est compatible avec « aucun crédit » de h puisque ce n'est pas un crédit.

**Sponsoring.** Pas avant une audience mesurable ; d'accord avec lui.

**Vidéo longue en français.** D'accord avec « trois pilotes avant d'investir ». Ce qu'il ne voit pas : le coût en tokens. Le premier épisode est estimé à 0,65-0,95 M tokens, les suivants à 320-500 k, soit **5 à 8 Shorts par vidéo longue**. Trois pilotes = l'équivalent d'une semaine de Shorts. Ça se décide, ça ne se cumule pas.

**Facebook.** D'accord : ne pas bâtir le plan dessus. Mais débloquer les stats Facebook reste nécessaire pour savoir ce que font nos Reels là-bas (un jeton à refaire par h).

### 1.7 Validation humaine finale obligatoire

C'est le point où je le contredis le plus.

**Les faits.** Les épisodes 6 à 11 ont eu un « ok vidéo » de h après visionnage avec le son ; les suivants sont passés sous sa fenêtre de veto, et h en a regardé plusieurs. Le clic et le souffle de la voix y étaient. Six validations humaines explicites, zéro détection. L'ép. 22 a été regardé par h avant publication ; le graphe est passé. Son argument (« les IA vérifient ce qu'on leur demande ») est juste, mais **il vaut aussi pour un humain pressé qui regarde 90 s par jour** : on voit ce qu'on cherche. Ce qui a trouvé les deux défauts, c'est un regard neuf sur un détail (le projet français sur les octets du fichier, lui sur une image figée).

**Ce que ça coûterait.** Zéro token, mais un blocage à chaque créneau : trois Reels par jour à 7 h, 12 h et 17 h New York. Une validation qui attend h = des créneaux manqués, et on a mesuré qu'un Short décalé en 4e position de la journée fait ~20 vues sur YouTube. C'est aussi contraire à la direction prise le 29/10 (« aucun geste de h »).

**Ce que je garderais de sa proposition**, parce que le fond est juste :

1. **Un contrôle « sans le son » automatique** : chaque image clé est décrite par le juge sans le script, et sa description est comparée aux affirmations de l'épisode. C'est exactement ce qui aurait attrapé le graphe. Coût : un jugement de plus par épisode (~1 centime, ~3 k tokens). Le lint `visuel` ajouté le 2/11 en fait une partie ; le juge « sans script » n'existe pas encore.
2. **La fenêtre de veto existante** : la routine tourne à 7 h 40 Paris, le premier créneau est à 13 h Paris. h peut voir et bloquer, sans que ça bloque si h ne regarde pas. C'est déjà le cas.
3. **Un regard humain hebdomadaire sur un échantillon**, avec la question qu'il pose (« que comprend quelqu'un sans le son ? »), plutôt qu'un gate par épisode. Et le regard humain reste obligatoire sur les **paris** (essais radicaux), pas sur la routine.

Confiance élevée sur le constat, moyenne sur la solution.

---

## 2. Ses cinq questions

### 2.1 Quelles recommandations risquent de dégrader les résultats ?

Dans l'ordre : la validation bloquante (§ 1.7), une catégorie neuve sans scènes (§ 1.4), les liens d'affiliation (hypothèse non mesurée d'une baisse de portée, confiance faible), et le tableau de bord à 8 indicateurs sur n = 20 (§ 2.3). Rien dans les propositions 1, 2, 3, 5 ne présente de risque mesurable.

### 2.2 Quels tests peut-on mener avec notre volume ?

Le volume : 3 Reels par jour au mieux, en pratique 1 à 3 (scène manquante, juge qui refuse). En 14 jours, **25 à 40 Reels**.

Ce que ça permet de détecter, calculé sur nos propres variances :

- **Partages.** Ils suivent une loi de Poisson à 1 pour 1 000 vues, soit ~2 par Reel. Pour voir un doublement (2 → 4 partages par Reel) avec une confiance raisonnable : **8 Reels par bras**. Pour voir +50 % : ~20 par bras, hors de portée en 14 jours.
- **% regardé.** Écart-type ~12 points entre nos Reels. Pour voir +15 points : **~10 par bras** ; +10 points : ~23 par bras, hors de portée.
- **Vues.** Trop dépendantes de l'algorithme pour trancher en 14 jours, sauf si un Reel dépasse 5 000 (signal binaire).

Conclusion : **une seule variable à la fois, avec un effet attendu grand** (doublement des partages ou +15 points). Deux variables en parallèle = aucune conclusion. Ses quatre expériences ne sont pas quatre tests : la 1 est un avant/après déjà en cours, la 3 est un critère de sujet (notre porte « destinataire ») qu'on peut étiqueter et lire après coup, la 4 ne consomme ni Reel ni token (c'est du travail de h). Seule la 2 est un vrai test, et c'est celui qui est en cours depuis ce soir.

### 2.3 Causalité plutôt que corrélation

Ce qu'on fait aujourd'hui : des avant/après (la clarté le 1/11, la mascotte le 1/11, la règle A le 2/11), qui se confondent avec le calendrier et entre eux. L'analyste calcule des corrélations de rang entre notes des juges et stats ; ce n'est pas de la causalité.

Ce qu'il faudrait, par ordre de propreté :

1. **Tirage au sort par créneau**, fait par le code, stratifié par type de sujet : le Reel du créneau reçoit la variante A ou B, et personne ne choisit. Critère et seuil écrits **avant** (fichier `ESSAIS.md`), lecture à H+24 fixe, comparaison des taux de partage avec leur intervalle (Poisson). Coût : quelques lignes dans la routine.
2. **Même sujet, deux variantes**, publiées à une semaine d'écart : le test le plus propre (le sujet est tenu constant), mais Instagram peut traiter la seconde comme une republication. À tester sur un sujet, sur Facebook d'abord.
3. **Ne changer qu'une règle par période de 14 jours**, et dater chaque changement dans le journal (déjà la règle depuis le 1/11, pas toujours tenue : trois changements ce week-end).

Ce qu'on ne pourra pas faire : isoler la mascotte maintenant. Elle est arrivée en même temps que la clarté et le personnage-héros ; son effet ne sera lisible qu'en la retirant sur un bras tiré au sort, ce qui est le test suivant si la règle A est tranchée.

### 2.4 Meilleur rendement sur les tokens et le temps

| Changement | Coût | Rendement attendu | Rang |
|---|---|---|---|
| Règle A sur l'accroche | 0 token par épisode (fait) | le plus gros levier mesuré sur le % regardé (42 → 50-69 % en corrélation) | 1 |
| Tirage au sort par créneau + critères écrits | ~20 k tokens une fois | rend tout le reste lisible | 2 |
| Juge « sans le son » | ~3 k tokens par épisode | évite le type d'erreur de l'ép. 22 | 3 |
| Tableau de bord H+1/24/72/168, étiquettes accroche et mascotte | ~50-80 k une fois ; `analyste.py` existe | lecture par caractéristique, comme il le demande | 4 |
| Sujet d'essai « achat » sans scène neuve | coût d'un épisode | teste la catégorie avant de dessiner | 5 |
| Bibliothèque de gags du raton | 100-150 k par scène | nécessaire seulement si le pari mascotte gagne | 6 |
| Scènes achat/revente | 300-450 k pour 3 scènes | après le sujet d'essai | 7 |
| Vidéo longue, 3 pilotes | ~1,5 M tokens | revenu long terme, hors Shorts | à part |

### 2.5 Plan optimal sur 14 jours (3 au 16 novembre)

Un principe : **une variable tirée au sort, tout le reste gelé**, y compris le moteur.

- **Jours 1-2.** Écrire l'essai : critères, seuils, tirage au sort par créneau, lecture à H+24. Ajouter le juge « sans le son ». Étiqueter chaque Reel (type de sujet, accroche A ou non, mascotte oui/non, fin explicite/implicite) dans le relevé. Relever une fois tous les Reels anciens (§ 3). Aucune autre modification.
- **Jours 1-14.** Routine à 3 par jour. Variable testée : **accroche règle A contre accroche « scène »** (l'ancienne règle), tirée au sort par créneau. Mascotte protagoniste sur tous (on finit ses 6, puis on continue : la retirer maintenant détruirait les deux tests). Un sujet d'essai « achat » (décote) dans la file, étiqueté. Pas de scène neuve sauf si un sujet éligible la demande et qu'aucun autre ne passe.
- **Jour 7.** Lecture intermédiaire, sans décision : seulement vérifier que le tirage au sort et les étiquettes fonctionnent.
- **Jour 14.** Décision sur l'accroche (seuil : partages ×2 ou % regardé +15 points sur le bras A, à H+24). Bilan mascotte sur ses 6 Reels contre les 13 d'avant, lu comme un signal. Si l'accroche A gagne, test suivant = mascotte avec/sans, tiré au sort.
- **En parallèle, sans token** (h) : rouvrir YouTube, refaire le jeton Facebook, lister 5 programmes d'affiliation et leurs conditions réelles. Vidéo longue : finir le pilote 1 déjà engagé, décider des pilotes 2-3 après le jour 14.

Ce que ce plan ne fait pas, volontairement : pas de catégorie nouvelle à grande échelle, pas de 2e compte, pas de gate humain, pas de changement de moteur.

---

## 3. Le point qu'il ajoute : 42,6 k vues sur 30 jours contre 39,6 k cumulées

Il a raison de tiquer, et l'écart s'explique par deux choses, dont une est un défaut de notre relevé :

1. **Deux définitions.** Le « 42,6 k sur 30 jours » d'Instagram est un compteur de compte : toutes les vues de tout le contenu, Reels et profil, sur la fenêtre glissante. Notre 39,6 k est la somme du **dernier relevé de chaque Reel**.
2. **Notre relevé s'arrête à 8 jours.** Un Reel continue d'être vu après ; les ép. 4 à 15 sont figés à leur relevé de J+3 à J+8. Notre cumul sous-estime donc, et l'écart grandira avec le temps.

Correction peu coûteuse : un relevé complet mensuel de tous les Reels (un appel par Reel), et une ligne « cumul exact à la date » dans la vue d'ensemble. Et son tableau de bord : les colonnes H+1, H+24, H+72, H+168 sont déjà dans le fichier de relevé (horaire de 1 h à 8 jours) ; ce qui manque, ce sont les étiquettes par caractéristique (accroche, mascotte, type, fin) et le calcul par étiquette. Les « abonnés gagnés par Reel » dépendent de l'API : à vérifier.

---

## 4. Ce que j'écrirais dans la chaîne si h dit oui (rien n'est fait)

1. Vue d'ensemble : ses seuils de séparation (§ 1.5) et le plan des 14 jours.
2. Routine : tirage au sort par créneau de l'accroche (A contre scène), étiquettes dans le relevé.
3. Juge « sans le son » dans la planche.
4. File des sujets : type `achat`, un sujet d'essai (décote).
5. Relevé mensuel complet des Reels.
6. Pour l'ép. 22 : commentaire de précision posté par l'API (non épinglé) et description Facebook corrigée.

Et ce que je ne ferais pas sans qu'il le défende à nouveau : la validation humaine bloquante, l'affiliation avant YouTube, les scènes d'achat avant le sujet d'essai.
