# Codage à l'aveugle des Reels publiés, croisé avec les stats

Grille v2. Juges : gemini-3-flash-preview, gemini-3.5-flash, gemini-3.6-flash (codes de gemini-3-flash-preview, les autres mesurent l'accord sur les Reels qu'ils ont codés).
 Seuil : vues Instagram max > 10 000. Exclus (pas de vidéo) : en_ep04_braking, en_ep06_ac_windows.

Lecture : avec ~20 traits testés, on attend environ un p < 0,05 par hasard. κ < 0,4 = trait mal défini ou mal vu, ne pas conclure.

### Tous les Reels codés : 72 Reels, 12 au-dessus de 10 k (vues max)

| trait | κ juges | avec : n, > 10 k | sans : n, > 10 k | écart (pts) | p Fisher | médiane vues avec / sans |
|---|---|---|---|---|---|---|
| coupe_objet | 0.7 | 35, 9 (26 %, IC 14-42) | 37, 3 (8 %) | +18 | 0.060 | 3.2 k / 2.3 k |
| schema | 0.17 | 40, 7 (18 %, IC 9-32) | 32, 5 (16 %) | +2 | 1.000 | 2.8 k / 2.7 k |
| nuit_dominante | 0.9 | 41, 9 (22 %, IC 12-37) | 31, 3 (10 %) | +12 | 0.212 | 3.6 k / 2.4 k |
| lumiere_objet | 0.86 | 35, 9 (26 %, IC 14-42) | 37, 3 (8 %) | +18 | 0.060 | 3.6 k / 2.6 k |
| un_seul_lieu | 0.81 | 5, 1 (20 %, IC 4-62) | 67, 11 (16 %) | +4 | 1.000 | 2.0 k / 2.9 k |
| main_0s | 0.63 | 8, 2 (25 %, IC 7-59) | 64, 10 (16 %) | +9 | 0.613 | 3.7 k / 2.4 k |
| main_partout | 0.8 | 42, 8 (19 %, IC 10-33) | 30, 4 (13 %) | +6 | 0.750 | 3.6 k / 2.3 k |
| visage_0_3s | 1.0 | 4, 0 (0 %, IC 0-49) | 68, 12 (18 %) | -18 | 1.000 | 2.5 k / 2.8 k |
| visage | 1.0 | 4, 0 (0 %, IC 0-49) | 68, 12 (18 %) | -18 | 1.000 | 2.5 k / 2.8 k |
| mascotte_0_3s | 0.92 | 23, 3 (13 %, IC 5-32) | 49, 9 (18 %) | -5 | 0.740 | 2.4 k / 2.9 k |
| jour_0_3s | 0.96 | 17, 1 (6 %, IC 1-27) | 55, 11 (20 %) | -14 | 0.271 | 2.4 k / 2.9 k |
| gros_plan_0s | 0.72 | 32, 11 (34 %, IC 20-52) | 40, 1 (2 %) | +32 | 0.000 | 3.8 k / 2.3 k |
| texte_titre_0s | 0.8 | 39, 4 (10 %, IC 4-24) | 33, 8 (24 %) | -14 | 0.128 | 2.9 k / 2.4 k |
| titre_fixe | 0.0 | 15, 1 (7 %, IC 1-30) | 57, 11 (19 %) | -13 | 0.438 | 3.7 k / 2.7 k |
| danger_0s | 0.71 | 17, 6 (35 %, IC 17-59) | 55, 6 (11 %) | +24 | 0.028 | 4.2 k / 2.3 k |
| transformation | 0.33 | 39, 11 (28 %, IC 17-44) | 33, 1 (3 %) | +25 | 0.004 | 3.2 k / 2.4 k |
| fausse_solution_jouee | 0.63 | 40, 6 (15 %, IC 7-29) | 32, 6 (19 %) | -4 | 0.756 | 3.2 k / 2.3 k |
| question_0_3s | 1.0 | 38, 6 (16 %, IC 7-30) | 34, 6 (18 %) | -2 | 1.000 | 3.1 k / 2.3 k |
| personnage_humain | 0.76 | 7, 0 (0 %, IC 0-35) | 65, 12 (18 %) | -18 | 0.592 | 2.9 k / 2.7 k |
| orange_cle | 0.02 | 58, 10 (17 %, IC 10-29) | 14, 2 (14 %) | +3 | 1.000 | 2.9 k / 2.3 k |

