# Under the Hood : audit complet du projet

**État au 2 novembre 2026.** Rédigé pour toi, après ton retour sur les trois derniers Reels. « Nous » désigne h et Claude, l'IA qui fait tourner la chaîne. Aucun mot de passe, clé, jeton ni identifiant de compte n'y figure. Chaque chiffre vient de nos relevés automatiques ; quand c'est une estimation ou un avis, c'est écrit avec un niveau de confiance.

> **Erratum du 2/11 au soir**, après relecture par un regard extérieur (détail : `reponse_2_corrections_2026-11-02.md`) :
> 1. Les liens en description et en commentaires des Shorts YouTube ne sont pas cliquables (depuis août 2023). Seul un lien « vidéo associée » vers une vidéo longue de la même chaîne l'est.
> 2. Facebook Content Monetization est un programme sur invitation, avec un formulaire d'intérêt ; les seuils « 10 000 abonnés et 600 000 minutes » du § 8.1 sont ceux des anciennes coupures publicitaires, pas la condition actuelle.
> 3. « 3 Shorts par journée américaine, jamais un 4e » est une règle interne provisoire tirée de deux journées mesurées, pas une loi de l'algorithme.
> 4. YouTube Partner Program : à partir du 1/2/2027, les nouvelles chaînes devront atteindre 8 000 h de visionnage sur 365 jours ou 20 M de vues Shorts sur 90 jours (1 000 abonnés toujours requis) ; les chaînes déjà admises gardent leur statut ; les publicités sur Shorts demandent 10 M de vues sur 90 jours pour tous.
> 5. Nos vues YouTube (§ 5) sont les vues publiques affichées, pas les vues qualifiées de la monétisation.
> 6. Les abonnés gagnés ne sont pas mesurés ; ils le seront.

---

## 0. En une page

