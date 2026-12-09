---
name: film-canvas
description: Réaliser un court film d'animation 2D original en Canvas/JS (Reel, épreuve muette, explicatif animé) avec les outils gratuits du dépôt : phase 0 éditoriale (skill cerveau-editorial), préproduction avec animatic, production par scènes, contrôle qualité, h évalue le film terminé. À utiliser pour toute nouvelle animation ou toute reprise d'un film Canvas.
---

# film-canvas

Ce skill transmet une **façon de décider**, apprise sur le moustique (6/11) et le jasmin (11-12/11), et la méthode de
studio fixée par h le 12/11. Il ne donne ni scénario, ni esthétique, ni nombre de plans, ni personnage, ni type de fin.
Le jasmin a eu un papillon et une fin féerique parce que *cette* histoire le demandait ; une animation sur une erreur
automobile peut n'avoir ni personnage attachant ni chute poétique, et tenir en un seul plan. Les règles permanentes
(validation, droits, publication) sont dans `/mnt/project-files/lecons_actives.md` (copie versionnée : `docs/lecons_actives.md`).

**Pourquoi quatre phases** (h, 12/11) : on accumulait les versions parce qu'on demandait une vidéo avant d'avoir verrouillé
sa réalisation ; les erreurs de scénario, de cadrage et de style se découvraient après le rendu. Désormais Claude montre
sa vision complète, en léger, avant de rendre. Claude y tient à la fois le rôle de réalisateur, de storyboarder, de
directeur artistique et d'animateur ; le moteur est au service du film.

