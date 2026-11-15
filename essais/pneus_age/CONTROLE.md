# Contrôle qualité : Reel « l'âge des pneus », défi A/B (film_ab.html, 15/11/2026)

Fichier contrôlé : `/mnt/project-files/videos/pneus_age/final/PneusAge_Instagram.mp4` (1080×1920, 30 i/s, 28,8 s). Statut de chaque point : **fait** (comment) ou **non vérifié**.

| # | Point | Observation | Statut |
|---|---|---|---|
| 1 | Premières secondes | À la 1re image : deux roues, pastilles A et B, cartouche « WHICH TIRE IS 7 YEARS OLDER? » en haut (940 px de large), question dite de 0,0 à 2,2 s, « A… or B? » à 2,2 s avec A puis B qui battent | fait (planche 1 i/s du fichier exporté) |
| 2 | Sans son | défi lisible par le cartouche ; réponse lisible : chiffres qui s'allument, WEEK 24 / 2019, BORN JUNE 2019, 2626 → JUNE 2026 · NEW, A 2019 / B 2026 / 7 YEARS, fiche en 3 étapes | fait (planche) ; lecture à l'aveugle par un tiers : non faite |
| 3 | Rythme | 39 événements dessinés (`EV`), écart max 1,5 s (5,35 → 6,9 : le zoom, lui-même en mouvement) ; la fiche finale occupe 22,4-28,8 s (22 % du film), ses 3 lignes arrivent à 22,4 / 23,6 / 24,95 | fait (liste EV) ; ressenti du rythme : à juger par h |
| 4 | Raccords | aucun changement de plan ; un seul point de montage technique à 22,3 s (fin du film re-rendue), contrôlé à 10 i/s : continu | fait |
| 5 | Identité | un lieu, une lumière (lampe du téléphone orange), mêmes roues du début à la fin | fait |
| 6 | Récompense finale | la réponse au défi (A = 2019) tombe à 9,3-12,8 s (32-44 %), B à 14,8 s ; la fin est un geste en 3 étapes, pas une révélation plus forte que le milieu | fait ; limite assumée (structure défi) |
| 7 | Son | −14,1 LUFS intégré, crête −3,6 dBFS après AAC ; bruitages posés sur les événements de la scène (`timeline_ab.json`) ; pings des chiffres ≈ −14 dB sous la voix, tocks −16 à −19 dB | mesures faites ; écoute : **non vérifiée** (Claude n'entend pas) |
| 8 | Lecture continue | freezedetect (−60 dB, 1,2 s) : 0 image figée après correction (la fiche avance lentement, reflet) ; fluidité de la lecture | détecteur fait ; visionnage continu **à faire par h** |

## Faits affichés ou dits
- 4 derniers chiffres = semaine + année : 49 CFR 574.5 ; NHTSA. 2419 = semaine 24 de 2019 (9-15 juin) ; 2626 = semaine 26 de 2026 (fin juin) : 7 ans d'écart.
- « Ford says replace at six years, whatever the tread » : ford.com « Replace your tires if they are more than six years old » ; roue de secours comprise.
- Rien n'affirme qu'un pneu de sept ans est dangereux : pastille « TREAD ✓ AGE ? », voix « check your own manual ». Michelin (10 ans, inspection après 5) : description seulement.
- Les craquelures dessinées sur A illustrent « rubber ages » ; un pneu de 7 ans n'en montre pas forcément : dit en description (« Good to know »).

## Limites
- Roues A et B coupées de ≈ 100 px sur les bords dans le plan large (choix : plus grosses à l'écran).
- Craquelures peu visibles dans le plan large final.
- La voix a été générée trois fois (v1, A/B, A/B corrigé) : 3 requêtes du quota Kore du jour.
