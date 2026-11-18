# Contrôle · volant bloqué v2 (en_ep78_wheellock2) · 18/11/2026

Export contrôlé : `/mnt/project-files/videos/volant_v2/VolantV2_Instagram.mp4` (1080×1920, 30 i/s, 22,53 s, 23 Mo).
Chaîne : voix `episodes/en_ep78_wheellock2/voix.mp3` → `voix/montage.py` → `reperes.js` → `film.html` (rendu_html.mjs, timeline.json)
→ `son.py` → `tools/export.sh`. Identifiant passé de en_ep76 à en_ep78 (en_ep76 = air recyclé, en_ep77 = roues droites).

## Voix
- 1 requête Gemini TTS (Kore, direction par phrase). La prise dure 80,8 s : Kore a d'abord improvisé (« It's locked », « See that? »,
  « please. Okay. ») et lu à voix haute des consignes (« Quiet satisfaction. Three short beats… », dont un passage absent du script),
  puis a lu le script **mot pour mot** de 55,1 à 80,3 s (faster-whisper small.en). Montage sur cette lecture finale, sans relance
  (quota 10/jour). `tools/voix_gemini.py` a jugé la prise « propre » : son contrôle ne voit pas l'improvisation (leçon).
- Débit 4,6 syll/s ; pauses resserrées dans le hook (règle 2 s) ; souffles du script (0,3-0,5 s) avant chaque phrase.
- Fins mesurées (spectateur.py) : 5 descendantes sur 6 comme demandé ; **« Pin out. Key turns. Engine on. » finit montante (+1,8 dt)**
  alors que le script demande descendante. Mesure, pas perception : l'oreille de h tranche.

## Temps (T4, T5)
- « Pin out » à 19,04 s = **84,5 %** de 22,54 s (cible 82-88 %) ; « Engine on » finit à 21,29 s, film fini 1,25 s après (≤ 1,5 s).
- Écart à la recette (24-27 s, 55-72 mots) : 22,5 s pour 66 mots, parce que la voix est rapide (4,6 syll/s) ; le film suit la voix.
- Fenêtres de 5 s, son coupé (planches 10 i/s) : 0-5 la clé bute, le volant tire, le moyeu rougit ; 5-10 la clé sort, le pêne **tombe**
  dans le cran (8,26 s), le volant tourne, la jauge **monte** ; 10-15 **coincé**, la clé tente puis force, la jauge **passe au rouge** ;
  15-20 les gants remuent le volant, la jauge **tombe** par paliers, le pêne **remonte** (FREE, 19,09 s) ; 20-22,5 la clé **tourne**,
  le moteur **part**, les phares **inondent** le plan. Aucune fenêtre sans verbe d'état.

## Image
- Planches 10 i/s autour de chaque geste et coupe (0-1,4 / 4,5-5,9 / 7,9-9,3 / 14,6-16 / 18,5-21,7 / 21,2-22,5 s) : la clé bute dès
  0,06 s ; plongée dans le moyeu sans coupe (4,8-5,7 s) ; écran partagé à 15,18 s ; coupe de sortie à 18,79 s ; carton « WIGGLE + TURN »
  à 21,04 s au-dessus du sous-titre « Engine on. », sans chevauchement.
- Image figée (freezedetect 0,6 s) : une seule, 6,23-6,90 s (plan de la colonne qui attend la sortie de la clé, voix en cours) ; gardée.
- Sous-titres à 60 % de la hauteur, jauge en haut : rien dans le cinquième bas.
- Pic (`contraste_pic.py` à 20,79 s, phares) : luminance ×5,04 sur les 5 s d'avant (seuil 1,4), mouvement ×120,9 (seuil 15) ; 0 point.

## Son (`ecoute_mix.py` sur l'export ; `ecoute.json`)
- −14,5 LUFS, crête vraie −3,1 dBTP, 0 écrêtage : **0 bloquant**. Musique « Vastness » −19,9 dB sous la voix (−17,8 dans les
  respirations) ; fond pendant la voix −16,0 dB.
- Sons nets : clac de la clé 0,06 s (synchro 0 ms) ; pêne 8,26 s (claquement déplacé de 0,12 s dans le silence après « out » :
  contraste téléphone passé de 7,6 à 8,2 dB) ; démarreur 20,64 s (synchro 0 ms ; seule la fin du lancement est gardée, le moteur prend
  avec les phares). Ambiance : vent d'hiver et rue lointaine filtrés par la caisse, −5 dB dans la colonne.
- 3 points À REVOIR gardés, avec la raison :
  1. clac de la clé : 65 % de l'énergie sous 300 Hz. La fenêtre mesurée contient « Your » (la voix part à 0,06 s avec le clac) ; le clac
     lui-même est filtré au-dessus de 900 Hz.
  2. moteur qui prend (20,79 s) : 67 % sous 300 Hz. Un moteur qui démarre est grave ; un éclat aigu ajouté ferait un 4e son net.
  3. à 21 s, fond à 6 dB de la voix : la seconde 21-22 ne contient que la fin de « on. » (21,29 s) ; le démarreur est baissé de 5 dB
     sous la voix.
- Ce que l'outil ne sait pas : si les sons sont beaux et justes ; à l'oreille de h.

## Six questions (film-canvas, point 10)
1. Sans le son, à 2 s : contacteur LOCK/ON/START, la clé qui bute, le volant qui tire : « la clé ne tourne pas » se lit ; la réponse
   (le pêne) n'est pas montrée avant 5,2 s. Entendu à 2 s : « Your key won't turn, your wheel » (objet + problème ; l'enjeu « stealing »
   arrive à 4,1 s).
2. Destinataire sans consigne : aucune phrase, aucun carton ni légende ne dit d'envoyer.
3. Avant 8 s : deuxième raison de rester = la plongée dans la colonne et le pêne d'acier (5,2 s).
4. Couleur : orange seulement sur les mots clés des sous-titres ; rouge réservé au pêne sous charge et à la jauge.
5. Changement d'état : voir « Temps ».
6. Arrêt du pouce entre 0 et 1,5 s : rupture sonore (clac métallique à 0,06 s) + trou de curiosité (« Your key won't turn. »).

## Faits et droits (bloquants)
- Relus à la source le 18/11 : Kia XCeed 2021 ch. 6 (« The steering wheel locks to protect against theft » ; « turn the key while
  turning the steering wheel right and left to release the tension ») ; Honda Jazz 2016, Ignition Switch (« turn the key while moving
  the steering wheel left and right. The steering wheel will unlock »).
- « Forcing it jams it harder » : déduction du principe (la tension sur le pêne retient la clé ; les manuels disent de la relâcher), pas
  une citation. Script accepté par h au pitch.
- Droits : dessin Canvas maison ; voix Gemini TTS (déjà au README) ; sons Mixkit sans attribution (`episodes/en_ep78_wheellock2/sons.json`).

## Non vérifié
- Fluidité en lecture continue et justesse de la voix : à h (Claude n'entend pas et ne lit pas le MP4 en continu).
- Lecture à l'aveugle Gemini : non lancée (quota partagé avec les voix du jour).
