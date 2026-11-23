# Techniques Canvas 2D éprouvées (moustique, jasmin, style nuit : 6-12/11/2026)

Référence technique du skill `film-canvas`. À lire quand on code, pas avant. Chaque ligne a coûté un aller-retour.

## Structure d'une scène
- `window.draw(t)` doit être une fonction **pure du temps** (aucun état qui dépend de l'image précédente) : on peut rendre
  n'importe quel passage, n'importe quelle image clé, et `tools/rendu_html.mjs --frames` donne la vraie image du film.
- `window.timeline()` exporte les événements et trajectoires (instants des chocs, position de l'insecte) vers le script
  son : le son suit l'image sans calage à la main.
- Plusieurs plans : `window.SHOTS = [0, t1, t2, …]` et une fonction par plan qui appelle la même fonction de décor
  (`garden()`) avec sa vue (`view([x, y, échelle])`) : un seul monde, plusieurs cadrages.
- Un paramètre d'événement ne prend jamais par défaut le temps d'un autre : chaque temps narratif est écrit.

## Lumière, texture, profondeur
- Texture naturelle (Voie lactée, nuages, écume) : bruit fbm calculé pixel par pixel dans une `ImageData` à
  demi-résolution, mis en cache, puis agrandi (`essais/style_nuit/nuit.js`). Dans un conte en aplats, 4 octaves + léger
  flou = « peint » ; 6 octaves = papier froissé.
- Liseré de lune sur un nuage = densité en P moins densité un peu plus loin vers la lune.
- Ciel ajouté à un film à plans montés : en coordonnées du monde, dans la fonction de décor partagée, texture en cache
  par lieu ; les deux côtés d'une coupe restent identiques.
- Bloom par seuil (brightness 0,45 + contrast 5, flou 6 et 22 px, `lighter`) : au-delà d'une force 0,7, des pétales
  blancs deviennent des taches ; doser selon le temps global, pas par plan (sinon marche aux coupes).
- Flou d'arrière-plan : dessiner les couches lointaines hors écran puis un seul `drawImage` flouté.
- Un sprite flouté dont les formes touchent le bord du canevas laisse une arête droite : garder les formes à plus d'un
  rayon du bord.
- `soft()` (jasmin) recopie tout le canevas basse résolution par-dessus : un calque peint avant disparaît ; peindre les
  voiles d'ambiance après.
- Astres cohérents dans un même film (une seule phase de lune ; le soleil se couche où la lune se lèvera si l'histoire
  relie les deux).

## Cadrage et personnages
- Une feuille de premier plan « pour cadrer » finit devant le sujet dès qu'il bouge : cadres sombres dans les coins,
  vérifiés sur l'image de l'action, pas de repos.
- Silhouette en ombre chinoise : la dessiner exprès (de dos, ailes étalées) ; un profil noirci devient une tache. Un
  personnage posé « sur la lune » se calcule dans le repère de la lune (parallaxe comprise).
- Personnage en traits épais d'une couleur : deux membres superposés = masse illisible ; valeurs différentes, membre
  avant dessiné devant.
- Insecte posé : pattes fines et repliées, ailes visibles (sinon araignée). Bras : au moins deux segments (sinon rigides).
- Tracer la trajectoire en mode DEBUG : des poses clés toutes alignées sur une droite se voient tout de suite (ajouter
  une flèche d'arc par segment).

## Fluidité (22/11, recherche/reel_De167Hmhesj/analyse.md)
- Caméra : `spline()` (univers_canvas.js), pas `curve()` : `curve()` remet la vitesse à zéro à chaque clé (saut de 0,25 s
  puis arrêt = saccade). Mouvements longs, clés 0,2 s après le mot, la caméra part avant ; zoom monotone sur tout le plan.
- Coupe ou plan continu (h 23/11 : « savoir quand le faire et quand utiliser des plans ») : une coupe fait relire l'espace,
  on ne la paie que si elle rapporte. Continu quand le trajet entre A et B EST l'information (lien spatial, chaîne de
  mécanisme, attente qui monte). Coupe pour un choc, une ellipse de temps, un insert dans un espace connu, un trajet vide.
  Écrire le choix à chaque raccord de l'animatic (fiche `raccord-par-transformation`).
- Une seule chose bouge à la fois : image tenue pendant que le texte arrive ; texte posé pendant que la caméra bouge.
- Sous-titres mot à mot (pâle → plein en 0,2 s, ease-out, mot clé souligné qui se trace) : `subCapMot` dans
  `essais/fluidite/passager_apres.html`.
- Flou de mouvement : moyenne de 6 sous-images sur 1/60 s (`drawFlou`, même fichier) ; garder `const drawBase = draw`
  avant de remplacer `window.draw` (une fonction déclarée au niveau global EST `window.draw` : récursion infinie sinon).
  Rendu ×2,5. Seulement sur les mouvements rapides.
- Mesurer : `tblend=difference` + signalstats par image ; images identiques pendant un mouvement = saccade ; pic isolé = coupe.

## Rendu et poids
- Rendu : `node tools/rendu_html.mjs` (Playwright + ffmpeg). Lancer un rendu long en tâche de fond
  (`run_in_background`), jamais avec `&` dans un appel (tué en fin d'appel).
- Grain en `soft-light` = MP4 deux fois plus lourd (25 Mo à crf 16) : livrer une copie à crf 22.
- WebGL headless cloud ≈ 2-4 s/image (`--gl`) : réservé aux images clés ou au Mac.
