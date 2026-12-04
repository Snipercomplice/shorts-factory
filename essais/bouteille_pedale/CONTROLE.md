# Contrôle · « la bouteille sous la pédale » (en_ep114_bottlepedal) · 4/12/2026

Fait main (h 4/12 22:45 : « Arrêter l'usine, refaire à la main »). Pitch : `editorial/selection/2026-12-04_bouteille_pedale.md`.
Film : `film.html` (21,4 s, 30 i/s, 1080×1920). Un monde : la coupe de côté de la berline crème de nuit (pédale, basket, bouteille, raton au volant), le souvenir en plein jour dans le même cadre, trois contrechamps de face depuis le coffre de la voiture arrêtée au feu.
- Voix : Kore, prise B, style « calm, low, steady storytelling… never alarmed » (consigne de h du 4/12 : pas de voix en alerte) ; `voix/montage.py B` resserre seulement les silences, sans accélération. 52 mots. Prise C gardée.
- Son : `son.py`, uniquement des enregistrements Mixkit (13 sons, provenance `episodes/en_ep114_bottlepedal/sons.json`). Aucun son de synthèse. -14,3 LUFS, crête -2,8 dBFS sur l'aperçu.
- Aperçu montré à h : `/mnt/project-files/videos/bouteille_pedale/Bouteille_v1.mp4` (multiplexage simple, pas l'export officiel `tools/export.sh`, qui attend l'accord de h et le CONTROLE complet).

**État : brouillon v1 envoyé à h pour avis. Rien n'est programmé ; aucune sortie sans son accord écrit.**

## Partition (prise B)
| t (s) | voix | image |
|---|---|---|
| 0-1,7 | « Red light. I hit the brake. » | coupe de côté, la route file sous le plancher, lueur rouge ; la basket appuie, la pédale bute sur la bouteille (1,73 s), lueur orange au contact |
| 2,0-3,0 | « It stopped halfway. » | la pédale tremble, ne descend plus |
| 3,0-3,6 | — | contrechamp : le raton derrière le pare-brise, les feux stop d'en face au premier plan |
| 3,7-5,4 | « My water bottle, stuck under it. » | retour sur la pédale, la caméra entre sur la bouteille éclairée |
| 5,7-8,4 | « Dropped it last week. It rolled under my seat. » | le souvenir en plein jour : elle tombe, rebondit, roule sous le siège |
| 8,7-10,6 | « Each time I braked, it slid closer. » | plan moyen, le raton au volant : trois freinages, elle avance à chaque fois jusqu'à la pédale |
| 11,1-12,9 | « I stomped. It wouldn't budge. » | le pied écrase, rien ne bouge ; contrechamp 2, plus près |
| 13,3-14,0 | « Then it popped loose. » | elle saute vers l'arrière, la pédale va au plancher |
| 14,4-16,9 | « I stopped inches from his bumper. » | contrechamp 3 : la berline plonge et s'arrête au ras du coffre, le raton ferme les yeux, klaxon d'en face |
| 17,2-21,4 | « Reach under your seat tonight. You'll find something. » | sous le siège, lampe du téléphone : canette, stylo, pièces, ticket ; la patte ressort une deuxième bouteille |

## Limites connues (dites à h)
- Image : dessin plat lisible, moins riche en matière que les câbles (pas d'équivalent de la neige et de la lampe sur l'objet) ; le haut du contrechamp de face reste vide.
- La coupe de côté est un schéma (porte enlevée) ; la position de la bouteille sous le patin est dessinée pour être lue, pas mesurée.
- Pas encore passés : test à l'aveugle, relecteur séparé, `ecoute_mix.py`, `oeil.py`, comparaison côte à côte aux câbles. Claude n'entend pas le mix : l'oreille de h juge la voix et les sons.