### Depuis le premier Reel > 10 k (clé morte, ép. 41) : même époque, même compte : 44 Reels, 11 au-dessus de 10 k (vues max)

| trait | κ juges | avec : n, > 10 k | sans : n, > 10 k | écart (pts) | p Fisher | médiane vues avec / sans |
|---|---|---|---|---|---|---|
| coupe_objet | 0.7 | 23, 8 (35 %, IC 19-55) | 21, 3 (14 %) | +20 | 0.169 | 4.3 k / 3.7 k |
| schema | 0.17 | 23, 7 (30 %, IC 16-51) | 21, 4 (19 %) | +11 | 0.494 | 4.2 k / 3.8 k |
| nuit_dominante | 0.9 | 28, 9 (32 %, IC 18-51) | 16, 2 (12 %) | +20 | 0.278 | 4.4 k / 2.5 k |
| lumiere_objet | 0.86 | 24, 9 (38 %, IC 21-57) | 20, 2 (10 %) | +28 | 0.044 | 4.8 k / 3.0 k |
| un_seul_lieu | 0.81 | 1, 0 (0 %, IC 0-79) | 43, 11 (26 %) | -26 | 1.000 | 1.7 k / 3.9 k |
| main_0s | 0.63 | 7, 2 (29 %, IC 8-64) | 37, 9 (24 %) | +4 | 1.000 | 3.8 k / 3.9 k |
| main_partout | 0.8 | 31, 8 (26 %, IC 14-43) | 13, 3 (23 %) | +3 | 1.000 | 4.2 k / 2.4 k |
| visage_0_3s | 1.0 | 2, 0 (0 %, IC 0-66) | 42, 11 (26 %) | -26 | 1.000 | 2.8 k / 4.0 k |
| visage | 1.0 | 2, 0 (0 %, IC 0-66) | 42, 11 (26 %) | -26 | 1.000 | 2.8 k / 4.0 k |
| mascotte_0_3s | 0.92 | 11, 2 (18 %, IC 5-48) | 33, 9 (27 %) | -9 | 0.701 | 2.9 k / 3.9 k |
| jour_0_3s | 0.96 | 7, 1 (14 %, IC 3-51) | 37, 10 (27 %) | -13 | 0.659 | 4.2 k / 3.8 k |
| gros_plan_0s | 0.72 | 27, 10 (37 %, IC 22-56) | 17, 1 (6 %) | +31 | 0.031 | 3.8 k / 3.9 k |
| texte_titre_0s | 0.8 | 25, 3 (12 %, IC 4-30) | 19, 8 (42 %) | -30 | 0.035 | 3.7 k / 5.1 k |
| titre_fixe | 0.0 | 13, 1 (8 %, IC 1-33) | 31, 10 (32 %) | -25 | 0.132 | 3.8 k / 3.9 k |
| danger_0s | 0.71 | 15, 5 (33 %, IC 15-58) | 29, 6 (21 %) | +13 | 0.468 | 4.2 k / 3.7 k |
| transformation | 0.33 | 22, 10 (45 %, IC 27-65) | 22, 1 (5 %) | +41 | 0.004 | 7.0 k / 3.3 k |
| fausse_solution_jouee | 0.63 | 27, 6 (22 %, IC 11-41) | 17, 5 (29 %) | -7 | 0.724 | 3.9 k / 3.6 k |
| question_0_3s | 1.0 | 26, 6 (23 %, IC 11-42) | 18, 5 (28 %) | -5 | 0.738 | 4.2 k / 3.6 k |
| personnage_humain | 0.76 | 4, 0 (0 %, IC 0-49) | 40, 11 (28 %) | -28 | 0.558 | 3.0 k / 4.2 k |
| orange_cle | 0.02 | 36, 9 (25 %, IC 14-41) | 8, 2 (25 %) | +0 | 1.000 | 3.9 k / 3.9 k |
