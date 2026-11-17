# Contrôle qualité · Reel « quiz des voyants » (en_ep64_oilquiz) v1

Fichier contrôlé : `/mnt/project-files/videos/quiz_voyants/final/QuizVoyants_Instagram.mp4` (30,9 s, 30 i/s, 1080×1920,
−14,0 LUFS, crête vraie −2,0 dBTP). Statuts : **fait** (comment) / **non vérifié** (pourquoi). Claude n'entend pas et n'a pas
lu le MP4 en continu. Publié sans visionnage de h, sur sa consigne du 17/11 01:30Z (« tu dois pouvoir vérifier comme si
c'était moi ») : ce contrôle tient lieu de son regard.

## Forme et recette
- **Forme voulue : QUIZ** (3e des 5 Reels « radicalement différents ») — fait : question écrite à 1,0 s « WHICH ONE = STOP NOW? »,
  voyants numérotés, compte à rebours muet 3-2-1 de 4,9 à 6,8 s (tic réel, musique coupée), deux pièges éliminés à l'image et
  à la voix, révélation à 16,6 s.
- **Six temps de la recette, dans l'ordre** — fait : « you » + objet (tableau de bord, pattes sur le volant) + vrai son à
  0,0 s (bip d'alerte, voyant moteur allumé dès la 1re image) ; « …right? » à 8,6 s (anneau + « ✓? » sur le voyant moteur) ;
  « But » à 9,2 s ; autorité (page du manuel surlignée, texte réel de Honda) puis danger montré (coupe du palier) et raton
  inquiet ; « Dad's rule » à 23,7 s : warnings, compteur à 0, START/STOP, tout s'éteint (« ENGINE OFF »), jauge sortie, l'huile
  est sous MIN (« LOW ») ; envoi précis « someone who ignores dashboard lights » ; carton 4 mots « RED LIGHT? ENGINE OFF. ».
- **Écarts** — durée 30,9 s et 80 mots (recette : 27-29 s, 65-80 mots) : le trou du quiz (2 s) est la forme même ;
  l'autorité vient avant le danger montré (la voix dit « Car manuals warn: low oil pressure can seriously damage your engine »
  d'un seul tenant).
- **Interdits § 3** — fait : la question est un quiz à réponse vraie (pas un débat « Should you…? ») ; pas de métaphore, pas de
  carton GUIDE.
- **Couleurs (h 17/11)** — fait : orange seulement sur le mot clé des sous-titres ; fond sombre ; voyants ambre et rouge,
  cadrans cyan et rose, sweat turquoise, chemise rouge de papa, huile dorée.

## Image
1. **Premières secondes** — fait : à 0,0 s le voyant moteur est allumé (ambre, case de 290 px ≈ 27 % de la largeur, ×1,1 de
   zoom) ; burette à 0,42 s, voiture ESC à 0,84 s ; question à 1,0 s. Trois objets côte à côte : aucun n'atteint la moitié de la
   largeur (choix du quiz).
2. **Sans son** — fait : lecture à l'aveugle (Gemini 3 Flash preview, planche muette 1 i/s, `lecture_aveugle.json`, ≈ 2,5 k
   tokens) : voyant d'huile, manuel, métal contre métal, raton, moteur coupé, jauge : tout compris ; 7/10 (bouchon 7, pneu 7) ;
   flou : pourquoi le témoin ESC est allumé (dit par la voix et l'étiquette, retirées en muet) et le petit texte de la page.
3. **Rythme** — fait (séquences à 10 i/s autour de 0-1,2 s, 16,3-17,5 s, 20,4-21,6 s, 25,5-26,7 s, 26,5-27,7 s) : un événement
   au moins toutes les 1,5 s ; le trou du quiz porte trois chiffres qui battent. Fluidité continue **non vérifiée**.
4. **Raccords** — fait : A→D même tableau de bord (la caméra se déplace de case en case, pas de coupe) ; F reprend le même
   tableau avec les pattes de papa ; page, coupe, raton, jauge = coupes franches de ponctuation, comme la pince.
5. **Identité** — fait : univers de la série (raton, papa, page du manuel, sous-titres), pas de nouvelle palette.
6. **Récompense** — fait : la réponse (16,6 s) est le plan le plus fort (poussée de caméra, halo rouge, « STOP NOW », coup
   métallique) ; la fin montre la cause trouvée (huile sous MIN) et le geste en carton.
7. **Technique** — fait : ffmpeg blackdetect / freezedetect : 0 image noire, 0 image figée ; sous-titres à y = 1500 ; question,
   compte à rebours et carton dans la zone sûre. Défaut corrigé avant livraison : la patte de papa ne tenait pas la jauge pendant
   qu'elle sortait (vu sur la séquence à 10 i/s) ; elle monte maintenant avec la lame.

## Son (`ecoute.json`, carte `/mnt/project-files/videos/quiz_voyants/carte.png`)
Bilan `tools/ecoute_mix.py` : 0 bloquant (une crête vraie à −0,8 dBTP corrigée par un limiteur suréchantillonné ×4 dans
`son.py`), 13 À REVOIR, chacun traité :
- **pop1 −110 ms, pick −50 ms** — gardés : l'attaque détectée est la voix (« Three » à 0,33 s, « pick » à 7,6 s) ; les sons
  sont posés sur l'image (bip à 0,42 s, clic à 7,70 s).
- **red contraste +6,5 dB, attaque 150 ms ; press 68 % sous 300 Hz, attaque 150 ms ; dmg contraste +4,7 dB** — gardés : les
  trois chocs tombent sur un mot (« red », « engine », « damage ») et l'outil mesure la voix avec eux ; la carte montre l'éclat
  large bande à 16,62 s et le clic à 25,78 s. Monter les chocs masquerait les mots.
- **fond à moins de 6 dB de la voix à 0, 16, 21 et 22 s** — voulu : bip à 0,0 s (le vrai son de l'ouverture), coup de la
  révélation, raclement et étincelles du palier ; à 6 s ce sont les tics du quiz avant la reprise de la voix.
- **fond −10,4 dB sous la voix** (cible ≈ −20) — la musique est à −19,7 dB ; ce sont les bruitages des temps forts qui
  remontent la moyenne (même cas que le bouchon).
- Synchro : 3 bips, 3 tics, ✓?, révélation, raclement, relais des warnings, bouton à 0 image ; quiz audible (tics −1 dB par
  rapport à la voix, ralenti moteur dessous, musique coupée).
Ce que l'outil ne sait pas : si les sons sont beaux et justes (bip d'alerte « vintage » à 1,3 kHz, raclement, étincelles de
soudure) ; à juger par h.

## Faits
- Fait (Honda, « If the Low Oil Pressure Indicator Comes On », lu le 17/11) : NOTICE « Running the engine with low oil pressure
  can cause serious mechanical damage almost immediately » ; garer, couper le moteur, vérifier le niveau. La page du film cite ce
  texte sans marque ni logo.
- Fait (Kia Sportage 2023, « Warning lights ») : témoin de pression d'huile = s'arrêter, couper le moteur, vérifier le niveau ;
  Mazda CX-5 2022 : le témoin d'huile est dans « Stop Vehicle in Safe Place Immediately ».
- Fait (Honda, « Malfunction Indicators ») : voyant moteur fixe = antipollution ou bouchon d'essence (« STEADY = CHECK SOON ») ;
  clignotant = s'arrêter : le film dit « steady ».
- Fait (Kia NQ5 « Indicator lights ») : le témoin ESC clignote pendant que l'ESC agit (« FLASHING = IT'S WORKING »).
- Illustration : la coupe du palier (film d'huile, contact métal, étincelles) et le niveau « LOW » (une pression basse peut aussi
  venir de la pompe ; les exceptions sont écrites dans `publication.json`).

## Droits
Dessin Canvas maison ; voix Gemini TTS Kore ; musique « Vastness » (Mixkit Stock Music Free License) ; 17 bruitages Mixkit
utilisés sur 22 pris (Mixkit Sound Effects Free License, sans crédit ; `episodes/en_ep64_oilquiz/sons.json`) ; pas de
clock_single ni cooking_bell. Aucun crédit en légende.

## Productivité
2 rendus complets (5,5 min chacun, 0 token) ; 1 TTS ; 3 appels Gemini (transcription de contrôle, lecture à l'aveugle ; 2 refus
429) ; faster-whisper small.en installé dans le cloud (lecture par tableau numpy : PyAV refuse le fichier). Non automatisé :
choix des pauses du montage voix, choix des sons.