> **V2 (h 8/12/2026 23:17).** Un Reel de la chaîne se fait selon `editorial/recette.md` (V2, validée par h le 8/12/2026 à 23:17 Bruxelles, `docs/refonte_2026-12-08.md`). Là où ce skill la contredit, la recette gagne. Ce que la V2 fixe et que ce skill laissait libre :
> - **trois feux verts écrits de h, avec l'heure** : « ok ép. » sur le pitch, « ok planche » sur les images clés (ouverture à 0 s, erreur, payoff), « ok vidéo » sur le film fini. Aucun rendu final avant « ok planche », aucune sortie sans « ok vidéo ». L'accord « publie seul » du 3/12 est levé ;
> - **le raton fait l'erreur** (`tools/univers_canvas.js`, `raccoon`) : il agit, se trompe une fois à l'image, regarde le spectateur à la question de prédiction et au payoff ; l'ouverture reste le gros plan de l'objet ;
> - **structure type** de la recette (gros plan de l'objet à 0 s avec le texte du hook, relances, pause de prédiction avant le payoff, fin en boucle de phrase ou promesse de série) ; repère de mots et de durée : `editorial/en_vigueur.json` → `reperes.film` ;
> - **son** : voix Kore enregistrée et sons Mixkit seulement, musique coupée vers 3 s ; jamais de son de synthèse maison comme son principal ;
> - **juges rendus par un fil séparé** (sujet, texte, images clés à l'aveugle, relecteur du film), jamais par le fil qui a fait le film.
> **Le verrou** (`tools/verrou_regles.py`, règles R01 à R31 de `editorial/regles_film.json`) fait tenir ces points à deux moments : avant l'encodage (`tools/export.sh` le lance) et avant la publication (les outils de publication le relancent). Ce qu'il attend dans le dossier du film est listé plus bas, section « Le dossier d'un film V2 ». `python3 tools/verrou_regles.py --liste` dit, règle par règle, ce que le code vérifie.

**Entrée attendue** : le pitch accepté par h en phase 0 (skill `cerveau-editorial`, recette `editorial/recette.md`). Sujet, angle et ouverture viennent de là, pas d'un sujet donné
puis habillé d'un hook. Si h impose un sujet, la phase 0 cherche quand même le meilleur angle.

| Phase | Livrable | Qui décide |
|---|---|---|
| 0. Éditorial | **pitch** = étapes 1-2 de `editorial/recette.md` (phrase, image d'ouverture dessinée, première phrase ; `editorial/selection/`) | h l'accepte (« ok ép. », avec l'heure) ou le tue, avant tout dessin |
| 0 bis. Procédés | `python3 tools/procedes.py brief --sujet <types> --sortie essais/<film>/PROCEDES.md` : obligations, pièges et 3 procédés au plus par étape, tirés de `editorial/procedes/` ; en garder 0 à 2 par étape, les noter dans CONTROLE.md (« Procédés : id1, id2 ») | Claude |
| 1. Préproduction | un **dossier unique** + un **animatic léger** | Claude |
| 2. Validation | les **images clés** (ouverture à 0 s, erreur, payoff) passent le juge à l'aveugle d'un fil séparé, puis h : « ok planche », avec l'heure (V2). Pas d'autre GO intermédiaire | h |
| 3. Production | scènes séparées, rendu final | Claude, dans le cadre verrouillé |
| 4. Contrôle qualité | fiche de contrôle (fait / non vérifié), une version | Claude, puis relecteur d'un fil séparé, puis « ok vidéo » de h avec l'heure |

## Quatre erreurs à empêcher dès la préproduction

1. **Un hook qui révèle sa réponse.** Le jasmin affichait « Some flowers wait for night » alors que l'histoire consiste à
   découvrir pourquoi la fleur ne s'ouvre pas. La promesse crée une attente ; le film la satisfait. Distinguer le
   **mécanisme** (mystère, contradiction, conflit, transformation, surprise, humour, résultat d'abord) du **canal**
   (image, texte, son) ; choisir la combinaison qui sert, sans imposer les trois.
2. **Des plans qui sont des illustrations indépendantes.** Sans géographie posée d'avance, chaque coupe change de monde.
3. **Un meilleur plan qui n'est pas centré sur le vrai sujet.** Le décor, la lune, un personnage secondaire, les effets
   servent le sujet ; ils ne prennent pas sa place. Le dernier moment est le plus fort, et il porte sur le sujet.
4. **Une animation techniquement juste mais pauvre** : formes trop parfaites, déplacements mécaniques, panoramiques qui
   remplacent l'action. Chaque mouvement exprime une intention.

## Phase 1 — Préproduction (aucun rendu final)

Un seul dossier, `essais/<nom>/PREPRODUCTION.md` + ses images, présenté d'un bloc. Ses six parties :

### 1.1 Concept créatif (quelques phrases)
À qui s'adresse le film ? Quelle émotion, et comment elle **évolue** (sourire → émerveillement ; inquiétude →
soulagement ; surprise → « je le savais pas ») ? Quelle action arrête le défilement dès la première image ? Quelle
question le spectateur se pose-t-il, qu'est-ce qui le fait rester, quelle révélation récompense son attention, pourquoi
l'enverrait-il à quelqu'un ? Il doit pouvoir **se reconnaître** (situation vécue, attente, erreur qu'il fait).
- L'histoire d'abord, la technique ensuite (jasmin V3-V5 : démonstrations parfaites sans raison de rester).
- Test du déroulement : ce qu'on veut voir arriver → la difficulté → la résolution → le résultat visible. Si la dernière
  question se ferme avant la moitié du film, changer d'histoire, pas de réalisation.
- **Montrer avant de dire** : la cause d'un changement est une **action visible du monde** (pièce qui casse, clapet qui
  se ferme), jamais un fondu de couleur ; un schéma qui se construit pièce par pièce au rythme de la voix explique sans
  ennuyer (règlement, règles 7-8). Un personnage qui veut est un outil, pas une obligation.
- **Muet, texte ou voix ?** Le muet convient quand l'action se lit seule ; un mécanisme abstrait (température, usure,
  argent) peut demander une jauge, un mot, une voix off (qui suit alors `script-short`). Un mot à l'écran est légitime
  quand il porte le sens ; une croyance montrée est étiquetée et démentie à l'image.
- **Faits à vérifier** : tout ce que le film affirme ou laisse croire, avec sa source primaire. Un sujet « erreur
  courante » vit ou meurt là.
- Le concept vient du pitch accepté (phase 0) ; le dossier le cite et ne le refait pas.

### 1.2 Carte spatiale (géographie)
Un plan vu de dessus du lieu : positions du sujet, des personnages, des repères (horizon, astres, objets), et la
direction de la caméra pour chaque plan. Point de départ : **un lieu, une caméra, une histoire**, parce qu'un spectateur
de Reel n'a pas le temps de se réorienter (jasmin : chaque coupe changeait de monde). On s'en écarte quand l'histoire est
un trajet, une comparaison de deux lieux, une ellipse ou un avant/après : alors chaque lieu a sa carte, et le passage de
l'un à l'autre est motivé et signalé (repère commun, mouvement qui traverse la coupe, changement franc et assumé). Exemple : `plan_jardin.html` et
`garden()` + `view()` dans `essais/jasmin/cartoon/film.html`.

### 1.3 Identité graphique (mini-guide commun à tous les plans)
Palette et éclairage (d'où vient la lumière, ce qu'elle éclaire), silhouettes des personnages, dessin du sujet dans ses
états (ex. fleur fermée / ouverte), style des décors, profondeurs (2-4 couches), textures, degré de stylisation. Le même
personnage et le même objet restent reconnaissables d'un plan à l'autre ; un seul langage visuel du début à la fin.
- Le style se choisit pour le sujet. Déjà maîtrisés : conte illustré nocturne (jasmin), comédie en aplats (moustique),
  schéma mécanique (Shorts EN). Aussi légitimes : écran partagé, avant/après, coupe d'objet, objet-narrateur sans visage.
  Les exemples du dépôt viennent de deux contes : ne pas les prendre pour la norme.
- Un décor simple admirablement composé vaut mieux qu'une profusion sans hiérarchie ; pas d'effets génériques.
- Dessiner un objet réel d'après sa description (botanique, mécanique) : une fleur « d'imagination » devient un lys ; un
  accessoire se lit par sa silhouette, pas par sa couleur. Des références guident le langage, elles ne deviennent pas des
  fonds fixes.
- Plafond du Canvas 2D : ambiance, lumière, illustration riche oui ; photoréalisme non.

### 1.4 Storyboard
**Faisabilité, après le choix** (h 15/11 : la facilité de dessin ne choisit plus le sujet ni l'angle) : le concept
retenu est donné ; on cherche comment le dessiner bien. Classer chaque plan « je sais le dessiner bien en Canvas » ou non.
Objets, visages de face, véhicules de face ou de profil, schémas : oui. Corps assis ou en perspective, mains qui
manipulent, poses complexes : à prouver sur une image de qualité finale, sinon contourner par le cadrage (compteur, 13/11 :
raton vu de face derrière le pare-brise, seule la tête ; pince : gros plan sur l'objet) plutôt que dessiner mal ou changer
de sujet.
Penser en **plans et compositions**, pas en coordonnées de caméra. Pour chaque plan : fonction dramatique ; cadrage et
échelle ; premier, deuxième, arrière-plan ; position et mouvement des personnages ; action réellement animée ; état de la
lumière ; début et fin approximatifs ; raccord vers le suivant ; ce que le spectateur a compris à la fin du plan.
- Le nombre de plans est une conséquence du récit (un seul peut suffire). Chaque coupe a une intention : montrer une
  réaction, révéler une information, changer l'émotion. Aucun cadrage répété sans raison ; la caméra arrive sur la chose.
- Une révélation se construit par des **événements**, la caméra accompagne : un décor où la caméra recule reste un dézoom
  si rien n'y vit.
- Ouverture : par défaut, sujet lisible dès la première image, assez grand pour un téléphone (repère : environ la
  moitié de la largeur), contrasté, hors du cinquième bas recouvert par l'interface ; éviter un plan d'ambiance vide en
  tête (jasmin V4 : 2,6 s de ciel ; moustique : −50 % à 3 s). Écarts possibles : une ouverture sur un résultat
  spectaculaire, un décor qui est lui-même l'énigme, une image d'ambiance où l'action commence déjà ; elles se jugent au
  même test : à 0,5 s, sait-on où regarder ?
- Raccords : quand une coupe doit passer inaperçue, faire commencer ou finir le plan dans le cadrage du voisin (même sujet,
  place, échelle) et changer la valeur de plan à l'intérieur du plan. Une coupe franche entre deux échelles est légitime
  quand elle veut surprendre ou ponctuer, si un repère commun (sujet, regard, lumière) garde le spectateur orienté.

### 1.5 Prévisualisation légère
- **Images de qualité finale** (2-3, obligatoires) : le cadre d'ouverture, le temps fort et le cadre final dessinés au
  niveau du film livré, à côté de l'animatic. h juge le dessin sur ce qu'il voit : un animatic seul en aplats fait rejeter
  un bon storyboard pour un dessin laid (compteur, 13/11, deux allers-retours).
- **Ces images se jugent deux fois** : `images_cles.jpg` = les trois images à côté de 2 gagnants de formes différentes
  (R24 ; liste : `editorial/recette.md`, « Trois gagnants pour CE Reel »). D'abord Claude les critique lui-même (h 22/11 18:32 : « toi-même doit
  dire si les images sont abouties, je dois pas à chaque fois te dire ») : décor détaillé et éclairé, personnages avec visage et
  geste, un événement dans le plan, rien de vide dans le cadre ; en dessous, on refait sans attendre personne. Ensuite **un fil
  séparé** rend le verdict qui compte (V2 : aucun juge n'est rendu par le fil qui fabrique) : `python3 tools/verrou_regles.py
  --gabarit essais/<nom> images` écrit `verdict_images_gabarit.json` avec l'empreinte de `images_cles.jpg` ; le fil demandé au
  coordinateur le remplit et le rend en `verdict_images.json` (R24 « au niveau », R25 « compris », son nom, la date et l'heure).
  Une image retouchée après le verdict change d'empreinte : le verdict tombe et se redemande. `tools/lisibilite_aveugle.py` reste
  une aide avant de demander le juge, pas la preuve. « ok planche » de h vient après ce verdict (siège passager 22/11 : envoyé en
  se sachant en dessous).
- **Planche des images clés** sortie du vrai fichier (`rendu_html.mjs --frames`), dont le cadre d'ouverture, le temps fort
  et le cadre final.
- **Planche des raccords** : pour chaque coupe, dernière image avant / première après, côte à côte.
- **Animatic complet** à faible coût : la même scène en silhouettes ou aplats, canevas réduit (540×960), 12 i/s, avec les
  vrais mouvements et les vraies durées. Il juge l'histoire, la continuité et le timing, pas le dessin. Piste son
  temporaire possible pour le rythme, aucun mixage définitif.

### 1.6 Critères d'acceptation et budget
Les conditions de fin propres à ce film (voir « Conditions de fin »), une cible chiffrée de tokens (repère de h : un Reel
d'un type déjà fait en 35-70 k ; un type neuf coûte plus, le dire), le nombre de rendus finaux prévus (1-2), et
l'hypothèse de résultat à H+72 si le film doit être publié.

## Comment décider (le savoir du réalisateur)

Les phases disent quoi produire ; cette section dit comment trancher. Chaque principe porte sa condition : quand il
s'applique, et quand le sujet demande autre chose.

**Choisir le hook.** Partir de la question que le film doit faire naître, puis prendre le mécanisme qui la pose le plus
vite *à l'image* :
- un personnage veut quelque chose et échoue → **conflit** (jasmin : le papillon cogne une fleur qui reste fermée) ;
- le spectateur croit savoir → **contradiction** (une croyance montrée puis démentie : l'erreur automobile classique) ;
- l'objet va changer d'état → **transformation** promise mais retenue (montrer l'état de départ, jamais l'arrivée) ;
- le résultat est spectaculaire et la cause intrigue → **résultat d'abord**, puis remonter à la cause ;
- la situation est vécue par tous → **humour** de reconnaissance (moustique à 3 h du matin).
Test : les premières secondes font-elles naître une attente (question, tension, envie de voir la suite) sans y répondre ?
Un résultat d'abord ou un gag immédiat peuvent répondre à une question pour en ouvrir une autre (« comment ? »). Si un texte ou une image donne la réponse (« Some
flowers wait for night »), le hook est grillé. Le canal suit : l'image d'abord ; un texte seulement s'il ajoute une
question que l'image ne pose pas ; un son seulement s'il porte le sens. Adapter : un sujet abstrait peut exiger un mot
dès 0 s ; une comédie muette n'en veut aucun.

**Construire l'attente.** L'attention tient tant qu'une question reste ouverte et qu'une nouvelle s'ouvre avant que la
précédente se ferme. Écrire la suite des questions du spectateur, temps fort par temps fort (« pourquoi elle ne s'ouvre pas ? »
→ « il abandonne ? » → « elle bouge dans son dos ! » → « elle va s'ouvrir ? » → « il va revenir ? »). Un long passage
sans question ni émotion nouvelle est du remplissage ; un temps de respiration voulu (laisser une beauté ou une réaction
se poser une à deux secondes) n'en est pas, s'il prépare ou prolonge un temps fort. Leviers : retenir l'information que le spectateur désire (montrer la cause, cacher
l'effet), donner au spectateur une longueur d'avance sur le personnage (la fleur se redresse quand le papillon a le dos
tourné), retarder la révélation par une action, pas par une attente vide. Adapter : un explicatif tient par une suite de
« et alors ? », pas par un suspense.

**Décider des cadrages.** La valeur de plan dit au spectateur ce qui compte : gros plan pour une intention, un détail ou
une transformation ; plan moyen pour une action entre deux acteurs ; plan large pour un lieu ou une conséquence d'ensemble,
et seulement quand quelque chose y bouge. Changer de valeur quand l'information change ; garder la même quand on veut
qu'il compare. Le sujet occupe la place forte du cadre (jamais derrière un élément de premier plan, jamais dans le
cinquième bas). Petit écran : au plus deux choses à lire à la fois. Adapter : un écran partagé ou un schéma garde un
cadrage fixe, c'est sa force.

**Tenir la continuité.** Avant chaque coupe, se demander ce que le spectateur doit garder (où est le sujet, où regarde
le personnage, d'où vient la lumière) et le garder identique des deux côtés ; tout ce qui change doit avoir une cause
visible. Respecter l'axe : un personnage qui sort à droite entre par la gauche. Un repère commun (la même fleur, le même
arbre, la même lune) suffit souvent à relier deux plans éloignés.

**Évaluer le payoff.** Trois tests : le dernier moment répond-il à la question du hook ? est-il plus fort que l'ouverture
(plus de lumière, de mouvement, d'émotion, ou une idée nouvelle) ? est-il centré sur le vrai sujet ? Jasmin : un joli
jardin où les fleurs sont petites échoue au troisième test, même si l'image est belle. Le payoff peut être une beauté, un
rire, un « je ne savais pas », un verdict net ; il dépend de l'émotion visée, jamais d'une habitude (féerie, chute
poétique, personnage qui sourit).

**Quand ne pas appliquer.** Chaque règle de ce skill vient d'un film précis. Avant de l'appliquer, se demander si le
nouveau sujet partage la cause qui l'a rendue nécessaire. Si non, la laisser et le dire dans le dossier (« pas de
personnage : l'erreur se lit sur l'objet »). Un écart assumé et expliqué vaut mieux qu'une règle appliquée à vide.

## Ce que l'œil accepte (essai du 23/11, h : « que chaque mouvement soit accepté par l'œil humain », « sans figer »)
La direction se décide pendant qu'on dessine, pas après (une passe de lumière posée sur un film fini ne change rien à l'essentiel).
Exemples : `essais/direction/` (point mort jugé clair par h ; rétro jugé confus ; levier faible). Analyse : `recherche/reel_DeTlbu_tH5Y/analyse.md`.
1. **Rien ne surgit** : chaque élément naît d'un autre (une goutte qui traverse la lettre et devient le chiffre) ou entre par un mouvement ; une coupe seulement si la rupture est le sens.
2. **Chaque transformation suit une vraie cause** : l'œil n'accepte un passage que si la cause qu'il suggère est vraie. Rétro (h 21:22, « confus ») : la carte qui gratte semblait fabriquer les fils chauffants, alors qu'ils sont là depuis toujours ; il fallait que la glace fonde et les découvre. Point mort : l'essence va au compteur, le D la ravale, chaque passage dit la vérité.
3. **Le regard est guidé** : le mouvement suivant commence là où l'œil se trouve, ou une lumière ou un mouvement l'y amène ; pas de saut de plus d'un quart d'écran sans guide.
4. **Vitesse lisible** : ce que l'œil suit ne dépasse pas environ 3 largeurs d'écran par seconde ; une chose bouge à la fois ; après un changement, 0,3-0,5 s pour que l'œil se pose.
5. **Le poids** : un objet lourd démarre et s'arrête lentement, un léger vite ; le recul avant un geste et ce qui continue après l'arrêt en découlent (pas une règle à part).
Mesure sur l'export : `python3 tools/oeil.py film.mp4` (à-coups, sauts de regard, vitesse) ; repère ≤ 1 à-coup et ≤ 4 sauts par 10 s, p95 ≤ 3,5 ; tout dépassement voulu se justifie dans CONTROLE.md. Les points 2 et 5 ne se mesurent pas : relecteur séparé, à l'œil, son coupé.

## Phase 2 — Validation

Trois feux verts écrits de h, avec l'heure (V2, 8/12) : « ok ép. » sur le pitch (phase 0, avant tout dessin), « ok planche » sur
les images clés une fois le verdict du fil séparé rendu (avant tout rendu final), « ok vidéo » sur le film terminé et relu
(avant toute sortie). Chacun se recopie dans `episodes/<id>/statut.json` (`ok_ep`, `ok_planche`, `ok_video`) avec ses mots, la
date et l'heure : le verrou de sortie les exige (R15). Entre deux feux verts, Claude passe sa critique sur l'animatic, corrige et
avance sans autre GO.

Après « ok planche », les choix structurants sont **verrouillés** : histoire, storyboard, style, personnages, continuité,
cadrages, rythme de l'animatic. Une modification importante ensuite se justifie par un **défaut observable**, pas par une
idée nouvelle ; elle se dit à h avec ce défaut.

## Phase 3 — Production

1. Construire les scènes à partir d'éléments Canvas réutilisables ; garder les mêmes modèles de personnages et les mêmes
   règles de lumière et de dessin partout. Tout ce qui est partagé (ciel, décor, étalonnage) se calcule en coordonnées du
   monde et en fonction du temps global, pas par plan, sinon chaque coupe « marche ».
2. Une fonction par plan (`SHOTS`), pour corriger et rendre un plan isolé (`--from`/`--to`) sans tout recalculer.
3. Animer selon les poses, trajectoires et raccords validés ; respecter le rythme de l'animatic sauf raison concrète.
4. Principes d'animation : staging (une action lisible à la fois), anticipation → action → conséquence → repos, poses
   clés en tableau, **arcs** pour ce qui vit (un piston ou une machine peuvent aller droit), squash/stretch dosé, timing, overlap (la pointe suit en retard,
   dépassement), ressorts amortis après un choc, actions secondaires au service de l'action. Jeu d'acteur : regard,
   paupières, mains ou antennes ; une intention lisible dans le corps. S'il y a du comique, il vient d'une action subie,
   jamais d'une échelle fausse. Un contact se **calcule** (point touché sur la forme, pose courante comprise). Une
   transformation du sujet est mise en scène (plan rapproché, étapes asymétriques), pas un fondu.
5. Pas d'architecture pour des besoins hypothétiques ; un film maîtrisé plutôt qu'une démonstration.
6. Son **après** l'animation approuvée : il amplifie les actions et les changements d'émotion, il ne masque pas une
   histoire illisible. Élégant, **jamais de bruitages enfantins** ; banque Mixkit, licence lue, aucun crédit ; aucun son de
   synthèse maison (h 3/12 18:54, R12). La musique s'écrit dans une piste à part, `musique.wav` (musique seule, même durée que le
   mix) : le verrou y mesure qu'elle joue de 0 à 3 s puis se tait, hors du sting déclaré au payoff (1 s au plus).
   Réglé par la mesure (`ebur128` ≈ −14 LUFS, crête vraie ≤ −1 dB après AAC, deux passes ou gain fixe + limiteur pour
   des transitoires, coupe une image avant l'attaque, haut-parleur de téléphone simulé par deux `highpass=f=400`).
   Claude n'entend pas : il règle à l'aveugle tant qu'il n'a pas passé le **contrôle son** ci-dessous, qui transforme
   le mix en chiffres et en carte lisibles. L'oreille de h reste le juge final, mais un film n'arrive plus chez lui plat
   ou décalé sans que Claude l'ait vu dans la mesure.
7. Habillage (carton, texte) seulement s'il apporte, dans la zone sûre, une phrase vraie. Export :
   `bash tools/export.sh muet.mp4 mix.wav Nom exports/<id> essais/<nom>`. Il n'encode que si le verrou passe et lit la
   liste de ce qui manque sinon ; il écrit le reçu `essais/<nom>/verrou_export.json`, à committer. Le débruitage est coupé par
   défaut (`DEBRUIT=1` pour une source bruitée, à justifier dans CONTROLE.md).
8. **Relecteur séparé : un fil Claude neuf** (h 23/11 12:58). L'export prépare `/mnt/project-files/relectures/<nom>/`
   (film, planches 2 i/s, son mesuré, `BRIEF.md`). Demander alors au coordinateur (`message_coordinator`) un fil
   « Relire <nom> » avec le chemin de `BRIEF.md` et l'id de ce fil. Le relecteur écrit `RELECTURE.md` et remplit
   `verdict_film.json` à partir de `verdict_film_gabarit.json` (empreinte de l'export déjà posée : R02, et la barre à trois
   gagnants R29) ; ce fichier se range dans `essais/<nom>/` et le verrou de sortie l'exige. Le film part chez h seulement avec son
   `RELECTURE.md`, et pour chaque défaut grave : corrigé, ou la réponse écrite (« Relecture : réponse : … » dans
   CONTROLE.md). Jamais relire son propre film. Ce relecteur attrape les incohérences (son contre état du moteur,
   objet qui disparaît, jauge qui contredit la phrase) ; il ne remplace pas le goût de h.

Techniques Canvas éprouvées (fbm, flou d'arrière-plan, bloom, pièges de `soft()`, sprites, silhouettes) :
`techniques_canvas.md`.

## Phase 4 — Contrôle qualité avant livraison

Ne jamais dire qu'une vidéo est prête après avoir regardé des images fixes seulement. Chaque point de la fiche porte une
**observation concrète** (« à 0,4 s la fleur occupe 60 % de la largeur ») et son statut : **fait** (comment) ou **non
vérifié** (pourquoi). Pas de note sur 10.

1. **Premières secondes** : sujet et action identifiables tout de suite en petit format ? le hook crée-t-il une question ?
2. **Sans son** : intentions, causes et conséquences comprises sans sous-titres ? (lecture à l'aveugle d'une planche 1 i/s
   sans script quand le montage est prêt : `essais/moustique/lecture_aveugle.py`, ~3 k tokens Gemini, avis de lecture et
   pas oracle).
3. **Rythme** : secondes où rien ne progresse ? transformation trop rapide ? réaction qui n'a pas le temps d'être lue ?
4. **Raccords** : chaque coupe sur le **fichier exporté**, avant/après côte à côte : regard, position des acteurs,
   orientation des objets, lumière, tailles relatives, lieu, motivation du changement de plan.
5. **Identité artistique** : une seule œuvre, ou plusieurs illustrations ?
6. **Récompense finale** : plus forte que le début, et centrée sur le vrai sujet ?
7. **Son** : suit les actions et les émotions ; **contrôle son passé** (section suivante), son bilan recopié dans
   `CONTROLE.md` avec, pour chaque point À REVOIR, « corrigé » ou la raison de le garder.
8. **Lecture continue** : quand le MP4 ne peut pas être lu en continu dans l'environnement, utiliser des séquences à
   10 i/s autour des gestes et des coupes, le détecteur d'image figée (un dormeur immobile peut être voulu), des mesures de
   temps, et écrire que la fluidité reste **à vérifier par h**. Une planche-contact n'est pas un visionnage.

9. **Recette (`editorial/recette.md`, V2 depuis le 8/12)** : le test de chacune des six étapes, noté sur
   l'export avec la seconde ; durée et mots de l'étape 6 servent de repère. Un écart est écrit comme tel, avec la raison.
10. **Six questions sur le film lui-même (h 17/11 13:09)**. Une règle écrite dans la recette ne compte pas : on note ce
   qu'on **voit dans l'export**, avec la seconde, et on compare au même point dans la pince ou le garage (niveau « bien
   fait », pas seulement « présent »). Une réponse « non » se corrige avant l'envoi à h ou s'écrit avec sa raison.
   1. **À 0 s, l'objet en gros plan, le problème déjà en cours** (V2, h 8/12 23:17 ; remplace « à 0,3 s, la main dans le
      geste » du 20/11) : l'objet en cause tient-il l'image, dans un vrai lieu, le problème visible son coupé, la réponse encore
      cachée ? Le texte du hook est-il à l'écran dès 0 s, en haut ou au centre, sorti entre 3,0 et 4,5 s (R03 : le verrou le
      mesure sur l'événement `texte_hook`) ? Le raton fait l'erreur plus tard, à l'image, et regarde le spectateur à la question
      de prédiction et au payoff (R10, événements `raton_regard`). Nos mesures sur le texte à 0 s vont contre (3 percées sur 25
      avec, 8 sur 19 sans : `editorial/recette.md`, dernier tableau) : c'est un pari de la V2, jugé sur le lot de 20.
   2. **Destinataire, sans consigne** (h 17/11 16:30) : à 3 s, le spectateur pense-t-il tout seul à une personne
      précise qui fait exactement ça (celle que nomme le pitch) ? Aucune phrase, aucun carton, aucune légende ne dit
      d'envoyer ; s'il en reste une, elle sort.
   3. **Questions en chaîne** (h 20/11 « que ce soit bien appliqué », remplace « avant 8 s, une deuxième raison ») :
      écrire, phrase par phrase, la question que le spectateur a en tête à la fin de cette phrase. Une phrase qui ferme
      une question sans en ouvrir une autre (hors résultat final) = un trou ; noter sa seconde. Aucun trou de plus de
      5 s, et la nouvelle question doit se voir à l'image, pas seulement s'entendre (`recherche/compte_robertmckeaveney/`).
   4. **Couleur** : l'orange n'est-il que sur l'élément critique (mot clé, pièce en cause) ?
   5. **Changement d'état** (T5, h 17/11 19:15, remplace « Mouvement ») : son coupé, chaque fenêtre de 5 s se décrit-elle par un verbe d'état sur l'objet ou la jauge (« tombe », « monte », « serre », « s'arrête ») ? Relance 1, relance 2, payoff et ouverture tombent-ils dans leurs fenêtres (`editorial/en_vigueur.json` → `reperes.film.fenetres` ; le verrou les mesure, R14 ; remplace « le résultat à 82-88 % » du 17/11), et la coupe suit-elle le résultat en moins de 1,5 s ? Noter les fenêtres sans verbe.
   6. **Une scène, pas des couches** (assemblage, h 20/11 13:31Z ; remplace « ce qui arrête le pouce ») : compter sur
      l'export. a) **Lieux** : le film reste à l'endroit du geste, la coupe du mécanisme s'ouvre dans l'objet ; un changement
      de lieu au plus. b) **Éléments de texte ou d'interface présents en même temps** : 2 au plus, sous-titre compris (il dit
      les mots prononcés à cet instant ; R05 : le verrou refuse deux textes incrustés en même temps, événements `texte_hook`,
      `texte`, `serie`) ; la
      menace et la source vivent dans la scène (étincelle, fumée, buée, voyant de la voiture, page du manuel), et une
      jauge incrustée compte parmi les 2. c) **Le moment** : aucun plan qui sort de la situation avant 5 s. Noter les
      trois chiffres ; un dépassement se corrige avant l'envoi à h. Jugé sur le balayage à H+1 (≤ 24 %) et, pour la
      série, sur 8 Reels.

11. **Voir et entendre en spectateur (h 18/11 01:20)** : `python3 tools/spectateur.py export.mp4 --voix essais/<film>/voix/voix.mp3
   --script episodes/<id>/script.json --sortie essais/<film>/spectateur` (≈ 1 min, local, sans Gemini). Lire
   `compte_rendu.md`, puis `planche_0-3s.jpg` (5 i/s, mots entendus sous chaque image) et `planche_film.jpg` (1 i/s, mots
   et sons de chaque seconde). Recopier dans `CONTROLE.md` : ce qui est entendu et lu à 2 s (objet + problème + enjeu ?),
   l'étendue de hauteur et les syllabes de 0-2 s, chaque fin de phrase mesurée contre le `ton.fin` demandé, le texte à
   l'écran tombé dans le cinquième bas. Ce sont des mesures : la voix « naturelle », l'émotion juste, le rythme senti
   restent à l'oreille de h.

Se juger comme h : une réussite technique n'est pas une réussite artistique ; dire les limites.

## Contrôle son et temps forts (obligatoire avant de montrer un film à h)

Sur le **fichier exporté** (pas le WAV de travail : l'export a déjà changé un mix), après chaque nouveau mix :

```
python3 tools/ecoute_mix.py export.mp4 --timeline essais/<film>/timeline.json --impacts <chocs> \
        --sync <événements qui ont un son> --silences <a-b> --voix essais/<film>/voix/voix_montee.wav@<décalage> \
        --carte /tmp/carte.png --json essais/<film>/ecoute.json
```

1. **Lire la carte** (Read sur le PNG) : spectrogramme, ligne des 300 Hz (sous elle, un haut-parleur de téléphone ne
   joue presque rien), niveau plein contre niveau téléphone, voix contre fond, attaques détectées, zoom de 3 s par choc.
   Écrire dans `CONTROLE.md` ce qu'on y voit pour chaque temps fort (« à 12,3 s le choc n'a d'énergie que sous 300 Hz »).
2. **Traiter chaque point** : BLOQUANT (crête vraie > −1 dBTP, écrêtage) = corriger avant tout envoi ; À REVOIR =
   corriger, ou écrire pourquoi on le garde. Les plus fréquents et leur remède :
   - choc **mou** (attaque > 60 ms ou pas d'attaque détectée) ou **sourd** (moins de 50 % de son énergie au-dessus de
     300 Hz) : poser un éclat net 1-5 kHz (craquement, claquement, verre) à l'image près sur le contact, le grave dessous ;
   - son **décalé** (avance > 45 ms, retard > 125 ms, seuils ITU-R BT.1359 ; un choc : plus d'une image) : recaler sur
     l'attaque réelle de l'enregistrement, pas sur le début du fichier ;
   - **silence** qui ne s'entend pas (moins de 15 dB sous le niveau médian) : couper aussi ambiances et queues de sons ;
   - **fond** trop fort (à moins de 6 dB de la voix sur une seconde où elle parle) ou trop faible (cibles de h :
     ≈ −20 dB sous la voix, audible dans les respirations).
   Le point 10 « Impact » (`tools/mesure_impact.py`) est appelé par l'outil pour chaque choc ; ses seuils vivent là-bas.
   Le temps fort passe aussi `python3 tools/contraste_pic.py export.mp4 <pic> --timeline …` (h 17/11 : « la chute est au même niveau que le reste ») : le contraste vit dans l'image (pince : éclair ×1,66, plan entier qui change ×36), pas dans la sonie ; une pause juste avant ne suffit pas, il faut un creux de 3-5 s.
3. **Écoute Gemini** quand un temps fort reste douteux après la mesure : ajouter `--gemini --reference <film aimé>:<t>`
   (comparaison A/B des chocs contre un choc que h a aimé, la pince : `/mnt/project-files/videos/demarrage/Demarrage_voix_v1.mp4:16.35`).
   ≈ 3,5 k tokens par appel, quota gratuit. Le jugement absolu de Gemini est instable (« plus fort / plus faible que la
   voix » change d'une passe à l'autre sur un mix inchangé) ; seule la comparaison A/B et les réponses identiques sur
   `--passes 2` comptent, comme indice.
4. **Ce que l'outil ne sait pas** (à dire à h en livrant) : si un son est beau, juste pour l'histoire, reconnaissable ou
   enfantin ; si la musique va avec l'émotion ; la fluidité perçue. Il dit où le son est faux ou plat, pas s'il est bon.

Les seuils À REVOIR sont provisoires (calés le 16/11 sur la pince, aimée, contre le whump de la neige sur le toit, jugé
plat) : chaque fois que h juge un son (« plat », « parfait »), relancer l'outil sur ce film et noter dans
`lecons_archive.md` si la mesure était d'accord avec son oreille ; un seuil qui se trompe deux fois se corrige.

## Le dossier d'un film V2 (ce que le verrou lit)

`python3 tools/verrou_regles.py --liste` donne, règle par règle, le moment, la sorte de preuve et ce que le code vérifie ; les
limites du verrou sont en tête du script. Un fichier qui manque fait refuser l'export ou la sortie, avec la liste de ce qui manque.

| Où | Fichier | Ce qu'il porte |
|---|---|---|
| `essais/<nom>/` | `CONTROLE.md` | une ligne `Fil fabricant : <nom de ce fil>` ; une ligne `Procédés : …` ; un tableau avec une ligne par règle, `\| R01 \| … \| fait : <ce qu'on voit, avec la seconde ou le fichier> \|` ou `sans objet : <raison>` (obligatoire pour R01, R03, R04, R09 à R14, R17 à R21) ; une exception se note sur la ligne de sa règle : `accord de h 9/12 18:02 « ses mots »` (admise pour R02, R14, R24, R25, R26, R31) |
| `essais/<nom>/` | `timeline.json` | `{"events": […]}` exporté par le film (`window.timeline()`, `rendu_html.mjs --timeline`) : `texte_hook {t, fin, zone, texte}`, `texte {t, fin, texte}`, `serie {t, fin}`, `relance1 {t}`, `relance2 {t}`, `payoff {t}`, `ouverture {t}`, `pause_prediction {t, fin}`, `pause_payoff {t, fin}`, `raton_regard {t}`, `sting {t, fin}`, en plus des événements du son |
| `essais/<nom>/` | `sources.md` | chaque fait avec son lien ; chaque nombre dit dans le script y figure tel qu'il est dit (R06) |
| `essais/<nom>/` | `musique.wav` | la piste de musique seule (R12) ; `voix/prise_*` : trois prises au moins (R23) |
| `essais/<nom>/` | `images_cles.jpg`, planches citées à la ligne R11 | pas plus anciennes que `film.html` |
| `essais/<nom>/` | `verdict_images.json`, `verdict_voix.json`, `verdict_film.json` | rendus par un fil séparé à partir du gabarit (`--gabarit essais/<nom> images`, `--gabarit essais/<nom> voix voix/prise_B.mp3`, `tools/relecteur.py` pour le film) : `{"fil", "date", "fichiers": {nom: SHA-256}, "verdicts": {…}}` ; refusés si le fil est celui de la ligne `Fil fabricant`, ou si le fichier jugé a changé |
| `essais/<nom>/` | `verrou_export.json` | le reçu, écrit par le verrou d'export : ne pas l'écrire à la main, le committer |
| `episodes/<id>/` | `script.json`, `sons.json` | le texte dit (mots, liste noire, première phrase reprise du pitch) ; chaque son avec sa page Mixkit et sa licence |
| `episodes/<id>/` | `statut.json` | `controle` (chemin de `essais/<nom>/CONTROLE.md`), `pitch` (la fiche de sélection acceptée), `ok_ep`, `ok_planche`, `ok_video` (les mots de h, la date et l'heure), `publish_at` (créneau 14-20 h Bruxelles, sinon `heure_hors_creneau` avec la raison), `pronostic_claude` et `pronostic_h` (une bande en tête du champ : « < 3 k », « 3-10 k » ou « > 10 k », puis la raison ; si h n'en donne pas : « non donné (demandé le <date> <heure>) ») |
| `episodes/<id>/` | `publication.json`, `images/couverture.jpg` | `serie {nom, n, suite}` avec `suite` = `{"fin": "boucle"}`, `{"fin": "save"}` ou `{"episode", "mot": "Tomorrow" ou "Next", "source"}` ; `couverture {t, lignes}` ; `exceptions` ou `exceptions_aucune` |
| `mesures/` | `codage_prealable.csv` | la ligne du film, posée au pitch par `tools/codage_prealable.py ajouter <id> essais/<nom> --gros-plan … --lumiere … --geste … --mouvement … --pause-prediction … --type-hook … --type-fin … --promesse-serie … --source-promesse …` (R27 ; la fin codée doit être celle de `publication.json`) |
| `mesures/` | `durees_reels.csv` | la durée du film, écrite par l'export (`tools/verrou_regles.py --duree`) : à committer avec le film, sans elle pas de part regardée |

Avant de pousser `statut.json` : `python3 tools/verrou_regles.py --sortie episodes/<id>` (les outils de publication le relancent
et retiennent l'épisode s'il est refusé ; une seule sortie par jour de Bruxelles).

## Conditions de fin

Le film n'est **pas** fini parce que le MP4 est exporté, que toutes les scènes existent, que le script est respecté ou que
l'animation fonctionne. Il est livrable quand : l'intention de chaque plan est lisible ; le hook et la révélation
fonctionnent ; les raccords sont cohérents ; l'esthétique est homogène ; l'action est réellement animée ; le rythme n'a
pas de remplissage injustifié ; le contrôle son est passé sur l'export et chaque point À REVOIR est corrigé ou expliqué ;
les défauts connus sont corrigés ou clairement signalés ; le verrou d'export est passé et le fil séparé a rendu
`verdict_film.json` ; rien n'est publié sans h.

## Un univers, pas un copier-coller (h 14/11 15:37)

« Avoir les bases mais pas uniquement les mêmes plans ; on reste dans un univers sans faire de copier-coller. »
- **Les bases** viennent de `tools/univers_canvas.js` : raton, papa, berline crème (de face, flanc), route, station,
  pompe, pistolet, bras, pattes, aides de dessin, sous-titres. On les inclut, on ne les recopie pas dans le film.
- **Le style de la pince est la base fixe** (règlement du 16/11, règle 10) : palette, gros plan sur l'objet, sous-titres,
  sobriété du son. On change **une seule chose** par Reel (sujet, ou structure, ou durée) pour savoir ce qui a joué.
  Remplace « un lieu ou un angle neuf par film » (h 14/11) ; les actions restent propres au sujet.
- Une pièce nouvelle réussie (objet, décor, personnage) rejoint `tools/univers_canvas.js` dans la PR du film.

## Limiter les retouches et le coût

- Après le GO, un défaut localisé se corrige **dans son plan**, puis on vérifie les raccords voisins ; on ne refait pas le
  film.
- Tests en basse résolution (`--frames`, canevas réduit, `--from`/`--to`) avant tout rendu final.
- Pas de sous-agents ni d'évaluations lourdes sans raison précise.
- **Deux tentatives ratées sur le même problème : s'arrêter**, nommer la cause, proposer une autre approche à h plutôt
  que de générer des variantes.
- Un rendu coûte 0 token (1 min pour 14 s en aplats, ≈ 12 min pour 19 s avec le ciel `nuit.js`) ; le coût est dans les
  appels et les images lues. Lire une planche une fois, pas dix images séparées.

## Livraison et publication

- Livrer **une** version : durée, intention, choix faits, fiche de contrôle (fait / non vérifié), limites, fichiers par
  chemin. Pas de lot de variantes à trier.
- Publication = « ok vidéo » écrit de h pour cette vidéo, avec une heure, recopié dans `statut.json` ; puis la tournée publie
  (`statut.json` sur `main`) si le verrou de sortie passe (`python3 tools/verrou_regles.py --sortie episodes/<id>`), une sortie
  par jour. Hypothèses et mesures (H+3, H+24, H+72) écrites avant, dans la fiche `editorial/experiences/<id>.md` ; les stats YouTube et Instagram disent où l'on décroche, pas
  la beauté du rendu.
- Après publication, deux tableaux séparés : productivité du studio (tokens, temps, retours de h, défauts trouvés avant
  livraison) et performance du contenu (% regardé, durée moyenne, partages ‰, abonnés).

## Outils (gratuits, déjà dans le dépôt ; ne pas en chercher d'autres avant d'avoir établi que ceux-ci ne suffisent pas)

| Besoin | Outil |
|---|---|
| Scène autonome | `scene.html` avec `<canvas width=1080 height=1920>`, `window.draw(t)` fonction pure du temps, `window.DUR`, `window.SHOTS` (exemples, pas gabarits : `essais/moustique/scene.html`, `essais/jasmin/cartoon/film.html`) |
| Rendu, images clés, plan isolé | `node tools/rendu_html.mjs scene.html muet.mp4 [--fps 12] [--from a --to b]` ; `--frames 0.5,3.2 --out dossier/` ; `--timeline t.json` |
| Personnages et décors de la série (raton, papa, berline, route, station, pompe) | `tools/univers_canvas.js`, inclus par `<script src="../../tools/univers_canvas.js">` ; contrôle : `essais/commun/essai_univers.html` |
| Ciel de nuit, bloom, halo | `essais/style_nuit/nuit.js` |
| Planche | `ffmpeg -i muet.mp4 -vf "fps=1,scale=270:-1,tile=6x4" -frames:v 1 planche.png` (adapter fps/tile) |
| Contrôle son (oreilles de Claude) | `python3 tools/ecoute_mix.py export.mp4 --timeline … --impacts … --voix …@décalage --carte c.png` (section « Contrôle son et temps forts ») |
| Voir et entendre en spectateur | `python3 tools/spectateur.py export.mp4 --voix … --script …` (Phase 4, point 11) ; prises de voix : `python3 tools/spectateur.py prises p1.wav p2.wav --script script.json [--reference aimee.wav]` |
| Son, export | script de son de l'essai (`essais/jasmin/cartoon/ambiance.py` : ambiance seule ; `essais/moustique/son.py`), `tools/export.sh` |
| Médias réels (si un jour autorisés) | `tools/montage.py` + `bibliotheque/medias.csv` (droits contrôlés) |

Historique détaillé du jasmin si besoin : `essais/jasmin/cartoon/LISEZMOI.md`.
