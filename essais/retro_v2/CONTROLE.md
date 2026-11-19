# Contrôle · rétroviseur jour/nuit v2 (en_ep81_mirrortab2) · 19/11/2026

> **ARCHIVÉ, EN PAUSE (h 19/11 18:15Z) : ne pas publier.**

Export contrôlé : `/mnt/project-files/videos/retro_v2/RetroV2_Instagram.mp4` (1080×1920, 30 i/s, 22,87 s).
Chaîne : voix `episodes/en_ep81_mirrortab2/voix.mp3` → `voix/montage.py` → `reperes.js` → `film.html` (rendu_html.mjs, timeline.json)
→ `son.py` → `tools/export.sh`. Forme : `editorial/forme_volant_v2.md` (F1-F10). Script et images clés validés par h (19/11 11:20Z).

## Voix
- 1 requête Gemini TTS (Kore). La prise dure 87,5 s : Kore a d'abord lu des consignes de la direction (0-61 s, même défaut que le
  volant v2), puis le script **mot pour mot** de 62,2 à 87,1 s (faster-whisper small.en). Montage sur cette lecture, sans relance.
  `voix_gemini.py` a encore jugé la prise « propre » (leçon déjà écrite au volant v2 : transcrire chaque prise).
- Débit 4,4 syll/s. Médiane de hauteur 161 Hz (repère du projet pour une Kore féminine : ≥ 170 Hz) : **à l'oreille de h**.
- Fins mesurées (spectateur.py) : 6 phrases, 4 descendantes comme demandé ; **« …at you » et le résultat finissent montants**
  (demandé descendant). Mesure, pas perception.

## Temps (F6, F7)
- « Glare's gone » à 19,90 s = **87,0 %** de 22,87 s (cible 82-88 %) ; dernier mot fini à 21,62 s, film fini 1,25 s après (≤ 1,5 s).
- 22,9 s, 62 mots (F7 : 22-24 s, 60-68 mots).
- Fenêtres de 5 s, son coupé (planche 10 i/s) : 0-5 le rétro **blanchit** (0,06 s), renvoie deux faisceaux, la caméra **plonge** ;
  5-10 le gros faisceau **frappe** l'œil, l'œil **se ferme**, la jauge est au rouge ; 10-15 le rétro est **poussé**, les faisceaux
  **partent**, la voiture de derrière **disparaît** (GONE), puis il revient ; 15-20 la languette est **tirée** (16,85 s), le coin
  **bascule**, le gros faisceau **monte** au plafond, la jauge **tombe** ; 20-22,9 la route **apparaît**. Aucune fenêtre sans verbe d'état.

## Image
- Planche 10 i/s autour de chaque geste et coupe (0-1,4 / 3,8-5,2 / 12,2-13,6 / 15-16,4 / 16,6-17,6 / 18,3-20,5 / 21,2-22,9 s).
- Plongée sans coupe (4,0-4,9 s) : un disque sombre s'ouvre au centre du rétro blanc pendant 2 images ; voulu (même passage que le
  volant), mais il peut se lire comme un trou : **à l'œil de h**.
- Image figée (freezedetect 0,6 s) : aucune.
- Sous-titres à 1 450 px (hors du cinquième bas), jauge en haut ; carton « FLIP THE TAB » à 1 170 px, sans chevauchement.
- Pic (`contraste_pic.py`, 19,90 s, la route apparaît) : luminance ×2,08 sur la médiane (×2,24 sur les 5 s d'avant ; repère 1,4),
  mouvement ×38,9 (repère 15) ; 0 point.

## Son (`ecoute_mix.py` sur l'export ; `ecoute.json`)
- −14,2 LUFS, crête vraie −3,5 dBTP, 0 écrêtage : **0 bloquant**. Musique « Vastness » −20,1 dB sous la voix (−17,4 dans les respirations).
- Sons nets synchronisés : phares 0,06 s (0 ms), coup sur le boîtier 12,36 s (+10 ms), languette 16,85 s (0 ms ; 80 % de l'énergie
  au téléphone, contraste +25,6 dB).
- 3 points À REVOIR gardés, avec la raison (deux essais faits) :
  1. phares : attaque 90 ms. L'éclat d'interrupteur part bien à 0,06 s ; la fenêtre mesurée contient aussi le souffle de la voiture
     et le début de « Headlights » (0,19 s).
  2. et 3. coup sur le boîtier : 76 % sous 300 Hz, contraste +6,4 dB. La fenêtre contient « mirror » (12,45 s) ; l'éclat aigu a été
     monté (+3 dB, passe-haut 900 Hz) sans changer la mesure.
- Ce que l'outil ne sait pas : si les sons sont beaux et justes ; à l'oreille de h.

## Six questions (film-canvas, point 10)
1. Sans le son, à 2 s : le rétro blanc, la jauge GLARE IN YOUR EYES au rouge : « je suis ébloui par le rétro » se lit ; la réponse
   (la languette) n'apparaît qu'à 16 s. Entendu à 2 s : « Headlights behind you. Your mirror » (objet + problème).
2. Aucune phrase, aucun carton ni légende ne dit d'envoyer.
3. Avant 8 s : la plongée dans le miroir (4 s) et le verre en coin (5 s).
4. Orange seulement sur les mots clés et sur la languette au moment du geste ; rouge réservé à la jauge et à GONE.
5. Changement d'état : voir « Temps ».
6. Arrêt du pouce entre 0 et 1,5 s : rupture (le rétro s'allume en blanc avec un éclat à 0,06 s).

## Faits et droits (bloquants)
- Relus à la source le 19/11 : manuel Kia Sportage 2026 US (« Pull the day/night lever toward you to reduce the glare from the
  headlights of the vehicles behind you » ; « Do not adjust the rearview mirror while your vehicle is moving » ; « you lose some
  rearview clarity in the night position »). Repris du dossier de l'ép. 37 : FMVSS 111 S4/S11, brevet US 4 679 906 (≈ 4 % / ≈ 90 %).
- « Shove the mirror away, and the car behind you vanishes too » : géométrie (le rétro ne vise plus la lunette), pas une citation.
- Droits : dessin Canvas maison ; voix Gemini TTS (README) ; sons Mixkit sans attribution (`son.py`, en-tête).

## Non vérifié
- Fluidité en lecture continue et justesse de la voix : à h.
- Lecture à l'aveugle Gemini : non lancée (quota partagé avec les voix du jour).
