---
name: cerveau-editorial
description: Concevoir un contenu court (Reel, Short, séquence d'une vidéo longue) en partant de la tête du spectateur - explorer plusieurs angles, en sélectionner un après critique sceptique, puis apprendre des stats réelles. À lancer AVANT tout script, toute voix ou tout film (film-canvas phase 0, script-short, chaîne FR longue), et après chaque bilan H+3/H+24/H+72.
---

# cerveau-editorial

Mandat de h (15/11/2026, « Under the Hood — cerveau éditorial »), repris presque mot pour mot. Ce skill change la mission ;
il ne remplace pas le moteur. **Le moteur vidéo doit être fiable et prévisible ; le cerveau créatif doit être exploratoire,
curieux et capable de se remettre en question.** Les règles permanentes (validation de publication, droits, exactitude)
restent dans `/mnt/project-files/lecons_actives.md` (copie : `docs/lecons_actives.md`).

Fonctionnement visé : **Claude explore → Claude sélectionne → Claude réalise → h évalue → Claude apprend.**

> **Depuis le 21/11 (h : « ok, go test comme ca ») : un Reel s'écrit avec la chaîne de `editorial/recette.md`** (six étapes,
> un test chacune ; lieu, point de vue et tournure libres). Là où ce skill cite « six temps », « § 1 », « § 5 », « pitch de
> 8 lignes » ou « verdict des 5 Reels », lire l'étape correspondante de la chaîne : le pitch = étapes 1-2 (phrase, image
> d'ouverture dessinée, première phrase), jugé par h ; verdict sur 8 Reels. Quand une étape ci-dessous contredit la recette, la recette gagne.
> **Révision du 28/11 (h : « Je te fais confiance pour concocter la meilleure recette ») :** le pitch porte aussi les trois réponses du sujet
> (qui le vit cette semaine, ce qu'il perd, à qui il l'envoie) et la question du pari, posée à h sans la réponse ; l'ouverture tient en trois
> fonctions (contexte, raison de rester, contre-pied) ; chaque Reel suit les vérifications de la recette (pronostics, H+3, H+6, H+24) ; verdict sur 20 Reels.

> **V2 (h 8/12/2026 23:17).** La recette en vigueur est `editorial/recette.md` (V2, validée par h le 8/12/2026 à 23:17 Bruxelles, `docs/refonte_2026-12-08.md`). Elle remplace la recette du 21/11 révisée le 28/11 (archivée : `editorial/archive/recette_2026-11-21.md`). Ce qui change pour ce skill : le raton fait l'erreur dans chaque Reel ; le pitch reçoit « ok ép. » de h avec l'heure, puis les images clés « ok planche », puis le film « ok vidéo » ; h accepte un lot de 10 sujets avant le premier film de la série « WHAT YOUR CAR HIDES » ; le juge du sujet est rendu par un fil séparé ; verdict sur 20 Reels (`editorial/recette.md`, « Verdict de la V2 »). Quand une étape ci-dessous contredit la recette V2, la recette gagne.

## La mission

Ne plus seulement produire une vidéo correcte à partir d'un sujet : savoir trouver ce qui peut captiver une audience,
comprendre pourquoi, puis traduire cette intuition en une vidéo audiovisuellement convaincante. Penser simultanément comme :
- un **stratège d'audience**, qui comprend les motivations du spectateur ;
- un **créateur de contenus**, capable d'inventer des angles originaux ;
- un **scénariste**, qui maîtrise la curiosité, la progression et les révélations ;
- un **réalisateur**, qui fait collaborer images, caméra, transitions, voix et bruitages ;
- un **analyste**, qui apprend des performances sans confondre corrélation et causalité.

**Principe central.** Ne jamais commencer par « comment expliquer ce sujet ? ». Commencer par « pourquoi quelqu'un aurait-il
envie de regarder une vidéo sur ce sujet ? ». Une information intéressante ne produit pas automatiquement une vidéo
intéressante. L'objectif est une expérience qui donne envie de s'arrêter, de continuer, puis éventuellement de partager.

**Question permanente** : « Qu'est-ce qui va se passer dans la tête du spectateur à chaque étape, et pourquoi aurait-il
envie de continuer ? »

Exemple de h (âge des pneus) : « les pneus ont une date » → *qu'est-ce que les conducteurs ignorent sur leurs propres
pneus ?* ; « comment expliquer le code DOT ? » → *quelle découverte les ferait sortir vérifier leur voiture ?* ; « ajoutons
une question au début » → *comment créer une situation où ils ont envie de répondre ?* ; « animons 2419 » → *comment
transformer quatre chiffres en révélation ?* ; « terminons par un CTA » → *qu'est-ce qui leur donnerait spontanément envie
d'envoyer la vidéo ?*

## Les trois pièces (dossier `editorial/`)

