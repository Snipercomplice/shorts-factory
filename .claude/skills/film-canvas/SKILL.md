---
name: film-canvas
description: Réaliser un court film d'animation 2D original en Canvas/JS (Reel, épreuve muette, explicatif animé) avec les outils gratuits du dépôt : intention, hook, direction artistique, storyboard, raccords, animation, contrôle en mouvement, son, validation. À utiliser pour toute nouvelle animation ou toute reprise d'un film Canvas.
---

# film-canvas

Ce skill transmet une **façon de décider**, apprise sur le moustique (6/11) et le jasmin (11-12/11). Il ne donne pas de
scénario, d'esthétique, de nombre de plans, de personnage ni de fin. Le jasmin a eu cinq plans, un papillon et une fin
féerique parce que *cette* histoire le demandait ; une animation sur une erreur automobile peut n'avoir ni personnage
attachant ni chute poétique, et tenir en un seul plan. Chaque section pose les questions à trancher, les options, et les
pièges déjà payés. Les règles permanentes (validation, droits, publication) sont dans `/mnt/project-files/lecons_actives.md`.

Principe directeur (h, 11/11) : **la technologie fonctionne, il manque le réalisateur.** L'animateur décide comment ça
bouge ; le réalisateur décide pourquoi on regarde, ce qu'on ressent, ce qu'on garde pour la fin. Trois étages, dans cet
ordre : direction créative → direction artistique → exécution. Le moteur est au service du film.

## 0. La fiche de production (avant toute ligne de code)

Une demi-page dans le dossier de l'essai (`essais/<nom>/FICHE.md`), écrite avant de coder, relue avant de livrer :
- **Objectif** : ce que le spectateur doit vivre (une phrase) et le format (durée cible, avec ou sans voix/texte).
- **Critères d'acceptation** vérifiables, dont la **condition de fin** : quand le film est-il livrable ? (ex. « compris
  sans son ni texte par un lecteur à l'aveugle », « l'image à 0,5 s dit où regarder », « aucune coupe qui saute »).
- **Choix créatifs importants** (concept, ton, fin) : ce sont eux, et seulement eux, que h valide avant le gros du
  travail. Pas de validation de h avant chaque rendu : on avance, on montre une version qui remplit la fiche.
- **Faits à vérifier** : tout ce que le film affirme ou laisse croire (mécanisme, chiffre, condition : « moteur récent,
  froid ordinaire »), avec sa source primaire, AVANT le storyboard. Un sujet « erreur courante » vit ou meurt là.
