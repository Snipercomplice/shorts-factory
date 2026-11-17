# Le format des Reels qui ont percé, et ce qu'on a changé depuis (17/11/2026)

Demande de h (17/11 00:52) : « on s'est éloigné de quelque chose, reprends les formats des reels qui ont percé ».
Données : `mesures/bilans_reels.md` (relevé 16/11 23:32Z), scripts des épisodes (`essais/*/voix/script.json`).

## 1. Les Reels > 10 k
| Reel | Vues | Durée | Mots | Ouverture | Fin |
|---|---|---|---|---|---|
| Pince (ép. 44) | 154 k | 29,0 s | 68 | « Ever jump-started a car? Think about where your last clamp went. » | « Dad's trick: clip that last clamp on bare metal » + envoi |
| Garage (ép. 46) | 85 k | 28,6 s | 78 | « Garage door wide open... so it's safe to warm up in here, right? » | « back it out first… » + « Now send this to someone who warms up in the garage. » |
| Clé morte (ép. 41) | 36 k | 27,4 s | 70 | « Your key fob just died, and the car won't start? » | « Dad's rule: a dead key isn't a dead car. » + envoi |
| Pédale dure (ép. 53) | 13,5 k | 30,9 s | 83 | « Ever felt your brake pedal sink…? » | « Your brakes still work. Press hard, and hold. » |
| Pare-brise (ép. 49) | 11 k | 23,5 s | 77 | « He's done this for years. So why did it crack today? » | « De-icer spray, plastic scraper. » + envoi |

## 2. Le format commun (fait vérifié sur les scripts)
6 phrases, 65-80 mots, 27-29 s :
1. **0 s : une situation que tu vis, ou un problème que tu as maintenant** (« Ever jump-started… », « Your key fob just died »).
2. **La croyance, dite à voix haute** : « …right? ».
3. **« But » + le danger caché, montré à l'image** (l'hydrogène, le CO, la puce).
4. **Une autorité en une ligne** : manuel du constructeur, CDC.
5. **« Dad's trick: » + UN geste qui règle le problème**, et son résultat.
6. **« Now send this to someone who… »**.
Les enjeux sont lourds et concrets : une explosion, la mort par le CO, la dépanneuse.

## 3. Ce qu'on a changé depuis le 16/11 (les 6 derniers, tous < 5 k pour l'instant)
| | Format qui a percé | Depuis le 16/11 (pompe, file, lavage, neige toit, clés, appui-tête) |
|---|---|---|
| Ouverture | une situation ou un problème vécu | une question débat oui/non (« Should you wash… », « Could you break out… ») |
| Longueur | 65-80 mots, 27-29 s | 86-112 mots, 30-41 s |
| Milieu | 1 mécanisme, 1 autorité | plusieurs couches : stats, amendes, « that's why », relances, structures S1/S3 |
| Fin | « Dad's trick » = un geste qui règle le problème + phrase d'envoi | une métaphore (A8 « It's seasoned », « golden retriever », « pillow ») + « Be honest: do you…? » (A9) |
| Sujet | un problème qu'on règle | une mise en garde ou un débat |
Le cadre « papa » et la phrase d'envoi ont disparu (le règlement les a rendus facultatifs le 16/11), et les accents A7-A9 les ont remplacés.

## 4. Limites (à lire avant d'y croire)
- Le format **ne suffit pas** : 5 Reels « Dad's trick » ont fait 1,9-4,2 k (essence, descente, volant, portière, rétro). Sur 9 Reels de ce format, 3 dépassent 10 k (33 %). Depuis le 16/11 : 0 sur 6 (taux de base du compte ≈ 8 %).
- Ce qui sépare les 3 succès des 5 ratés du même format : **l'enjeu** (explosion, mort, dépanneuse contre voyant moteur, éblouissement, volant bloqué). C'est l'hypothèse « habitude qui coûte cher » de #121.
- n petit, et les succès datent tous du 14 au 15/11 : un effet de période (l'audition par l'algorithme) n'est pas exclu. Confiance que le retour au format remonte le taux : ≈ 55 %. Ce qui la ferait changer : 3 Reels de ce format, sur des sujets à fort enjeu, tous < 5 k à H+24.

## 5. Proposition
- **Format « papa » figé** pour les 3 prochains Reels : les 6 phrases ci-dessus, 65-80 mots, ≤ 30 s, image style pince. Retirés : A7 question-titre, A8 métaphore, A9 « Be honest », structures S1-S3, cartons. Une seule variable : le sujet.
- **Critère de sujet** : enjeu lourd (corps, feu, explosion, dépanneuse ou centaines de $), dans une situation de la semaine, réglé par UN geste contre-intuitif.
- Cela casse le gel du règlement (7/10) : décision de h, à recopier dans `editorial/en_vigueur.json`.

## 6. Pitch n° 1 dans ce format : le pot d'échappement sous la neige
```
Sujet : coincé dans la neige, moteur allumé pour le chauffage      Format : papa (6 phrases)
Enjeu : le CO (même mécanisme que le garage, 85 k), autre lieu ; voisin du garage, pas un doublon
0 s : voiture ensevelie la nuit, phares, la neige monte sur le pot ; « Stuck in snow? Keep the engine running for heat... right? »
Script (≈ 70 mots) :
  « Stuck in a snowstorm? You keep the engine running, for the heat... right?
  But look behind you. The snow is burying your tailpipe.
  The exhaust has nowhere to go... so it slips into the car. Carbon monoxide. No color, no smell.
  The CDC says: keep that pipe clear.
  Dad's trick: dig out the tailpipe first, crack a window, and run the engine ten minutes an hour.
  Now send this to someone who drives in snow. »
Image : coupe de la voiture, la neige qui bouche le pot, le gaz gris qui remonte sous le plancher vers l'habitacle
Sources à vérifier en production (bloquant avant la voix) : CDC « Stay Safe and Healthy in Winter » ; mass.gov
  « In case you are stranded while driving in the winter » ; Michigan State Police « winter driving emergencies »
  (10 min par heure, pot dégagé, fenêtre entrouverte)
Pronostic Claude : P(> 10 k) ≈ 35 %, P(> 100 k) ≈ 8 % (confiance faible)
```
Autres sujets à fort enjeu en réserve : rouler sur la glace noire (le geste au volant, source AAA à lire) ; batterie à plat par grand froid (vérifier qu'il existe une source primaire).
