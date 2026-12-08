# Charte « motion design 2D » (flat2d) : essai du 29/10 sur l'ép. 9

> **État au 8/12/2026.** La chaîne fixe flat2d est en réserve depuis le 14/11. Depuis la V2 (h 8/12 23:17 Bruxelles, « ok design, V2 sur films Canvas »), le chemin nominal d'un Reel est le film Canvas (skill `film-canvas`, `editorial/recette.md`). Cette charte reste la référence de la palette et du dessin, communs aux deux chaînes, et vaut pour un épisode en chaîne fixe (pilote ép. 143). La section « Direction V2 » ci-dessous gagne sur toute règle plus ancienne de cette page.

## Direction V2 (h 8/12/2026, `docs/refonte_2026-12-08.md`)
- **Ouverture** : à 0 s, un gros plan de l'objet en action, dans un vrai lieu, le problème déjà en cours, compris son coupé. Ni logo, ni carte de titre. Chaque Reel a une image d'ouverture qui ne ressemble à aucune autre.
- **Texte du hook** : à l'écran dès 0:00, en haut ou au centre, sorti entre 3,0 et 4,5 s. Deux textes au plus à la fois ; le repère de série entre à 4,5 s. Remplace « sous-titres seuls à l'écran ».
- **Lumière** : la scène est éclairée par l'objet ou par sa source, le reste dans l'ombre.
- **Orange** : sur le seul objet clé et les mots clés.
- **Personnage** : le raton agit, se trompe une fois à l'image et regarde le spectateur à la question de prédiction et au payoff. Il dit « je » par la voix Kore. Remplace « il réagit, il ne parle pas ». Ni bruitages enfantins, ni voix aiguë.
- **Rythme** : rapide de 0 à 3 s, lent pendant l'explication (plans tenus 3 à 5 s, schéma qui reste à l'écran, coupe seulement quand l'information visuelle change). Remplace, pour l'explication, « un changement visuel au moins toutes les 4 s ».
- **Fin** : promesse de série, boucle de phrase ou question pour la vidéo suivante. Aucun carton « FOLLOW FOR MORE! » ni bouton d'abonnement.

Demande de h (29/10 20:22Z) : nos vidéos 3D font « amateur » ; viser quelques plans de motion design 2D faits
proprement (graphes, schémas d'explication, voiture dessinée). Code : `studio/runtime/elements/flat2d.js`
(fond `"type": "flat2d"` dans `episode.json`), exemple complet : `episodes/en_ep09_warmup_2d/`.
Rendu 2D = SVG capturé par HyperFrames : **26,6 s rendues en ~4 min dans le cloud**, sans le Mac.

## Modèles et ce qu'on leur prend (connaissance générale, non mesuré sur nos shorts ; confiance moyenne)
- **Kurzgesagt** : formes plates sans contour, 2 valeurs par objet (lumière/ombre), fond sombre et sujet clair,
  tout bouge un peu en permanence (neige, fumée, vibration du moteur), entrées avec léger dépassement.
- **Vox / Johnny Harris (graphes)** : la courbe se trace pendant que la voix la décrit, une seule courbe en couleur,
  le reste en gris ; étiquette posée au bout de la courbe, pas de légende à part.
- **TED-Ed / schémas** : un flux = une flèche épaisse dont l'épaisseur dit la quantité (100 % chaleur, 0 % roues).

## Règles
- **Palette marque** : fond nuit `#0E1621`, sujet crème `#F4F1EA`, **orange `#FF6B1A` = ce qui coûte (une seule chose
  par plan)**, cyan `#6FD3F7` = froid, ardoises `#24324A` / `#5B6B82` = décor. Fenêtres éclairées `#F2D9A6` (seul
  ton chaud hors orange).
- **Traits** : pas de contour ; traits de graphe 7-12 px, bouts arrondis ; pointillé = ce qu'on croit, plein = le vrai.
- **Typo** : Inter Display 900 pour les chiffres, 800 capitales espacées pour les axes ; sous-titres seuls à l'écran
  (pas de phrase-clé, h 29/10) ; depuis la V2, le texte du hook s'y ajoute de 0 à 4 s (voir « Direction V2 »).
- **Voiture signature** : berline crème de profil, regarde à droite, dessin original (aucune licence tierce) ; états :
  phares, givre, capot en coupe (moteur froid cyan → neutre → chaud orange), huile qui circule, roues qui tournent.
- ~~**Rythme** : coupe franche toutes les 1,5-2,5 s avec petit coup de zoom (3,5 %) ; caméra qui glisse lentement dans
  le plan ;~~ **30/10 (h, carte « mouvement continu ») : la caméra ne s'arrête jamais (travelling, zoom vers la pièce,
  montée en vue de dessus) ; un changement de décor passe par un mouvement, pas par une coupe ; coupe franche seulement
  sur un pic (le chiffre, l'échec) et au plus 2-3 par short ; un changement visuel calé sur un mot au moins toutes les 4 s ;** plans « vécu » (rue) et « mécanisme » (coupe, graphe, schéma) en alternance ; le dernier plan reprend le
  cadrage du premier (boucle).
- **Indicateur persistant** : le chrono en haut à droite (crème = normal, orange = temps payé pour rien).
- **Personnage récurrent** (1/11, essai radical n° 1, h : « un perso 2D pour créer un lien ») : raton laveur mécano « UH » (`personnage`, `perso` : SCENES.md §4), crème / ardoise / brume, jamais orange. Depuis la V2 il est le personnage : il agit, se trompe, regarde le spectateur (voir « Direction V2 ») ; avant : voix hors champ, il réagissait sans parler.
- Zone sûre du brief inchangée (rien sous y 1440, ni dans les 230 px du haut).
