# Jasmin, séquence muette en animation 2D originale (11/11/2026)

Demande de h du 11/11 : arrêter les médias réels, réaliser un dessin animé 2D original avec le Canvas et les outils de
rendu du dépôt. Première preuve : une séquence muette de 8 s où une action est animée par déformation vectorielle
contrôlée, avec poses clés, trajectoires et mouvements secondaires montrables. Rien n'est publié.

## L'histoire (lisible sans son ni texte)

Un papillon de nuit donne un coup de tête à un bouton de jasmin endormi : rien. Il repart déçu. La nuit tombe, la tige
se redresse, il se retourne. Le bouton s'écrase, frémit, puis s'ouvre pétale par pétale ; la bouffée fait culbuter le
papillon, qui revient ravi dans le parfum pendant que d'autres fleurs s'ouvrent au loin.

## Fichiers

| Fichier | Rôle |
|---|---|
| `scene.html` | Scène autonome (`window.draw(t)`, `window.DUR = 8`). Tout est dessiné en vectoriel, sans image ni police. `const DEBUG = true` trace les trajectoires. |

```bash
node tools/rendu_html.mjs essais/jasmin/cartoon/scene.html build/jasmin/cartoon/jasmin_cartoon_muet.mp4     # 78 s de rendu
node tools/rendu_html.mjs scene_debug.html x.mp4 --frames 0.6,1.62,1.76,1.98,3.3,4.3,4.6,5.25,5.42,5.78,6.6,7.6 --out images/   # poses clés (copie avec DEBUG = true)
```

Sorties : `/mnt/project-files/videos/jasmin/cartoon/` (`jasmin_cartoon_muet.mp4`, `planche_poses.png`).

## Où sont les principes d'animation dans le code

- **Poses clés et trajectoires** : tableau `K` (temps, position, interpolation, flèche de l'arc). Aucun trajet en ligne droite.
- **Anticipation, action, conséquence, repos** : recul du papillon avant le coup (1,62 s) ; écrasement du bouton avant
  l'éclosion (5,0 à 5,3 s) ; ressorts amortis `spr` / `sprc` après chaque choc.
- **Déformation** : `petal()` déforme une courbe de Bézier par pétale ; l'ouverture `o` et l'enroulement de la pointe
  `cu` sont décalés (la pointe suit en retard) et dépassent avant de se poser (`back`). Pétales décalés de 0,085 s.
- **Cause et effet** : coup de tête → oscillation du bouton ; nuit → redressement ; éclosion → bouffée (`burst`) → culbute.
- **Jeu d'acteur** : yeux (regard vers la fleur, surprise, paupières, joie), antennes, fréquence des ailes.
- **Animation secondaire** : feuilles de la tige et feuillage qui réagissent, lucioles, étoiles, volutes.
- **Caméra** : couches en parallaxe, poussée avant l'éclosion, secousse à l'impact, recul final (`cam`).

## Limites dites à h

Timing contrôlé sur images fixes, pas en lecture continue. Fleur stylisée de profil (11 pétales), pas un sambac fidèle.
Le parfum en volutes est une convention graphique. Ouverture du jasmin d'Arabie au crépuscule : à revérifier sur une
source avant tout texte ou voix.
