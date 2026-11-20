# Contrôle · jauge d'huile lue trop tôt (en_ep86_dipstick) · 20/11/2026

Export contrôlé : `/mnt/project-files/videos/jauge/JaugeHuile_Instagram.mp4` (1080×1920, 30 i/s, 28,7 s). **v2** (h 10:52 « Tout le monde sait ce que c'est un dipstick ? », 10:52 « On sait qu'on parle de l'huile direct ? ») : accroche « My oil dipstick said low. » (« oil » dit et écrit à 0,24 s ; v1 : « oil » à 8,5 s), voix narratrice regénérée (Kore, lecture mot pour mot), couverture « OIL LOOKS / LOW? ». Les secondes ci-dessous sont celles de la v1 (décalées d'environ +1 s après 1 s dans la v2).
Chaîne : `episodes/en_ep86_dipstick/script.json` → voix (2 requêtes Gemini TTS : narratrice Kore, carter Charon) → `voix/montage.py`
→ `reperes.js` → `film.html` (rendu_html.mjs, timeline.json) → `son.py` → `tools/export.sh`. Couverture : `episodes/en_ep86_dipstick/images/couverture.jpg`.

## Voix
- Kore a lu le script mot pour mot (faster-whisper small.en, `voix/narr/mots.json`), 25,4 s, sans improvisation. Charon : « Hold on. I'm still filling up. » (2,9 s).
- Le mode deux voix en une requête est refusé par gemini-3.8-flash-tts (400 : `speech_metadata.speaker` exigé) : deux requêtes, montées (leçon notée).
- Montage : pause 3,36-3,91 s resserrée à 0,28 s ; carter inséré après « draining down » (0,30 s de chaque côté) ; 0,5 s avant la dernière phrase.
- Fins mesurées (spectateur.py) : 6 sur 8 comme demandé. « Anyone would, right? » finit descendante (demandée montante) ; « Honda warns… » montante (demandée descendante). Mesure, pas perception : l'oreille de h tranche.
- Porte des 2 s (moteur à scripts) : passée (« This dipstick said low » : objet + problème à 1,1 s). Deux « phrases sans verbe » signalées par l'outil (« Then wipe, dip, read. » ; « The dipstick wasn't wrong. ») : faux positifs (verbes à l'impératif, contraction).
- 69 mots, 26,8 s de voix, film 27,8 s.

## Six questions (film-canvas, point 10)
1. **Sans le son, à 2 s** : une jauge d'huile en gros plan, l'huile au-dessus du trou du haut, l'excès en orange, une goutte tombe à 0,44 s ; à 1,1-1,9 s le niveau bas passe en fantôme bleu, puis l'huile revient au-dessus. La réponse (attendre) n'est pas montrée. **Texte = voix** de 0 à 3 s : seuls textes lus par l'OCR = « This dipstick said », « low, », « now it's over », « the line. » (aucun titre fixe, aucune étiquette). Les trous de la jauge ne portent pas de lettres avant 3 s.
2. **Destinataire, sans consigne** : le parent ou le conjoint qui vérifie l'huile à chaque plein. Aucune phrase, aucun carton ni légende ne dit d'envoyer.
3. **Questions en chaîne** (phrase par phrase, la question à la fin, et où elle se voit) :
   | s | phrase | question ouverte | à l'image |
   |---|---|---|---|
   | 0-3,3 | This dipstick said low. Now it's over the line. | comment est-elle passée de bas à trop plein ? | fantôme bleu bas → orange au-dessus |
   | 3,7-6,4 | In between, I poured in a quart. Anyone would, right? | qu'est-ce qui cloche à rajouter ? | le quart versé ; la bande du haut monte |
   | 6,9-10,1 | But it wasn't low. The oil was still draining down. | où est l'huile, et que se passe-t-il quand elle arrive ? | coupe : huile qui brille en haut, ruisselle vers le carter |
   | 10,4-12,9 | (carter) Hold on. I'm still filling up. | trop, c'est grave ? | le niveau du carter passe MAX, l'excès vire à l'orange |
   | 13,5-16,4 | Honda warns overfilling can cause leaks and engine damage. | alors comment la lire juste ? | fuite au joint, tache qui grandit, étiquette du manuel |
   | 17,0-18,0 | So when do you check it? | quand ? (réponse annoncée) | chrono vide qui hésite, jauge au-dessus du tube |
   | 18,6-23,5 | Engine off, flat ground, wait five minutes. Then wipe, dip, read. | est-ce que ça lit juste, cette fois ? | moteur qui s'arrête, se met à plat, chrono 5:00, l'huile redescend, chiffon |
   | 24,2-26,6 | The dipstick wasn't wrong. I was just early. | (résolue) | la jauge entre les deux trous, bouteille fermée |
   Plus long passage sans question nouvelle : aucun au-delà de 5 s. Le geste arrive pendant que « when? » est ouverte (défaut de P et de la ceinture corrigé). Résultat à 24,2 s = 87 % ; fin 1,2 s après la voix.
4. **Couleur** : orange seulement sur l'huile en trop (au-dessus du trou du haut, et dans le carter), les mots clés des sous-titres, l'arc du chrono et le carton.
5. **Changement d'état** (fenêtres de 5 s, son coupé) : 0-5 la goutte **tombe**, le niveau **s'efface** puis **revient** au-dessus, le quart **se vide** ; 5-10 la caméra **plonge**, l'huile **ruisselle** ; 10-15 le carter **se remplit**, passe MAX, **fuit** ; 15-20 la tache **grandit**, le moteur **s'arrête**, **se met à plat** ; 20-25 le chrono **tourne**, le niveau **remonte**, le chiffon **essuie**, la jauge **plonge** ; 25-27,8 elle **se lit** entre les trous. Aucune fenêtre sans verbe.
6. **Ce qui arrête le pouce entre 0 et 1,5 s** : trou de curiosité visuel (jauge trop pleine pendant que la voix dit « said low ») à 0,0-1,1 s + rupture : la goutte qui tombe avec son son net à 0,44 s.

## Image et raccords
- Planches à 10 i/s (0-1,6 / 3,2-4,0 / 6,4-7,6 / 23,6-24,4 s) : coupe A→B **dans le mouvement** (la goutte tombe de la jauge à la fin de A, une goutte tombe du bec en tête de B) ; B→C : plongée dans le goulot, ressortie dans la coupe du moteur ; C→D→E : la caméra glisse sans coupe (carter puis recul).
- Bande-jauge du haut (même lame, mêmes trous) visible de 3,5 à 16,7 s puis de 18,3 à 21,9 s : la question se voit en continu.
- Mouvement 0-3 s : 1,0 (médiane du film 1,1) : ouverture calme, faite de changements d'état (fantôme, poussée de caméra) plutôt que de coupes. Écart assumé avec « un plan toutes les 2-3 s » : 0-3,5 s est un seul plan.
- Pic (`contraste_pic.py` à 6,9 s, l'entrée dans le moteur) : luminance ×1,44, mouvement ×25 : 0 point.
- Sous-titres à y = 1450 (hors cinquième bas) ; carter en italique crème, narratrice en blanc.
- Schéma du moteur : retours d'huile et carter = principe exact ; aucun contact vilebrequin/huile montré (non sourcé).

## Son (`ecoute_mix.py` sur l'export ; `ecoute.json`)
- v2 : −14,4 LUFS, crête vraie −1,2 dBTP, 0 écrêtage, goutte synchro 0 ms, musique −19,9 dB. v1 : −14,4 LUFS, crête vraie −3,2 dBTP, 0 écrêtage : **0 bloquant**. Musique « Vastness » −19,7 dB sous la voix (−17,7 dans les respirations).
- Sons nets : goutte 0,44 s (synchro −10 ms) ; quart versé ; moteur qui tourne puis se coupe (18,3-19,5 s, synchro +20 ms ; la musique se retire pendant ce temps).
- 2 points À REVOIR gardés, avec la raison :
  1. goutte « molle » (attaque 120 ms) : c'est une goutte de liquide, pas un choc ; pic de l'enregistrement calé sur l'image.
  2. « pour » 110 ms avant l'événement : l'événement est posé 0,25 s après le début du versement ; le son part avec le filet visible (4,4 s). Synchro réelle bonne.
- Ce que l'outil ne sait pas : si la voix du carter sonne juste (adulte, sèche) ; à l'oreille de h.

## Faits et droits (bloquants)
- Relus à la source le 20/11 : Mazda CX-5 2025 (« wait at least 5 minutes for the oil to return to the oil pan… Do not overfill… may cause engine damage ») ; Toyota OM04051U (« wait about 5 minutes for the oil to drain back ») ; Honda, Adding Oil (« Overfilling the engine oil may result in leaks and engine damage »).
- Sons Mixkit (licence Sound Effects Free, sans attribution) ; voix Gemini TTS (licence déjà vérifiée au README) ; dessin maison.

## Non vérifié
- Fluidité perçue en lecture continue et justesse des voix : à vérifier par h.