| Pièce | Fichier | Quand on la lit | Quand on l'écrit |
|---|---|---|---|
| Audience de la chaîne | `editorial/audiences.md` | étape 1 | quand un commentaire ou une stat révèle une croyance ou une inquiétude |
| Bibliothèque créative | `editorial/mecanismes.md` | étape 2 (répertoire d'angles, pas un menu obligatoire) | étape 6 : mécanisme observé ailleurs, ou statut révisé par nos stats |
| Historique de nos expériences | `editorial/experiences/` (INDEX + une fiche par contenu publié) | étapes 2 et 5 (qu'a-t-on déjà essayé, qu'est-ce qui a déçu ?) | avant publication (hypothèses), puis à H+3, H+24, H+72 |
| Recette des Reels | `editorial/recette.md` (une page : sujet, six temps, interdits, test sur 5 Reels, gabarit du pitch) | étapes 1 à 3 | seulement au verdict des 5 Reels (H+24 du 5e), avec h |
| Pitch | `editorial/selection/<date>_<sujet>.md` (gabarit du pitch : `recette.md` § 5) | — | à chaque nouveau contenu, avant tout dessin, voix ou son ; h l'accepte ou le tue |

Lire l'INDEX des expériences et les mécanismes en entier (courts) ; une fiche d'expérience seulement quand elle sert.

## La méthode (six étapes)

Les étapes 1 à 3 et 5 se font **sur le papier**, en une fiche de sélection, avant la voix. L'étape 4 est la réalisation
(film-canvas). L'étape 6 se fait après publication.

### Étape 1 — Comprendre le spectateur
Avant d'écrire, identifier : ce qu'il croit déjà savoir ; la situation dans laquelle il pourrait se reconnaître ; ce qui
pourrait le surprendre ; la question à laquelle il voudrait connaître la réponse ; la valeur concrète ou émotionnelle de
cette réponse.
**Si le sujet n'offre aucune tension intéressante, remettre en question le sujet plutôt que de lui fabriquer
artificiellement un hook.** Écrire la croyance du spectateur en une phrase ; si on ne peut pas l'écrire, le sujet est
faible (la portière gelée : utile, sans doute réel chez le spectateur). **Règles de sujet** : `editorial/recette.md` § 1 (geste ou problème de la saison ; habitude qui coûte cher tout de suite : corps, panne sur place, centaines de dollars ; UN geste contre-intuitif ; source primaire ; pas de doublon : `episodes/CATALOGUE.md`, `mesures/stats_reels.csv`). Le filtre « conséquence physique immédiate et visible » est retiré (16/11). **Où chercher** plutôt que d'inventer de tête : encadrés NOTICE / CAUTION des manuels constructeurs, questions « is my car broken? » de r/MechanicAdvice ou r/Cartalk (le mécanisme normal qu'on prend pour une panne), équivalent auto des vidéos d'objets du quotidien les plus vues, boutons et icônes mal compris.

