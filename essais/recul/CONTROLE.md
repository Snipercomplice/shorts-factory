# Contrôle · caméra de recul entre deux SUV (en_ep88_backupcam) · 20/11/2026

Export contrôlé : `/mnt/project-files/videos/recul/MarcheArriere_Instagram.mp4` (1080×1920, 30 i/s, 28,4 s). Forme exacte de la
jauge (en_ep86), seul le sujet change (h 20/11 11:07Z) ; règle de sujet du 20/11 (un truc que fait ta voiture et que tu
ignores : la caméra et les capteurs ne voient pas l'allée entre deux SUV). Pièce qui parle : le capteur de recul (Charon), fautif naturel.
Chaîne : `episodes/en_ep88_backupcam/script.json` → voix (2 requêtes Gemini TTS : Kore narratrice, Charon capteur) →
`voix/montage.py` (respirations resserrées, atempo 1,05) → `reperes.js` → `film.html` (rendu_html.mjs, timeline.json) →
`son.py` → `tools/export.sh`.
Couverture : `episodes/en_ep88_backupcam/images/couverture.jpg` (« BACKUP CAMERA / SAID CLEAR? », vue de dessus à 8,3 s :
le cône de la caméra bouché par les SUV, la voiture orange dans l'angle mort).

## Voix
- Kore et Charon ont lu le script mot pour mot (faster-whisper small.en, `voix/narr/mots.json`, `voix/pan/mots.json`), 27,5 s monté.
- 81 mots (jauge 69, recette 65-80), voix 27,5 s (jauge 27,7), film 28,4 s (jauge 28,7) : un mot de trop au-dessus de la fourchette, durée dans la forme.
- Porte des 2 s (moteur à scripts) : passée (« My backup camera said clear » : objet + problème à 1,7 s).
- Fins mesurées (spectateur.py) : « thirty percent of the time » et la dernière phrase finissent montantes (demandées descendantes) ; « So how do you get out? » finit descendante (demandée montante). C'est une mesure : l'oreille de h tranche.

## Six questions (film-canvas, point 10)
1. **Sans le son, à 2 s** : l'écran de la caméra de recul la nuit, lignes de guidage vert/jaune/rouge, les flancs noirs des
   deux SUV qui bouchent les côtés ; à 0,35 s une voiture orange traverse la fente derrière (phares + klaxon), elle repasse à
   2,4 s sur « A car was right behind me ». **Texte = voix** de 0 à 3 s (aucun autre texte à l'écran).
2. **Destinataire, sans consigne** : celui qui se gare en marche avant au supermarché ou au bureau, entre deux gros véhicules. Aucun envoi dit.
3. **Questions en chaîne** :
   | s | phrase | question ouverte | à l'image |
   |---|---|---|---|
   | 0-3,8 | My backup camera said clear. A car was right behind me. | comment elle a pu la rater ? | écran de recul, voiture orange dans la fente |
   | 4-6,2 | I trusted the screen. Anyone would, right? | qu'est-ce qui cloche ? | on recule en suivant l'écran ; bande du haut (allée vue) qui rétrécit |
   | 6,4-10,4 | But between two SUVs, it can't see the lane until I'm already in it. | alors on fait comment ? | plongée dans l'écran, vue de dessus : cône bouché par les SUV, voiture fantôme orange |
   | 10,5-13,6 | (capteur) Don't look at me. I can't see past that SUV. | même les capteurs ? | ondes du capteur arrêtées par le flanc du SUV |
   | 13,7-19,1 | AAA tested these alerts between SUVs. They missed passing cars thirty percent of the time. | combien de fois ? | 10 essais, 3 ratés en orange, étiquette « AAA TESTING » |
   | 19,2-20,9 | So how do you get out? | (dite) | anneau en pointillés sur la place |
   | 21,1-23,7 | Back in when you arrive, while the spot's empty. | ça change quoi ? | on rentre en marche arrière dans la place vide |
   | 24-27 | The camera wasn't lying. It just can't see sideways. | (résolue) | sortie en marche avant, on voit l'allée, la voiture orange passe devant ; carton BACK IN |
   Plus long passage sans question nouvelle : 5,4 s (le test AAA, porté par les 10 essais qui tombent un à un). Réponse dite à 21,1 s, après « So how do you get out? ».
4. **Couleur** : orange seulement sur la voiture qui passe (le danger), les ratés AAA, les mots clés et le carton.
5. **Changement d'état** (fenêtres de 5 s) : 0-5 la voiture **traverse**, la lumière **balaie** l'habitacle ; 5-10 la caméra
   **plonge**, la voiture **recule**, le fantôme **passe** ; 10-15 les ondes **butent**, les essais **commencent** ; 15-20 les
   ratés **s'allument** ; 20-25 la voiture **entre** en marche arrière puis **ressort** ; 25-28,4 la voiture orange **passe**, le carton **tombe**. Aucune fenêtre sans verbe.
6. **Ce qui arrête le pouce entre 0 et 1,5 s** : le klaxon + les phares d'une voiture qui traverse un écran qui « dit » vide.

## Image et raccords
- Planches (spectateur) : A→B on recule en suivant l'écran ; B→C plongée blanche dans l'écran, la vue de dessus sort du blanc ; G→H on rentre en arrière, on ressort en avant.
- Pic (`contraste_pic.py` à C, la plongée « But ») : luminance ×4,5, mouvement ×40 sur la médiane : 0 point.
- La voiture orange de l'ouverture redessinée lisible (carrosserie, vitres, roues, phare) après la première planche où elle n'était qu'un halo.
- Le test AAA est un schéma de principe (10 essais, 3 ratés = 30 %) ; les SUV et le cône sont schématiques.

## Son (`ecoute_mix.py` sur l'export)
- −14,4 LUFS, crête vraie −3,7 dBTP, 0 écrêtage : 0 bloquant, 0 à revoir. Musique « Vastness » −20,0 dB sous la voix.
- Sons nets : klaxon + passage à 0,35 s ; bips du radar puis le capteur qui parle ; passage final de la voiture orange.

## Faits et droits (bloquants)
- Relus à la source le 20/11 : AAA, communiqué du 11/12/2015 (76 % se garent en marche avant ; alertes de trafic arrière
  testées garées entre véhicules plus grands : « failed to detect a passing vehicle 30 percent of the time »). Le chiffre est
  dit tel quel ; « these alerts » = alertes de trafic arrière, la caméra n'est pas le système testé (la phrase dit « alerts »).
- Sons Mixkit (licence Sound Effects Free, sans attribution) ; voix Gemini TTS ; dessin maison.

## Non vérifié
- Fluidité perçue et justesse des deux voix : à vérifier par h.
