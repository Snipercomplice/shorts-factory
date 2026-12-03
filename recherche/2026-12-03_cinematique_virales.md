# Cinématique, effets, récit des Reels auto viraux, mesurés image par image (3/12/2026)

Question de h (28/11) : « oui la durée mais en terme de cinématique storytelling FX etc etc ? ». Suite de l'étude du 28/11 sur les comptes qui font des virales ([Doc partagé](https://claude.ai/artifact/8hwZevRsCc27UmqEbR8Zat), section « Cinématique, effets, récit » ajoutée le 3/12).

## Réponse
Deux choses séparent ces comptes des nôtres : chez eux quelque chose bouge presque tout le temps, surtout dans les 3 premières secondes, et l'image change deux fois plus souvent. Le rythme des coupes, le style des sous-titres, la couleur et la sonie ne séparent rien. Le mouvement est le seul trait de forme qui sépare aussi virales et ratées d'un même compte (5 comptes sur 6), et chez nous il suit la rétention (rho 0,64), pas les vues. Le sujet reste le premier facteur : même montage, sujet usé = raté (howitactually, pergelexplains). Confiance : 65 %.

## Matériau et méthode
- 26 virales et 30 ratées de 7 comptes (mrr_scroller, pergelexplains, howitactually, factsunfoldedstudio, voiture.expliquee, mr_engineer1109, allkindsostuff ; aerojax exclu), choisies dans `classes.json` de l'étude du 28/11 ; 21 de nos exports (branches `tmp/export-*`).
- `tools/mesure_forme_reel.py` sur les 77 : flux optique (Farneback, 10 images/s, 144x256), coupes (histogramme + différence), pics de changement visuel, part d'images figées, fin en boucle ; voix transcrite par faster-whisper small (débit, pauses).
- 14 films lus sur planches (0-3 s à 4 images/s puis 1 image/s) : 6 virales, 4 ratées, 4 des nôtres.
- Tests par permutation des étiquettes à l'intérieur de chaque compte (virales contre ratées) ; nous contre virales, permutation simple.
- Gemini (découpage plan par plan, grille `grille_cine.txt`) non fait : quota gratuit de 20 requêtes par jour et par modèle épuisé.
- Données, scripts, planches lues : `/mnt/project-files/recherche_virales_auto_2026-11-28/cine_2026-12-03/` (vidéos d'autrui non gardées).

## Mesures (médianes)
| Trait | Virales | Ratées | Nous | Test |
|---|---|---|---|---|
| Durée | 49 s | 49 s | 27 s | V=F |
| Coupes franches / 10 s | 1,8 | 1,7 | 2,0 | rien |
| Changements visuels / s | 0,92 | 0,86 | 0,49 | nous contre V p < 0,001 |
| Part du temps où quelque chose bouge | 0,76 | 0,47 | 0,49 | V/F p < 0,01 |
| Mouvement 0-3 s (px/image) | 1,12 | 0,45 | 0,43 | V/F p < 0,01 ; N/V p = 0,01 |
| Part du temps figé | 0,05 | 0,19 | 0,11 | V/F p < 0,01 |
| Travelling ou zoom (moyenne) | 0,19 | 0,10 | 0,09 | V/F p = 0,01 |
| Fin qui reboucle (sim. > 0,9) | 6/26 | 5/30 | 0/21 | N/V p < 0,001 sur la similarité |
| Débit de voix | 3,2 mots/s | 3,05 | 2,8 | N/V p < 0,001 |
| Plus longue pause | 0,66 s | 0,63 s | 1,0 s | N/V p < 0,001 |
| Silence après le dernier mot | 0,4 s | 0,8 s | 1,1 s | V/F p = 0,03 |
| Luminosité | 0,39 | 0,41 | 0,28 | N/V p = 0,02 |

Limites : confusion possible avec le sujet (neige, vapeur, flux plus fréquents dans certains thèmes) ; factsunfoldedstudio va en sens inverse ; une trentaine de tests, les traits de mouvement sont à p < 0,01 et cohérents entre eux.

## Planches
- Ouverture sur la pièce en mouvement (mrr : crémaillère du frein à main en très gros plan, caméra qui glisse ; mr_engineer : descente du ciel au capot, gant qui tape la neige). Nos ouvertures posent un décor et un titre.
- Échelles variées dans le même espace (macro, personnage, main, transparence, plan large) ; la ratée de mrr reste 10-15 s sur un plan moyen. Nos films tiennent un seul cadre (ep46 vue de côté, ep107 vue de dessus).
- Instrument permanent qui chiffre l'enjeu (l/h, ml, kW, mph, compteur) chez 3 des 6 virales lues et une ratée : standard du format.
- Sous-titres sans norme chez les virales ; nos sous-titres de 8-12 mots (ep42, ep44) sont l'écart le plus visible, ep107 est déjà à 3-4 mots.
- Fins : retour à l'image d'ouverture, verdict sur un visage, téléphone qui montre le partage ; nous : carton fixe 3-5 s.
- Récit porté par un être (chat sous le capot, toi contre ton ami, personnage qui grimace).

## Changements proposés (par effet attendu), à appliquer dans le test « 6 sujets du canon en 40-55 s »
1. Image 0 : pièce ou geste en mouvement ; `mouvement_0_3s` ≥ 1,0 sur l'export.
2. Rien de figé : `part_arret` < 0,05.
3. Trois échelles au moins dans le même lieu, un élément nouveau toutes les 1-1,5 s.
4. Voix 3,1-3,3 mots/s, pauses ≤ 0,6 s.
5. Fin qui revient à l'image d'ouverture, voix et image s'arrêtent ensemble.
6. Sous-titres 2-4 mots, mot clé en couleur.

Fiches : `editorial/procedes/image-jamais-figee.json` (nouvelle), `fin-rappelle-hook.json` (preuve mise à jour).