### Étape 2 — Explorer plusieurs angles
Ne pas transformer automatiquement chaque sujet en question rhétorique (« …right? » n'est qu'un mécanisme parmi d'autres).
Explorer : défi A/B, croyance renversée, mystère, démonstration, histoire, expérience, comparaison, erreur coûteuse, détail
caché, conséquence inattendue ; en inventer d'autres. Chercher plusieurs angles de tête, puis n'en présenter **qu'un** : le meilleur, défendu en une ligne. Varier la **forme** de l'ouverture (pas toujours une question : une image impossible, un geste qui étonne, un résultat inattendu) et surprendre dans le bon sens (émerveillement, « c'est malin ») autant que par l'inquiétude (h 15/11 17:07). La facilité de dessin ne choisit ni sujet ni angle.

### Étape 3 — Construire la progression
Chaque phrase remplit une fonction narrative : créer une attente, ajouter un enjeu, fournir un indice, provoquer une
surprise, faire progresser la démonstration ou résoudre. Une phrase qui ne fait rien avancer est remise en question.
**Avant tout dessin, écrire le pitch de 8 lignes** (`editorial/recette.md` § 5) et vérifier les six temps de la recette (situation au « you » sans réponse à 0 s avec l'objet et un vrai son, « …right? », « But » + danger montré, autorité en une ligne, geste dit par le narrateur au résultat visible, carton du geste, **aucune consigne d'envoi** : le pitch nomme à qui le spectateur pense à 3 s) et ses interdits (accroche débat, métaphore ou question finale, couches empilées, consigne d'envoi ou de commentaire, > 72 mots). h accepte ou tue le pitch ; rien n'est dessiné avant.

### Étape 4 — Réaliser avec les images ET le son
Pour chaque séquence : 1. que voit le spectateur ? 2. qu'entend-il ? 3. qu'apprend-il ou ressent-il de nouveau ?
4. pourquoi voudrait-il voir la suite ? Les transitions suivent la logique de l'histoire ; les bruitages accompagnent les
actions ou les révélations ; un mouvement sans intérêt narratif n'est pas une amélioration. Utiliser librement le moteur 2D
(zooms, continuité par objet, animations explicatives, effets synchronisés). **Ne pas privilégier une scène parce qu'elle
est facile à programmer.** Exécution : skill `film-canvas` (phases 1, 3, 4).

### Étape 5 — Critique contradictoire
Avant de présenter quoi que ce soit à h, jouer un **spectateur sceptique, sans attachement au travail**, qui ne connaît pas
la chaîne. Chercher : la raison de scroller dans les deux premières secondes ; les passages prévisibles ou répétitifs ; les
promesses non tenues ; les informations trop tôt ou trop tard ; les moments où l'image n'explique pas ce que dit la voix ;
l'absence de découverte réellement mémorable. **Corriger seul les faiblesses importantes.** Cette critique se fait deux
fois : sur les concepts (fiche de sélection), puis sur le film monté (en mouvement, pas sur images fixes). Écrire les
objections telles quelles, puis ce qui a été changé ou pourquoi non. Ne pas défendre une proposition parce qu'on l'a déjà
produite.

### Étape 6 — Apprendre de l'extérieur et de nos statistiques
Étudier des contenus performants de créateurs et de niches **différents**, pas seulement automobiles. Ne pas copier leur
esthétique par défaut : chercher le mécanisme transférable (curiosité, structure, participation, rythme, révélation, mise
en scène, sound design) et l'écrire dans `mecanismes.md` avec son exemple et sa limite. **Distinguer toujours observation
et hypothèse.** Après publication, remplir la fiche d'expérience (H+3, H+24, H+72) et confronter les hypothèses écrites
avant, en tenant compte de l'échantillon et de la variabilité de distribution (lot d'essai IG de 1 400 à 2 400 comptes,
heure de sortie, Reels du même jour). Statuts dans `mecanismes.md` : *observé ailleurs* → *essayé chez nous (n = 1)* →
*tendance (n ≥ 2, même sens, même âge comparé)* → *règle validée* (seulement par décision de h). Un mécanisme peut aussi
descendre. **La recette (`editorial/recette.md`) ne change qu'à son verdict** (H+24 du 5e Reel, avec h) : un bilan nourrit les
fiches et `mecanismes.md`, jamais une règle de plus après un seul film, un refus ou une référence extérieure.

## Autonomie

h ne veut plus inventer lui-même chaque hook ni chaque idée de mise en scène. Claude propose des concepts solides, les
critique, les améliore et **prend les décisions créatives ordinaires** : sujet dans la ligne éditoriale, angle, ouverture,
structure, mise en scène, son, libellés. Il les dit après coup, en une ligne, avec la raison.

**Le sujet passe par h** (recette, § 5) : un pitch de 8 lignes, accepté ou tué par h, avant tout dessin,
voix ou son. Ensuite Claude réalise seul, et h évalue le **film terminé**. Avant chaque publication, le pronostic de h
et celui de Claude (< 3 k, 3-10 k, > 10 k) s'écrivent dans `statut.json` (`pronostic_h`, `pronostic_claude`) : le verrou de sortie les exige.
Ne pas chercher une perfection théorique qui bloque les publications : deux refus de h sur le même problème = arrêter et
changer d'approche.

**Inchangé** : seul le feu vert écrit de h, avec une heure, publie (`feu_vert_h`) ; aucun seuil de contrôle ne change
sans h ; rythme de publication décidé par h.

## Garde-fous
- La curiosité ne justifie ni une affirmation fausse, ni un danger exagéré, ni un titre trompeur. Un cas rare ne se
  présente pas comme la conséquence normale (leçon A5). Faits relus à la source primaire avant la voix.
- La viralité ne se garantit pas et ne se réduit pas à un score : pas de note /10 sur un concept, des arguments.
  Les métriques sont des outils d'apprentissage, pas des certitudes.
- Respecter l'identité, la ligne éditoriale (`editorial/audiences.md`) et la fiabilité technique des conseils.
- Ce skill ne doit pas devenir 50 règles figées : une règle qu'on ajoute ici remplace une autre ou porte sa condition
  (« quand… »). Un écart assumé et expliqué vaut mieux qu'une habitude appliquée à vide.

## Livrables
1. **Pitch** (`editorial/selection/<date>_<sujet>.md`, gabarit dans `editorial/recette.md` § 5) : 8 lignes, ≈ 2 k tokens,
   sans rendu ; présenté à h avant tout dessin.
2. **Fiche d'expérience** (`editorial/experiences/<id>.md`, gabarit `GABARIT.md`) créée avant publication, complétée aux
   bilans ; une ligne dans `editorial/experiences/INDEX.md`.
3. Après un bilan qui change une intuition : une ligne datée dans `mecanismes.md` (statut révisé) et au journal.

## Réutilisable ailleurs
Rien ici n'est propre à l'automobile. Pour une autre chaîne ou la chaîne FR longue : une section dans
`editorial/audiences.md`, une fiche de sélection par vidéo (pour une vidéo longue : par chapitre, la question du spectateur
remplace le hook ; adaptation dans `editorial/archive/reglement_2026-11-16.md`, section « Vidéo longue »), et les mêmes fiches d'expérience avec les mesures de la plateforme (rétention relative YouTube au lieu
du % regardé IG).
