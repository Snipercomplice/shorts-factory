# Contrôle · « le sapin et le coffre ouvert » (en_ep146_treetrunk) · 10/12/2026

Fait main (h 10/12 19:04 : trois Reels faits main, un seul filtre : le récit, le dessin, la voix et les sons servent ensemble ce sujet ; les règles R01-R29 ne sont plus que des alertes). Film 1 sur 3, montré à h avant toute sortie.

- Film : `film.html` (35,2 s, 30 i/s, 1080×1920), dix plans, chacun avec sa transition : poursuite de dos au crépuscule (le sapin dans le hayon ficelé, la vapeur du pot rougie par les feux qui s'enroule et rentre) → plongée dans l'ouverture → le conducteur, tête qui cogne → glissement vers l'enfant qui s'endort, la boule de Noël tombe → arrêt sur image, balayage → coupe en transparence (vent relatif, tourbillon derrière la voiture, les gaz qui rentrent et remplissent l'habitacle, « CO ») → la couleur s'en va → retour dedans, tout a l'air normal → panoramique filé vers la notice Mazda surlignée → bascule vers le tableau de bord (air extérieur, ventilation à fond) → la maison → l'an prochain, même cadre que l'ouverture, le sapin sur le toit.
- Voix : Kore, prise A (une seule : le 2e appel a pris un 429), `atempo=1.07`, silences resserrés par `voix/montage.py A107`. 89 mots.
- Son : `son.py`, 18 enregistrements Mixkit (`episodes/en_ep146_treetrunk/sons.json`), aucun son de synthèse. -14,4 LUFS, crête -2,9 dBTP. `tools/ecoute_mix.py` : 0 bloquant ; restent le cœur à 5-6 s (voulu, sous la voix), l'attaque du battement 70 ms avant l'image.
- Sources (lues le 10/12) : Mazda MX-5 2023, Honda « Carbon Monoxide Gas », Kia K4 2026 (citations dans `script.json`). Les notices se contredisent sur les vitres (Honda : ouvertes, Kia/Hyundai : fermées) : le film n'en parle pas ; le geste dit est celui que toutes donnent (air extérieur, ventilation à fond).
- Aperçu : `/mnt/project-files/videos/sapin_coffre/Sapin_coffre_v1.mp4` (multiplexage simple, pas `tools/export.sh`).

Procédés : geste du quotidien qui rate au « je » en < 3 s, question (« Here's what I couldn't see »), arrêt sur image avant la révélation, mécanisme invisible rendu visible, source à l'écran, fin en boucle d'image.

## Limites connues
- « Behind a moving car, the air swirls back toward it » : image juste du sillage d'un arrière plat, mais aucune des notices ne décrit le mécanisme ; elles disent seulement que l'air aspire les gaz dans l'habitacle.
- La notice citée est celle d'une MX-5, qui n'a pas de hayon ; la phrase vaut pour tout coffre ouvert.
- Claude n'entend pas le mix : l'oreille de h juge la voix et les sons.
