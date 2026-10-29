# Ép. 9 « Should you still warm up your car in the morning? » : découpage plan par plan

Texte validé par h le 29/10 19:04Z. Voix Kore générée (25,9 s, sans accélération) ; minutage provisoire tiré des silences
de `voix.mp3`, à remplacer par `align_voice.py` sur le Mac. Script de montage : `make_episode.py`.

**Indicateur persistant** : barres « ENGINE WARM-UP » PARKED / DRIVING (blanches, sans chiffre). Pari (P2) : PARKED monte
lentement ; P4 : elle cale ; P5 : DRIVING file au maximum ; verdict : les deux côte à côte.
**Fil rouge (T2)** : la fumée du pot. Blanche dès le contact (matin froid), elle devient orange en P4 (l'essence payée qui
part en chaleur), faible en roulant, présente au verdict. **Planté / payé (T6)** : P1 et le verdict ont le même cadrage.

| # | t | Phrase | Verbe visible | Phrase-clé | Orange | Caméra | Lien | Tension |
|---|---|---|---|---|---|---|---|---|
| 1 | 0-2,5 | On freezing mornings… | phares qui s'allument, fumée blanche du pot | question-titre | — | hero, recule→avance | — | 3 |
| 2a | 2,5-4,4 | You'd think a cold engine… | la fumée sort, on laisse tourner | COLD ENGINE | — | 3/4 arrière bas sur le pot | donc | 3 |
| 2b | 4,4-7,0 | …needs a few minutes before you drive. | compteur 0→5 MINUTES?, barre PARKED monte (pari) | A FEW MINUTES? | — | face au ras du sol | donc | 3 |
| 3a | 7,0-8,5 | But a modern engine… | profil figé | MODERN ENGINE | — | side | mais | 4 |
| 3b | 8,5-10,7 | …is ready after about thirty seconds. | compteur qui tombe sur 30 (impact, ralenti) | 30 SECONDS | — | hero_tight | donc | 4 |
| 4a | 10,7-12,3 | While the car sits still… | fumée orange qui part, chaleur sur le capot (contre-exemple T4) | PARKED | fumée | 3/4 arrière latéral | donc | 5 |
| 4b | 12,3-14,6 | …all your gas money just becomes heat. | capot ôté, la chaleur monte (transformation fumée→chaleur, T3) | GAS MONEY = HEAT | chaleur | hood | donc | 5 |
| 5a | 14,6-16,0 | If you drive off gently… | la voiture part | DRIVE GENTLY | — | side large | mais (vécu) | 3 |
| 5b | 16,0-17,9 | …the engine gets warm much sooner. | barre DRIVING au maximum, on suit la voiture | WARM MUCH SOONER | — | rear34 qui suit | donc | 4 |
| 6 | 17,9-22,2 | Your car only needs thirty seconds, then the best warm-up is driving. | image fixe = plan 1, barres côte à côte | 30 SECONDS, THEN DRIVE | — | hero | verdict | 4 |
| 7a | 22,2-23,6 | And next time… | la voiture file | NEXT: | — | side très large | — | 3 |
| 7b | 23,6-25,9 | …should you pump the brakes in an emergency stop? | arrêt brutal, secousse | SHOULD YOU PUMP THE BRAKES? | — | face au ras du sol | — | 4 |

Code neuf : fumée du pot (`exhaust` 0-1, `exhaust_hot` 0-1 blanc→orange, `studio/holo3d/src/air.js`), chaleur plus dense (520 points).
Limites : pas de givre ni de neige dans la boîte à outils ; le moteur sous le capot reste le bloc simplifié du modèle (vu à 5,8 m, jamais en macro).