- **Le produit.** Des Shorts verticaux de 25 à 35 s, en anglais, qui expliquent une erreur courante d'automobiliste et ce qu'elle coûte (argent, sécurité, usure). Compte public : Under the Hood, @underthehoodcars (Instagram) et @Underthehoodcars (YouTube), plus une Page Facebook.
- **Le volume.** 24 épisodes produits depuis le 18 octobre. 20 ont un relevé automatique sur Instagram (et sont aussi sur Facebook), 10 sont sur YouTube. Tu en as vu 3 : les épisodes 22, 23 et 24.
- **L'audience.** 39 600 vues Instagram cumulées. Médiane d'environ 2 100 vues par Reel, plafond à 3 956 (ép. 22, l'essence premium). YouTube : 13 400 vues sur 10 Shorts.
- **La fabrication.** Tout est automatique, du sujet à la publication. Claude écrit, un moteur d'animation maison dessine, Gemini fait la voix et note chaque étape, et des scripts publient seuls aux créneaux. h donne la direction et peut bloquer une vidéo. Il ne monte rien et ne fait aucun geste de publication.
- **L'argent.** 0 € de revenu à ce jour. Les dépenses sont faibles (§ 8). Aucun seuil de monétisation n'est encore atteint.
- **Le vrai blocage.** Les partages. Il y a environ 0,5 partage pour 1 000 vues en médiane. Les Reels qui décollent sur Instagram tournent entre 10 et 30 pour 1 000. Tant que ce chiffre ne bouge pas, chaque Reel reste autour de 2 000 vues.
- **Ce qu'on te demande.** Ton avis sur les questions du § 11, en particulier : comment rendre un explicatif auto « à envoyer à quelqu'un », et si la marque doit rester une seule chaîne.

---

## 1. Ce que tu as vu, et ce qui manquait dans le cadre

Tes trois chiffres sont justes, mais ils n'ont pas été pris au même âge :

| Épisode | Ce que tu as vu | Âge du Reel au moment de ton relevé | Notre dernier relevé (2/11, 21 h UTC) |
|---|---|---|---|
| 24 · vidange tous les 3 000 miles | 1 100 vues, 8 j'aime | moins de 2 h | 480 vues à H+1, relevé suivant à venir |
| 23 · doudoune et ceinture | 2 100 vues, 19 j'aime | ~1 jour | 2 181 vues, 55 % regardé, 0 partage |
| 22 · essence premium | 3 900 vues, 72 j'aime | ~1,5 jour | 3 956 vues, 67 % regardé, **13 partages** |

Ta conclusion tient : l'ép. 22 fait mieux, et c'est surtout par les partages (13 contre 0). Mais l'ép. 24 n'avait que quelques heures. Il faut comparer à H+24, ce que notre relevé fait déjà (§ 5).

Avant ces trois-là, il y a 17 autres Reels, et quatre changements de style : animation codée, images générées par IA (FLUX), 3D en hologramme, puis la 2D actuelle depuis le 29/10. La mascotte est arrivée à l'ép. 22, le 1er novembre, et ne fait l'erreur elle-même que depuis l'ép. 23. Ce que tu as vu est donc la toute dernière version.

---

## 2. Réponses à tes trois questions

### 2.1 Images, animations, voix et sous-titres : automatiques de bout en bout ?

Oui, avec une nuance sur le mot « automatique ».

- **Images et animations.** Elles sortent d'un moteur 2D écrit dans le dépôt, appelé `flat2d` : des scènes dessinées en code vectoriel (route, rue, coupe moteur, graphe, habitacle, pompe, garage, personnage…), une vingtaine aujourd'hui. Pour chaque épisode, Claude écrit un **découpage plan par plan** : quelle scène, quel cadrage, quel geste sur quel mot. Le moteur calcule l'animation et le rendu se fait en ~4 min dans le cloud. Aucune image n'est générée par IA : c'est ce qui garde le dessin exact et sans logo de marque.
- **Le raton laveur « UH ».** C'est un personnage du moteur, avec des poses et des actions comiques (glisser, être projeté, fumée, sueur…). Depuis le 1/11, il **fait l'erreur et la subit** : par exemple, il s'attache fièrement sur sa doudoune ; au choc, elle s'écrase, la sangle pend et il est projeté.
- **Voix.** Gemini TTS (Google), voix « Kore », générée à partir du texte. Un contrôle refuse une voix avec un mot manquant, un débit trop rapide ou un défaut de son.
- **Sous-titres.** La voix est retranscrite par Whisper, qui donne l'heure de chaque mot. Les sous-titres et chaque animation s'accrochent à un mot précis (« la sangle pend » sur le mot *slack*).
- **Son.** Musique et bruitages Mixkit (libres, sans crédit à afficher), mixés à −14 LUFS.
- **La nuance.** Chaque épisode est conduit par une session Claude, lancée chaque matin par une routine. Elle enchaîne les outils et s'arrête si un juge refuse. Quand une scène manque (par exemple une vidange), Claude la dessine en code, ce qui coûte plus cher. On n'a donc pas encore un bouton « produire » qui tourne sans IA conversationnelle.

### 2.2 Les scripts : écrits par Claude ou par h ?

Par Claude. h ne réécrit pas les textes ; il fixe les règles et la direction, et il intervient quand un résultat ne lui plaît pas (plusieurs de nos règles viennent de ses refus).

1. **Sujet.** Il sort d'une file classée (`sujets/file_sujets.json`). Un script vérifie six portes mesurables : surprise, enjeu pour le spectateur, envie de l'envoyer à quelqu'un, une image claire, le raton peut faire l'erreur, une scène existe pour la montrer. Ensuite, un juge Gemini indépendant note le sujet.
2. **Texte.** 7 phrases au plus, 2 nombres au plus, aucun calcul, langage parlé, une phrase-clé à retenir. Un contrôle par script, puis un juge de clarté.
3. **Exactitude.** Chaque chiffre est vérifié à la source primaire avant la voix : AAA, NHTSA, Transport Canada, normes FMVSS, études publiées. La limite connue du sujet va en description, sur une ligne « Good to know: ».

### 2.3 Plateformes

| Plateforme | État |
|---|---|
| Instagram Reels | Publication automatique par l'API officielle, 3 créneaux par jour (7 h, 12 h, 17 h, heure de New York). |
| Facebook Reels | Même chose. Les stats Facebook restent illisibles pour l'instant (une permission manque sur le jeton). |
| YouTube Shorts | Épisodes 6 à 15 en ligne. **En pause depuis l'ép. 16** : quota gratuit de l'outil d'envoi épuisé jusqu'au 28/11. Deux solutions sont en cours : la formule payante (24 $/mois) ou la validation de notre propre accès à l'API YouTube. |
| TikTok | Abandonné. TikTok refuse l'accès API aux outils internes, le compte était rattaché à la région Belgique et non au public anglophone, et la publication à la main allait contre le principe du projet. |
| Snapchat | Jamais lancé. |

---

## 3. Architecture de la chaîne

**Sujet → texte → voix → calage mot à mot → découpage → planche → rendu et son → contrôle → publication → statistiques.** Chaque flèche passe par un contrôle ou un juge :

| Étape | Ce qui se passe | Où |
|---|---|---|
| Sujet | file classée + 6 portes vérifiées par le code + juge sujet | cloud |
| Texte | Claude écrit ; `check_script.py` (clarté, durée, oral) ; juge de clarté | cloud |
| Voix | Gemini TTS ; contrôle des mots, du débit et du son | cloud |
| Calage | Whisper donne l'heure de chaque mot | Mac ou cloud |
| Découpage | Claude écrit le plan par plan ; un outil le transforme en projet de montage ; un lint vérifie (zone sûre, trous, variété des plans, musique sous licence) | cloud |
| Planche | 8 images clés + texte ; un juge Gemini les regarde **avant tout rendu** | cloud |
| Rendu et son | moteur 2D, rendu HyperFrames (Apache 2.0), mixage | cloud, ~4 min |
| Contrôle vidéo | `qa_video.py` mesure format, volume, écran noir, image figée, zone sûre (pixels) et clic de voix ; puis juge vidéo, juge publication et un **contradicteur** sans consignes | cloud |
| Publication | un fichier d'état par épisode sur GitHub ; deux publieurs (GitHub Actions et le Mac en secours) publient au créneau ; un verrou empêche les doublons | GitHub / Mac |
| Statistiques | relevé horaire de 1 h à 8 jours : vues, durée moyenne, partages, enregistrements (API Instagram, YouTube par lecture publique) | Mac |

**Tout vit dans un dépôt GitHub privé.** Code, règles, textes, état de chaque épisode, journal des changements. La branche principale est l'état réel de la chaîne. Le dépôt est conçu pour pouvoir être repris par quelqu'un d'autre.

**Les juges.** Chaque étape a son juge (Gemini). Tous écrivent dans un dossier de bord par épisode, renvoient un défaut à l'étape qui l'a causé, disent ce qu'ils n'ont pas examiné, et se comparent aux chaînes qui réussissent. **Règle : si un juge n'est pas d'accord, l'épisode ne sort pas**, sauf feu vert explicite de h après avoir vu la vidéo. Deux tours de correction au plus.

**Le calibrage des juges.** Un « analyste » compare chaque matin leurs notes aux vraies stats. Aujourd'hui, la note du juge vidéo prédit un peu le % regardé (corrélation de rang 0,39 sur 9 épisodes). Celle du juge planche ne prédit rien (0,28 sur 8). Les autres juges ont moins de 6 épisodes. **Une bonne note de nos juges ne garantit donc pas encore une bonne vidéo.** Confiance élevée.

---

## 4. Règles de production (les principales)

Chaque règle vient d'une erreur ou d'une mesure. La plupart sont vérifiées par un script plutôt que par la bonne volonté.

**Sujet**

- Il doit révéler un mécanisme que le spectateur ignore, avec un enjeu pour lui : argent, sécurité ou usure. Un conseil de prévention connu de tous ne suffit pas, même avec un chiffre fort.
- Pas un sujet déjà dit, même en passant : un catalogue de ce qui a été expliqué est vérifié avant chaque texte.

**Écriture**

- Une idée, une phrase-clé, 2 nombres au plus, aucun calcul, 7 phrases au plus, 5 mots au moins par phrase. Écrit pour l'oreille.
- Accroche de moins de 3 s, avec une conséquence visible dès la première image.
- Fin : « Send this to someone who… » plus une carte de fin. La question au public va en description et en premier commentaire, posté automatiquement.
- Unités : mph et km/h, °F et °C.

**Image**

- Jamais d'écran vide. Une idée par plan, montrée littéralement : la planche doit se comprendre texte caché.
- Au moins 4 plans nouveaux par épisode par rapport aux 5 précédents (mesuré). 12 décors qui tournent, selon l'humeur et la saison.
- Zone sûre des boutons respectée, vérifiée au pixel.
- Depuis aujourd'hui (ton retour) : **toute croyance montrée à l'écran est étiquetée dès son premier pixel, puis barrée** sur le mot qui la dément (§ 6.2).

**Son et voix**

- Musique sous licence Mixkit uniquement, aucun crédit à afficher, jamais la même que l'épisode précédent. Silence avant le chiffre-clé.

**Publication**

- 3 Shorts par journée américaine, jamais un 4e : règle interne provisoire. Mesuré sur deux journées : le 4e et le 5e ont fait 20 à 27 vues sur YouTube.
- Rien ne sort si un juge refuse.

---

## 5. Résultats par épisode

Instagram, dernier relevé du 2/11. **% regardé** = durée moyenne de visionnage ÷ durée de la vidéo. **‰** = pour 1 000 vues. L'âge du Reel au relevé est indiqué ; on compare normalement à H+24.

| Ép. | Sujet | Âge (h) | Vues | % regardé | Partages | Enreg. | J'aime |
|---|---|---|---|---|---|---|---|
| 4 | Distance de freinage | 191 | 1 217 | 41 % | 1 | 0 | 6 |
| 6 | Clim ou vitres ouvertes | 122 | 160 | 22 % | 0 | 0 | 0 |
| 7 | Ceinture à charge explosive | 107 | 3 025 | **72 %** | 0 | 2 | 36 |
| 8 | Différentiel en virage | 101 | 2 146 | 46 % | 0 | 2 | 13 |
| 9 | Faire chauffer le moteur le matin | 96 | 2 211 | 51 % | 4 | 0 | 23 |
| 10 | ABS : pomper la pédale ? | 93 | 2 676 | 61 % | 0 | 1 | 23 |
| 11 | Pieds sur le tableau de bord (airbag) | 82 | 2 864 | 52 % | 4 | 2 | 25 |
| 12 | Start-stop au feu rouge | 78 | 2 294 | 46 % | 3 | **8** | 61 |
| 13 | Témoin des pneus par grand froid | 76 | 1 837 | 34 % | 1 | 2 | 20 |
| 14 | Point mort en descente | 74 | 1 822 | 44 % | 6 | 4 | 30 |
| 15 | Batterie qui lâche au froid | 72 | 1 936 | 44 % | 2 | 2 | 28 |
| 16 | Plein le matin | 56 | 875 | 32 % | 0 | 0 | 19 |
| 17 | Freins en descente | 48 | 2 284 | 47 % | 0 | 1 | 24 |
| 18 | Pneus usés sous la pluie | 51 | 2 008 | 63 % | 2 | 2 | 34 |
| 19 | Feux de croisement à 60 mph | 35 | 1 480 | 33 % | 0 | 0 | 10 |
| 20 | Distance de sécurité | 34 | 2 005 | 50 % | 1 | 0 | 18 |
| 21 | Feux arrière éteints la nuit | 33 | 2 108 | 60 % | 0 | 1 | 20 |
| 22 | Essence premium | 30 | **3 956** | 67 % | **13** | 2 | **72** |
| 23 | Doudoune et ceinture | 25 | 2 181 | 55 % | 0 | 2 | 19 |
| 24 | Vidange tous les 3 000 miles | 1 | 480 | — | 0 | 1 | 3 |

Les épisodes 1 à 3 et 5 n'ont pas de relevé automatique (publiés avant sa mise en place, ou en français). Médianes à H+24 (n = 19) : **47 % regardé, 0,5 partage pour 1 000 vues.**

**YouTube (ép. 6 à 15) :** 664 · 2 400 · 3 300 · 3 200 · 21 · 1 200 · 1 400 · 1 200 · 27 · 25 vues. Les trois Shorts à 21-27 vues étaient le 4e ou le 5e de leur journée américaine, d'où la règle provisoire des 3 par jour. Ce sont des vues publiques, pas les vues qualifiées de la monétisation.

**Facebook :** publié, mais les stats ne sont pas lisibles (permission manquante, à refaire par h).

### Lecture

**Ce qui marche (mesuré)**

- Les sujets où **le corps est en danger** retiennent le mieux : ceinture 72 %, pneus usés 63 %, ABS 61 %.
- Les **mythes d'argent avec un vrai montant** se partagent : premium 13 partages, point mort 6. Le start-stop est le plus enregistré (8) grâce à une carte « à retenir ».
- Peu d'abandon dans les premières secondes, et une audience stable autour de 2 000 vues depuis l'ép. 7.
- La chaîne tourne seule : les épisodes 16 à 21 ont été produits et publiés sans geste de h. Sur les ép. 22 à 24, h est intervenu pour avancer un créneau ou donner un feu vert, jamais pour monter ou publier.

**Ce qui ne marche pas (mesuré)**

- **Les partages**, comme dit plus haut. C'est ce qui empêche un Reel de passer à 10 000 vues et plus.
- Les **conseils sans perte visible** (plein du matin, feux, témoin des pneus) tombent à 32-34 % regardé.
- Les textes surchargés : quand on a ajouté des règles d'« envie » sans en retirer, les épisodes 19-20 sont montés à 5-6 nombres et 9-12 phrases. h s'est dit « embrouillé ». Corrigé par la limite chiffrée.
- YouTube à l'arrêt depuis l'ép. 16, Facebook sans stats.

**Ce qu'on ignore encore**

- Si la mascotte qui fait l'erreur change les partages. Test sur 6 Reels ; il en est à 3 (ép. 22-24). Critère : partages médians ≥ 3 ‰, % regardé ≥ 55 %, et au moins un Reel au-delà de 5 000 vues.
- Si une fin explicite (« Send this to someone who… ») bat une fin implicite. Test A/B en cours.
- Si la voix freine la rétention. Test prévu : même texte, autre voix.
- Ce qui compte le plus entre le sujet et le texte.
- Avec 19 épisodes et des partages comptés à l'unité, toutes ces lectures ont une **confiance faible à moyenne**. Un seul Reel viral changerait le tableau.

---

## 6. Ton retour, point par point

### 6.1 Les accroches

Tu as raison sur l'exigence, et tes trois exemples suivent la même formule que nos règles : une perte chiffrée, ou une interdiction qui touche « you ». Voici nos dernières accroches réelles :

- ép. 22 : *You pay extra for premium, and your engine burns it just like regular.*
- ép. 23 : *That seatbelt feels tight, but it's strapped around a big cloud of air.*
- ép. 24 : *You change your oil every 3,000 miles, like the sticker says.*

Mon avis franc : celle de l'ép. 22 est bonne. Celles des ép. 23 et 24 décrivent une situation **sans dire l'enjeu**. Ta version « Never wear this while driving in winter » crée plus de manque, et elle est vraie. On peut donc durcir la règle : l'enjeu (argent perdu, blessure) est dit dans la première phrase, pas seulement montré. Confiance : moyenne. Notre seule mesure sur l'accroche est le faible abandon au départ, qui est déjà bon. Le décrochage se faisait plutôt entre 3 et 5 s (courbes lues à la main sur les ép. 3 et 4).

### 6.2 La précision technique (graphe de l'essence premium)

**Tu avais raison, et c'est corrigé.** On a revu la vidéo publiée image par image. La courbe pointillée « le premium donne plus de puissance » se dessinait seule pendant ~1,3 s, sans étiquette (le mot « YOU'D THINK » arrivait après, en partie caché), puis elle restait plus haute que la vraie courbe jusqu'à la fin du plan. Le son disait juste, mais une image regardée sans le son disait le mythe.

