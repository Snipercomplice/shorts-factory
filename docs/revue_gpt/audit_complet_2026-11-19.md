# Audit complet « Under the Hood » — état au 19/11/2026, 01 h 30 (heure de Paris)

Demande de h (19/11 00:13Z) : « fais-moi un audit complet avec ce qu'on a mesuré, calculé, les mesures qu'on prend, ce à quoi on fait attention, comment on crée un Reel, comment on trouve les idées et les tournures ; je veux absolument tout documenté ». Rédigé par Claude. Il remplace l'audit du 17/11 (écrit pour DeepSeek), dont il reprend le cadre et met à jour tous les chiffres. Il ajoute ce qui n'existait pas le 17/11 : trois moteurs (sujets, scripts, réalisateur), un corpus de 1 995 Shorts, l'outil spectateur, la sonde Meta, les relevés Facebook, le gabarit « second frein » et la méthode de la période pince. Il se termine par la liste des contradictions entre nos règles, ce qui est obsolète, et des actions ordonnées.

Aucune clé, aucun jeton, aucun mot de passe ni aucune adresse e-mail ne figure ici.

## 0. Comment lire ce document

Chaque affirmation porte un statut :

- **[M] Mesuré** : lu dans l'API Instagram ou Facebook, dans un fichier du dépôt ou sur une page publique ; source indiquée.
- **[C] Calculé** : statistique faite sur des données mesurées (test, corrélation, p) ; méthode et effectif indiqués.
- **[P] Probable** : observation sur petit effectif ou raisonnement appuyé sur des faits ; confiance en %.
- **[I] Inconnu** : hypothèse non testée ou donnée absente.
- **[D] Décision** de h, appliquée qu'elle soit prouvée ou non.

Vocabulaire : **h** = le propriétaire (Belgique, heure de Paris) ; **fil** = une session Claude dédiée à un sujet ; **H+3, H+24, H+72** = âge du Reel depuis sa sortie Instagram ; **abandon à 3 s** = `reels_skip_rate` de l'API (part des vues quittées avant 3 s ; plus bas = meilleure ouverture) ; **‰ partages** = partages pour 1 000 vues sauf mention « ‰ portée » ; **audition** = premier lot de non-abonnés (≈ 1 000-2 600 comptes) à qui Instagram montre un Reel avant de décider de l'élargir.

Sources de chiffres : `mesures/stats_reels.csv` (dernier relevé utilisé : **18/11 23:32Z**), `mesures/accroche_ig.csv`, `mesures/abonnes.csv`, `mesures/bilans_reels.md`, `mesures/sonde_meta.json`, `recherche/corpus_shorts/RESULTATS.md`, `recherche/2026-11-18_*.md`, `recherche/spectateur_2026-11-18.md`, `editorial/*`, `tools/*` (en-têtes), `journal.md` (fin), `lecons_actives.md`.

---

## 1. Résumé en vingt lignes

