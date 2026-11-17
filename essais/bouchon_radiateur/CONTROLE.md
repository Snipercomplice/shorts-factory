# Contrôle qualité · Reel « bouchon de radiateur » (en_ep62_radiatorcap) v1

Fichier contrôlé : `/mnt/project-files/videos/bouchon_radiateur/final/BouchonRadiateur_Instagram.mp4` (28,6 s, 30 i/s, 1080×1920,
−14,3 LUFS, crête vraie −1,7 dBTP). Statuts : **fait** (comment) / **non vérifié** (pourquoi). Claude n'entend pas et n'a pas
lu le MP4 en continu. Publié sans visionnage de h, sur sa consigne du 17/11 01:30Z (« tu dois pouvoir vérifier comme si
c'était moi ») : ce contrôle tient lieu de son regard.

## Recette (`editorial/recette.md`, contrôle 9 de film-canvas)
- **§ 1 sujet** — fait : geste des mains ; enjeu = le corps (liquide bouillant au visage) ; UN geste (laisser refroidir,
  serviette, premier cran, reculer) ; source primaire manuel Kia (même consigne Nissan, Honda, Hyundai) ; pas de Reel publié
  sur ce sujet (version du 15/11 refusée par h, jamais publiée).
- **§ 2 six temps** — fait : 6 phrases, 78 mots, 28,6 s ; 0-4,5 s « you » + objet du geste (bouchon) + problème en cours
  (vapeur, jauge dans le rouge) + vrai son à 0,0 s (sifflement de gaz) + question « OPEN IT? » ; « …right? » joué (la patte
  tourne, « ✓? » à 5,55 s) ; « But » + danger montré en coupe (pression, BOIL, ouverture, ébullition, geyser) ; autorité
  (page du manuel surlignée, texte réel) puis raton inquiet ; « Dad's trick » et le résultat se voit (jauge qui redescend,
  serviette, quart de tour, clic, recul, vapeur sur le côté, bouchon retiré, liquide calme, ✓) ; envoi précis ; carton
  4 mots « COOL. TOWEL. FIRST STOP. ».
- **§ 3 interdits** — fait : pas de question débat, pas de métaphore, pas de carton GUIDE, < 80 mots, < 30 s.
- **Couleurs (h 17/11)** — fait : orange seulement sur le mot clé des sous-titres ; fond sombre ; liquide rose, culasse rouge,
  étiquette jaune, sweat turquoise, chemise rouge de papa, serviette bleue rayée.
- **Écart** — le Dad's trick enchaîne quatre gestes (c'est la consigne du manuel d'un seul tenant) ; le carton les résume.

## Image
1. **Premières secondes** — fait : à 0,1 s le bouchon occupe ≈ 45 % de la largeur, étiquette « NEVER OPEN WHEN HOT » lisible,
   vapeur, jauge rouge clignotante en haut à droite, patte au bord du cadre ; « OPEN IT? » à 0,28 s.
2. **Sans son** — fait : lecture à l'aveugle (Gemini 3.6 Flash, planche muette 1 i/s, `lecture_aveugle.json`, ≈ 2,4 k tokens) :
   histoire, danger et geste tous compris ; 7/10 (pneu 7, appui-tête 5) ; seul point flou : le petit texte de la page du
   manuel (lu par la voix ; le surlignage porte la ligne utile).
3. **Rythme** — fait (images, pas visionnage) : 5 plans ; le plus long (E, papa) 11 s avec 7 événements ; la coupe (7,5 s)
   a 6 événements. Fluidité continue **non vérifiée** (pas de lecteur continu ici) ; images à 5 i/s autour du geyser vues.
4. **Raccords** — fait : A et E même cadre vu de dessus (bouchon au même endroit) ; A→coupe sur le même bouchon et la même
   patte turquoise ; page et raton = coupes franches de ponctuation, comme la pince.
5. **Identité** — fait : univers de la pince (vue de dessus, coupe, page, raton de face), pas de nouvelle palette.
6. **Récompense** — fait : la fin montre le même bouchon ouvert sans geyser, liquide calme, ✓ : réponse au « OPEN IT? ».
7. **Technique** — fait : ffmpeg blackdetect / freezedetect : 0 image noire, 0 image figée ; sous-titres à y = 1500 (au-dessus
   du cinquième bas) ; question et carton dans la zone sûre.

## Son (`ecoute.json`, carte `/mnt/project-files/videos/bouchon_radiateur/carte.png`)
Bilan `tools/ecoute_mix.py` : 0 bloquant, 9 À REVOIR, chacun traité :
- **towelLand −100 ms** — gardé : l'attaque détectée est le mot « towel » de la voix ; le tissu (pointe à 1,42 s du fichier)
  est calé sur l'image.
- **jet contraste +6,6 dB, face +7,7 dB** — gardés : la voix parle dessus (« all at once », « face ») ; monter les chocs
  masquerait les mots (point suivant).
- **face et stop attaque 90 ms** — gardés : éclaboussure et clac réels ; un pop sec (hard_pop) est déjà posé sur le bouchon
  qui saute (11,3 s).
- **fond à moins de 6 dB de la voix à 11, 13 et 20 s** — corrigé en partie (geyser −3 à −4 dB, ducking des bruitages −9 dB) ;
  reste voulu au sommet du geyser ; à juger à l'oreille par h.
- **fond −10,9 dB sous la voix** (cible ≈ −20) — la musique est à −20,0 dB ; ce sont les bruitages des temps forts qui
  remontent la moyenne.
- Synchro : pose, ouverture, ébullition, geyser, visage, raton, crans, premier cran, ✓ calés à ≤ 2 images.
Ce que l'outil ne sait pas : si les sons sont beaux et justes ; à juger par h.

## Faits
- Fait (manuel Kia Sportage 2024, page « Checking the coolant level », lue le 17/11) : « Never attempt to remove the radiator
  cap while the engine is operating or hot… could result in serious personal injury » ; « Wrap a thick towel around it, and
  turn it counterclockwise slowly to the first stop. Step back while the pressure is released ». La page du film cite ce texte
  sans marque ni logo.
- « hotter than boiling » : circuit sous pression (point d'ébullition relevé) ; aucun chiffre dit.
- « it can boil all at once, right into your face » : formulé « can » ; Nissan « pressurised hot water will spurt out and
  possibly cause burning, scalding ».

## Droits
Dessin Canvas maison ; voix Gemini TTS Kore ; musique « Vastness » (Mixkit Stock Music Free License) ; 24 bruitages Mixkit
(Mixkit Sound Effects Free License, sans crédit ; `episodes/en_ep62_radiatorcap/sons.json`). Aucun crédit en légende.

## Productivité
Coût : contexte du fil élevé (≈ 250 k tokens relus par appel selon le coordinateur) ; rendus 2 × 6,7 min (0 token) ; 2 appels
Gemini (transcription, lecture à l'aveugle) + 1 TTS. Non automatisé : calage mot à mot (faster-whisper installé à la main,
puis recalage sur l'enveloppe : les mots de Whisper « base » étaient décalés de 0,3-0,5 s).