- **Correction du moteur (2/11) :** une croyance est étiquetée dès son premier pixel, puis barrée (croix et courbe pâlie) sur le mot qui la dément. Un contrôle automatique bloque désormais une courbe « croyance » muette plus de 0,4 s.
- **La règle plus large qu'on en tire :** nos juges vérifiaient que l'image montre ce que dit la voix. Aucun ne vérifiait qu'une image prise seule ne dit pas le contraire. C'est ajouté.
- **L'ép. 22 est resté en ligne** : la fenêtre trompeuse dure ~1,3 s, la voix et l'image finale sont justes, et c'est notre meilleur Reel. C'est notre recommandation ; h n'a pas encore tranché, et ton avis compte ici.
- Sur le fond, le message de l'épisode est exact : AAA (2016) n'a mesuré aucun gain de puissance ni de consommation pour une voiture conçue pour l'ordinaire. La description dit l'exception : quand le constructeur exige le premium (turbo, forte compression), il faut en mettre.

### 6.3 La rétention

On la mesure déjà, Reel par Reel, de 1 h à 8 jours (tableau du § 5). C'est d'ailleurs notre critère principal avec les partages, avant les vues. Ce qu'on ne sait pas encore faire automatiquement, c'est lire la **courbe** de rétention seconde par seconde : l'API ne donne que la moyenne. Les courbes lues à la main (ép. 3 et 4) montraient la chute entre 3 et 5 s, d'où nos règles sur les premières secondes.

