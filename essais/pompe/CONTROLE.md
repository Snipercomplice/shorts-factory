# Contrôle · Reel 6 « lecteur de carte de la pompe » (en_ep73_skimmer, test d'ouverture, bras É) · v1, 18/11/2026

Export contrôlé : `/mnt/project-files/videos/pompe/v1/Pompe_Instagram.mp4` (24,01 s, 1080×1920, 30 i/s), planche 1 i/s
`videos/pompe/v1/planche.png`. Pitch v3 accepté par h le 18/11 00:17:59Z (« oui ! »). 1er sujet issu du moteur à sujets.

## Voix (h 18/11 01:18 : « il faut aussi l'intonation, l'émotion »)
- Profil neuf `secret_pompe` (`tools/voix_gemini.py`) : même narratrice féminine ; 1re phrase plus basse et tendue (un
  secret), « je » avec un vrai regret, dernière phrase posée comme un mécanicien. 3 prises Kore (gemini-3.8-flash-tts).
- Mesures (F0 médian par phrase, autocorrélation) : prise 1 accroche 158 Hz / « je » 174 / fin 167 ; **prise 2 accroche
  160 / « je » 229 (p10-p90 157-281) / fin 168** ; prise 3 accroche 165 / « je » 180 / fin 158.
- **Prise 2 montée** : plus grand écart entre le secret (bas) et le regret (vivant), « never the thing » étiré. Prise 3
  écartée : « It clips » avalé (lu « Eclipse » par Whisper), pause à contre-sens « pay / Grab ».
- **Sauf la dernière phrase, prise 1** : `tools/spectateur.py` (fins de phrase, Praat) mesure « If it moves, go pay inside. »
  **montante (+4,2 dt) dans la prise 2**, contraire à la consigne « fin posée » ; **descendante (−4,3 dt) dans la prise 1**.
  Raccord dans le blanc de 0,9 s après le pic (même voix, même profil ; prise 1 un peu plus grave, médiane 161 contre 178 Hz).
  **Non vérifié** : que le raccord ne s'entende pas ; à l'oreille de h.
- Whisper entend « paid up pumps » au lieu de « paid at pumps » dans les prises 2 et 3 (« at » avalé ?) : à l'oreille de h.
- **Non vérifié** : Claude n'entend pas. L'émotion se juge à l'oreille de h ; les 3 prises sont dans `videos/pompe/v1/`.

## Le film
Un lieu, une caméra qui ne coupe jamais (petit moteur 3D maison en Canvas, façade de pompe la nuit vue de trois quarts).
- 0-4,85 s : gros plan du lecteur, main gantée et carte, jauge « 40 mm TO THE SLOT » ; bip + écran qui s'allume à 0,0 s ;
  liseré orange autour de la coque sur « fake » (1,65 s).
