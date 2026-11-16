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

## Impact (16/11 : avalanche du Reel neige sur le toit jugée « plate » par h)
Valeurs du skill game-feel (gamedev-skills, Apache 2.0) transposées à 1080×1920, 30 i/s ; code : `tools/impact_canvas.js`
(`Impact.tier('gros')`, `gel`, `secousse`, `enfonce`, `eclat`, `debris`). Comparaison complète : `recherche/skills_impact_emotion_2026-11-16.md`.
- **Un seul gros impact par film** ; le reste en petit (trauma 0,15, pas de gel) ou sans effet. Si tout secoue, plus rien ne frappe.
- Anticipation en ease-in : contre-mouvement de 2-4 images, glissement lent de 0,3-0,5 s, puis chute rapide. Le poids se lit à la
  distance de chute × la vitesse : une plaque qui tombe de 5 % de l'écran paraît légère.
- Arrêt sur image : l'objet qui frappe reste 3-5 images (0,10-0,15 s) sur la pose de contact (`gel(t, tc, 0.12)`). La caméra et le
  son continuent. Moyen : 0,05 s.
- Secousse sur la **caméra** (tout le canevas), jamais sur un seul objet : trauma 0,8, décroissance linéaire 1,2 /s, amplitude =
  trauma², 28 × 20 px, rotation 0,03 rad, sinus à fréquences sans rapport (pas de `random()` par image : ça grésille). Retour exact à 0.
- Le receveur réagit : la caisse s'enfonce de 3-6 % en 1-2 images, puis remonte avec un dépassement d'environ 10 % en 0,24 s. La masse
  qui frappe s'écrase (1,3 × 0,7). Quelqu'un qui subit montre sa réaction (yeux, bouche, recul) avant que la voix reprenne.
- Éclat blanc de 2 images au contact (au plus 3 éclats par seconde) ; 20-40 débris projetés depuis le point de contact.
- Son : le téléphone ne rend presque rien sous 200 Hz. Un choc tout en grave (whump) y sonne plat : lui donner une couche d'attaque
  et d'éclat (craquement, impact sec, 1-5 kHz) pour que ≥ 60 % de son énergie soit au-dessus de 300 Hz ; le grave s'ajoute pour
  le casque. Musique et ambiance baissées sous l'impact ; ensuite ≥ 0,8 s sans mot (la secousse, la retombée, la réaction).
  Impact ≥ voix + 3 dB et silence avant : repères seulement (les trois chocs de la pince, 150 k vues, les ratent).
- Contrôle (consultatif) : `python3 tools/mesure_impact.py export.mp4 <t> --mot <t_mot>`. Neige sur le toit à 12,4 s : 18 % au-dessus
  de 300 Hz, retombée 0,24 s ; mouvement 5 × la médiane en v1, 15 × en v2 (la chute sur l'autoroute : 74 % et 80 ×). Calibrage croisé
  avec le fil « oreilles pour le son » (`tools/ecoute_mix.py`) sur la pince : n = 3 chocs aimés contre 1 plat, à revoir au prochain cas.

## Rendu et poids
- Rendu : `node tools/rendu_html.mjs` (Playwright + ffmpeg). Lancer un rendu long en tâche de fond
  (`run_in_background`), jamais avec `&` dans un appel (tué en fin d'appel).
- Grain en `soft-light` = MP4 deux fois plus lourd (25 Mo à crf 16) : livrer une copie à crf 22.
- WebGL headless cloud ≈ 2-4 s/image (`--gl`) : réservé aux images clés ou au Mac.