### 6.4 La mascotte

D'accord avec toi. Elle a été choisie pour devenir la signature. Le test en cours vérifie si elle fait aussi partager (§ 5).

### 6.5 Trois formats et plusieurs comptes

C'est le seul point où je ne te suivrais pas maintenant. Confiance élevée sur le « pas maintenant », faible sur le « jamais ».

- « Car Myths » et « Car Owner Tips » existent déjà comme **types de sujets** dans Under the Hood : mythe d'argent, danger pour le corps, usure de la voiture, conseil de saison. Ils sont mesurés séparément (§ 5).
- À ~2 000 vues par Reel et 0,5 partage pour 1 000, trois comptes diviseraient une audience qui n'a pas encore décollé, et triplerait le travail de publication et de suivi.
- Le système est déjà prêt à faire plusieurs comptes : il suffit d'un fichier de chaîne et de jetons de plus. Le jour où un type de sujet tire nettement plus que les autres, en faire un compte coûtera peu. Avant, ce serait deviner.

---

## 7. Erreurs trouvées et corrigées (sélection)

Chaque erreur devient une règle écrite et, si possible, un contrôle automatique.

| Date | Erreur | Correction |
|---|---|---|
| 20/10 | « Vitesse ×2 = 4 fois plus pour s'arrêter » : faux. C'est la distance de **freinage** qui est ×4, pas la distance d'arrêt. | Chaque chiffre est vérifié à la source primaire. |
| 23/10 | Ép. 4 jugé « brouillon » : 7 nombres et des calculs. | Une idée, un chiffre, aucun calcul (puis ≤ 2 nombres, contrôlé). |
| 23/10 | Ép. 4 : écran vide à 2-3 s et révélation à 11 s, après le décrochage mesuré. | Jamais d'écran vide ; révélation avant 6-8 s. |
| 23/10 | Appli Meta en mode développement : Reels à 0 vue. | Appli passée en production ; test avant toute publication. |
| 28-29/10 | 3D jugée « horrible », puis « démo technique qui n'explique pas ». | Passage à la 2D (« PERFECT », h, 29/10). Une idée par plan, montrée littéralement. |
| 30/10 | Une musique demandant un crédit (CC BY) publiée alors que h veut zéro crédit. | Le contrôle refuse toute musique hors licence Mixkit. |
| 30/10 | Sous-titres entrés dans la zone des boutons sans que personne le voie. | Contrôle de la zone sûre au pixel. |
| 31/10 | 4e et 5e Shorts du même jour sur YouTube : ~20 vues. | 3 par journée américaine, au plus. |
| 31/10 | Deux publieurs qui pouvaient publier deux fois la même vidéo. | Verrou pris avant tout appel d'API. |
| 1/11 | Ép. 23 publié avec un défaut réel sous une exception de règle. | Retiré. Règle : un juge pas d'accord = pas de publication. |
| 2/11 | **Clic au début et souffle à la fin de la voix sur 18 épisodes publiés** : le fichier audio de Gemini était lu comme du son brut, en-tête compris. Aucun juge ne l'a entendu. | Fichier décodé selon son type ; contrôle bloquant ; outil de réparation. Les épisodes déjà en ligne restent tels quels (décision de h). |
| 2/11 | Graphe de l'ép. 22 (ton retour). | § 6.2. |

