# Miniatures et titres de la chaîne FR longue

17/11/2026, après le refus de h (« on est à des années-lumière de miniatures qui fonctionnent, le titre aussi ») des
miniatures en aplats SVG de l'ép. 1. Ce document remplace pour les miniatures le point 2 du §5 de
`reference_cheat_codes_2026-11-15.md`.

## 1. Ce que font les miniatures qui marchent dans le créneau

16 miniatures de vidéos à plus de 100 k vues étudiées (vulgarisation, santé, maison, « ce que tu ne sais pas ») ; les 9
retenues comme témoins sont dans `references_miniatures.json`.

- **Une image riche** : 3D stylisée, photo ou illustration dense, lumière de cinéma, couleurs saturées. Mesure : 1 600 à
  4 800 couleurs distinctes (320 × 180, 5 bits par canal). Nos aplats SVG : 246 à 351. C'est l'écart qu'on voyait d'un
  coup d'œil.
- **2 à 4 mots énormes**, jaune ou blanc, contour noir épais, qui **complètent** le titre au lieu de le répéter.
- **Un repère** (cercle ou flèche rouge) sur le détail qui compte, ou un **avant / après** en deux panneaux.
- **Un visage qui ressent quelque chose** (surprise, peur, sommeil inconscient du danger).
- **Titres** : « tu / ton », un retournement ou une exception (« … Sauf de Celui-Là », « … Et Tu Ne Le Sais Pas »),
  majuscule à chaque mot, 40-60 caractères.

## 2. La méthode

1. Image de fond générée : `python3 tools/image_gemini.py <sortie.png> "<scène>"` (Gemini 3 Pro Image, 16:9). Toujours
   3D stylisée, jamais photoréaliste (pas de faux document, pas de personne réelle), aucun texte dans l'image.
2. Texte posé par le code, police Anton (`studio/fonts/anton/`, SIL OFL), contour noir : exemple complet dans
   `essais/identite_fr/miniatures_ep1_v2.py`.
3. 3 miniatures × 3 titres dans `episodes_fr/<id>/miniatures/` (la 1re = la retenue) et `publication.json` → `titres`,
   dans le même ordre ; les deux autres servent au test A/B de YouTube.
4. `python3 tools/miniature_fil.py episodes_fr/<id>` : **0 ALERTE** (format, poids, richesse ≥ 1 000 couleurs, titres),
   puis regarder le fil simulé `/mnt/project-files/videos/<id>/fil_miniatures.png` : chaque miniature avec son titre,
   au milieu de 9 concurrents, à la taille réelle de l'accueil. On ne montre à h que ce fil, jamais la miniature seule
   en grand.

**Limite connue** : la richesse en couleurs sépare les aplats des images riches ; elle ne dit pas si la miniature donne
envie de cliquer. Le jugement reste l'œil sur le fil, puis le taux de clic réel du test A/B.

## 3. Ép. 1 (monoxyde), propositions du 17/11

| | Miniature | Titre |
|---|---|---|
| 1 (**retenue par h le 18/11**) | `1_ca_sent.jpg` : à gauche un homme se pince le nez devant une odeur de gaz, à droite le même, inconscient et pâle, enveloppé par le gaz qui sort d'une chaudière rougeoyante (demandes de h, 18-19/11) ; « ÇA SENT » / « ÇA, NON » | Ton Nez Te Protège du Gaz… Sauf de Celui-Là |
| 2 | `2_sans_odeur.jpg` : famille endormie sur le canapé, brume rouge, chaudière cerclée de rouge ; « SANS ODEUR » | Ce Gaz Sans Odeur Tue Près de 100 Français par An |
| 3 | `3_ils_ne_sentent_rien.jpg` : rue enneigée la nuit, une seule maison aux fenêtres rouges ; « ILS NE SENTENT / RIEN » | Ta Chaudière Marche Bien… Et Pourtant Elle Peut Te Tuer |

Grandes versions et essais écartés : `/mnt/project-files/identite_fr/miniatures_ep1_v2/`.