- **Budget** : cible chiffrée de tokens (question de h du 5/11 : un Reel d'un type déjà fait en 35-70 k ; un type neuf
  peut coûter plus, le dire d'avance), nombre de rendus complets prévus (1-2).
- **Hypothèse écrite avant publication** (ce qu'on attend des stats à H+72), si le film doit être publié.

## 1. Intention et émotion

Questions : quelle émotion, et comment elle **évolue** (ex. sourire → émerveillement ; inquiétude → soulagement ;
surprise → « je le savais pas ») ? Pourquoi s'arrêter, pourquoi rester jusqu'au bout, **pourquoi l'envoyer à quelqu'un** ?
Le spectateur doit pouvoir **se reconnaître** (situation vécue, attente, erreur qu'il fait).
- L'histoire d'abord, la technique ensuite : on ne choisit pas une technique avant d'avoir une histoire qui mérite d'être
  regardée (jasmin V3-V5 : démonstrations parfaites sans raison de rester).
- Test du déroulement : ce qu'on veut voir arriver → la difficulté → comment elle se résout → le résultat visible. Si la
  dernière question du spectateur se ferme avant la moitié du film, changer d'histoire, pas de réalisation.
- Comparer plusieurs concepts **sans rendu** (une phrase + une image mentale chacun) ; h choisit, car c'est un choix
  créatif important. En attendant sa réponse, avancer sur le concept recommandé (faits, fiche, cadres clés), sans rendu
  complet ni son.

## 2. Hook et narration visuelle

- **Choisir le mécanisme du hook selon l'histoire**, pas une recette : mystère, conflit immédiat, contradiction,
  transformation, surprise, humour, résultat d'abord. Il oriente tout le scénario, pas seulement 2 s. Visuel, texte ou son
  seulement si chacun apporte quelque chose. Jamais de fausse promesse.
- **Faire découvrir, ne pas expliquer.** Un personnage (ou un objet) **veut** quelque chose ; la cause d'un changement est
  une **action visible du monde** (un soleil qui descend derrière un arbre, une pièce qui casse), jamais un fondu de
  couleur. Montrer la cause, pas seulement l'effet.
- Test de l'**épreuve muette** : sans voix ni texte, comprend-on le conflit, l'attente, la révélation ? Lisibilité > qualité
  du dessin.
- Ouverture : le sujet est à l'image dès la première image, grand (≥ la moitié de la largeur), contrasté, hors du
  cinquième bas recouvert par l'interface. Pas de plan d'ambiance en tête (moustique : l'entrée muette a perdu 50 % à 3 s).
- Ce qui est dit (voix, carton) doit être **montré** ; une croyance montrée est étiquetée et démentie à l'image (un
  mot à l'écran est légitime quand il porte le sens : c'est ce que veut dire « le texte s'il apporte »).
- **Muet, texte ou voix ?** Le muet convient quand l'action se lit seule (comédie, transformation). Un mécanisme abstrait
  (température, usure, argent) peut demander une jauge, un mot ou une voix off ; on le décide dans la fiche, on ne le
  subit pas. Une voix suit alors `script-short` et ses contrôles.

## 3. Direction artistique adaptée au sujet

Le style se choisit pour le sujet et l'émotion, puis s'applique du début à la fin (un seul langage visuel).
- Options déjà maîtrisées : conte illustré nocturne (jasmin), comédie de personnage en aplats (moustique), schéma
  mécanique clair (Shorts EN). Autres formes légitimes : comparaison en écran partagé, avant/après, coupe d'objet,
  objet-narrateur sans visage. Les exemples du dépôt viennent de deux contes : ne pas les prendre pour la norme.
- Décider : palette (peu de couleurs, une seule chose qui « coûte » ou brille par plan), formes (organiques ou
  géométriques), profondeur (2-4 couches), lumière (d'où elle vient, ce qu'elle éclaire ; pas de lumière surnaturelle sans
  raison), texture (dosée).
- Un décor simple admirablement composé vaut mieux que des centaines d'éléments sans hiérarchie. Pas d'effets génériques
  (particules, néons) ajoutés partout.
- Dessiner un objet réel d'après sa description (botanique, mécanique) avant de l'inventer : une fleur « d'imagination »
  devient un lys ; un accessoire se lit par sa silhouette, pas par sa couleur.
- Plafond connu du Canvas 2D : ambiance, lumière, illustration riche oui ; photoréalisme non. Ne pas le promettre.

## 4. Storyboard et composition

- Penser en **plans et compositions**, pas en coordonnées de caméra. Pour chaque plan : rôle narratif, cadrage, ce qui
  bouge, émotion, raccord vers le suivant. Aucun cadrage répété sans raison ; la caméra arrive sur la chose.
- Le nombre de plans découle de l'histoire : un seul plan peut suffire ; plusieurs plans montés valent mieux qu'un
  mouvement continu par facilité (« un bon raccord vaut mieux qu'un mouvement continu »). Un décor unique où la caméra
  recule reste un dézoom si rien n'y vit : une révélation se construit par des **événements**, la caméra accompagne.
- Avant le rendu complet : sortir du vrai fichier le **cadre d'ouverture** et le **cadre final** (plus le cadre du temps
  fort), en planche, et vérifier que le film peut les relier. C'est une preuve de faisabilité, pas une porte de validation.
- Ne pas illustrer phrase par phrase ; caméra de cinéma avec la liberté de l'animation.

## 5. Continuité spatiale et raccords

- Un film = **un lieu, une caméra, une histoire** : un espace cohérent que le spectateur ne perd jamais (un écran
  partagé ou un schéma est un « lieu » s'il garde ses repères du début à la fin). Dessiner le lieu une fois (plan vu de dessus, coordonnées du monde) ;
  chaque plan est une vue de ce lieu (`garden()` + `view()` dans `essais/jasmin/cartoon/film.html`, plan
  `plan_jardin.html`). Mêmes repères des deux côtés d'une coupe, entrées et sorties cohérentes.
- Tout ce qui est partagé (ciel, décor, lumière, étalonnage) se calcule en coordonnées du monde et en fonction du temps
  global, pas par plan : sinon chaque coupe « marche ».
- Pour qu'une coupe ne saute pas : le plan commence ou finit dans le cadrage du voisin (même sujet, même place, même
  échelle) ; on change la valeur de plan ou la mise au point à l'intérieur du plan.
- **Contrôle obligatoire** : pour chaque coupe, la dernière image avant et la première après, côte à côte.

## 6. Animation réelle

- Poses clés en tableau, interpolation sur des **arcs** (jamais de trajet droit), anticipation → action → conséquence →
  repos, ressorts amortis après chaque choc, décalage des parties (la pointe suit en retard), dépassement.
- Jeu d'acteur : regard, paupières, antennes/mains, rythme ; une intention lisible dans le corps. S'il y a du comique, il vient
  d'une action subie, jamais d'une échelle fausse.
- Animation secondaire (feuilles, poussière, vapeur) au service de l'action, pas en remplissage.
- Un contact se **calcule** (point touché sur la forme, pose courante comprise) et tient pendant tout le contact.
- Une transformation de l'objet principal est mise en scène (plan rapproché, étapes asymétriques), pas un fondu.
- Détails techniques Canvas (bruit fbm, flou d'arrière-plan, bloom, pièges de `soft()`, sprites) : `techniques_canvas.md`.

## 7. Vérifier en mouvement

Une planche fixe ment par omission (gestes manqués, à-coups, axes faux). Ordre de contrôle :
1. Planche de 9-12 images clés prises **juste après chaque geste** (`--frames`) : cadrage, lisibilité, personnage coupé.
2. Mode DEBUG (trajectoires tracées) pour les arcs et les poses alignées.
3. Rendu à 10 i/s autour de chaque temps fort, et lecture de la vidéo elle-même (détecteur d'image figée : un dormeur
   immobile peut être voulu).
4. Coupes avant/après (§ 5), sur le **fichier exporté**, pas sur la scène.
5. Lecture à l'aveugle quand le montage est jugé prêt (pas avant) : planche 1 i/s sans script → récit attendu ?
   (`essais/moustique/lecture_aveugle.py`, ~3 k tokens Gemini ; c'est un avis de lecture, pas un oracle.)
6. Petit format téléphone : à 0,5 s sait-on où regarder ? Le final est-il nettement plus fort que l'ouverture ?

Se juger comme h : ne pas présenter une réussite technique comme une réussite artistique ; dire les limites.

## 8. Son, habillage, contrôle final

- Le son suit l'histoire et l'émotion : élégant, il émerveille ou porte la tension ; **pas de bruitages enfantins**.
  Synthèse maison (numpy) ou Mixkit/CC0 seulement, aucun crédit (`essais/jasmin/cartoon/son.py`, `essais/moustique/son.py` :
  un son qui suit une trajectoire vient gratuitement de `window.timeline()`).
- Régler par la mesure : `ebur128` (≈ −14 LUFS), crête vraie ≤ −1 dB après AAC ; mixage à transitoires = normalisation
  en deux passes ou gain fixe + limiteur ; coupe calée une image avant l'attaque. Simuler un haut-parleur de téléphone
  (deux `highpass=f=400`). L'« écoute » d'un modèle ne règle pas un mixage ; l'oreille est celle de h.
- Habillage (carton, texte) : seulement s'il apporte ; dans la zone sûre ; une phrase vraie.
- Export : `bash tools/export.sh muet.mp4 mix.wav Nom dossier` (Instagram, YouTube 60 i/s, TikTok ≤ 9,8 Mo).

## 9. Validation avant publication

- Livrer **une** version : durée, intention, choix faits, contrôles passés (fiche § 0), limites connues, fichiers par
  chemin. Pas de lot de variantes à trier.
- Publication = feu vert écrit de h pour cette vidéo, séparé de la validation artistique ; puis la tournée publie
  (`statut.json` sur `main`). Hypothèse et mesures (H+24, H+72) écrites avant.
- Après publication : relever les deux tableaux séparés, productivité du studio (tokens, temps, retours de h, défauts
  trouvés avant livraison) et performance du contenu (% regardé, durée moyenne, partages ‰, abonnés).

## Outils (tous gratuits, déjà dans le dépôt ; ne pas en ajouter sans problème précis)

| Besoin | Outil |
|---|---|
| Scène autonome | un `scene.html` avec `<canvas width=1080 height=1920>`, `window.draw(t)` fonction pure du temps, `window.DUR` (patrons : `essais/moustique/scene.html`, `essais/jasmin/cartoon/film.html`, à lire comme exemples, pas comme gabarits) |
| Rendu vidéo / images clés | `node tools/rendu_html.mjs scene.html muet.mp4` ; `--frames 0.5,3.2 --out dossier/` ; `--timeline t.json` |
| Ciel de nuit, bloom, halo | `essais/style_nuit/nuit.js` |
| Planche | `ffmpeg -i muet.mp4 -vf "fps=1,scale=270:-1,tile=6x4" -frames:v 1 planche.png` (adapter fps/tile) |
| Médias réels (si un jour autorisés) | `tools/montage.py` + `bibliotheque/medias.csv` (droits contrôlés) |
| Son, export | `son.py` de l'essai, `tools/export.sh` |

Un rendu complet coûte 0 token (1 min pour 14 s en aplats, ≈ 12 min pour 19 s avec le ciel `nuit.js` à 1,3 s/image) ; le coût est dans les appels et les images lues.
Lire une planche une fois, pas dix images séparées. Historique détaillé du jasmin si besoin : `essais/jasmin/cartoon/LISEZMOI.md`.
