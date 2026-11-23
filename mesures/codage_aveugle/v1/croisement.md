# Codage à l'aveugle des Reels publiés, croisé avec les stats

Grille v1. Juges : gemini-3.1-flash-lite, gemini-3.5-flash-lite, gemini-3.6-flash (vote à la majorité). Seuil : vues Instagram max > 10 000. Exclus (pas de vidéo) : en_ep04_braking, en_ep06_ac_windows.

Lecture : avec ~20 traits testés, on attend environ un p < 0,05 par hasard. κ < 0,4 = trait mal défini ou mal vu, ne pas conclure.

### Tous les Reels codés : 72 Reels, 12 au-dessus de 10 k (vues max)

| trait | κ juges | avec : n, > 10 k | sans : n, > 10 k | écart (pts) | p Fisher | médiane vues avec / sans |
|---|---|---|---|---|---|---|
| coupe_objet | 0.72 | 35, 8 (23 %, IC 12-39) | 37, 4 (11 %) | +12 | 0.214 | 3.7 k / 2.3 k |
| schema | 0.13 | 34, 5 (15 %, IC 6-30) | 38, 7 (18 %) | -4 | 0.758 | 2.8 k / 2.7 k |
| nuit_dominante | 0.71 | 38, 9 (24 %, IC 13-39) | 34, 3 (9 %) | +15 | 0.119 | 2.9 k / 2.6 k |
| lumiere_objet | 0.78 | 29, 6 (21 %, IC 10-38) | 43, 6 (14 %) | +7 | 0.527 | 2.9 k / 2.7 k |
| un_seul_lieu | 0.22 | 8, 3 (38 %, IC 14-69) | 64, 9 (14 %) | +23 | 0.123 | 3.0 k / 2.8 k |
| main_0s | 0.52 | 3, 1 (33 %, IC 6-79) | 69, 11 (16 %) | +17 | 0.426 | 5.1 k / 2.7 k |
| main_partout | 0.58 | 43, 8 (19 %, IC 10-33) | 29, 4 (14 %) | +5 | 0.751 | 3.6 k / 2.2 k |
| visage_0_3s | 0.82 | 12, 1 (8 %, IC 1-35) | 60, 11 (18 %) | -10 | 0.676 | 2.6 k / 2.8 k |
| visage | 0.75 | 16, 1 (6 %, IC 1-28) | 56, 11 (20 %) | -13 | 0.277 | 2.3 k / 2.9 k |
| mascotte_0_3s | 0.92 | 15, 2 (13 %, IC 4-38) | 57, 10 (18 %) | -4 | 1.000 | 2.9 k / 2.7 k |
| jour_0_3s | 0.78 | 21, 2 (10 %, IC 3-29) | 51, 10 (20 %) | -10 | 0.489 | 2.7 k / 2.9 k |
| gros_plan_0s | 0.19 | 19, 4 (21 %, IC 9-43) | 53, 8 (15 %) | +6 | 0.720 | 3.7 k / 2.4 k |
| texte_titre_0s | 0.75 | 27, 2 (7 %, IC 2-23) | 45, 10 (22 %) | -15 | 0.190 | 3.6 k / 2.4 k |
| titre_fixe | 0.22 | 2, 1 (50 %, IC 9-91) | 70, 11 (16 %) | +34 | 0.308 | 6.9 k / 2.8 k |
| danger_0s | 0.63 | 5, 0 (0 %, IC 0-43) | 67, 12 (18 %) | -18 | 0.582 | 4.2 k / 2.7 k |
| transformation | 0.67 | 21, 6 (29 %, IC 14-50) | 51, 6 (12 %) | +17 | 0.095 | 3.2 k / 2.4 k |
| fausse_solution_jouee | 0.51 | 20, 4 (20 %, IC 8-42) | 52, 8 (15 %) | +5 | 0.727 | 4.0 k / 2.3 k |
| question_0_3s | 0.81 | 35, 4 (11 %, IC 5-26) | 37, 8 (22 %) | -10 | 0.346 | 3.2 k / 2.3 k |
| personnage_humain | 0.19 | 4, 0 (0 %, IC 0-49) | 68, 12 (18 %) | -18 | 1.000 | 2.8 k / 2.8 k |
| orange_cle | 0.3 | 55, 9 (16 %, IC 9-28) | 17, 3 (18 %) | -1 | 1.000 | 2.7 k / 3.7 k |

