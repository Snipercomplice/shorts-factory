# Cinq concepts et audit de la grille des sujets (5/11/2026)

Demande de h (5/11 22:01Z, après le refus de l'ép. 33 « 10 and 2 ») : auditer la grille, présenter cinq concepts réellement différents, sans vidéo ni changement de code ou de juge. Niveaux : **fait vérifié** (mesuré ou lu à la source), **observation**, **hypothèse**.

## En bref

- La grille n'a pas mal noté « 10 and 2 » : elle l'a noté exactement selon ce qu'elle mesure. Ses portes **imposent** le schéma que h refuse (habitude → conséquence montrée à 0 s → explication → geste à changer). Un sujet qui ne suit pas ce schéma ne peut pas être éligible.
- Elle ne mesure ni l'intérêt spontané, ni la durée pendant laquelle la question reste ouverte, ni la diversité au-delà des 3 derniers épisodes. Et son juge « indépendant » applique les mêmes règles.
- Sa propre règle d'arrêt est déjà atteinte : les épisodes passés par les portes restent sous 2 ‰ de partages.
- Je recommande le concept **A, « la lumière orange »** (voyant moteur et bouchon de réservoir), puis **B** (pot catalytique). Les détails et les risques sont plus bas.

## 1. Audit : pourquoi « 10 and 2 » arrive premier

### Le calcul (fait vérifié, `tools/sujets.py`, `sujets/file_sujets.json`)
Score = S + E + D + I + H, chaque critère noté de 0 à 3 **par l'auteur de la fiche**, plus un bonus par type mesuré sur nos Reels. `hands1002` a reçu 3 partout, soit 15, plus le bonus « danger_corps » de +1 que ce type avait le 5/11 au matin (meilleur % regardé). Total : 16. Ce soir, le bonus est passé au type « usure_voiture » (n = 2) et le sujet retombe à 15.

Ensuite, le juge sujet Gemini lui a donné **12/12 et 10/10**, avec une prévision de 68 % regardé et de **12 ‰ de partages** (`episodes/en_ep33_tenandtwo/critique_sujet.json`). Notre médiane est de 0,5 ‰, et notre meilleur épisode, l'ép. 29, a fait 1,6 ‰. Cette prévision est donc 7 fois au-dessus de notre meilleur résultat réel.

### Six causes

1. **La grille sature et ne départage plus.** Sur les 10 sujets libres, 4 ont 15 points et 8 ont un 3 sur au moins trois critères (fait vérifié). L'auteur note ses propres fiches, et une fiche qui est écrite est rarement mal notée. Comme les notes ne séparent plus les sujets, le classement se fait sur le bonus de type et sur les portes de faisabilité.

2. **Les portes imposent le schéma refusé (cause principale, fait vérifié dans le brief §0).**
   - E exige « un geste à changer demain », donc chaque sujet finit par un conseil. C'est le passage 19-27 s critiqué par h.
   - P3 exige une « perte visible à 0 s », donc la surprise est consommée dès l'ouverture. C'est le passage 0-6 s critiqué par h.
   - H et P4 exigent que le raton laveur fasse l'erreur puis subisse une punition physique (thrown, smoke, slip…). Cela favorise mécaniquement les sujets où le corps est en danger.
   - Un sujet de pure histoire (enquête, valeur cachée, arnaque, transformation) n'a ni « geste à changer » ni punition physique à 0 s. Il est donc refusé d'office.

3. **Le bonus de type mesure la rétention, pas l'intérêt.** Le type « danger_corps » a reçu +1 pour sa rétention (52 % regardé médian, n = 11) alors que sa médiane de partages est de **0,0 ‰**. Le type qui se partage le plus, « mythe_argent », est à 1,3 ‰ (fait vérifié, `sujets.py --bilan`). La reconnaissance personnelle et le partage, qui sont la priorité éditoriale du 5/11, ne pèsent rien dans le score.

4. **La diversité n'est contrôlée que sur 3 épisodes, et à la main.** L'espacement (P6) ne regarde que les 3 derniers épisodes publiés et la liste `proche_de` écrite par l'auteur. L'ép. 11 (airbag), 22 épisodes plus tôt, ne bloque donc rien. La grille n'a aucune notion d'« univers narratif ». Résultat : 13 des 26 épisodes publiés sont du type « danger_corps » (fait vérifié, `faits`).

5. **Le juge n'est indépendant que de nom.** Son prompt contient le brief §0, le critère du raton laveur et les stats par type (`tools/juges.py`, `consigne_sujet`). Il ne voit pas les notes de l'auteur, mais il applique la même règle, donc il revalide la grille. Nos juges ne prédisent pas les résultats : corrélation +0,30 pour le juge vidéo et +0,07 pour le juge publication (analyste, 5/11). Le juge sujet n'a jamais été calibré.

6. **Rien ne compare les sujets entre eux.** `--prochain` prend le premier sujet éligible, et une file vide déclenche une production (la routine du 5/11 a dessiné une scène pour rendre « 10 and 2 » éligible). Aucune étape ne pose la question « parmi 5 idées très différentes, laquelle donnerait envie ? ».

### Ce qui manque à la grille
- **L'intérêt spontané** : le spectateur se pose-t-il déjà cette question, ou vit-il déjà cette situation, sans nous ? (Reconnaissance, h 5/11.)
- **La durée de la question ouverte** : jusqu'à quelle seconde la dernière question du spectateur reste-t-elle sans réponse ? Le test existe dans lecons.md (3/11) mais pas dans les portes.
- **La structure narrative** et sa variété : enquête, valeur cachée, transformation, fausse piste, rebondissement.
- **La portée** : vues à H+1 et taux de balayage, en plus de la rétention et des partages.

### Ce que disent les données (observations, n petit, confiance faible)
- **La grille échoue à sa propre règle.** Le brief §0 dit de revoir les portes si les épisodes qui y passent n'atteignent pas 50 % regardé et 2 ‰ de partages. Deux épisodes publiés y sont passés : ép. 23 (55 %, 0 ‰) et ép. 24 (64 %, 1,05 ‰). Les deux sont sous 2 ‰.
- **Le meilleur épisode est sorti hors de la file.** L'ép. 29 (filet arraché, un procédé à regarder se dérouler, ni danger pour le corps ni conseil) a fait **10 572 vues, 69 % regardé et 1,6 ‰ de partages** (dernier relevé IG). Les ép. 30 et 31, pilotes eux aussi, sont dans la médiane (environ 2 100 vues). Être hors de la file ne suffit donc pas.
- **Les meilleurs partages viennent de sujets d'argent du quotidien** : ép. 14 roue libre (3,3 ‰), ép. 22 essence premium (4 228 vues, 67 %, 3,1 ‰), ép. 9 chauffer le moteur (1,8 ‰). C'est un signal qui va dans le sens de la direction de h (factures, consommation, décisions au garage), sans être une preuve.

**Hypothèse à tester** (formulée par h) : nous gagnerons plus en racontant des histoires sur ce qui préoccupe les automobilistes qu'en expliquant des mécanismes. Ce qui ferait changer d'avis : un concept de ce type qui retombe à la médiane (environ 2 100 vues, 50 %, moins de 1 ‰) sur 3 épisodes.

## 2. Cinq concepts

Chaque concept a une structure narrative différente, et aucun ne finit par « fais plutôt ceci ». Le catalogue a été vérifié : aucun de ces mécanismes n'a été traité. Le plus proche est l'ép. 19 (portée des phares), signalé au concept D.

### A. « La lumière orange » : le voyant moteur et le bouchon du réservoir
*Structure : enquête avec fausse piste, puis délai.*
- **Qui est concerné** : presque tout conducteur a vu un jour le voyant moteur s'allumer, et sait qu'il ne sait pas ce qu'il veut dire.
- **Problème ou coût** : la peur de la facture. La réparation la plus fréquente derrière ce voyant est le pot catalytique, à 1 304 $ en moyenne (CarMD 2024, données 2023).
- **Découverte** : dans le même classement, la 7e cause est le bouchon du réservoir mal serré : 25 $. Puis vient le rebondissement : on le resserre, et le voyant **reste allumé**. Le manuel Toyota dit : « The indicator lamp goes off after driving several times. » La voiture vérifie elle-même l'étanchéité du réservoir sur plusieurs trajets.
- **Histoire visuelle** : le voyant s'allume, des factures imaginaires défilent (moteur, catalyseur), puis le calculateur « renifle » le réservoir à la recherche de vapeurs qui fuient, et un bouchon n'a pas fait clic. On resserre : le voyant reste allumé, des jours passent, la tension monte, et il s'éteint seul. La question « il va s'éteindre ? » reste ouverte jusqu'au dernier tiers.
- **Pourquoi partager** : on l'envoie à l'ami qui a paniqué devant ce voyant ou qui a payé un diagnostic pour un bouchon.
- **Risques** : ne jamais dire « c'est toujours le bouchon » (c'est une cause parmi d'autres, 7e sur 10). Un voyant qui **clignote** veut dire qu'il faut s'arrêter, et ça doit être dit en description. Le test d'étanchéité est à décrire sans détail technique faux : la méthode (pression ou dépression) varie selon la marque.
- **Sources** : CarMD Vehicle Health Index 2024 (stg.carmd.com/pdf/VHI/2024/CarMD_Index_APR24_042424.pdf) ; manuel Toyota Highlander 2007 p. 48 (manualowl.com).

### B. « Plus précieux que l'or, sous ta voiture » : le pot catalytique
*Structure : valeur cachée, puis l'économie d'un vol.*
- **Qui est concerné** : tout propriétaire, et en premier ceux qui ont entendu parler d'un vol dans leur rue (Prius, pick-up).
- **Problème ou coût** : remplacer un pot volé coûte de 1 000 à 3 500 $ (NICB 2023). La déclaration de sinistre moyenne est de 2 900 $ (State Farm 2024).
- **Découverte** : dans une boîte rouillée sous la voiture, il y a un nid d'abeilles en céramique recouvert de quelques grammes de platine, de palladium et de rhodium. Le rhodium valait environ 440 $ le gramme en 2022. Rebondissement : les vols ont chuté de 74 % entre le 1er semestre 2023 et celui de 2024 (State Farm), au moment où le prix des métaux baissait. C'est la bourse qui commandait les voleurs.
- **Histoire visuelle** : on zoome de la voiture au pot, puis du pot au nid d'abeilles, puis aux grammes sur une balance avec un compteur en $. Ensuite viennent les courbes du prix du métal et des vols, qui montent et retombent ensemble.
- **Pourquoi partager** : « tu gares un lingot » ; on l'envoie à l'ami qui a une Prius.
- **Risques** : ce ne doit **jamais** devenir un tutoriel de vol (aucun geste de découpe). Les prix de 2022 sont datés, et la tendance en baisse rend le sujet moins actuel. Les sujets de type « curiosité » ont été faibles chez nous (45 %), ce qui fait douter de la pertinence personnelle (confiance moyenne).
- **Sources** : Insurance Journal 12/5/2023 (NICB : 16 660 vols en 2020, 64 701 en 2022) ; Autobody News 26/9/2024 (State Farm) ; Yahoo News d'après Waste Advantage et Ecotrade (grammes et prix).

### C. « Ce qu'il y a derrière ta boîte à gants » : le filtre d'habitacle
*Structure : révélation d'un objet, et l'écart de prix.*
- **Qui est concerné** : quiconque a fait une vidange et s'est vu proposer « un filtre d'habitacle » sans savoir ce que c'est.
- **Problème ou coût** : jusqu'à « $50 or more at dealerships » (AAA) pour une pièce vendue bien moins cher en magasin. S'y ajoutent l'odeur et le souffle faible de la ventilation.
- **Découverte** : sur beaucoup de voitures, le filtre est derrière la boîte à gants et se change sans outil. Le filtre usé sort plein de feuilles, de brindilles et d'insectes (AAA). Tout l'air qu'on respire dans la voiture est passé par là.
- **Histoire visuelle** : on suit le trajet de l'air, de la grille sous le pare-brise jusqu'au visage du conducteur. La boîte à gants s'ouvre, on pince les côtés, et le filtre sort brun de feuilles. Il est posé à côté d'un filtre neuf, avec les deux prix.
- **Pourquoi partager** : on l'envoie à celui qui vient de payer, ou à celui qui a des allergies.
- **Risques** : l'emplacement dépend du modèle (parfois sous le capot), donc dire « sur beaucoup de voitures ». Les prix sont à resourcer à la date de production. La fin peut glisser vers le conseil : il faut finir sur l'image du filtre, pas sur « fais-le toi-même ». La vidange est un univers proche de l'ép. 24.
- **Sources** : AAA Central Penn, « Change your cabin air filter ».

### D. « Le jaune revient » : les phares opaques
*Structure : transformation à l'écran, puis une réparation qui se défait.*
- **Qui est concerné** : les propriétaires de voitures de plus de 3 à 5 ans. La voiture américaine moyenne a 11,6 ans (AAA 2018).
- **Problème ou coût** : on voit mal la nuit, et une optique neuve d'origine coûte cher.
- **Découverte** : un phare opaque ne donne plus que **20 %** de la lumière d'un phare neuf, et 22 % en feux de croisement (AAA, 2018). Une rénovation remonte à environ **70 %** seulement. Le jaune revient parce que le vernis anti-UV d'usine a disparu avec le ponçage (mécanisme décrit par les fabricants de produits, confiance moyenne, à sourcer à la source primaire).
- **Histoire visuelle** : le faisceau sur la route raccourcit à mesure que l'optique jaunit. Le ponçage se fait couche par couche, et l'optique redevient claire, ce qui est très satisfaisant à regarder. Puis vient un accéléré des mois qui passent, et le jaune remonte.
- **Pourquoi partager** : on l'envoie à l'ami du « truc du dentifrice ».
- **Risques** : c'est le même univers que l'ép. 19 (voir la nuit), donc à espacer. Le mécanisme du vernis repose aujourd'hui sur des sources commerciales.
- **Sources** : AAA Colorado, 20/12/2018 (« Study: Cloudy Headlights 80% Less Effective »).

### E. « 2,45 millions de compteurs menteurs » : le kilométrage trafiqué
*Structure : enquête de détective, où l'usure contredit le compteur.*
- **Qui est concerné** : quiconque achète ou vend une voiture d'occasion, ou conseille un proche qui en achète une.
- **Problème ou coût** : environ **3 300 $** de valeur perdue par voiture concernée (Carfax, 12/2025).
- **Découverte** : environ 2,45 millions de voitures en circulation aux États-Unis auraient un compteur reculé, soit 14 % de plus en un an. La hausse vient du passage au **compteur numérique** et d'outils bon marché. On croit le numérique inviolable, alors qu'il est devenu plus facile à modifier.
- **Histoire visuelle** : les chiffres du compteur défilent à l'envers et la voiture « rajeunit ». Mais les indices restent : pédale lisse, volant usé, siège affaissé. Le spectateur joue au détective.
- **Pourquoi partager** : on l'envoie à l'ami qui achète une occasion ce mois-ci.
- **Risques** : Carfax vend des rapports d'historique, c'est une source intéressée, et le chiffre est une estimation (confiance moyenne). Les indices d'usure sont à sourcer (page NHTSA sur la fraude au compteur). Aucune méthode de fraude ne doit être montrée.
- **Sources** : Claims Journal 24/12/2025 (communiqué Carfax).

## 3. Comparaison et recommandation

Les notes ci-dessous sont **mon jugement** de 1 à 5, pas un calcul : c'est un outil de discussion, pas une nouvelle grille.

| | Pertinence personnelle | Enjeu | Surprise | Potentiel visuel | Question ouverte jusqu'à |
|---|---|---|---|---|---|
| A voyant et bouchon | 5 | 4 | 4 | 3 | dernier tiers (s'éteindra-t-il ?) |
| B pot catalytique | 3 | 4 | 5 | 5 | milieu, puis rebondissement de la bourse |
| C filtre d'habitacle | 4 | 3 | 3 | 4 | révélation vers 60 % |
| D phares | 4 | 3 | 3 | 5 | rebondissement final (le jaune revient) |
| E compteur | 3 | 4 | 4 | 4 | indices jusqu'à la fin |

**Recommandation : A**, avec une confiance moyenne.
- C'est le seul concept où le spectateur a déjà vécu la situation et ressenti la peur. C'est le critère « se reconnaître » posé par h le 5/11.
- C'est une histoire de facture évitée, dans la lignée de nos meilleurs partages (ép. 14, 22).
- Le rebondissement du voyant qui reste allumé garde la question ouverte au-delà de la moitié. C'est le test de lecons.md du 3/11.

**Second choix : B**, plus spectaculaire mais moins personnel.

Ce qui me ferait changer d'avis : un retour de h ou de GPT disant que « voyant moteur » est un sujet vu partout. La surprise tomberait alors à 2, et D ou E passeraient devant.

**Gestes suivants, proposés sans rien produire ni modifier dans le code :**
1. h choisit un concept, ou en rejette plusieurs.
2. Pour le concept choisi : une page avec le déroulé en étapes et la seconde où la dernière question se ferme. On s'arrête si elle se ferme avant la moitié.
3. Ensuite seulement, h autorise la production.
4. La refonte de la grille (comparer des concepts entre eux, intérêt spontané, diversité sur 10 épisodes, juge sans les règles de l'auteur) est une décision séparée, après ce choix.

Le gel de production est écrit en tête de `plans/routine_consigne.md` depuis le 5/11 22:05Z : la routine de 7 h 40 ne produira rien tant que h n'a pas choisi.