1. **But** [D] : Reels courts en anglais d'astuces auto « malines, documentées, vraiment utiles », sur Instagram (@underthehood1.cars) et la Page Facebook liée, produits par Claude sans aucun service payant. Objectif écrit par h : « 90 % > 100 k vues » ; cible de travail : au moins 1 Reel sur 5 > 10 k, puis > 100 k.
2. **Volume** [M] : 64 Reels publiés sur Instagram du 24/10 au 18/11 (63 mesurés ; le volant v2, sorti le 18/11 23:11Z, n'a pas encore de relevé). 528 409 vues Instagram cumulées ; 70 631 vues Facebook relevées.
3. **Le plafond tient** [M] : sur 59 Reels âgés d'au moins 20 h, médiane 2 298 vues ; 51 restent sous 10 k ; la plupart finissent entre 1 500 et 4 500.
4. **Huit sorties du plafond** [M] : pince 156 055, garage 96 476, clé morte 54 669, second frein 35 101 (+ 60 541 sur Facebook), pédale dure 15 480, essuie-glaces 11 794, filet de vidange 11 406, pare-brise 11 158.
5. **Le taux s'est effondré après le 16/11 midi** [M/C] : 6 Reels > 10 k sur 13 entre le 14/11 16 h Z et le 16/11 12 h Z ; 1 sur 16 depuis (le second frein). p ≈ 0,01 (Fisher unilatéral, recherche du 19/11).
6. **Facebook compte désormais** [M] : relevé depuis le 18/11 (PR #388). Plancher ≈ 230-280 vues ; le second frein y fait 60 541 vues, plus que sur Instagram. Seuls la pince et le second frein sortent du plancher.
7. **Public réel** [M, sonde Meta 18/11] : États-Unis 33 %, Inde 16 %, Canada 6 %, Royaume-Uni 6 %, Australie 5 % ; 18-34 ans 81 % ; hommes 72 %. Abonnés : 166 sur Instagram, 189 sur Facebook (18/11 23:32Z).
8. **Ce qui sépare, mesuré chez nous** [C] : un abandon à 3 s précoce < 27 % est nécessaire (5/15 > 10 k contre 0/14 au-dessus), jamais suffisant ; les sujets « froid » pendant le premier gel américain (6/10 > 7 k contre 1/13, p 0,02, codage après coup) ; la coupe de l'objet (7/7 gagnants contre 8/20).
9. **Ce qui ne sépare rien** [C] : nos juges IA (ρ ≈ 0), le % regardé seul, les j'aime, la forme de la 1re phrase, toutes les mesures de forme de l'ouverture sur 26 Reels (spectateur), la musique, le rythme de coupe et les bruitages sur 100 Shorts d'autres chaînes.
10. **Ce qui sépare chez les autres** [C, corpus de 1 995 Shorts de 20 chaînes] : le **sujet** (sans enjeu 33 % des Shorts qui explosent contre 47 % des flops ; avis/actualité 28 % contre 39 % ; panne 30 % contre 19 % ; problème de la semaine 42 % contre 33 % ; tous p < 0,01) ; le script beaucoup moins (question au spectateur sur sa situation 15 % contre 9 %, p 0,014 ; idée reçue démentie 9 % contre 4 %, p 0,044).
11. **Les partages viennent après la percée** [M] : 42 Reels sur 53 ont 0 partage pendant l'audition, gagnants compris. Instagram décide dans les 1-2 premières heures sur ce que les inconnus regardent.
12. **Trois moteurs construits le 17-18/11** [M] : sujets (`tools/moteur_sujets.py`), scripts (`tools/moteur_scripts.py`), réalisateur (`tools/moteur_realisateur.py` + le « chef »). Le moteur réalisateur a gagné le test à l'aveugle de h 2 paires sur 3 ; le moteur à scripts ne fait passer sa propre porte des 2 s qu'à 0-1 ouverture sur 14 ; le moteur à sujets n'a jamais été comparé à Claude comme prévu.
13. **Trois régimes d'écriture coexistent au 19/11** [M] : la recette T1-T7 (`editorial/recette.md`), le gabarit « second frein » qui en suspend une partie pour 5 Reels (`editorial/gabarit_second_frein.md`), et la méthode pince proposée pour des échantillons (pitch lave-glace, en attente). Ils se contredisent sur l'envoi, la croyance, la durée, le nombre de phrases, le montage et le rythme (§ 9).
14. **Rythme réel** [M] : 4 Reels Instagram le 18/11 (13:36, 19:06, 21:34, 23:11Z), chacun sur décision de h, contre une règle écrite de 1 à 3 par jour selon le document (§ 9).
15. **Tests en cours** [M] : gabarit second frein (Reel 1 publié, Reel 2 prêt ; verdict sur 5 à H+24) ; H-moteur (tapis, bilan 19/11 13:36Z) ; test d'ouverture suspendu après 8 Reels (2 gelés, 1 bras inversé) ; aucun n'a encore atteint son verdict.
16. **Pronostics** [C] : Claude a écrit P(> 10 k) pour 11 Reels jugeables depuis le 16/11 (moyenne 32 %) ; 1 a passé. Score de Brier 0,124, moins bon que la constante « taux de base » (0,083) : Claude surestime ses chances de 3 à 4 fois. h n'a donné de pronostic chiffré, avant les vues, que pour 4 Reels.
17. **Mesures prises à chaque Reel** [M] : 12 contrôles outillés avant envoi à h (§ 4), dont 3 bloquants mesurés (son, règles du moteur, faits/droits) ; relevé horaire IG + FB pendant 8 jours ; bilans H+3/H+24/H+72 générés.
18. **Bloqués** [M] : YouTube (quota jusqu'au 28/11), voix (≈ 10 prises/jour au meilleur modèle Gemini gratuit), courbes de rétention et provenance des vues hors API, planificateur GitHub peu fiable.
19. **Coût** [P] : 0 € ; le coût réel est le plafond de jetons Claude (≈ 55-130 k générés par film Canvas, contexte final 190-290 k).
20. **Mon diagnostic** (§ 13) : le sujet décide presque tout, la période 14-16/11 cumulait sujet de la semaine + premier gel + compte en audition, et nous changeons de régime avant qu'un test ne réponde. Confiance 70 %.

---

## 2. Ce que nous avons mesuré

### 2.1 Tous les Reels Instagram, avec leurs vues Facebook

Source : `mesures/stats_reels.csv` et `mesures/accroche_ig.csv`, relevé du 18/11 23:32Z. Relevé le plus proche de chaque jalon (H+3 : 2,5-4,5 h ; H+24 : 20-30 h) ; « — » = aucun relevé dans la fenêtre. « (tard) » = abandon à 3 s relevé seulement après H+6. % regardé = durée moyenne ÷ durée de la vidéo (`mesures/durees_reels.csv`). Vues FB = dernier relevé du champ `views` de la vidéo Facebook (relevé depuis le 18/11 ; « — » pour l'ère 1, publiée avant que la Page soit reliée aux relevés). Le volant bloqué v2 (IG 18/11 23:11Z) n'a pas encore de relevé.

**Ère 1, Shorts à voix flat2d (24/10-5/11) ; puis hors voiture ; puis ère 2, films Canvas (13/11-18/11), dans l'ordre de sortie.**

| Reel | Sortie IG | Durée | H+3 | H+24 | Dernier relevé (âge) | Portée | % regardé | Partages (‰ vues) | Enreg. | Abandon 3 s ≈H+3 | Vues FB |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Distance de freinage | 24/10 | ≈30 s | — | — | **1 217** (H+191) | 1 076 | — | 1 (0,8 ‰) | 0 | — | — |
| Clim ou vitres | 28/10 | ≈30 s | — | — | **160** (H+192) | 147 | — | 0 (0,0 ‰) | 0 | 74 % (tard) | — |
| Prétensionneur de ceinture | 29/10 | ≈30 s | — | 3 024 | **3 026** (H+191) | 2 120 | — | 0 (0,0 ‰) | 2 | 26 % (tard) | — |
| Différentiel | 29/10 | ≈30 s | — | 2 142 | **2 146** (H+191) | 1 746 | — | 0 (0,0 ‰) | 2 | 27 % (tard) | — |
| Chauffer le moteur à l'arrêt | 29/10 | ≈30 s | — | 2 207 | **2 213** (H+192) | 1 879 | — | 4 (1,8 ‰) | 0 | 45 % (tard) | — |
| ABS qui vibre | 29/10 | ≈30 s | — | 2 672 | **2 677** (H+192) | 2 249 | — | 0 (0,0 ‰) | 1 | 30 % (tard) | — |
| Pieds sur le tableau | 30/10 | ≈30 s | 2 658 | 2 854 | **2 870** (H+191) | 2 514 | — | 4 (1,4 ‰) | 2 | 29 % (tard) | — |
| Start-stop | 30/10 | ≈30 s | 2 152 | 2 292 | **2 298** (H+192) | 1 932 | — | 3 (1,3 ‰) | 8 | 40 % (tard) | — |
| Témoin pneus au froid | 30/10 | ≈30 s | 1 333 | 1 836 | **1 837** (H+192) | 1 679 | — | 1 (0,5 ‰) | 2 | 45 % (tard) | — |
| Roue libre au point mort | 30/10 | ≈30 s | 1 789 | 1 820 | **1 823** (H+192) | 1 628 | — | 6 (3,3 ‰) | 4 | 36 % (tard) | — |
| Batterie | 30/10 | ≈30 s | 1 400 | 1 932 | **1 936** (H+192) | 1 700 | — | 2 (1,0 ‰) | 2 | 43 % (tard) | — |
| Plein le matin | 31/10 | ≈30 s | — | 833 | **876** (H+192) | 771 | — | 0 (0,0 ‰) | 0 | 49 % (tard) | — |
| Pneus usés | 31/10 | ≈30 s | 1 951 | 1 998 | **2 011** (H+191) | 1 803 | — | 2 (1,0 ‰) | 2 | 37 % (tard) | — |
| Freins qui chauffent | 31/10 | ≈30 s | 2 167 | 2 273 | **2 285** (H+192) | 2 007 | — | 0 (0,0 ‰) | 1 | 34 % (tard) | — |
| Feux au changement d'heure | 01/11 | ≈30 s | 1 235 | 1 438 | **1 481** (H+192) | 1 209 | — | 0 (0,0 ‰) | 0 | 54 % (tard) | — |
| Coller la voiture devant | 01/11 | ≈30 s | 1 921 | 2 005 | **2 010** (H+191) | 1 700 | — | 1 (0,5 ‰) | 0 | 27 % (tard) | — |
| Feux arrière éteints | 01/11 | ≈30 s | 2 092 | 2 108 | **2 113** (H+192) | 1 760 | — | 0 (0,0 ‰) | 1 | 31 % (tard) | — |
| Essence premium | 01/11 | ≈30 s | 2 329 | 3 650 | **4 313** (H+191) | 3 466 | — | 13 (3,0 ‰) | 2 | 28 % (tard) | — |
| Doudoune et ceinture | 01/11 | ≈30 s | 2 166 | 2 181 | **2 183** (H+192) | 1 753 | — | 0 (0,0 ‰) | 2 | 25 % (tard) | — |
| Vidange tous les 3 000 mi | 02/11 | ≈30 s | 2 239 | 2 748 | **2 945** (H+191) | 2 447 | — | 4 (1,4 ‰) | 3 | 30 % | — |
| Pneus neufs à l'arrière | 03/11 | ≈30 s | 1 974 | 2 082 | **2 089** (H+191) | 1 889 | — | 1 (0,5 ‰) | 2 | 33 % | — |
| Filet de vidange | 04/11 | ≈30 s | 3 137 | 8 714 | **11 406** (H+192) | 8 470 | — | 17 (1,5 ‰) | 8 | 21 % | — |
| Soudage par friction | 04/11 | ≈30 s | 1 961 | 2 104 | **2 136** (H+192) | 1 837 | — | 0 (0,0 ‰) | 1 | 17 % | — |
| Moteur calé dans l'eau | 04/11 | 31,0 s | 1 149 | 2 076 | **2 081** (H+192) | 1 709 | 47 % | 0 (0,0 ‰) | 0 | 27 % | — |
| P avant le frein à main | 05/11 | 30,0 s | 2 603 | 3 109 | **3 182** (H+191) | 2 746 | 49 % | 5 (1,6 ‰) | 5 | 40 % | — |
| Moustique | 05/11 | 14,0 s | 1 328 | 2 032 | **2 035** (H+191) | 1 404 | 55 % | 1 (0,5 ‰) | 0 | 41 % | — |
| Jasmin | 12/11 | 26,8 s | 1 572 | 1 780 | **1 815** (H+148) | 1 231 | 54 % | 0 (0,0 ‰) | 2 | 36 % | 221 |
| Odeur de clim | 13/11 | 28,4 s | 1 564 | 1 877 | **1 945** (H+122) | 1 496 | 55 % | 1 (0,5 ‰) | 3 | 33 % | 221 |
| Pression des pneus | 13/11 | 24,2 s | 1 853 | 2 062 | **2 174** (H+121) | 1 890 | 53 % | 0 (0,0 ‰) | 3 | 24 % | 862 |
| Languette du rétro | 14/11 | 23,3 s | 1 708 | 2 143 | **2 269** (H+107) | 1 775 | 76 % | 10 (4,4 ‰) | 2 | 37 % | 285 |
| Clé morte | 14/11 | 27,4 s | 2 313 | 13 870 | **54 669** (H+103) | 45 017 | 49 % | 830 (15,2 ‰) | 516 | 32 % | 265 |
| Clic de la pompe | 14/11 | 26,3 s | 2 118 | 4 068 | **4 207** (H+102) | 3 450 | 54 % | 16 (3,8 ‰) | 3 | 32 % | 254 |
| Descente | 14/11 | 26,0 s | 1 604 | 1 818 | **1 956** (H+100) | 1 604 | 55 % | 6 (3,1 ‰) | 1 | 42 % | 5 |
| Volant bloqué | 14/11 | 28,6 s | 1 747 | 2 176 | **2 370** (H+100) | 2 050 | 50 % | 5 (2,1 ‰) | 9 | 31 % | 275 |
| Dernière pince (câbles) | 14/11 | 29,0 s | 15 472 | 143 470 | **156 055** (H+98) | 99 275 | 78 % | 513 (3,3 ‰) | 614 | 18 % | 1 338 |
| Portière gelée | 15/11 | 33,0 s | — | 3 533 | **3 730** (H+92) | 3 041 | 49 % | 2 (0,5 ‰) | 5 | 30 % (tard) | 243 |
| Garage (CO) | 15/11 | 28,6 s | — | 65 808 | **96 476** (H+82) | 75 842 | 58 % | 703 (7,3 ‰) | 141 | 30 % (tard) | 239 |
| Âge des pneus (A/B) | 15/11 | 28,8 s | — | 2 324 | **2 349** (H+80) | 1 990 | 42 % | 0 (0,0 ‰) | 1 | 29 % (tard) | 421 |
| Eau chaude pare-brise | 15/11 | 23,5 s | 6 109 | 11 063 | **11 158** (H+75) | 8 416 | 57 % | 2 (0,2 ‰) | 1 | 20 % | 269 |
| Écrous avant le cric | 15/11 | 23,6 s | — | 3 695 | **3 759** (H+73) | 2 912 | 57 % | 11 (2,9 ‰) | 13 | 31 % | 799 |
| Coincé dans la neige | 16/11 | 22,0 s | — | 2 817 | **2 853** (H+71) | 1 982 | 61 % | 2 (0,7 ‰) | 2 | 30 % (tard) | 380 |
| Pédale de frein dure | 16/11 | 30,9 s | — | 14 077 | **15 480** (H+70) | 10 573 | 63 % | 8 (0,5 ‰) | 9 | 30 % | 372 |
| Essuie-glaces givrés | 16/11 | 24,3 s | 7 289 | 11 006 | **11 794** (H+60) | 8 956 | 60 % | 3 (0,3 ‰) | 7 | 30 % | 264 |
| Statique à la pompe | 16/11 | 31,3 s | 3 500 | 4 432 | **4 471** (H+59) | 3 450 | 53 % | 8 (1,8 ‰) | 3 | 26 % | 430 |
| Yeux invisibles | 16/11 | 34,8 s | 1 676 | — | **2 023** (H+8) | 1 639 | 50 % | 1 (0,5 ‰) | 0 | 28 % | 274 |
| La file d'à côté | 16/11 | 40,7 s | 2 058 | 2 284 | **2 313** (H+56) | 1 847 | 47 % | 1 (0,4 ‰) | 3 | 30 % | 302 |
| Laver en hiver | 16/11 | 31,8 s | 2 054 | 6 551 | **7 660** (H+54) | 6 852 | 46 % | 10 (1,3 ‰) | 14 | 33 % | 259 |
| Neige sur le toit | 16/11 | 37,6 s | 1 761 | 1 881 | **1 900** (H+52) | 1 704 | 58 % | 3 (1,6 ‰) | 0 | 24 % | 283 |
| Clés à la porte | 16/11 | 29,7 s | 1 853 | 2 244 | **2 279** (H+50) | 1 787 | 48 % | 7 (3,1 ‰) | 0 | 34 % | 11 |
| Appui-tête et vitre | 16/11 | 32,9 s | 1 750 | 1 941 | **1 945** (H+48) | 1 476 | 49 % | 1 (0,5 ‰) | 2 | 26 % | 12 |
| Pneu qui éclate | 17/11 | 27,0 s | 2 208 | 3 933 | **4 061** (H+46) | 3 329 | 61 % | 11 (2,7 ‰) | 14 | 28 % | 12 |
| Bouchon de radiateur | 17/11 | 28,6 s | 1 825 | 2 482 | **2 517** (H+45) | 2 066 | 44 % | 11 (4,4 ‰) | 3 | 38 % | 11 |
| Texto à l'aveugle | 17/11 | 22,4 s | 1 553 | 1 621 | **1 628** (H+43) | 1 385 | 56 % | 2 (1,2 ‰) | 0 | 37 % | 16 |
| Quiz des voyants | 17/11 | 30,9 s | 2 436 | 4 077 | **4 133** (H+41) | 3 566 | 37 % | 5 (1,2 ‰) | 14 | 44 % | 15 |
| Ce que papa dit | 17/11 | 27,8 s | 2 694 | 2 812 | **2 820** (H+39) | 2 281 | 57 % | 0 (0,0 ‰) | 9 | 34 % | 18 |
| Second frein | 17/11 | 28,5 s | 12 342 | 34 409 | **35 101** (H+34) | 29 182 | 55 % | 100 (2,8 ‰) | 41 | 25 % | 60 541 |
| Siège couché | 17/11 | 26,3 s | 1 986 | 2 288 | **2 306** (H+30) | 1 865 | 56 % | 2 (0,9 ‰) | 4 | 26 % | 314 |
| Second radiateur | 17/11 | 25,4 s | 2 367 | 3 313 | **3 357** (H+28) | 2 181 | 55 % | 3 (0,9 ‰) | 2 | 42 % | 349 |
| Fumée sous le capot (v4) | 17/11 | 26,7 s | 200 | 894 | **895** (H+26) | 718 | 40 % | 2 (2,2 ‰) | 0 | 51 % | 240 |
| Galette sous 50 | 17/11 | 26,9 s | 1 743 | 1 981 | **1 987** (H+25) | 1 569 | 57 % | 1 (0,5 ‰) | 3 | 32 % | 277 |
| Tapis d'hiver empilé | 18/11 | 23,4 s | 2 257 | — | **2 693** (H+10) | 1 918 | 58 % | 4 (1,5 ‰) | 1 | 30 % | 278 |
| Rétroviseur angle mort | 18/11 | 24,3 s | 1 951 | — | **1 967** (H+4) | 1 361 | 58 % | 0 (0,0 ‰) | 2 | 32 % | 276 |
| Air recyclé | 18/11 | 29,4 s | — | — | **1 945** (H+2) | 1 480 | 48 % | 0 (0,0 ‰) | 1 | 35 % | 0 |

Le volant bloqué v2 (`en_ep78_wheellock2`, 22,5 s, refait du volant bloqué du 14/11) est sorti sur Facebook à 23:09Z et sur Instagram à 23:11Z le 18/11 ; premier relevé attendu au prochain passage de `stats.yml`. Pronostic de h : 3-10 k à H+24.

**Lecture rapide du tableau** [M] :
- La pince, le garage et la clé morte font 307 k vues sur 528 k (58 %).
- Les trois plus gros Reels ont les trois plus gros partages : clé morte 830 (15,2 ‰), garage 703 (7,3 ‰), pince 513 (3,3 ‰). Les autres Reels > 10 k ont 2 à 17 partages (≤ 1,5 ‰), sauf le second frein (100, 2,8 ‰).
- Le « capot » v4 est le seul Reel à n'avoir fait que 200 vues à H+3 (abandon 51 %) : ouverture-ordre « Don't. » et image figée à 0 s, jugés après coup.
- Depuis le 16/11 13 h Z, aucun Reel jugeable n'a dépassé 7 660 vues, sauf le second frein.

### 2.2 YouTube (ère 1 seulement) [M]
Derniers relevés à H+191-192 : différentiel 3 300, chauffer le moteur 3 200, prétensionneur 2 400, start-stop 1 400, pieds sur le tableau 1 300, témoin pneus 1 200, clim 664 ; ABS 26, roue libre 29, batterie 35 (5e et 6e Shorts d'une même journée). Rien depuis le 5/11 : quota gratuit d'Upload-Post épuisé jusqu'au 28/11, notre accès API attend Google. TikTok : publications manuelles en octobre, jamais mesurées.

### 2.3 Abonnés [M]
Instagram : 14 (3/11) → 16 (13/11) → 28 (15/11) → 66 (16/11) → 99 (17/11) → 145 (18/11 matin) → **166** (18/11 23:32Z). Facebook : **189**. Conversion : 0,2 à 0,8 abonné pour 1 000 vues ; les plus gros Reels convertissent le moins (pince 0,2) (`tools/croisements_stats.py abonnes`). L'API refuse `profile_visits` et `follows` par Reel : impossible d'attribuer un abonné à un Reel.

### 2.4 Taux de sortie du plafond par période [M/C]
Reels âgés d'au moins 20 h, hors moustique, jasmin et yeux (hors voiture).

| Période | Reels | > 10 k | Médiane | Commentaire |
|---|---|---|---|---|
| Ère 1 flat2d, 24/10-5/11 | 25 | 1 (4 %) | 2 136 | voix + motion design, raton, juges Gemini |
| Canvas avant la pince, 13-14/11 midi | 3 | 0 | 2 174 | |
| **Période pince, 14/11 16 h Z → 16/11 12 h Z** | 13 | **6 (46 %)** | 4 207 | sujet « réflexe de la semaine », premier gel US, 6 Reels/jour |
| Après, 16/11 12 h Z → 18/11 | 16 | 1 (6 %) | 2 415 | régimes 3 à 8 + gabarit ; le seul gagnant = second frein |
| dont depuis le second frein (17/11 13 h Z) | 5 | 1 | 2 306 | tapis, rétroviseur, air recyclé pas encore jugeables |

Fisher unilatéral, période pince contre après : p ≈ 0,02 (6/13 contre 1/16) ; la recherche du 19/11, qui borne la période à 12 Reels, trouve p ≈ 0,01. L'écart n'est pas un hasard [C] ; sa cause n'est pas isolée [P] (§ 3.2).

### 2.5 Public (sonde Meta, 18/11, `mesures/sonde_meta.json`) [M]
Touché ce mois-ci : États-Unis 33 %, Inde 16 %, Canada 6 %, Royaume-Uni 6 %, Australie 5 %, Allemagne 4 % ; 18-24 ans 44 %, 25-34 ans 37 %, 13-17 ans 10 %, 35 ans et plus 9 % ; hommes 72 %, femmes 6 %, non dit 23 %. Abonnés : États-Unis 39 %, 25-44 ans 51 %. Conséquences tirées : porte « universel » (le geste doit valoir partout où l'on conduit) et règle « Moment » (la météo américaine ne parle qu'à un tiers du public).

### 2.6 Facebook [M]
- Le jeton n'a pas la permission `read_insights` (5 667 relevés sur 5 667 en erreur 403 jusqu'au 18/11), mais le champ `views` de la vidéo répond : relevé horaire IG + FB depuis la PR #388.
- Historique des 62 vidéos de la Page : plancher ≈ 230 vues (médiane 235 ; médiane des Reels Canvas relevés 269). Sortent du plancher : la pince (1 338, ×6) et surtout le second frein (60 541, ×230). Les autres succès Instagram (garage, clé morte, pédale, essuie-glaces, pare-brise) restent au plancher sur Facebook.
- Lecture [P, 50 %] : un sujet fort traverse deux algorithmes (pince, frein) ; les autres succès tiennent davantage à l'audition Instagram du moment.

---

## 3. Ce que nous avons calculé (tests, corrélations, p)

Règle de lecture : avec ~8 gagnants sur ~60 Reels, un trait doit être présent chez au moins 5 gagnants sur 7 et au plus 3 perdants sur 20 pour atteindre p < 0,05. La plupart de nos analyses n'ont pas la puissance pour conclure ; les p ci-dessous sont des indices, pas des preuves, et plusieurs tests faits sur les mêmes données en produisent un ou deux « significatifs » par hasard.

### 3.1 Sur nos propres Reels

| Analyse | Donnée | Résultat | Statut | Source |
|---|---|---|---|---|
| Plafond | 59 Reels ≥ H+20 | médiane 2 298 ; 51 sous 10 k ; ~92 % des vues dans les 3 premières heures pour un Reel au plafond (ère 1, n = 19) | M | `stats_reels.csv` |
| 2e vague | clé morte, garage | clé 2 313 (H+3) → 13 870 (H+24) → 54 669 ; garage 9 164 (H+12) → 65 808 (H+24) : jamais juger avant H+24 | M (n = 2) | idem |
| Abandon 3 s précoce (≤ 2 h) | 29 Reels | < 27 % : 5/15 > 10 k ; ≥ 27 % : 0/14 → nécessaire, pas suffisant | C | `croisements_stats.py audition` |
| Partages pendant l'audition | 53 Reels | 42 à 0 partage (portée 1 200-2 600), gagnants compris ; pince 0 partage sur 929 comptes à H+1,5, puis 15 472 vues à H+3 | M | idem |
| Deux étages | 8 gagnants | > 30 k : 2,8-15,2 ‰ de partages ; 10-16 k : 0,2-1,5 ‰ (percée par la vue seule) | M | tableau § 2.1 |
| Sujets « froid » pendant le 1er gel US (13-16/11) | 23 Reels Canvas | froid 6/10 > 7 k contre 1/13, Fisher p = 0,02 ; classement fait après coup, non aveugle | C, confiance 55 % | `croisements_stats.py froid` |
| Patterns des 7 gagnants contre 20 flops | codage non aveugle des images | coupe de l'objet 7/7 contre 8/20 ; visage de mascotte à 0-3 s 0/7 contre 7/20 ; décor de jour 0/7 contre 6/20 ; trio « nuit éclairée par l'objet + coupe + sans mascotte » 5/7 contre 0/20 (après coup) ; menace corps à 0 s réfutée (1/7 contre 5/20) | C | `recherche/2026-11-17_patterns_reels_perces.md`, PR #365 |
| Le trio appliqué ensuite | capot v4, galette, siège, radiateur, tapis, rétroviseur | 0 sur 4 jugeables > 10 k (capot 895, galette 1 987, siège 2 306, radiateur 3 357) : le trio ne suffit pas | M (n = 4) | journal 18/11 23:20 |
| Forme de l'ouverture (spectateur) | 26 Reels voiture, 18 mesures | aucune ne sépare l'abandon à 3 s : étendue de hauteur 0-2 s ρ = −0,29 (p 0,14), contraste objet/fond ρ = −0,31 (p 0,12), syllabes, éveil, coupes, mouvement, luminance \|ρ\| ≤ 0,21 | C | `recherche/spectateur_2026-11-18.md` |
| Même mesure, moteur à scripts | 36 Reels | étendue ≥ 10 demi-tons à 0-2 s : abandon médian 26,5 % contre 32,5 % (ρ = −0,37, p ≈ 0,03, mesure maison) | C, contredite en partie par la ligne précédente | `scripts/moteur/CALAGE.md` |
| Forme de la 1re phrase | 36 Reels | objet, problème, enjeu, question : \|ρ\| < 0,2 avec l'abandon | C | idem |
| Juges IA | Gemini texte (n = 8), vidéo (n = 15) ; analyste 18/11 (n = 52) | ρ = +0,04 et +0,16 avec le % regardé ; « ne prédisent pas » | C | `mesures/analyste.md` |
| J'aime / vues ; partages / vues | n = 37 | ρ = 0,01 ; ρ = 0,40 | C | audit 17/11 |
| Densité de publication | pince, pédale, lavage | sortis avec 3-4 Reels dans les 6 h d'avant, sans portée coupée (n petit) | M | données inexploitées |
| Contraste du pic | 3 films de calage | pince ×1,66 luminance / ×36 mouvement ; second frein ×0,96 / ×6,7 ; radiateur ×1,11 / ×5,3 → seuil ≥ ×1,4 et ≥ ×15 | M (n = 3) | en-tête `tools/contraste_pic.py` |
| Diagnostic portière/écrous (19/11) | abandon 3 s, % regardé, partages | abandon 29,9 % et 34,9 % (gagnants 22-37 %), % regardé comparable (49-57 %), partages 2 et 11 contre 513-830 → l'écart est dans l'envoi, pas dans l'attention | M | journal 19/11 01:15 |
| Pronostics de Claude | 11 Reels jugeables avec P(> 10 k) écrit avant | moyenne 32 % ; 1 succès (second frein) ; Brier 0,124 contre 0,083 pour la constante 1/11 | C | `editorial/experiences/*.md` |
| Pronostics de h | 4 chiffrés avant les vues | pédale « > 10 k » → 15,5 k ✓ ; essuie-glaces « 3-10 k » → 11,8 k (limite) ; statique « 5 k » → 4,5 k ✓ ; volant v2 « 3-10 k » (en cours) | M (n = 3) | audit 17/11, fiche ép. 78 |
| Test d'ouverture (partiel) | 5 Reels mesurés | abandon à H+3 : É (énigme) siège 26 %, tapis 30 % ; N (enjeu) capot 51 %, galette 32 %, rétroviseur 32 % ; écart de moyenne 10 points, porté par le seul capot (ouverture-ordre, image figée) | M, non concluant | `editorial/test_ouverture.md`, `bilans_reels.md` |
| Moteur réalisateur contre montage Claude | 3 paires à l'aveugle | moteur préféré 2/3 (paire 1 perdue avant le chef ; 2 de peu ; 3 nette) ; limites : h avait vu les versions Claude, durées différentes en paire 3 | M | `docs/moteur_realisateur.md` |
| Moteur à sujets : calage des partages TikTok | 9 sujets déjà publiés | partages ‰ ailleurs contre nos partages ‰ : ρ = −0,08 → aucun pouvoir prédictif avec 1-3 vidéos | C | `sujets/moteur/CONCEPTION.md` § 4 |
| Moteur à scripts : porte des 2 s | lots du 18/11 | 1/14 (tapis) puis 0/14 (rétroviseur) ouvertures générées passent ; les ouvertures publiées sont de Claude | M | journal 18/11 |

### 3.2 Pourquoi la période pince a marché (14-16/11) [C/P]
- **La forme seule ne suffit pas** (confiance élevée) : la structure exacte de la pince a été refaite au moins 5 fois sans succès (portière 3,7 k, écrous 3,8 k, pneu 4,1 k, bouchon de radiateur 2,5 k, recette du 17/11) ; deux gagnants n'ont pas cette forme (clé morte, pare-brise).
- **Le type de sujet sépare dans la période** (codage après coup, n = 13, confiance moyenne) : les gagnants sont une situation que le spectateur vit **cette semaine** (matin froid, givre, pile de clé morte, batterie à plat) où **son réflexe est le mauvais geste**, avec une conséquence immédiate physique ou chère. Les perdants de la même période sont rares dans la vie (descente longue, volant bloqué, crevaison, enlisement) ou sans conséquence immédiate (âge des pneus).
- **Confondants non séparables** : premier gel américain (13-16/11), compte neuf en audition, 6 Reels par jour. L'heure de sortie ne sépare pas (gagnants de 01:48Z à 21:28Z).

### 3.3 Sur les Shorts d'autres chaînes

| Analyse | Donnée | Résultat | Source |
|---|---|---|---|
| Corpus de 20 chaînes voiture | 1 995 Shorts, chacun comparé à la médiane de 20 voisins de sa chaîne (haut ≥ 2× : 377 ; bas ≤ 0,5× : 296), permutations dans la chaîne | **Sujets (671 titres codés à l'aveugle)** : aucun enjeu 33 % contre 47 % (p < 0,001) ; avis/actualité/achat 28 % contre 39 % (p < 0,001) ; enjeu panne 30 % contre 19 % (p 0,001) ; « comment faire » 11 % contre 5 % (p 0,004) ; problème de la semaine 42 % contre 33 % (p 0,006) ; réparation soi-même 28 % contre 19 % (p 0,015) ; geste du conducteur 12 % contre 8 % (p 0,025) ; contre-intuitif 15 % contre 10 % (p 0,051) ; enjeu corps p 0,11 ; enjeu argent, question dans le titre, fonction cachée : égaux | `recherche/corpus_shorts/RESULTATS.md` |
| Scripts du corpus | 550 sous-titres anglais | 1re phrase = question au spectateur sur sa situation 15 % contre 9 % (p 0,014) ; idée reçue démentie 9 % contre 4 % (p 0,044) ; démonstration 30 % contre 22 % (p 0,08) ; voix avant 0,5 s 84 % contre 82 % (p 0,08 ; était 0,012 sur 281) ; appel à s'abonner 9 % contre 15 % (p 0,12) ; objet/problème nommés tôt, réponse tôt, « but », chiffre, « je », histoire, liste : égaux | idem |
| Forme (musique, montage, bruitages) | 100 Shorts, 10 chaînes × 5 haut / 5 bas | rien ne sépare (meilleur p 0,035 sur 18 mesures, 5 chaînes sur 9 : faux positif attendu) | `mesures/spectateur_externe.json` |
| 28 Shorts voiture (22 > 1 M) | relevé du 17/11 | question oui/non 2/22 au-dessus contre 1/6 ; chute drôle 7/22 contre 3/6 : ne sépare pas ; revient : geste du spectateur, objet sous la main dès 0 s (EE 4/5 contre 0/3) ; 0 commentaire sur 420 ne dit « je l'envoie » | `recherche/ouvertures_shorts_1M_2026-11-17.md` |
| Reel « How much time does speeding save you? » | @neuronvisuals, 1 286 706 vues à J+8 ; copie @mindset.therapy 201 005 à H+28 | 58,5 s, 156 mots, voix à 0,0 s, quiz à deux options + « Most people guess the opposite », révélation chiffrée toutes les 8-10 s, danger en chute à 84 %, envoi nommé dans la légende ; sans objet, sans geste, sans autorité dite ; calculs refaits : justes | `recherche/reel_DfkP-8PRko8/analyse.md` |
| Concurrents analysés avant le 17/11 | @whatmakesitrun 4,57 M ; @abiodun_studio 19,1 M ; @brainsnack.sience 770 k ; Why Cars Work (format jumeau) meilleur Short 3,7 k ; 45 chaînes YouTube ; @robertmckeaveney (66 Reels, médiane 295 k) | un geste hebdomadaire + mécanisme inconnu suffit sans dégât visible ; le même compte va de 3,8 k à 333 k : la facture fixe le plancher, pas l'exception ; expliquer un mécanisme en animation ne suffit pas | audit 17/11 § 8 |

---

## 4. Les mesures que nous prenons à chaque Reel

### 4.1 Avant l'envoi à h (contrôles de production)

| # | Contrôle | Outil | Ce qu'il mesure | Seuil / règle | Bloquant ? | Fiabilité connue |
|---|---|---|---|---|---|---|
| 1 | Faits | lecture des sources primaires le jour même (`script.json` porte les citations), `tools/lint_sources.py` | chaque chiffre ou fait dit ou montré | source primaire (manuel, NHTSA, CDC, AAA, norme) ; jamais une presse qui fait d'un cas rare la norme | **oui** | humaine (Claude), relue |
| 2 | Droits | tableau des licences du README ; `sons.json` par épisode | licence d'usage commercial lue dans le texte même ; aucun crédit nécessaire | CC BY / BY-SA exclus | **oui** | humaine |
| 3 | Porte des 2 s (script) | `moteur_scripts.py noter` | objet ET problème entendus avant 2,0 s au débit Kore mesuré (4,6 syllabes/s) ; réponse cachée ; interdits (débat, quiz, faute prêtée, ordre en tête, « Be honest », envoi, phrase sans verbe) ; 55-72 mots, 5 phrases | règle de h 18/11 01:16 | consultatif depuis le gabarit | la règle « objet + problème tôt » n'a aucun appui dans le corpus ni chez nous (§ 3) |
| 4 | Choix de la prise de voix | `spectateur.py prises` | mots manquants, débit, étendue de hauteur 0-2 s (cible ≥ 10 demi-tons), fin de phrase montante/descendante contre le `ton` demandé | — | non | fins de phrase jamais calées sur l'oreille de h |
| 5 | Règles du montage | `moteur_realisateur.py decouper` / `controle` | R-coupe (coupe de l'objet sur « But »), R-nuit, R-cran (crans sur les mots appuyés), R-jauge, R-creux (3-5 s), R-fin (résultat à 82-88 %, fin ≤ 1,5 s), R-coupes, R-son, R-textes | code 1 si une règle casse | **oui** pour un film du moteur | règles tirées de n = 7 gagnants |
| 6 | Le chef | `chef()` (spaCy) | chaque mot concret du script a une image (étiquette, mouvement + bruit sur chaque verbe, insert du pic, source à l'écran) | refus du film sinon | **oui** pour un film du moteur | jugé par h au test à l'aveugle |
| 7 | Contraste du pic | `tools/contraste_pic.py export.mp4 <t>` | luminance, saturation, mouvement au pic contre la médiane et les 5 s d'avant ; sonie courte, LRA | luminance ≥ ×1,4, mouvement ≥ ×15 (calé sur la pince) | non (règle T5) | n = 3 ; le second frein (meilleur Reel depuis le 16/11) échoue à ce seuil (×0,96) |
| 8 | Son | `tools/ecoute_mix.py` (+ `mesure_impact.py`) | sonie −14 LUFS, crête vraie ≤ −1 dBTP, part > 300 Hz (téléphone), attaques (≤ 60 ms), synchro son/image (avance ≤ 45 ms, retard ≤ 125 ms), silences (≥ 15 dB sous la médiane), fond à −20 dB sous la voix | BLOQUANT : écrêtage, crête > −1 dBTP ; À REVOIR : le reste, corrigé ou expliqué | **oui** (bloquants) | seuils calés sur la pince contre la neige sur le toit ; l'oreille de h tranche |
| 9 | Écoute Gemini A/B | `ecoute_mix.py --gemini --reference pince` | comparaison d'un choc avec celui de la pince | réponses identiques sur 2 passes | non | jugement absolu instable |
| 10 | Image | `tools/controle_film.py` + planches 10 i/s autour des gestes | sauts aux coupes (×1 invisible, ×10 franc), sauts involontaires (> 8× la médiane), images figées > 0,5 s, luminosité de zones | — | défauts techniques mesurables = bloquants (lecons A2) | ne dit pas si c'est beau |
| 11 | Spectateur | `tools/spectateur.py export.mp4 --voix --script` | seconde par seconde : mots entendus, syllabes, hauteur, éveil, sons (AST), coupes, mouvement, objet détaché du fond, texte à l'écran (OCR), texte dans le cinquième bas | — | non (information) | mesures, pas perception ; aucune mesure de forme ne sépare nos Reels |
| 12 | Six questions (h 17/11 13:09) | fiche `CONTROLE.md` (film-canvas phase 4 point 10) | 1. sens à 2 s sans son ; 2. le spectateur pense tout seul à quelqu'un à 3 s ; 3. 2e raison de rester avant 8 s ; 4. orange seulement sur l'élément critique ; 5. un changement d'état par fenêtre de 5 s, résultat à 82-88 %, fin ≤ 1,5 s ; 6. mécanisme qui arrête le pouce à 0-1,5 s | un « non » se corrige ou s'écrit avec sa raison ; question 2 rendue bloquante pour le lave-glace (19/11) | partiel | jugé par Claude, qui surestime son travail (lecons B) |
| 13 | Lecture à l'aveugle | `essais/moustique/lecture_aveugle.py` | Gemini voit une planche 1 i/s muette et raconte l'histoire | — | non | avis de lecture, pas oracle |
| 14 | Conformité technique | `tools/qa_video.py` | 1080×1920, durée, −14 LUFS ± 1, écran noir > 0,4 s, image figée ≥ 1 s, zone sûre | alerte = code 1 | **oui** (défaut technique) | conçu pour l'ère flat2d, encore utilisé sur les exports |

### 4.2 Au moment de publier
- **Feu vert écrit de h** pour cette vidéo, copié dans `statut.json` (`feu_vert_h`) avec l'heure (`publish_at`).
- **Pronostic de h** demandé après qu'il a vu le film et avant qu'il voie les vues (< 3 k / 3-10 k / > 10 k à H+24) ; pronostic de Claude écrit dans la fiche `editorial/experiences/<id>.md` avec l'hypothèse testée.
- **Verrou** par plateforme (`tools/verrou.py`) avant tout appel d'API ; contrôle de `statut.json` ou de l'onglet Actions dans le quart d'heure.
- **Durée** ajoutée à `mesures/durees_reels.csv` et **nom court** dans `editorial/en_vigueur.json` (`tools/vue_reels.py`).

### 4.3 Après la publication
| Mesure | Outil | Fréquence | Ce qui manque |
|---|---|---|---|
| Vues, portée, durée moyenne, partages, enregistrements, j'aime, commentaires (IG) ; vues (FB) | `tools/stats_reels.py` dans `.github/workflows/stats.yml` | chaque heure en théorie, à chaque push sur main, après chaque tournée ; 8 jours | le planificateur GitHub saute la plupart des passages : relancer à la main aux jalons |
| Abandon à 3 s | idem → `mesures/accroche_ig.csv` | idem | — |
| Bilans H+3 / H+24 / H+72 | `stats_reels.py --bilans` → `mesures/bilans_reels.md` | à chaque relevé | — |
| Abonnés IG et FB | idem → `mesures/abonnes.csv` | idem | non attribuables à un Reel (API) |
| Public (pays, âge, genre) | `tools/sonde_meta.py` (`sonde.yml`, à la main) | ponctuel (2 fois le 18/11) | — |
| Tableau des Reels (page épinglée) | `tools/vue_reels.py`, tâche planifiée | 1 fois par jour à 8 h 44 | — |
| Analyste (médianes, calibrage des juges) | `tools/analyste.py` | routine du matin | — |
| Courbe de rétention, provenance des vues | captures de h | à la demande | hors API |
| Commentaires | — | jamais relevés en texte | le compteur vaut 1 sur 45 Reels : c'est notre propre commentaire |

---

## 5. Comment on crée un Reel, de A à Z (chaîne en service au 19/11)

La chaîne ci-dessous est celle du gabarit « second frein », en vigueur pour les 5 Reels en cours. Les variantes (recette T1-T7, méthode pince) sont signalées.

| Étape | Qui | Outil / fichier | Durée, coût | Humain |
|---|---|---|---|---|
| **0. Idées** | moteur à sujets + Claude | `moteur_sujets.py recolter` (cloud : Shorts ≥ 2,5× la médiane de leur chaîne, ≥ 200 k vues, 10 chaînes de `config/moteur_chaines.txt`, saisie semi-automatique) → `partages` (Mac : partages TikTok par yt-dlp) → `classer` (note /14 et portes) → `sujets/moteur/lot_<date>.md` ; ou demande mesurée par recherche YouTube (lot 4) ; ou sujet de Claude / de h | un fil, ≈ 40 appels d'outils par lot | — |
| 1. Pitch de 8 lignes | Claude | gabarit § 5 de la recette (sujet, enjeu, croyance, objet qui change d'état, bras, 0 s, script, geste, destinataire, sources, condition de sortie) → `editorial/selection/<date>_<sujet>.md` + puce dans `episodes/A_FAIRE_H.md` | ≈ 10-20 k jetons | **h accepte ou tue** |
| 2. Sources | Claude | manuels constructeurs (Kia, Hyundai, Mazda, Honda, Nissan…), NHTSA, CDC, DMV ; citations dans `script.json` | jour même | — |
| 3. Script | moteur à scripts + Claude | `moteur_scripts.py ouvertures` (Gemini 3.5 Flash-Lite propose 14 ouvertures, le code trie) puis `noter` ; au gabarit : six phrases au moule du second frein (70-75 mots) ; champ `ton` par phrase (émotion, fin, mot appuyé) | — | — |
| 4. Voix | Gemini TTS Kore | `tools/voix_gemini.py` (consignes `direction` tirées de `ton`) ; 3 prises, choix par `spectateur.py prises` ; tempo ×0,92 à ×1,07 ; envoi en prise séparée | ≈ 10 prises/jour au meilleur modèle gratuit | — |
| 5. Montage de la voix | moteur réalisateur | `moteur_realisateur.py voix` (respirations par rôle de phrase) → `voix_montee.wav`, `reperes.json` | secondes | — |
| 6. Dessin de l'objet | Claude | `essais/<film>/moteur/objet.js` (l'objet dans ses états : dehors, coupe, conséquence, détail du résultat ; ancres) + `fiche.json` (jauge, question, autorité, carton, sons, vocabulaire) ; univers commun `tools/univers_canvas.js` | la plus grosse part des jetons | — |
| 7. Découpage | moteur réalisateur + chef | `decouper` → `decoupage.json` (plans, coupes, crans calés 0,04 s avant le mot appuyé, creux, pic, résultat, textes ; carnet du chef) | secondes | — |
| 8. Mise en images et rendu | moteur | `realisateur_canvas.js` → `film_moteur.html` → `node tools/rendu_html.mjs` (navigateur sans tête, image par image) | ≈ 2 min de rendu, 0 jeton | — |
| 9. Son | moteur (ou `son_gabarit.py` au mix du second frein) | ambiance dès 0 s (roulement d'habitacle Mixkit), 2-3 sons nets calés sur leur attaque mesurée (`production/banque_sons_mixkit.json`), musique « Vastness » ≈ −20 dB qui se retire dans le creux, −14 LUFS | — | — |
| 10. Export | | `tools/export.sh` → Instagram, Facebook, YouTube (60 i/s), TikTok | — | — |
| 11. Contrôles | Claude + outils | § 4.1 ; bilan dans `essais/<film>/CONTROLE.md` | ≈ 10-20 k jetons | — |
| 12. Fiche d'expérience | Claude | `editorial/experiences/<id>.md` : hypothèse, pronostic Claude, champs à remplir à H+3/H+24/H+72 | — | — |
| 13. Livraison | Claude | film + créneau proposé, puce A_FAIRE_H | — | **h regarde, écoute, donne son pronostic, puis « publie » / « ok go »** |
| 14. Publication | tournée | `episodes/<id>/statut.json` → `video_validee` + `publish_at` + `feu_vert_h`, poussé sur main (branche `tmp/export-<id>` pour les vidéos) ; `publier.yml` (GitHub) ou la tournée du Mac (15 min) publient IG + FB ; YouTube bloqué | — | — |
| 15. Après | Claude | `vue_reels.py` (durée, nom), journal, CHANGELOG, retrait de la puce | — | — |
| 16. Mesure et verdict | `stats.yml`, Claude | bilans H+3, H+24 (verdict), H+72 ; fiche et fichier du test mis à jour | — | — |

**Variantes.** Recette T1-T7 : 5 temps, 24-27 s, 55-72 mots, croyance en « je », autorité en étiquette, aucune consigne d'envoi ; montage moteur ou à la main. Méthode pince (pitch lave-glace, en attente) : script au moule de la pince (question-souvenir + « right? » + « Dad's trick » + envoi dit), **scène faite à la main** avec un lieu neuf (`film.html` + `univers_canvas.js`, `film-canvas` phases 1-4), Kore à débit naturel.

**Temps et coût par film** [P] : ≈ 1 h 20 à 1 h 30 du pitch accepté à la livraison ; 55-130 k jetons générés, 4-29 M relus en cache. Un film refusé coûte autant. Le moteur réalisateur réduit le travail à `objet.js` + `fiche.json` ; aucun relevé de jetons ne le chiffre encore.

**Ce qui reste humain** [M] : accepter le sujet, regarder et écouter le film, le pronostic, le feu vert. L'objectif de h (« si tout le Reel est faisable en automatique, on a la recette ») est atteint sur la mécanique, pas sur le jugement.

---

## 6. Comment on trouve les idées et les tournures

### 6.1 Les sources d'idées
| Source | Ce qu'elle donne | État au 19/11 |
|---|---|---|
| Moteur à sujets, `recolter` | Shorts YouTube qui battent leur chaîne + saisie semi-automatique Google/YouTube | 4 lots (17-18/11) ; presque plus de sujet éligible après les portes « universel » et « logique » |
| Demande mesurée par recherche YouTube (yt-dlp, 20 résultats × 2 requêtes par sujet) | nombre de vidéos ≥ 100 k sur la même question | lot 4 (rétroviseur 10 vidéos ≥ 100 k dont 4,8 M) |
| Partages TikTok (Mac) | partages ‰ des vidéos du même sujet | calage ρ = −0,08 : ne prédit pas avec 1-3 vidéos ; viser ≥ 5 vidéos |
| Corpus de 20 chaînes (`tools/corpus_shorts.py`) | quels types de sujets battent leur chaîne | 1 995 Shorts au 18/11 ; lot 3 en est tiré (tapis d'hiver) |
| Radar et veille (`tools/radar.py`, `tools/veille.py`) | tendances de la semaine, comparaison aux chaînes virales | radar du lundi (tournée Mac) ; peu utilisé depuis le 13/11 |
| Reels envoyés par h | formats qui marchent ailleurs (speeding 1,29 M, satisfaisants, Math Mellow, theballrace) | analysés à la demande |
| Nos gagnants | « réflexe de la semaine qui est le mauvais geste » (période pince) | 4 échantillons proposés le 19/11 : lave-glace (choisi par h), frein à main gelé, pot dans la neige, batterie gelée |
| Manuels constructeurs | mises en garde lues (« Do not use the parking brake in freezing weather ») | source de preuve et d'idées |
| h | sujets imposés ou choisis sur carte | décisif : h accepte ou tue chaque pitch |

### 6.2 Les filtres d'un sujet (dans l'ordre où ils s'appliquent)
1. **Portes bloquantes du moteur à sujets** : source primaire lue ; vrai (pas un canular : la « vis dans le pistolet de la pompe », 112 ‰ de partages, est un canular selon Snopes) ; pas déjà fait ; pas « logique » (« bah oui » : il faut une inversion « on fait X, il faut Y ») ; enjeu jugé (panne / corps / argent), pas « sans enjeu » ; pas d'avis ni d'actualité ; **universel** (ni loi, ni code de la route, ni paiement, ni marque, ni convention propres à un pays).
2. **Note /14, partage d'abord** : PE partages ailleurs (0-3), DE vues ailleurs (0-3), GE geste de tous les jours (0-2), DS destinataire immédiat à protéger ou dépanner (0-2), NS « je ne savais pas » (0-2), DV gros plan + coupe + nuit éclairée par l'objet (0-2).
3. **R1 de la recette** : un adulte qui conduit depuis dix ans se tromperait ; si on connaît la réponse à 2 s, sujet refusé ; pas de message de prévention connu (texto, alcool, voyant rouge, radiateur chaud, plaquettes qui couinent).
4. **T1** : un seul geste contre-intuitif fait changer d'état un objet visible (la menace recule) ; pas de quiz, pas d'« attendre ».
5. **Gabarit second frein** (pour ses 5 Reels, à la place de 3-4) : six critères (les gens ne savaient pas ; objet touché tous les jours à fonction cachée OU décision de trajet à calcul caché ; enjeu chiffrable ; un geste ≤ 10 mots OU conclusion chiffrée ; deux sources primaires ; demande prouvée au million) ; les portes ajoutées depuis ne retirent pas un sujet qui les remplit.
6. **Moment** : la condition de sortie (froid, neige, pluie, chaleur, aucune) ; un sujet à condition sort un jour où elle touche ≥ 40 % du public américain (`tools/meteo_public.py`, api.weather.gov, domaine public).
7. **Facile à illustrer** : objet en gros plan, coupe technique ; le code dessine mal les corps entiers et les véhicules en mouvement.

### 6.3 Les tournures : d'où viennent nos phrases
| Source de la tournure | Ce qu'elle impose | Exemples tirés de nos Reels |
|---|---|---|
| Recette R2 (ouverture) | une énigme ou un gain, jamais une faute, un ordre, un quiz, ni le prix | « Ever jump-started a car? Think about where your last clamp went. » ; « Your key fob just died? Don't call a tow truck yet. » |
| Gabarit second frein § 2 | six phrases dans l'ordre : situation au « you », énigme en deux phrases, « Most people think… », « But » + fonction cachée, « Car manuals say: … », geste à l'impératif en phrases de 2-4 mots, envoi à quelqu'un de précis | « Your brake pedal just went to the floor. / There's a second brake. You touch it every day. / Most people think that parking brake button would lock the wheels at this speed. / But that button has a second job, built for exactly this moment. / Car manuals say: it brakes only while you hold the switch. / Pull it up. Hold it until you stop. Emergency only. / Now send this to someone who just started driving. » |
| Gabarit § 2 bis, variante « décision » | question chiffrée au « you », quiz à deux options, « Most people guess the opposite », calcul montré, danger en chute à 80-88 %, conclusion qui renvoie au chiffre du début | « How much time does speeding actually save you? » … « All that for 6 minutes. » |
| Méthode pince | question sur un souvenir + question écrite de ≤ 5 mots ; croyance du spectateur jouée comme sa checklist avec « right? » ; « But » ; « Dad's trick » ; envoi dit | « Red, red, black… and the last black clamp goes on the dead battery, right? » ; carton « WHERE DOES THIS GO? » |
| Recette R3 / T6 (17/11 17:29) | croyance avouée par la narratrice en « je », phrase citable | « I slept like that on every road trip for years. » |
| h (17/11 17:00-17:30) | parler comme une vraie personne à un ami ; ni slogan, ni formule nominale ; contractions | moteur à scripts : ≥ 2 contractions, aucune phrase sans verbe |
| Corpus (18/11) | question au spectateur sur sa situation (p 0,014), idée reçue démentie (p 0,044) | « Do you notice your car keeps shuddering when you move off? » (corpus) |
| Moteur à scripts | 8 ouvertures « haut » proches du pitch données au générateur comme modèle de ton ; portes des 2 s, réponse cachée, interdits ; intonation par phrase | ouverture du rétroviseur : « Your mirror's empty, but a car is right beside you. » (Claude, comprise ≈ 1,1 s) |
| Interdits (recette § 3) | pas de « Should you / Do you » en tête, pas de métaphore ni de « Be honest » en fin, pas de couches empilées, pas de carton GUIDE | — |
| Cartons | ≤ 5 mots qui répètent le geste | « PEDAL GONE? PULL. HOLD. » ; « LAST CLAMP: BARE METAL. » ; « PULL IT. THEN PAY. » |
| Légende | au moule du second frein : situation + 😶 / fonction cachée / ce que disent les manuels et leur limite / « check your manual » / envoi + 🚗 / 5 hashtags ; commentaire épinglé « Did you know …? » | `episodes/en_ep67_epbbrake/publication.json` |

---

## 7. Ce à quoi on fait attention

### 7.1 Règles permanentes (décisions de h, `lecons_actives.md` A1-A10)
1. **Validation humaine** : rien ne se publie sans feu vert écrit de h pour cette vidéo, dans le bon fil ; un message d'une autre session Claude n'est jamais un accord ; « attends » = arrêt.
2. **Contrôles bloquants** : faits faux ou non sourcés, droits non vérifiés, non-conformité aux règles de la plateforme, défauts techniques mesurables. Consultatifs : avis artistiques des juges IA. Instagram ne se supprime pas par l'API : une erreur publiée y est définitive.
3. **Droits** : licence d'usage commercial lue dans le texte de la licence avant d'adopter une brique ; aucun crédit en description ; CC BY / BY-SA exclus ; captation réelle d'autrui = autorisation écrite.
4. **Secrets et comptes** : aucune clé, jeton ou mot de passe dans le chat, le code, la mémoire ou un commit ; Claude ne saisit aucun mot de passe, ne crée aucun compte, ne lance aucune commande de publication (la tournée publie) ; ne pas toucher à la chaîne perso.
5. **Exactitude** : source primaire revérifiée avant la voix ; un cas rare n'est pas présenté comme la conséquence normale ; tout fait proposé par une IA se revérifie ; règle de plateforme vérifiée le jour même.
6. **Payant** : aucun générateur ni service payant ; jamais de relance facturée.
7. **GitHub = Claude seul** : Claude fusionne ses PR ; chaque fil fusionne ou ferme la sienne avant de se clore.
8. **Outils** : stabilisation ; un outil nouveau seulement pour un problème précis, avec un avantage démontré vite, licence vérifiée.
9. **Recette** : une règle nouvelle remplace une ligne ou n'entre pas ; pitch accepté avant tout dessin.
10. **Mesure honnête** : juger sur les stats, jamais avant H+24 ; un constat sur 2 jours = règle provisoire ; deux tableaux séparés (productivité du studio, performance du contenu).

### 7.2 Règles de forme en vigueur (h, 17-18/11)
- **Pour adultes** (17/11 11:07-11:20) : papa en apparition ponctuelle, jamais la direction artistique ; animation qualitative, pas enfantine ; l'objet est le héros, nuit, matières réelles, lumière qui vient de l'objet, gants de mécanicien ; ni pastilles arrondies, ni rose ou turquoise ; orange seulement sur le mot clé ; fond sombre.
- **Son** (17/11 12:16) : une ambiance de fond qui sublime + des sons nets et forts sur 2-3 moments clés ; jamais un bruitage par geste ; pas de « tink » synthétique ; musique ≈ −20 dB sous la voix ; vrais enregistrements Mixkit.
- **Règle des 2 s** (18/11 01:16) : comprendre objet + problème + enjeu en 2 s, ou accroche assez forte.
- **Contraste** (17/11 21:00) : un creux de 3-5 s puis un pic qui casse le cadre (seul plan entier qui change, seul éclair).
- **Envoi subtil** (17/11 16:31) : jamais dire d'envoyer ni nommer le destinataire ; l'envie naît du film dès 3 s.
- **Moteurs = chefs** (18/11 17:07) : un moteur décide lui-même quels détails ajouter et où ; il ne recopie pas un script.
- **Priorité** (18/11 01:45) : sujet et script d'abord ; musique, montage, bruitages ensuite.
- **Gel de publication** (18/11 02:57) : voiture dans l'eau v3 et lecteur de carte ne sortent pas tant qu'ils ne suivent pas les règles en cours.

### 7.3 Conventions de travail (lecons B)
Heure de Paris pour h ; créneaux comptés en journée de New York ; un fil = un sujet ; avant de produire, `list_threads` et dernière consigne de h ; un seul fil de production à la fois ; se juger comme h (l'autoévaluation de Claude est trop haute ; une lecture à l'aveugle trouve le défaut principal) ; laisser h finir d'évaluer avant de réécrire ; ne pas rejeter une idée de h sur sa forme ; une règle de h sans contrôle n'est pas appliquée ; vérifier un outil neuf sur un cas connu ; lectures YouTube en volume et Whisper sur le Mac, voix, son, rendu et juges dans le cloud.

### 7.4 Leçons techniques récentes (journal 17-19/11)
- Les sous-titres à y = 1580 de nos films tombent dans le cinquième bas recouvert par l'interface (spectateur) : 1440 sur le lecteur de carte, 1530 au gabarit.
- Gemini TTS lit à voix haute les consignes citées dans `direction` (3 prises sur 3) : couper sur le texte exact.
- `voix_gemini.py` dit « propre » sur une prise improvisée (volant v2 : 80,8 s improvisées avant la lecture exacte).
- `spectateur.py` n'a pas ses dépendances dans un conteneur neuf (≈ 3 min de pip) ; faster-whisper sur un .mp3 casse avec la version d'`av` installée : lui passer un tableau lu par soundfile. yt-dlp non installé non plus.
- Un compteur peut être pollué par nos propres gestes (commentaire épinglé = « 1 commentaire ») ; 5 667 relevés Facebook en erreur n'ont alerté personne ; le champ `views` répondait depuis le début : sonder les champs simples avant de conclure qu'une permission manque.
- La ligne T4 (« résultat à 82-88 % » + « fin ≤ 1,5 s ») ne tient qu'en lisant « le résultat commence à 82-88 % et la fin tombe ≤ 1,5 s après qu'il est acquis ».
- Le Reel de la nuit a refait le tirage du test d'ouverture (tapis en É au lieu de N) : vérifier `editorial/test_ouverture.md` avant d'attribuer un bras.
- Penser l'ouverture comme une scène, pas comme l'illustration de la phrase (roues droites v2-v3 : h « tu ne montres pas la conséquence », « on dirait qu'il est timide »).
- Un mod ne se voit pas dans un fil de projet ; une page ne peut pas appeler Claude Code Remote.

---

## 8. Les régimes d'écriture successifs (mise à jour)

| # | Date | Régime | Né de | Fin / état | Résultat pendant sa durée |
|---|---|---|---|---|---|
| 1 | 23/10-5/11 | Brief flat2d (50 Ko), juges Gemini, raton qui fait l'erreur | produire vite | plafond ≈ 2 k, juges sans valeur prédictive | 1/25 |
| 2 | 13-15/11 | Ère Canvas + cerveau éditorial + filtre des succès (geste de tous + blocage immédiat + geste utile) | changer d'image ; tirer des règles de la pince | remplacé par le règlement | **6/13** (période pince) |
| 3 | 16/11 01:46 | Règlement simplifié (14 règles), gel de 10 | critique de Gemini Pro | ajouts le jour même | pédale, essuie-glaces (sujets choisis avant) |
| 4-6 | 16/11 12:58-21:02 | A1-A6, A7-A9, S1/S2, accroche « trigger », carton GUIDE | Reels envoyés par h, relevé de 45 chaînes | archivés le 17/11 | 0 > 10 k (lavage 7,7 k) |
| 7 | 17/11 01:32 | Recette d'une page « Dad's trick », 6 temps | « reprends les formats des Reels qui ont percé » | critique 11:07 | appui-tête, pneu < 4,1 k |
| 7 bis | 17/11 02:30 | Nuit autonome, 5 Reels « radicalement différents » | mandat de h | critique | 1,6-4,1 k |
| 8 | 17/11 11:19-21:11 | R1-R5 adultes, son, envoi subtil (16:31), « je » (17:29), T1-T7 (19:15), contraste (21:00) | critique de h | en vigueur sur le papier | second frein 35 k (écrit avant T1-T7, avec envoi dit et « Most people ») ; siège, radiateur, capot, galette < 3,4 k |
| 9 | 17/11 13:11 | Test d'ouverture (É/N, 10 Reels) | h | suspendu après 8 Reels | non concluant |
| 10 | 18/11 | Moteurs à sujets, à scripts, réalisateur ; portes universel, Moment, 2 s | h | en service | tapis 2,7 k (H+10), rétroviseur 2,0 k (H+4) |
| 11 | 18/11 19:24 | **Gabarit second frein** (5 Reels, sujet seule variable, moteur verrouillé à `61d21f7`), révisé 19:53 (variante « décision ») | h : « on ne fait plus de vues depuis la pédale de frein » | en cours, Reel 1/5 publié | air recyclé 1,9 k à H+2 |
| 12 | 19/11 00:55 | **Méthode pince** (échantillons) | h : « essayons des échantillons comme la pince » | pitch lave-glace en attente | — |

**Lecture** [C/P 85 %] : douze régimes en 26 jours, dont dix en 72 heures (16-19/11). Aucun n'a atteint son verdict écrit. Le seul gagnant depuis le 16/11 midi (second frein) a été écrit à 12 h 12 Z le 17/11, avec des éléments que les régimes suivants ont retirés (envoi dit, « Most people », autorité dite), puis rétablis par le gabarit.

---

## 9. Contradictions entre nos règles (au 19/11)

Chaque ligne cite les deux textes qui se contredisent. La colonne « Proposition » est mon avis ; rien n'a été changé dans ce fil.

| # | Règle A | Règle B | Effet concret | Proposition |
|---|---|---|---|---|
| 1 | **CLAUDE.md, lecons A9, en_vigueur** : `editorial/recette.md` est « la seule règle d'écriture » | `editorial/gabarit_second_frein.md` (h 18/11 19:24) suspend T1-T7, la règle des 2 s, le « je », l'envoi subtil et les portes du moteur pour 5 Reels ; la méthode pince (pitch lave-glace) en propose un troisième jeu | trois régimes actifs ; un fil qui lit CLAUDE.md applique la recette, un autre le gabarit | écrire en tête de `recette.md` et dans CLAUDE.md : « pendant le gabarit, le gabarit prime » ; trancher le statut de la méthode pince (test parallèle ou après le verdict) |
| 2 | **Envoi** : recette § 2-3 et en_vigueur (h 17/11 16:30) : aucune consigne d'envoi, ni dite, ni écrite, ni en légende ; mémoire : « JAMAIS dire d'envoyer » | gabarit § 2 et § 6 : « Now send this to someone who just started driving. » dite + envoi en légende, « point confirmé qui ne se retire plus sans h » ; lave-glace : envoi dit « par exception » ; accroche « best friend » (h 17/11 20:13) hors test | la même règle de h est en vigueur et suspendue ; la question 2 des six questions (« aucune phrase ne dit d'envoyer ; s'il en reste une, elle sort ») fait échouer tout Reel du gabarit | une seule ligne « Envoi » datée : dit en vidéo pendant le gabarit et les échantillons pince, retiré ailleurs ; corriger la question 2 de film-canvas en conséquence |
| 3 | **Croyance** : recette R3 (h 17/11 17:29) : narratrice en « je » | gabarit : « Most people think… », « pas de je », point confirmé ; méthode pince : croyance du spectateur avec « right? » ; moteur à scripts : exige la 2e phrase « belief en I » | le moteur à scripts rejette les scripts du gabarit et de la pince | paramétrer la porte du moteur à scripts par régime (`--regime gabarit`) |
| 4 | **Durée / mots / phrases** : recette 5 temps, 24-27 s, 55-72 mots ; moteur à scripts 55-72 mots, 5 phrases ; film-canvas point 9 « 24-27 s, 55-72 mots… chacun des six temps » | gabarit : six phrases, 70-75 mots, 28,5 s ± 0,5 ; variante « décision » 28-60 s ; recette § 3 interdit > 72 mots ou 27 s | film-canvas se contredit lui-même (5 ou 6 temps) ; un Reel du gabarit viole l'interdit de la recette | même correction que 1 ; corriger le point 9 de film-canvas |
| 5 | **Rythme** : lecons B « 3 Reels/jour au plus » ; recette « un Reel par jour proposé, trois au plus » ; test d'ouverture « deux au plus » ; en_vigueur `rythme_max_jour: 2` | gabarit : « un Reel par jour vers 13:40Z, aucun autre dans les 5 h » ; réalité du 18/11 : 4 Reels IG en 9 h 35 (tapis, rétroviseur, air recyclé à 2 h 28 du rétroviseur, volant v2 à 1 h 37 de l'air recyclé), tous sur décision de h | quatre plafonds écrits, aucun tenu ; l'air recyclé (Reel 1 du gabarit) est sorti hors de son propre créneau, son Facebook reste programmé au 19/11 13:40Z | une seule valeur dans en_vigueur.json, contrôlée par `vue_reels.py` ; noter dans la fiche que le Reel 1 du gabarit a violé la règle de rythme (biais pour le verdict) |
| 6 | **Montage** : mémoire (« le moteur monte les Reels suivants, montage Claude = témoin ») et gabarit § 7 (moteur verrouillé) | méthode pince : « scène faite main (pas le moteur) » ; volant v2 monté à la main le 18/11 | deux méthodes de montage en parallèle sans plan de comparaison | si h accepte le lave-glace, l'écrire comme un bras « main » face au bras « moteur » du gabarit, avec le même critère (≥ 1/n > 10 k) |
| 7 | **Contraste** : recette T5 et `contraste_pic.py` : luminance ≥ ×1,4, mouvement ≥ ×15 | le second frein, modèle du gabarit et seul gagnant depuis le 16/11, est à ×0,96 / ×6,7 ; le gabarit fige ses plans | la règle de contraste aurait refusé notre dernier succès | rétrograder le seuil en « information » tant qu'il n'a pas été validé hors des 3 films de calage |
| 8 | **Règle des 2 s** (h 18/11 01:16) et porte « objet + problème nommés tôt » du moteur à scripts | corpus (550 scripts) et nos 36 Reels : aucun écart ; la pince ouvre sur une question-souvenir, pas sur un problème en cours | une porte bloquante sans appui dans les données ; 0-1 ouverture générée sur 14 la passe | la garder comme repère (règle de h), la retirer des portes qui éliminent |
| 9 | **Effet de la voix à 0-2 s** : moteur à scripts (ρ = −0,37, p ≈ 0,03, n = 36) « ce qui sépare, c'est la voix » | spectateur (ρ = −0,29, p 0,14, n = 26) « repère, pas porte » | deux fils tirent deux conclusions de la même mesure | réécrire l'en-tête de `moteur_scripts.py` : « tendance, non prouvée » |
| 10 | **Payant** : lecons A6, mémoire « interdits : ligne de crédit » | `episodes/A_FAIRE_H.md` demande encore à h un prépaiement Gemini de 10 $ et un abonnement Upload-Post à 24 $/mois ; README liste Gemini 3 Pro Image (fonds de miniatures FR, 17/11) alors que A6 cite « pas de Gemini image » | une demande payante reste affichée au panneau de h | retirer ces deux puces ; vérifier si Gemini 3 Pro Image tourne sur le quota gratuit et, sinon, le retirer du README |
| 11 | **Un seul fil de production à la fois** (lecons B) | le 18/11, cinq fils produisaient en même temps (Reel de la nuit, prochain Reel avec les moteurs, second frein, volant v2, moteur réalisateur) | collisions de numéros (en_ep76 donné deux fois), créneaux qui se chevauchent | soit supprimer la règle, soit la contrôler avec `list_threads` au démarrage de chaque fil de production |
| 12 | **README, « Règles qui ne bougent pas »** : « un short = une idée, un chiffre, aucun calcul » ; « fin = question-titre de l'épisode suivant » ; « rien n'est publié sans « ok vidéo ép. N » » | gabarit révisé : calcul sourcé montré, quiz ; recette : fin ≤ 1,5 s sur le carton ; feu vert = « publie » / « ok go » | un repreneur qui lit le README applique des règles de l'ère 1 | remplacer la section par un renvoi à recette / gabarit |
| 13 | **Test d'ouverture** : bras tirés au sort avant l'écriture, forme figée | tapis publié en É au lieu de N (tirage refait), rétroviseur en N au lieu de É, paire 2 hors comparaison, Reels 5 et 6 gelés, H+3 du siège noté « non relevé » alors que `bilans_reels.md` a 26 % à H+3,1 | le test ne peut plus répondre | le déclarer clos sans verdict ; garder les 5 mesures comme données |
| 14 | **Pronostic de h avant publication** (règle permanente) | 6 puces de pronostic en attente dans A_FAIRE_H ; « pronostic de h : non donné » sur la plupart des fiches ; le tapis est passé en « 2 k en 2 h » (non aveugle) | la mesure du goût de h n'avance pas (n = 3) | demander le pronostic sur la même carte que le feu vert, une seule question |
| 15 | **A_FAIRE_H** : « 6 puces au plus, la plus urgente en haut » | 24 puces, dont des demandes du 12/11 au 15/11 | le panneau de h est illisible | vider (voir § 10) |
| 16 | **T4** : « résultat à 82-88 % » et « fin ≤ 1,5 s après » | sur 25 s, les deux ne tiennent pas ensemble au sens littéral | lu différemment par le moteur (commence à 82-88 %) et par le radiateur (85-91 %) | écrire dans la recette la lecture du moteur |
| 17 | **Sous-titres** : y = 1580 dans les films Canvas | spectateur : cinquième bas recouvert par l'interface ; 1440 (lecteur), 1530 (gabarit) | trois hauteurs selon le film | fixer 1440 dans `univers_canvas.js` et `realisateur_canvas.js` après accord de h |
| 18 | **Mandat « Claude = contradicteur »** et « juger sur les stats » | trois nouvelles règles de forme (2 s, contraste, trio) entrées le 17-18/11 sur n ≤ 7, aucune testée avant d'être bloquante | répétition du défaut relevé par l'audit du 17/11 (huit régimes en 72 h) | appliquer lecons A10 : « règle provisoire » tant qu'un test ne l'a pas validée |

---

## 10. Ce qui est obsolète

| Élément | Où | Pourquoi il est dépassé | Action proposée |
|---|---|---|---|
| Chiffres des succès « pince 154 k, garage 85 k, clé morte 36 k » | `editorial/recette.md` (intro, annexe), mémoire « STATS » | 156 k, 96,5 k, 54,7 k au 18/11 23:32Z ; clé morte 830 partages | mettre à jour à la prochaine PR qui touche la recette |
| « Facebook : aucune statistique lisible » | audit du 17/11, `docs/`, A_FAIRE_H (« refaire le jeton avec read_insights ») | relevé par le champ `views` depuis la PR #388 | retirer la puce A_FAIRE_H |
| Puces A_FAIRE_H du 12/11 au 16/11 : jasmin, flèche de la jauge, buée version grille, hologramme ép. 6, « ok #30 », descriptions de l'ép. 9, lavage d'hiver, portière gelée, courbe du frein de secours | `episodes/A_FAIRE_H.md` | Reels publiés, abandonnés ou formats archivés | supprimer ; garder lave-glace, roues droites, pronostics des 3 Reels du 18/11, mini-guide, chaîne FR |
| Puces payantes (prépaiement Gemini 10 $, Upload-Post 24 $/mois) | idem | contraires à A6 et à la mémoire | supprimer |
| Test d'ouverture « en cours » | `editorial/test_ouverture.md`, lecons A9, en_vigueur.json (règle « Test d'ouverture ») | suspendu après 8 Reels, bras inversés, 2 Reels gelés | marquer « clos sans verdict » |
| Six questions, question 2 (« s'il reste une phrase d'envoi, elle sort ») | film-canvas phase 4 point 10 | contredit le gabarit et la méthode pince en vigueur | conditionner au régime |
| « Six temps » au point 9 de film-canvas | film-canvas | la recette dit cinq temps depuis T1-T7 | corriger |
| README « Règles qui ne bougent pas » | `README.md` | règles de l'ère 1 flat2d | remplacer par un renvoi |
| Lignes de licence FLUX, holo3d (CarConcept CC-BY avec crédit), HyperFrames, Kevin MacLeod barré | README | briques abandonnées ; CC-BY contraire à A3 | déplacer dans une section « abandonnées » |
| Routine « Shorts du jour » et skill `production-quotidienne` (2 Shorts par jour, scripts EN à voix) | tâche planifiée, `.claude/skills/production-quotidienne` | format en réserve ; la routine du 18/11 a constaté « gel → aucune production » et coûté ≈ 15 k jetons | suspendre la tâche ou la réduire au relevé |
| Tableau « vues au même âge » de l'annexe de la recette | `editorial/recette.md` § 6 | relevé du 16/11 23:32Z | remplacer par un lien vers `mesures/bilans_reels.md` |
| Lecteur de carte (Reel 6) | `episodes/en_ep73_skimmer` | non universel, gelé ; la porte « universel » le bloquera toujours | le déclarer abandonné |
| Voiture dans l'eau v3 et v2 moteur | `episodes/en_ep72_sinking` | gelée ; sujet déjà très couvert ailleurs | décision de h : refaire au gabarit ou abandonner |
| Pronostics « à demander avant publication » sur des Reels déjà jugés | fiches ép. 60-71 | les vues sont connues : un pronostic serait non aveugle | écrire « non obtenu » et fermer |
| Mémoire « RYTHME : max 3 Reels/jour » et « en_vigueur rythme_max_jour 2 » | mémoire, en_vigueur | voir contradiction 5 | une seule valeur |
| `lecons.md` (690 octets) à la racine du dossier projet | `/mnt/project-files/` | remplacé par `lecons_actives.md` + archive | supprimer ou rediriger |

---

## 11. Tests ouverts et verdicts écrits d'avance

| Test | Question | Critère écrit avant | État au 19/11 01 h 30 | Date du verdict |
|---|---|---|---|---|
| Gabarit second frein | figer les sept éléments du second frein et ne varier que le sujet remonte-t-il le taux ? | ≥ 1 sur 5 > 10 k à H+24 (78 % de chances par hasard au taux d'avant le 17/11 ; ≈ 28 % au taux d'après le 16/11) | Reel 1 air recyclé publié 18/11 21:34Z (1 945 vues à H+2) ; Reel 2 roues droites v3 attend pronostic + feu vert | 24 h après le 5e Reel, soit au plus tôt le 23-24/11 si 1 Reel/jour |
| H-moteur (tapis) | un Reel dont sujet et script viennent des moteurs fait-il au moins la médiane post-pince (3 744) ? | ≥ 3 744 vues à H+24 | 2 693 à H+10 | 19/11 13:36Z |
| Moteur réalisateur | le montage du moteur est-il préféré ? | ≥ 2 paires sur 3 | **gagné** (2/3) ; limites écrites | clos |
| Moteur à sujets contre Claude | le moteur choisit-il de meilleurs sujets que Claude ? | 5 + 5 Reels, moteur ≥ 2 Reels de plus > 10 k | **jamais lancé** (pas de fil neuf pour le bras Claude) | — |
| Test d'ouverture | énigme ou enjeu à 0-4 s ? | écart d'abandon à 3 s ≥ 8 points sur 5 contre 5 | suspendu après 8 Reels, non concluant | — |
| Échantillons pince | la méthode pince reste-t-elle vivante ? | sur 3 échantillons, ≥ 1 > 10 k | pitch lave-glace attend h | — |
| Moment (météo) | les sujets « froid » font-ils ≥ 2× la médiane un jour froid ? | sur 6 Reels froid étiquetés avant publication | aucun Reel froid depuis (redoux 19-22/11 ; `meteo_public.py` : aucun jour favorable) | ~23/11 et après |

---

## 12. Ce qui est bloqué et ce que ça coûte

| Blocage | Effet | Ce qui le lèverait |
|---|---|---|
| YouTube : quota gratuit Upload-Post épuisé jusqu'au 28/11 ; accès API propre en attente de Google | aucune publication YouTube depuis le 5/11 | le 28/11, ou la validation Google |
| Voix : ≈ 10 prises par jour au meilleur modèle Gemini gratuit, erreurs 429 | repli sur un modèle plus ancien, 3 prises par Reel | — (payant refusé) |
| Planificateur GitHub (≈ 10 % des passages) | jalons H+3 perdus (deux Reels du 16/11) ; ceux de l’air recyclé et du volant v2 tombent cette nuit | relancer `stats.yml` à la main aux jalons |
| Courbes de rétention, provenance des vues, visites de profil par Reel | hors API | captures de h |
| TikTok et YouTube refusent l'IP du cloud | partages TikTok et sous-titres YouTube seulement par le Mac | Mac allumé |
| Dessin en code | corps et véhicules en mouvement peu crédibles (h l'a relevé) | rester sur gros plans, coupes, vues de dessus |
| Commentaires | jamais relevés en texte | une passe API (≈ 6 k jetons) |

**Coût** [P] : 0 € de service. Par film Canvas : 55-130 k jetons générés, 4-29 M relus en cache, contexte final 190-290 k ; un film refusé coûte autant. Une analyse ≈ 8-15 k ; un audit ≈ un fil entier. Le tableau des Reels est passé de toutes les 2 h à 1 fois par jour (18/11) pour économiser. La limite réelle est le plafond de jetons Claude par fenêtre de 5 heures.

---

## 13. Mon diagnostic (Claude), avec confiance

Ces points sont là pour être contredits.

1. **Le sujet décide presque tout.** Nos 63 Reels, le corpus de 1 995 Shorts et les 100 Shorts mesurés disent la même chose : la forme (ouverture, musique, coupes, contraste) ne sépare rien de mesurable ; le type de sujet sépare (p < 0,01 dans le corpus, 6/13 contre 1/16 chez nous). Le sujet gagnant chez nous : **un réflexe de la semaine qui est le mauvais geste, avec une conséquence immédiate**. Confiance 75 % que le sujet décide ; **correction du 19/11 01:55 (critique relayée par h)** : cette formule décrit la pince et le garage, pas le second frein (urgence rare) ni vraiment la clé morte ; le point commun des 4 Reels > 30 k est une panique concrète réglée par un geste contre-intuitif, mais ce trait laisse aussi passer des flops (second radiateur, volant bloqué, capot, pneu qui éclate, descente, tapis) : environ 5 gagnants sur 11-12 admis, codage non aveugle. Les enregistrements, rapportés aux vues, ne séparent pas (seule la clé morte sort, 9,4 ‰) et ne sont pas plus nombreux pendant l'audition. Ce qui la ferait baisser : 3 sujets de ce type, bien faits, sous 5 k à H+24 un jour de froid.
2. **La période pince est en partie un moment.** Premier gel américain, compte neuf en audition, sujets de saison : au moins un tiers de son taux de 46 % tient au moment, pas à la méthode. Confiance 60 %. Test : les sujets froid au retour du froid (~23/11).
3. **Nous changeons de régime avant que les tests répondent.** Douze régimes en 26 jours ; trois actifs en même temps aujourd'hui ; quatre plafonds de rythme écrits, aucun tenu. Tant que cela dure, le gabarit lui-même ne pourra pas conclure (son Reel 1 a déjà violé sa règle de rythme). Confiance 85 %.
4. **Les règles de forme du 17-18/11 sont surapprises.** Contraste (n = 3), trio des gagnants (n = 7, réfuté sur 4 Reels ensuite), règle des 2 s (aucun appui dans les données) : elles sont entrées comme portes avant d'être testées. La règle de contraste aurait refusé notre dernier succès. Confiance 70 %.
5. **Claude surestime ses pronostics d'un facteur 3 à 4.** Brier 0,124 contre 0,083 pour la constante. Mes « 30-40 % » valent ≈ 10 %. Confiance 80 % (n = 11). Conséquence : mes pronostics ne doivent pas servir à choisir un sujet.
6. **Facebook est un deuxième juge gratuit.** Le second frein y fait 60 k quand le reste stagne à 250 : un sujet qui traverse deux algorithmes est plus probablement un bon sujet qu'un accident d'audition. Confiance 50 %.
7. **Les partages mesurent l'ampleur, pas la percée.** La décision d'Instagram se prend avant tout partage ; c'est la rétention des inconnus pendant l'audition qui ouvre la porte, l'envoi qui la tient ouverte au-delà de 30 k. Confiance 70 %.

---

## 14. Actions ordonnées

Chaque action dit comment savoir si elle a marché.

1. **Aujourd'hui, avant tout nouveau Reel : une seule page de règles en vigueur.** Écrire en tête de `editorial/recette.md`, de CLAUDE.md et de `lecons_actives.md` A9 : « jusqu'au verdict du gabarit second frein, le gabarit prime sur la recette » ; décider si la méthode pince est un bras parallèle (avec son créneau du soir) ou attend le verdict. *Marche si* un fil neuf qui lit CLAUDE.md produit un Reel au gabarit sans demander lequel appliquer. Décision de h requise sur la méthode pince.
2. **Une seule valeur de rythme**, écrite dans `editorial/en_vigueur.json`, affichée et contrôlée par `tools/vue_reels.py` (rouge au-delà). Proposé : gabarit 1/jour à 13:40Z + 1 échantillon pince le soir, 2 au plus. *Marche si* aucun jour ne dépasse la valeur sans une décision de h écrite dans `statut.json`.
3. **Noter le biais du Reel 1 du gabarit** (sorti 2 h 28 après le rétroviseur, Facebook resté au 19/11 13:40Z) dans sa fiche et dans le § 8 du gabarit. *Marche si* le verdict du gabarit le mentionne.
4. **Vider `episodes/A_FAIRE_H.md` à 6 puces** (lave-glace, roues droites, pronostics des 3 Reels du 18/11, mini-guide, chaîne FR) et retirer les demandes payantes. *Marche si* le panneau de h tient sur un écran de téléphone.
5. **Aligner les outils sur le régime** : option `--regime gabarit|recette|pince` dans `moteur_scripts.py noter` (phrases, mots, croyance, envoi) et dans la question 2 des six questions de film-canvas ; corriger le point 9 (cinq temps) ; passer `contraste_pic.py` en information. *Marche si* le script du second frein passe `noter --regime gabarit` et échoue en `--regime recette`.
6. **Clore le test d'ouverture sans verdict** dans `editorial/test_ouverture.md` et en_vigueur.json ; garder ses 5 mesures. *Marche si* plus aucun fil n'attribue de bras.
7. **Pronostic de h sur la carte du feu vert** (une question à trois choix avant « publie »), et « non obtenu » écrit sur les fiches déjà jugées. *Marche si* les 5 Reels du gabarit ont chacun un pronostic de h écrit avant leurs vues ; au 10e, calculer le Brier de h contre celui de Claude.
8. **Relancer `stats.yml` à la main** à H+3 et H+24 de chaque Reel du gabarit et au bilan H-moteur (19/11 13:36Z). *Marche si* `bilans_reels.md` a une valeur dans chaque fenêtre.
9. **Préparer le retour du froid (~23/11)** : `python3 tools/meteo_public.py --condition froid` chaque matin ; garder les sujets froid acceptés (lave-glace, frein à main gelé, batterie gelée) pour un jour favorable ; noter chaque Reel froid comme test « Moment ». *Marche si* les 6 premiers Reels froid sortent un jour où la condition touche ≥ 40 % du public américain.
10. **Mettre à jour le README** (règles de l'ère 1, licences abandonnées) et les chiffres de la recette, à la PR suivante qui touche ces fichiers. *Marche si* un repreneur qui lit seulement README + recette applique les règles du jour.

---

## Annexe A. Glossaire

| Nom | Ce que c'est |
|---|---|
| Canvas 2D | dessin en JavaScript ; chaque film est un fichier HTML rendu image par image dans un navigateur sans tête |
| flat2d | ancien moteur de motion design (ère 1) |
| Kore | voix de synthèse anglaise féminine de Gemini TTS (quota gratuit) |
| Mixkit | banque de sons et musiques gratuite, sans crédit ; « Vastness » = musique de fond de la série |
| Univers de la pince | bibliothèque de dessins commune (`tools/univers_canvas.js`) : nuit, voitures, habitacle, pièces |
| Moteur réalisateur, le chef | outil qui monte un film à partir du script dit et du dessin de l'objet ; le chef exige une image pour chaque mot concret |
| Gabarit second frein | régime du 18/11 19:24 : sept éléments du Reel « second frein » figés, sujet seule variable, 5 Reels |
| Méthode pince | régime proposé le 19/11 : sujet « réflexe de la semaine », script au moule de la pince, scène faite main |
| statut.json | fichier d'état d'un épisode : feu vert, heure, identifiants de publication |
| Tournée | passage automatique (GitHub Actions ou Mac, 15 min) qui lit les statuts et publie |
| Audition | premier lot de non-abonnés d'Instagram (~1 000-2 600 comptes) |
| Abandon à 3 s | `reels_skip_rate` de l'API Instagram |
| A_FAIRE_H | `episodes/A_FAIRE_H.md`, liste de ce qui attend h, lue par le panneau « vue d'ensemble » |

## Annexe B. Fichiers de référence

- Règles : `editorial/recette.md`, `editorial/gabarit_second_frein.md`, `editorial/en_vigueur.json`, `editorial/test_ouverture.md`, `/mnt/project-files/lecons_actives.md` (copie `docs/lecons_actives.md`), `.claude/skills/film-canvas/SKILL.md`.
- Moteurs : `tools/moteur_sujets.py` + `sujets/moteur/CONCEPTION.md` ; `tools/moteur_scripts.py` + `scripts/moteur/CALAGE.md` ; `tools/moteur_realisateur.py` + `tools/realisateur_canvas.js` + `docs/moteur_realisateur.md`.
- Mesures : `mesures/stats_reels.csv`, `mesures/accroche_ig.csv`, `mesures/abonnes.csv`, `mesures/bilans_reels.md`, `mesures/sonde_meta.json`, `mesures/spectateur_corpus.json`, `mesures/spectateur_externe.json`, `mesures/traits_reels_17-11.csv`.
- Recherches du 17-19/11 : `recherche/2026-11-17_patterns_reels_perces.md`, `recherche/2026-11-18_donnees_inexploitees.md`, `recherche/corpus_shorts/RESULTATS.md`, `recherche/spectateur_2026-11-18.md`, `recherche/reel_DfkP-8PRko8/analyse.md`, `recherche/2026-11-18_methode_pince.md`.
- Audit précédent : `/mnt/project-files/audit/audit_complet_2026-11-17.md`.

## Annexe C. Ce que ce document ne contient pas

- Les vues du volant v2 (aucun relevé au 18/11 23:32Z) et les verdicts H+24 du tapis, du rétroviseur et de l'air recyclé.
- La provenance des vues et les courbes de rétention (hors API, 5 captures du 16/11 seulement).
- Le texte des commentaires (jamais relevé).
- Un relevé exact des jetons par film (l'outil ne l'expose pas ; estimations de fil).