- 4,85-11,4 s : la caméra recule (prix, écran, clavier, lecteur dans l'ombre), « price » 7,66 s allume le prix, « screen »
  8,48 s l'écran ; retour sur le lecteur, la carte avance (30 → 12 mm).
- 11,4-16,4 s : **coupe de l'objet** (le faux devient translucide) : il se soulève, le vrai est dessous, il se reclipse à
  13,86 s (claquement) ; la carte entre, la tête cachée s'allume, « COPIED 4000 1234 5678 9010 » se remplit.
- 16,4-17,3 s : retour en arrière. 17,3-20 s : **creux** (écran en veille, ville et musique retirées, bourdon seul) ;
  la main saisit le lecteur.
- **Pic 20,02 s** (juste après « pull. ») : la coque s'arrache vers l'objectif, éclair, éclats ; le vrai lecteur nu,
  fente verte allumée (20,4 s). 21,05 s : la main montre la coque retournée (carte électronique, puce). Étiquette
  « FTC CONSUMER ALERT “Wiggle the card reader before you put in your card.” » 21,1 s. Carton « PULL IT. THEN PAY. » 22,72 s.

## Recette (R1-R5, T1-T7) et faits
- **Fait** : 69 mots (55-72 ✓), 24,01 s (24-27 ✓), aucune consigne d'envoi, aucun interdit du § 3, papa absent, aucune mascotte.
- **Fait** : règle des 2 s (h 18/11) : « The card reader on this pump is fake » fini à 2,2 s ; la réponse (tirer) n'arrive qu'à 18,6 s.
- **Écart** : croyance en « je » à 5,1-11,2 s (recette : 4-10 s) ; pas de « But » (script v3 accepté tel quel).
- **Écart** : autorité en étiquette à 21,1 s (recette : 10-20 s) ; placée sur le résultat pour ne pas couvrir la coupe.
- **Écart T4** : résultat (arrachement) à 20,02 s = 83 % ✓, mais fin 4,0 s après (≤ 1,5 s demandé) : la phrase « If it moves,
  go pay inside » (1,7 s) suit le geste dans le script accepté. Même conflit que la ligne T4 déjà soumise à h.
- **Fait (exactitude)** : FTC Consumer Alert 7/8/2018 : « Try to wiggle the card reader before you put in your card. If it moves,
  report it to the attendant » ; « pay inside rather than at the pump ». Le film ne dit pas que tirer attrape tous les skimmers ;
  numéro de carte factice (4000 1234 5678 9010), prix fictif.

## Trois traits de nos gagnants
- Nuit éclairée par l'objet : **fait** (écran de la pompe, afficheur du prix, LED ; tout le reste retombe dans le noir).
- Coupe de l'objet : **fait** 11,4-16,4 s (un peu après la fenêtre 7-14 s), en transparence dans le même plan, sans cadre ni schéma.
- Ni mascotte ni jour à 0-3 s : **fait**.

## Contraste du pic (`tools/contraste_pic.py`, contraste.json)
- **Fait** : luminance ×2,90 sur les 5 s d'avant (seuil ×1,4), mouvement ×31,6 (seuil ×15), saturation ×1,69. 0 point à revoir.

## Son (`tools/ecoute_mix.py`, ecoute.json, carte lue)
- **Fait** : −14,7 LUFS, crête vraie −4,9 dBTP, 0 écrêtage, 0 bloquant. Synchro : reclipse 13,86 s +0 ms, arrachement 20,02 s +0 ms.
- Carte : l'arrachement a 73 % de son énergie dans la bande du téléphone, attaque 10 ms ; la reclipse 76 %, attaque 20 ms ;
  le creux 17,3-20 s se voit (ville et musique retirées) ; la musique remonte après le pic.
- À REVOIR 13,86 s (contraste +4,9 dB sur 0,4 s) : **gardé**, c'est le son net secondaire, voulu plus petit que le pic ;
  il tombe dans le blanc après « the real one ».
- À REVOIR 20,02 s (contraste +5,3 dB) : **gardé avec raison** : le mot « pull. » est dans la fenêtre des 0,4 s d'avant
  (le pic suit le mot sans le couvrir ; la v0, crack posé sur le mot, le masquait). Deux réglages essayés (hors ducking, gain) ;
  arrêt selon la règle des deux tentatives. Le contraste du pic vit dans l'image (×2,9 / ×32).
- Fond pendant la voix −14,3 dB ; musique sous la voix −26,8 dB, −20,7 dB dans les respirations (cible ≈ −20 ✓).
- Bip à 0 s : non mesuré comme choc (son tonal, au tout début du fichier, aucune fenêtre avant) ; raccourci à 0,14 s pour finir avant « The ».

## Spectateur (`tools/spectateur.py`, point 11 ; sans les modèles d'émotion et d'événements, non installables ici)
- À 2 s : entendu « The card reader on this pump is fake » (8 mots, 9 syllabes) et lu dans le sous-titre ; objet (lecteur) +
  problème (faux) + enjeu (la carte, implicite) ✓. Voix 0-2 s : médiane −1,6 dt sous la médiane de la narratrice (le secret,
  plus bas), étendue 6,2 dt ; 1re phrase finit descendante.
- Fins de phrase sur l'export : accroche descendante (−2,8), « je » descendante (−5,2), fin du film descendante (−4,3) ✓.
- Texte dans le cinquième bas : les sous-titres (y = 1580) y tombaient → remontés à y = 1440 ; 0 texte dans la zone de l'interface.
- Luminance à 0 s 27 (film 44) : l'ouverture est sombre (nuit), l'écran s'allume à 0,1 s.

## Lecture à l'aveugle (Gemini, planche 1 i/s avec sous-titres, sans son ; lecture_aveugle.json)
- Histoire, danger (skimmer), geste (tirer, sinon payer à l'intérieur) compris ; « pour adultes » ; lisible 9/10.
- Points relevés : sens des millimètres flou → étiquette « TO THE SLOT » ajoutée ; étiquette FTC trop petite → agrandie (50/38 px).

## Six questions (sur l'export)
1. **Sans son, à 2 s** : on voit une carte qui approche d'un lecteur de pompe éclairé la nuit, une cote « 36 mm TO THE SLOT »,
   et un liseré orange qui court autour du lecteur (1,65 s). On sait que le sujet est le lecteur et que son contour cloche ;
   le danger (« fake ») est dans le sous-titre. Rien ne montre le geste. Pince à 2 s : la pince et l'étincelle disent le danger sans mot (plus fort).
2. **Destinataire, sans consigne** : celui qui paie à la pompe avec sa carte de débit (parent, ado qui fait le plein seul) ; aucune phrase, aucun carton n'invite à envoyer.
3. **Avant 8 s** : la caméra recule sur une pompe normale (« you'd never know ») pendant que la cote fond (40 → 29 mm) : l'enjeu monte.
4. **Orange** : liseré de la coque, tête de lecture cachée, chiffres copiés, les 10 derniers mm de la jauge, mots clés. Écart : le cœur de l'éclair du pic et 1 éclat sur 4 sont orange.
5. **Changement d'état par 5 s** : 0-5 la carte approche (40 → 33 mm) ; 5-10 la carte avance, le prix puis l'écran s'allument ; 10-15 la coque devient transparente, se soulève, se reclipse, la carte entre ; 15-20 la copie se remplit, retour en arrière, la main saisit ; 20-24 la coque s'arrache, le vrai lecteur s'allume. Aucune fenêtre sans verbe. Fin 4 s après le résultat (écart T4 ci-dessus).
6. **Ce qui arrête le pouce entre 0 et 1,5 s** : rupture à 0,0 s (bip + écran qui s'allume, la lumière tombe sur le lecteur), puis trou de curiosité à 0,15-2,2 s (« The card reader on this pump is fake »), enjeu $ implicite (sa carte). À juger sur l'abandon à 3 s à H+3.

## Non vérifié / limites
- Fluidité perçue (vue en planches à 10 i/s autour du pic et de la coupe, pas en lecture continue) : à vérifier par h.
- Les mains gantées restent stylisées (poing simple) ; la coque translucide superpose beaucoup de traits pendant 5 s.
- Beauté et justesse des sons, émotion de la voix : l'oreille de h.
