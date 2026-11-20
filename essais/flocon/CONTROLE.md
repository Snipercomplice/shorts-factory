# Contrôle · le flocon à 4 °C (en_ep89_snowflake) · 20/11/2026

Export contrôlé : `/mnt/project-files/videos/flocon/Flocon_Instagram.mp4` (1080×1920, 30 i/s, 29,1 s). Forme exacte de la
buée (en_ep87), seul le sujet change (h 20/11 15:46Z, carte « le flocon seul » 16:01Z). Degrés dits en Celsius, écrits
« 4 °C » puis « 39 °F », « 0 °C / 32 °F » (h 16:02Z). Pas de pièce qui parle (aucune n'est fautive : le flocon a raison).
Chaîne : `episodes/en_ep89_snowflake/script.json` → voix (1 requête Gemini TTS, Kore) → `voix/montage.py` (respirations
resserrées, tempo 1,0 ; une phrase doublée par Kore et une phrase hors place sautées au montage) → `reperes.js` →
`film.html` (rendu_html.mjs, timeline.json) → `son.py` → `tools/export.sh`.
Couverture : `episodes/en_ep89_snowflake/images/couverture.jpg` (« SNOWFLAKE / AT 4 °C? », image muette à 3,4 s).
**Reprise du 20/11 17:45 Bruxelles** (h : « le signal du flocon n'est pas un vrai signal, les gens vont partir ») : l'afficheur
inventé (flocon bleu lumineux dans un cadre, deux unités) est remplacé par un combiné réaliste : deux cadrans gradués à
aiguille rouge, écran central avec le pictogramme réel (flocon blanc plein à branches coupées net, celui de Volkswagen,
https://www.volkswagen.co.uk/en/owners-and-services/my-car/warning-light/electric-outside-temperature-colder-than--4c--39f.html,
relevé le 20/11) à côté de « 4.0 °C », kilométrage, jauge. Une seule unité à l'écran comme sur une vraie voiture ; le
Fahrenheit est écrit par nous dans un repère au-dessus (« 4 °C = 39 °F », puis « ice: 0 °C = 32 °F »). Le flocon clignote
à l'allumage (notice Mazda : l'affichage clignote).

## Voix
- Kore a lu le script mot pour mot (faster-whisper small.en) sauf une écoute douteuse : « So why warn at four? » est
  transcrit « warn it for? ». Le sous-titre écrit « at four? ». L'oreille de h tranche.
- 80 mots (buée 75), voix 28,0 s (buée 28,8), film 29,1 s (buée 29,8).
- Porte des 2 s (moteur à scripts) : passée (« A snowflake lit up on my dash » : objet + problème à 1,09 s).
- Fins mesurées (spectateur.py) : « but », « ask », « manual », « geste » ne tombent pas comme le script le demande. Mesure
  seulement.

## Contrôle d'assemblage (h 20/11 13:31Z, 2e Reel de la série de 8)
1. **À 0,3 s, à la place du spectateur** : vue du conducteur, l'écran du combiné en grand (flocon qui vient de s'allumer avec son
   bip à côté de « 4.0 °C », repère « 4 °C = 39 °F »), la route et le pont dans le pare-brise, la main gantée sur le volant. **Limite** : le
   geste du film est un pied qu'on lève ; il ne se voit pas à 0,3 s. Ce qui le porte : l'aiguille du compteur (stable
   jusqu'à 22,9 s, puis elle descend avant le pont). Point tenu à moitié.
2. **Une scène, pas des couches** : 2 décors (habitacle ; coupe de côté du pont). Au plus 2 éléments de texte à la fois,
   sous-titre compris : sous-titre + repère « 4 °C = 39 °F » (puis « ice: 0 °C = 32 °F ») ; sous-titre + étiquette du thermomètre ; sous-titre +
   étiquette du manuel ; sous-titre + carton. L'afficheur du tableau de bord est l'objet du film, pas un calque.
   Aucun plan hors de la situation avant 5 s (la coupe arrive à 8,0 s).
3. **Balayage H+1 ≤ 24 %** et **audition ≥ 1 000 comptes à H+3** : à lire après la sortie.

## Six questions (film-canvas, point 10)
1. **Sans le son, à 2 s** : un combiné de voiture, un flocon blanc qui clignote à côté de « 4.0 °C », le repère « 4 °C = 39 °F », de nuit, un pont éclairé devant.
   **Texte = voix** de 0 à 3 s (l'OCR lit le combiné, le repère et les sous-titres).
2. **Destinataire, sans consigne** : celui qui roule tôt le matin avec ce voyant allumé. Aucun envoi dit.
3. **Questions en chaîne** :
   | s | phrase | question ouverte | à l'image |
   |---|---|---|---|
   | 0-3,7 | A snowflake lit up on my dash. It was four degrees Celsius. | pourquoi une alerte au-dessus de zéro ? | flocon + « 4.0 °C », repère « 4 °C = 39 °F » |
   | 4,2-7,9 | Water freezes at zero, so I kept my speed. Anyone would, right? | qu'est-ce qui cloche ? | repère « ice: 0 °C = 32 °F » ; plan large, aiguille stable, le pont approche |
   | 8,2-12,0 | But my car reads the air. The bridge ahead was already colder. | pourquoi le pont ? | plongée blanche, coupe de côté : le capteur du pare-chocs, puis le tablier à −1 °C / 30 °F |
   | 12,4-13,7 | So why warn at four? | (dite) | anneau en pointillés : capteur, tablier, vide dessous |
   | 14,1-17,8 | Because a bridge has cold air above and below. It freezes first. | et ma voiture le sait ? | air froid dessus et dessous, sol tiède sous la route, le givre prend sur le tablier |
   | 18,4-21,0 | Mazda's manual says it warns of possible icy roads. | je fais quoi ? | afficheur en gros plan, étiquette du manuel |
   | 21,5-25,5 | Snowflake on: slow down before the bridge, not on it. | ça passe ? | l'aiguille descend avant le pont, puis le joint passe sans coup de frein |
   | 25,8-27,9 | The road looked wet. The snowflake knew better. | (résolue) | le tablier brille comme mouillé ; carton |
   Plus long passage sans question nouvelle : moins de 5 s. Réponse dite à 14,1 s, après la question.
4. **Couleur** : orange seulement sur les mots clés, le tablier sous zéro (étiquette −1 °C, liseré du givre).
5. **Changement d'état** (fenêtres de 5 s) : 0-5 le flocon **s'allume** et **clignote**, le repère **change** (4 °C puis 0 °C) ; 5-10 la caméra
   **recule**, la vue **blanchit**, le capteur **émet** ; 10-15 le thermomètre **passe sous zéro**, l'anneau **hésite**,
   l'air **circule** ; 15-20 le givre **prend** ; 20-25 l'aiguille **descend**, le joint **claque** ; 25-29 le carton **tombe**.
6. **Ce qui arrête le pouce entre 0 et 1,5 s** : un voyant que le spectateur a déjà vu sur son propre combiné s'allume avec son bip. **Faiblesse mesurée** contre
   la buée : image plus sombre à 0 s (luminance 35 contre 61) et objet plus petit (17 % de l'image contre 38 %).

## Image et raccords
- Planches (`spectateur/planche_0-3s.jpg`, `planche_film.jpg`) relues : 2 coupes franches (vers 7,7 et 18,2 s), mouvement médian
  1,6 (buée 1,7).
- Pic (`contraste_pic.py` à C, la plongée « But ») : luminance ×5,3, mouvement ×45 sur la médiane : 0 point.
- La coupe du pont est un **schéma de principe**. « −1 °C / 30 °F » sur le tablier est un chiffre d'illustration (un
  tablier sous zéro alors que l'air est à 4 °C), il ne vient d'aucune mesure citée.

## Son (`ecoute_mix.py` sur l'export)
- −14,0 LUFS, crête vraie −3,7 dBTP, 0 écrêtage : 0 bloquant, 0 à revoir. Musique « Vastness » −20,0 dB sous la voix.
- Sons nets : bip de l'alerte à 0,03 s ; givre qui prend (la musique se retire) ; joint du pont à 24,8 s (écart 4 ms).

## Faits et droits (bloquants)
- Relus à la source le 20/11 : Mazda CX-5 (« Warns the driver of the possibility of icy roads […] lower than about
  4 °C (39 °F), a beep sound is heard once and the outside temperature display flashes », « Some Models ») ;
  Volkswagen UK (flocon sous +4 °C / +39 °F) ; NWS (« cold air surrounds the bridge both above and below », « SLOW DOWN!
  And do it before you cross the bridge — changing speed on ice is dangerous »).
- Le voyant n'existe pas sur toutes les voitures : dit dans la légende (« Not every car has this light »).
- Sons Mixkit (licence Sound Effects Free, sans attribution) ; voix Gemini TTS ; dessin maison.

## Non vérifié
- Fluidité perçue, justesse de la voix, « at four » à l'oreille : à vérifier par h.
- Légende : format habituel (résumé du Reel). Le nouveau format proposé à h le 20/11 (question, source, mots de recherche)
  attend son accord.