**La leçon qui revient** : nos juges vérifient ce qu'on leur a appris à vérifier. Deux défauts réels (le souffle de la voix, le graphe) ont été trouvés de l'extérieur, par le projet français puis par toi. D'où l'intérêt d'un regard comme le tien.

---

## 8. Coûts

### 8.1 Argent (par mois)

| Poste | Coût | État |
|---|---|---|
| Abonnement Claude (h) | le poste principal | en cours |
| Gemini (voix et juges) | gratuit aujourd'hui ; ~0,35 $/jour estimé en payant (~1 centime par jugement) | passage en payant décidé, geste de h à faire, pour ne plus subir les refus de quota |
| Envoi YouTube (Upload-Post) | 0 $ (10 envois/mois) ; 24 $/mois pour continuer | en attente de h |
| API Meta, GitHub Actions, musique Mixkit, moteur, rendu | 0 $ | — |
| Abonnements vidéo IA (Higgsfield, etc.) | 0 $ | volontairement écartés |

**Revenus : 0.** Instagram ne rémunère pas les Reels chez nous (confiance moyenne). Facebook Content Monetization est sur invitation (formulaire d'intérêt). YouTube demande aujourd'hui 1 000 abonnés plus 10 millions de vues Shorts en 90 jours, ou 4 000 heures de visionnage en vidéo longue ; dès le 1/2/2027, 20 millions ou 8 000 heures pour les nouvelles chaînes.

### 8.2 Le vrai coût : la capacité de l'IA

La limite qui compte est la quantité de travail de Claude par semaine, plus que les euros. Un épisode coûte aujourd'hui **50 000 à 230 000 tokens**, selon qu'il réutilise des scènes existantes (50-80 k) ou qu'il faut en dessiner une neuve (150-230 k). L'objectif est 60 k. Le poste le plus cher est l'inspection d'images par l'IA, d'où la priorité donnée aux contrôles par script. Ces chiffres sont des estimations mesurées par fil, à ±30 %.

### 8.3 Le temps de h

Proche de zéro par épisode depuis le 31/10, hors feux verts ponctuels. Son temps va aux décisions (direction, validation des paris) et aux gestes que seule une personne peut faire : créer un compte, une facturation ou une permission.

---

## 9. Projets en cours

1. **Test de la mascotte** qui fait l'erreur : 3 Reels sur 6, bilan vers le 4-6/11.
2. **Bilan des deux semaines** (6/11) : quels sujets retiennent et se partagent, et ce qu'on garde de la recette.
3. **Chaîne française en vidéo longue** (15-20 min, 16:9, sur YouTube). Thème : « comment marchent les objets du quotidien, et ce qu'ils te coûtent ». Raison : la vidéo longue éducative paie beaucoup mieux que les Shorts, et la monétisation YouTube y est accessible plus vite. État : épisode 1 (le monoxyde de carbone), texte de 2 230 mots vérifié sur 32 sources et validé ; voix de 14 min validée ; images et montage en cours avec le même moteur adapté au 16:9. Il reste à créer la chaîne.
4. **Rouvrir YouTube** pour les Shorts : formule payante ou notre propre accès API (dossier prêt).
5. **Stats Facebook** : refaire le jeton avec la bonne permission.
6. **Monétisation** : objectif réaliste à court terme = programme Facebook (10 000 abonnés) et la vidéo longue. Une 2e chaîne en vidéo générée par IA a été étudiée et écartée pour l'instant : sur 24 chaînes mesurées, la majorité fait moins de 600 vues par Short, et l'espérance chiffrée était négative à 12 mois.

---

## 10. Limites connues (auto-critique)

- **La note d'un juge ne prédit pas encore la performance.** On produit « propre », mais propre ne veut pas dire partagé.
- **Aucun humour mesurable avant la mascotte**, et aucun personnage qui vivait l'erreur. C'est le pari en cours.
- **Dépendance aux plateformes** : quotas, permissions et contrôles de sécurité Meta ont chacun bloqué la chaîne au moins une fois.
- **Dépendance à un Mac** de 16 Go pour une partie des tâches (relevé des stats, publication de secours, calage). Le reste est passé dans le cloud.
- **Les règles s'empilent.** Le système de leçons empêche de refaire une erreur, mais il grossit et coûte à relire. Chaque nouvelle règle doit dire ce qu'elle remplace.
- **Une seule langue et un seul public** pour l'instant, avec un échantillon trop petit pour des conclusions fermes.

---

## 11. Ce sur quoi on veut ton avis

Réponds à ce que tu veux, avec ton niveau de certitude si possible.

1. **Partages.** Qu'est-ce qui te ferait **envoyer** un de ces Reels à quelqu'un ? Lequel des 20 l'aurait mérité, et pourquoi pas les autres ?
2. **Accroches.** Faut-il dire l'enjeu chiffré dès la première phrase, comme dans tes exemples, quitte à « spoiler » la réponse ? Prends deux de nos accroches et réécris-les.
3. **L'ép. 22.** Le laisser en ligne (meilleur Reel, ~1,3 s ambiguë) ou le retirer pour la crédibilité ?
4. **Mascotte.** Le raton qui subit l'erreur te fait-il sourire, ou c'est un décor ? Faut-il qu'il parle ?
5. **Sujets.** Vois-tu des catégories qui nous manquent (achat, revente, assurance, électrique…) ? Le « danger pour le corps » retient, l'« argent » se partage : faut-il les combiner dans chaque épisode ?
6. **Formats et comptes.** Quel signal chiffré te ferait dire « maintenant on sépare en plusieurs comptes » ?
7. **Monétisation.** Facebook et la vidéo longue en français d'abord, ou autre chose (affiliation, produit, sponsor) ? À quel niveau d'audience le ferais-tu ?
8. **Qualité contre automatisation.** Où mettrais-tu le regard humain, s'il n'en fallait qu'un par épisode ?

---

### Annexe : glossaire

- **% regardé** : durée moyenne de visionnage divisée par la durée du Reel.
- **‰ partages** : partages pour 1 000 vues.
- **Juge** : un appel à Gemini qui note une étape et peut bloquer l'épisode.
- **Planche** : 8 images clés de l'épisode avec le texte, regardées avant le rendu.
- **Zone sûre** : les zones de l'écran couvertes par les boutons et la légende des applis, où rien d'important ne doit apparaître.
- **flat2d** : notre moteur d'animation 2D en code.
