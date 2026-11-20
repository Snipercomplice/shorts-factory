# Contrôle · buée malgré le chauffage (en_ep87_defog) · 20/11/2026

Export contrôlé : `/mnt/project-files/videos/buee/BueeClim_Instagram.mp4` (1080×1920, 30 i/s, 29,8 s). Forme exacte de la
jauge (en_ep86), seul le sujet change (h 20/11 11:07Z) ; règle de sujet du 20/11 (un truc que fait ta voiture et que tu
ignores : la clim est le seul organe qui sèche l'air). Pas de pièce qui parle (aucune n'est fautive).
Chaîne : `episodes/en_ep87_defog/script.json` → voix (1 requête Gemini TTS, Kore) → `voix/montage.py` (respirations
resserrées, atempo 1,05) → `reperes.js` → `film.html` (rendu_html.mjs, timeline.json) → `son.py` → `tools/export.sh`.
Couverture : `episodes/en_ep87_defog/images/couverture.jpg` (« WINDSHIELD / FOGGED UP? », image muette à 0,3 s).
Même sujet que en_ep39_defog (14/11) : validé par h mais jamais publié sur IG (créneau cédé à la pince, FB supprimé).

## Voix
- Kore a lu le script mot pour mot (faster-whisper small.en, `voix/narr/mots.json`), 32,6 s brut → 28,8 s monté.
- 75 mots (jauge 69), voix 28,8 s (jauge 27,7), film 29,8 s (jauge 28,7) : 1 s de plus.
- Porte des 2 s (moteur à scripts) : passée (« My windshield kept fogging up » : objet + problème à 1,3 s).
- Fins mesurées (spectateur.py) : plusieurs phrases finissent montantes là où le script les veut descendantes. C'est une mesure : l'oreille de h tranche.

## Six questions (film-canvas, point 10)
1. **Sans le son, à 2 s** : un pare-brise embué de nuit, une traînée essuyée qui se referme, une goutte qui coule à 0,3 s, le
   cadran de chauffage à fond en orange sous la vitre. **Texte = voix** de 0 à 3 s : l'OCR ne lit que les sous-titres (le
   bouton A/C porte un flocon dans les plans larges, pas de texte).
2. **Destinataire, sans consigne** : celui qui part au travail le matin d'hiver, vitres embuées. Aucun envoi dit.
3. **Questions en chaîne** :
   | s | phrase | question ouverte | à l'image |
   |---|---|---|---|
   | 0-3,1 | My windshield kept fogging up. The heat was on full. | pourquoi le chauffage à fond ne suffit pas ? | buée + cadran orange |
   | 3,5-7,1 | So I cranked it and wiped it. Anyone would, right? | qu'est-ce qui cloche ? | cadran contre la butée, la traînée se ré-embue ; bande du haut pleine |
   | 7,5-11,6 | But heat doesn't dry the air. My breath kept hitting cold glass. | alors qu'est-ce qui sèche ? | plongée blanche dans la buée, coupe : l'eau des respirations se pose sur la vitre froide ; gouttelettes en gros plan |
   | 12,1-13,5 | So what dries it? | (dite) | anneau en pointillés qui hésite entre les commandes |
   | 13,7-17,4 | The A/C. Its cold coil pulls the water out first. | la clim en hiver, vraiment ? | le bouton s'allume ; coupe du bloc : l'évaporateur capte l'eau, elle coule par le drain |
   | 18,0-20,8 | Mazda's manual says run it in cold weather to defog. | quoi appuyer exactement ? | bloc entier, thermomètre froid, étiquette du manuel |
   | 21,4-25,8 | Defrost on, A/C on, outside air. Keep the heat high. | ça dégage ? | 3 boutons pressés, puis la buée recule du bas vers le haut |
   | 26,2-28,6 | The heater was fine. It just can't dry air. | (résolue) | pare-brise net, la ville se voit ; carton A/C ON |
   Plus long passage sans question nouvelle : moins de 5 s. Réponse dite à 13,7 s, après « So what dries it? ».
4. **Couleur** : orange seulement sur le cadran au maximum (l'erreur), le liseré de la bande quand la vitre est embuée, les mots clés et le carton.
5. **Changement d'état** (fenêtres de 5 s) : 0-5 la goutte **coule**, la traînée **se referme**, le cadran **force** ; 5-10 la
   manche **essuie**, la vue **blanchit**, l'air **longe** la vitre ; 10-15 les gouttes **se posent**, l'anneau **hésite**, le
   bouton **s'allume** ; 15-20 l'eau **coule** au drain, la caméra **recule** ; 20-25 les boutons **s'allument**, la buée
   **recule** ; 25-29,8 la ville **apparaît**. Aucune fenêtre sans verbe.
6. **Ce qui arrête le pouce entre 0 et 1,5 s** : le pare-brise opaque (on ne voit pas la route) alors que le chauffage est à fond + la goutte qui coule à 0,3 s.

## Image et raccords
- Planches à 10 i/s (0-1,6 / 6,6-8,2 / 13,6-15,2 / 24,4-26,0 s) : B→C plongée dans la buée (tout blanchit, la coupe sort du blanc) ; E→E2 plongée dans le bouton A/C ; G2 : la buée recule du bas vers le haut.
- Pic (`contraste_pic.py` à C, la plongée « But ») : luminance et mouvement ×33,8 sur la médiane : 0 point.
- Bande du haut (pare-brise miniature, part embuée) visible de 3,2 à 11,8 s puis de 24,6 à 26,0 s.
- Le bloc de clim est un schéma de principe (évaporateur, drain, radiateur de chauffage).

## Son (`ecoute_mix.py` sur l'export)
- −14,0 LUFS, crête vraie −3,5 dBTP, 0 écrêtage : 0 bloquant, 0 à revoir. Musique « Vastness » −19,8 dB sous la voix.
- Sons nets : goutte 0,3 s ; clic du bouton A/C + compresseur ; souffle qui monte pendant que la buée recule (la musique se retire).

## Faits et droits (bloquants)
- Relus à la source le 20/11 : Mazda3 2024 (« Operate the air conditioner in cool or cold weather to help defog the
  windshield and side windows » ; déshumidifier sans régler sur froid) ; Kia 2026 (A/C sélectionnée automatiquement en
  désembuage). Légende : « many cars switch the A/C on by themselves in defrost mode ».
- Sons Mixkit (licence Sound Effects Free, sans attribution) ; voix Gemini TTS ; dessin maison.

## Non vérifié
- Fluidité perçue et justesse de la voix : à vérifier par h.