### Depuis le premier Reel > 10 k (clé morte, ép. 41) : même époque, même compte : 44 Reels, 11 au-dessus de 10 k (vues max)

| trait | κ juges | avec : n, > 10 k | sans : n, > 10 k | écart (pts) | p Fisher | médiane vues avec / sans |
|---|---|---|---|---|---|---|
| coupe_objet | 0.72 | 24, 7 (29 %, IC 15-49) | 20, 4 (20 %) | +9 | 0.728 | 4.3 k / 3.7 k |
| schema | 0.13 | 18, 5 (28 %, IC 12-51) | 26, 6 (23 %) | +5 | 0.738 | 4.4 k / 3.8 k |
| nuit_dominante | 0.71 | 26, 9 (35 %, IC 19-54) | 18, 2 (11 %) | +24 | 0.155 | 4.8 k / 3.4 k |
| lumiere_objet | 0.78 | 21, 6 (29 %, IC 14-50) | 23, 5 (22 %) | +7 | 0.732 | 4.2 k / 3.8 k |
| un_seul_lieu | 0.22 | 5, 3 (60 %, IC 23-88) | 39, 8 (21 %) | +39 | 0.091 | 11.2 k / 3.8 k |
| main_0s | 0.52 | 3, 1 (33 %, IC 6-79) | 41, 10 (24 %) | +9 | 1.000 | 5.1 k / 3.8 k |
| main_partout | 0.58 | 33, 8 (24 %, IC 13-41) | 11, 3 (27 %) | -3 | 1.000 | 3.8 k / 4.5 k |
| visage_0_3s | 0.82 | 6, 1 (17 %, IC 3-56) | 38, 10 (26 %) | -10 | 1.000 | 3.8 k / 4.0 k |
| visage | 0.75 | 9, 1 (11 %, IC 2-44) | 35, 10 (29 %) | -17 | 0.411 | 2.9 k / 4.3 k |
| mascotte_0_3s | 0.92 | 6, 1 (17 %, IC 3-56) | 38, 10 (26 %) | -10 | 1.000 | 4.3 k / 3.8 k |
| jour_0_3s | 0.78 | 9, 2 (22 %, IC 6-55) | 35, 9 (26 %) | -3 | 1.000 | 4.2 k / 3.8 k |
| gros_plan_0s | 0.19 | 16, 3 (19 %, IC 7-43) | 28, 8 (29 %) | -10 | 0.719 | 3.7 k / 4.4 k |
| texte_titre_0s | 0.75 | 21, 1 (5 %, IC 1-23) | 23, 10 (43 %) | -39 | 0.004 | 3.8 k / 5.1 k |
| titre_fixe | 0.22 | 1, 0 (0 %, IC 0-79) | 43, 11 (26 %) | -26 | 1.000 | 2.3 k / 3.9 k |
| danger_0s | 0.63 | 5, 0 (0 %, IC 0-43) | 39, 11 (28 %) | -28 | 0.309 | 4.2 k / 3.8 k |
| transformation | 0.67 | 11, 5 (45 %, IC 21-72) | 33, 6 (18 %) | +27 | 0.108 | 4.6 k / 3.8 k |
| fausse_solution_jouee | 0.51 | 14, 3 (21 %, IC 8-48) | 30, 8 (27 %) | -5 | 1.000 | 4.3 k / 3.4 k |
| question_0_3s | 0.81 | 25, 4 (16 %, IC 6-35) | 19, 7 (37 %) | -21 | 0.164 | 3.8 k / 3.9 k |
| personnage_humain | 0.19 | 3, 0 (0 %, IC 0-56) | 41, 11 (27 %) | -27 | 0.561 | 3.6 k / 4.2 k |
| orange_cle | 0.3 | 31, 8 (26 %, IC 14-43) | 13, 3 (23 %) | +3 | 1.000 | 3.8 k / 4.2 k |
