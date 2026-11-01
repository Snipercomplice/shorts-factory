# Charte « motion design 2D » (flat2d) : essai du 29/10 sur l'ép. 9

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
  (pas de phrase-clé, h 29/10).
- **Voiture signature** : berline crème de profil, regarde à droite, dessin original (aucune licence tierce) ; états :
  phares, givre, capot en coupe (moteur froid cyan → neutre → chaud orange), huile qui circule, roues qui tournent.
- ~~**Rythme** : coupe franche toutes les 1,5-2,5 s avec petit coup de zoom (3,5 %) ; caméra qui glisse lentement dans
  le plan ;~~ **30/10 (h, carte « mouvement continu ») : la caméra ne s'arrête jamais (travelling, zoom vers la pièce,
  montée en vue de dessus) ; un changement de décor passe par un mouvement, pas par une coupe ; coupe franche seulement
  sur un pic (le chiffre, l'échec) et au plus 2-3 par short ; un changement visuel calé sur un mot au moins toutes les 4 s ;** plans « vécu » (rue) et « mécanisme » (coupe, graphe, schéma) en alternance ; le dernier plan reprend le
  cadrage du premier (boucle).
- **Indicateur persistant** : le chrono en haut à droite (crème = normal, orange = temps payé pour rien).
- **Personnage récurrent** (1/11, essai radical n° 1, h : « un perso 2D pour créer un lien ») : raton laveur mécano « UH » (`personnage`, `perso` : SCENES.md §4), crème / ardoise / brume, jamais orange, voix hors champ ; il réagit, il ne parle pas.
- Zone sûre du brief inchangée (rien sous y 1440, ni dans les 230 px du haut).
