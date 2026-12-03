# Rythme de sortie et taux de percée : 4 Reels par jour font-ils baisser le taux par Reel ? (3/12/2026)

Question posée par la décision de h du 3/12 à 15:38 Bruxelles : « on reprend le rythme de 4 reels/jour », « mais des BONS SQUJETS ».

## Méthode
`mesures/stats_reels.csv`, relevés Instagram. Vues à H+24 de chaque Reel par interpolation entre les deux relevés qui encadrent
24 h (79 Reels sur 82 en ont). Jour de sortie en heure de Bruxelles. Percée = 10 000 vues ou plus à H+24.

## Résultat
| Reels sortis ce jour-là | Jours | Reels | Percées | Taux | Médiane H+24 |
|---|---|---|---|---|---|
| 1 | 9 | 9 | 2 | 22 % | 2 991 |
| 2 | 3 | 6 | 2 | 33 % | 6 382 |
| 3 | 5 | 15 | 0 | 0 % | 2 207 |
| 4 ou plus | 8 | 49 | 10 | 20 % | 2 817 |

- Le taux par Reel des jours à 4 ou plus (20 %) est celui des jours à 1 (22 %) : le volume n'a pas coûté à chaque Reel.
- Dix des quatorze percées viennent des jours à 4 ou plus : le volume multiplie les essais.
- Aucun jour n'a donné plus de 2 percées (14/11, 15/11, 16/11, 20/11) ; le 17/11, 11 Reels, 1 percée, 8 sous 4 k.
- Le plancher ne bouge pas avec le volume : médiane de 2 200 à 3 000 vues partout, sauf les jours à 2 (6 Reels).

## Limites
Petits effectifs (9, 6, 15 et 49 Reels). Le rythme est confondu avec la période : les jours à 4 ou plus sont ceux du 14 au
20/11, où la forme de la pince venait d'être trouvée. Les jours à 3 sont surtout ceux d'octobre (avant cette forme). Ce relevé
ne dit donc pas que 4 par jour fait percer ; il dit qu'on ne voit pas de coût par Reel. Confiance 60 %. L'intervalle entre deux
sorties d'un même jour n'est pas étudié ici ; `mesures/rafale_2026-10-30.md` (une sortie toutes les 2 h) reste le seul relevé sur ce point.

## Conséquence pour le plan
La limite est le nombre de bons sujets, pas le nombre de cases : environ un Reel sur cinq perce, et le 3/12 un film prêt sur six
a passé les deux critères de h (pas de niche, image claire). Quatre bons Reels par jour demandent 15 à 20 sujets proposés par
jour. Règle retenue : tri par lot (8 sujets en une ligne, oui ou non de h), jusqu'à 4 sorties par jour, jamais un sujet non
accepté pour remplir une case. Fiche : `editorial/procedes/rythme-suit-les-sujets.json`.
