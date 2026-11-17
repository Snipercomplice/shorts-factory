# Contrôle · « Ce que papa dit quand tu conduis » (en_ep65_dadsays)

Contrôle fait par Claude à la place de h (consigne de h 17/11 01:30Z, déléguée pour les 5 Reels de la nuit seulement).
Fichier contrôlé : `/mnt/project-files/videos/papa_dit/final/PapaDit_Instagram.mp4` (27,8 s, 1080×1920, 30 i/s ; le même
fichier, sans la signature C2PA du dossier partagé, est sur `tmp/export-en_ep65_dadsays` pour la tournée).

## Recette (`editorial/recette.md`) et forme
- Durée 27,8 s (27-29 s) ; 73 mots (65-80). **Fait** (montage `voix/reperes.json`, 26,2 s de voix + 0,3 s + 1,3 s de carton).
- Forme voulue par le brief : HUMOUR à deux voix (narratrice Kore, papa Algenib), trois répliques de papa, chacune confirmée par
  une source primaire. **Écarts assumés** : trois faits au lieu d'un seul geste ; pas de « …right? » ni de « But ». Gardés :
  situation au « you » dès 0 s, vrai son à 0,0 s, autorité nommée, « send this to… », carton ≤ 5 mots (« SEND THIS TO YOUR DAD. »).
  Aucun interdit du § 3 (pas d'accroche débat, pas de métaphore finale, pas de carton GUIDE).
- Couleurs : fond sombre (habitacle de nuit), objets colorés (voiture rouge, CRUISE vert, pièces dorées, chemise rouge de papa),
  orange seulement sur le mot clé des sous-titres. **Fait** (planche ci-dessous).

## Image (séquences à 10 i/s autour de chaque geste, puis planche 1 i/s de l'export)
1. **Premières secondes** : à 0,05 s papa (tête ≈ 45 % de la largeur) tressaute au claquement de la portière, il regardait
   dehors et se tourne vers nous (0,3-0,65 s), index levé à 1,6 s, il pointe vers notre rétro à 2,3 s. **Fait.**
2. **Rétro (3,4-8,95 s)** : la glace montre notre flanc crème sur un tiers (« YOUR CAR ») ; tampon « ✓ NHTSA » à 6,35 s ; la
   glace tourne (6,83-7,45 s), le flanc sort à droite, la voiture rouge (invisible avant la rotation : vérifié sur 4,5 s et 6,5 s)
   entre par la gauche, appel de phares + klaxon à 8,15 s, « BLIND SPOT ». **Fait.**
3. **Régulateur (9,85-11,25 s)** : la patte turquoise du raton monte vers CRUISE (il s'allume en vert), la patte de papa l'écarte
   à 10,38 s (« cruise »), cercle barré rouge. **Fait.**
4. **Page du manuel (11,25-14,6 s)** : texte exact du manuel Mazda3 2026, sans marque ni logo ; surligneur sur « slippery
   roads such as icy or snow-covered » (« on ice ») puis « it may result in an accident » (« crash »). Texte de la page en
   44 px : la lecture à l'aveugle le trouve petit ; le sous-titre porte le sens. **Gardé.**
5. **Compteur (16,85-21,6 s)** : aiguille immobile sur 50 doré (« Past fifty »), puis 50 → 70 ; une volée de pièces et +0,21 $
   à chaque tranche (18,57 / 18,84 / 19,11 / 19,80 s) ; « EVERY +5 MPH = +21¢ » et tampon « ✓ FUELECONOMY.GOV » à 20,2 s. **Fait.**
6. **Chute** : le raton lève les yeux au ciel (21,8 s, « Annoying? Yes. ») ; papa, trois coches (rétro, régulateur barré, pièce)
   sur « Wrong? Never. » ; yeux plissés, sourire, éclat des lunettes sur « Told you. » ; carton à 25,44 s. **Fait.**
7. **Raccords** : quatre retours sur le même plan de papa (même cadre, léger zoom 1,75 → 1,95 de plan en plan, la neige
   apparaît sur « Snow? » et reste) : refrain voulu de la blague. Objets en coupe franche sur la réplique qui les nomme. **Fait.**
8. **Zone sûre** : sous-titres à y = 1500 (au-dessus du cinquième bas), étiquettes entre y = 300 et 1380, carton à y = 420. **Fait.**
9. **Lecture continue** : non lue en vrai temps réel dans le cloud ; séquences à 10 i/s autour des gestes et des coupes.
   Fluidité perçue : **non vérifiée** (à h).

## Lecture à l'aveugle (`lecture_aveugle.json`, Gemini, planche 1 i/s AVEC sous-titres, SANS son)
8/10 lisible au téléphone ; histoire, trois faits et chute compris ; « funny » : reconnaissance du papa qui radote et qui a
raison ; partage : « to my dad ». Défaut cité : texte de la page du manuel petit (voir point 4). Variante assumée : ce format est
porté par les mots, la lecture se fait donc sous-titres visibles (téléphone en silencieux).

## Son (`tools/ecoute_mix.py` sur l'export, `ecoute.json`, carte `/mnt/project-files/videos/papa_dit/carte.png`)
−14,4 LUFS, crête vraie −3,3 dBTP après AAC, 0 écrêtage ; voix recalée à 0,301 s (corrélation 0,97) ; musique −19,7 dB sous
la voix. **0 bloquant, 8 À REVOIR, chacun traité :**
- **door +70 ms, contraste +4,4 dB** : faux positif de bord : le son commence au premier échantillon (−10 dBFS dès les 5
  premières ms, mesuré sur l'export) ; l'outil ne peut pas détecter une attaque sans fenêtre avant 0 s. Le coup de portière
  est grave par nature : éclat aigu ajouté (clic métallique et claque passés au-dessus de 600-900 Hz), 86 % → 63 % sous 300 Hz.
- **stamp1 57 % sous 300 Hz, contraste +7,8 ; slap 59 %, +6,4 ; stamp3 +7,6** : chacun tombe sur un mot (« agrees »,
  « cruise », « about ») ; éclat aigu ajouté sur les trois après le 1er passage ; les monter encore masquerait la voix. Gardés.
- **stamp3 attaque 260 ms** : la volée de pièces qui précède remplit les 0,4 s d'avant (voulu) ; synchro du tampon 0 ms.
- Synchro mesurée : tampon NHTSA +10 ms, klaxon −40 ms, claque +10 ms, page −40 ms, pièces +10/−20/+40 ms, tampon 3 0 ms,
  coches 0 ms (coin2 et check1 : pas d'attaque isolable, masquées par la précédente).
Ce que l'outil ne sait pas : si la voix de papa (Algenib, jamais entendue par h) est drôle et crédible, si les pièces sonnent
« satisfaisantes » ; à juger par h.

## Faits (sources primaires lues le 17/11/2026)
- NHTSA, fiche « Blindzone Glare Elimination Mirror Method » (nhtsa.gov/node/7491) : rétros extérieurs « rotated outward to
  look into the blindzones instead of looking along the sides of the car », ≈ 15° vers l'extérieur. Le film dit « angled out,
  they cover your blind spots » et montre la voiture cachée. **Fait.**
- Manuel Mazda3 2026, « Warnings and Cautions for Using the Cruise Control » : « Do not use the cruise control under the
  following conditions. Otherwise, it may result in an accident. … The vehicle is driven on slippery roads such as icy or
  snow-covered roads, and unpaved roads. » Le film dit « Car manuals warn: on ice, it can cause a crash ». Même consigne dans
  les manuels Nissan (« cold weather driving »). **Fait.**
- FuelEconomy.gov, « Driving More Efficiently » : « each 5 mph you drive over 50 mph is like paying an additional $0.21 per
  gallon for gas » (base 2,94 $/gal). Le film dit « about twenty cents a gallon » et montre +21 ¢ par tranche. **Fait.**
- Locuteurs : F0 ≈ 100 Hz sur les répliques de papa, 160-195 Hz pour la narratrice ; « Told you » plus proche du spectre de
  papa (distance 5,4 contre 8,6). **Fait** (mesure ; pas d'écoute).

## Droits
Dessin Canvas maison ; voix Gemini TTS (Kore + Algenib, même API et mêmes conditions que la voix de la série) ; musique
« Vastness » Mixkit ; 17 bruitages Mixkit réels (Mixkit Sound Effects Free License, sans crédit), provenance dans
`episodes/en_ep65_dadsays/sons.json`. Aucune marque ni logo (la page de manuel ne nomme pas Mazda). **Fait.**

## Limites dites franchement
- La voix de papa est une première : si h la trouve fausse, c'est le défaut principal du film.
- L'humour est écrit, pas joué : papa a trois expressions (sévère, regard dehors, sourire), pas de vrai jeu d'acteur.
- Trois faits en 28 s : chacun dure ≈ 3-5 s ; un spectateur peut retenir la blague sans retenir les chiffres.
