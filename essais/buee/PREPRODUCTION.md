# Reel auto « pare-brise embué » : dossier (skill film-canvas, recette du Reel rétroviseur)

## 0. Version grille rétention (15/11/2026, fil « Refaire la voix du Reel buée selon la grille rétention », h « vasy » 01:14 Paris)
Test « structure contre sujet » (§ 8 de `recherche/grille_retention_approfondie_2026-11-15.md`) : même sujet, mêmes faits, même lieu, même dessin ;
seule la voix est réécrite selon la fiche 8 points (§ 6), et les plans existants sont réordonnés sur elle. Ce que l'ancienne voix faisait :
le geste dans la 1re phrase (« a button you save for summer ») puis les boutons à 4 s ; ici le geste de papa tombe à 22,95 s sur 31,6 (72,6 %).
Fichiers : `voix_grille/script.json`, `voix_grille/poser.py`, `film.html` (repères SS/SUBS), `son.py` ; vidéo `/mnt/project-files/videos/buee/Buee_grille_v1.mp4`.
Version précédente : `voix/`, `Buee_voix_v3.mp4` (git `c09d865`).

**Les 4 forces de la dernière pince (leçon h 15/11 00:42), vérifiées avant la fiche** : (1) vécu par tout le monde : oui, le pare-brise embué un matin froid ;
(2) mécanisme qu'on voit : le souffle qui monte sur la vitre, le rond essuyé qui se rembue, l'anneau sur RECIRC ; reste 3 étiquettes dans la coupe (COLD GLASS,
YOUR BREATH, FOG : dessin conservé, c'est le prix du test « même dessin ») ; (3) UN lieu, UNE action continue : l'habitacle vu du conducteur de 13,3 à 27,9 s
sans coupe (croyance → piège → geste de papa), une seule coupe schéma de 4,7 s ; (4) le personnage veut quelque chose : voir la route, il essuie, il monte le chauffage.

**Croyance du spectateur (1 phrase)** : « Quand ça s'embue, je mets le chauffage à fond et le recyclage pour que ça chauffe plus vite ; la clim, c'est pour l'été. »
Elle est validée par l'image (sa patte fait exactement ça, « ✓? » vacille sur « right? ») puis renversée par le manuel Kia (chauffage en recyclage → buée).

| # | Question (§ 6) | Seuil | Buée grille v1 |
|---|---|---|---|
| 1 | Croyance écrite, fausse ou douteuse | oui | ci-dessus ✔ |
| 2 | Enjeu visible à 0 s (image + son réel) sans la réponse | oui | la buée gagne la vitre, deux visages qui s'effacent, moteur au ralenti dehors ; pas de geste ✔ |
| 3 | Texte du hook ≤ 5 mots, question | oui | « FOGGED UP. NOW WHAT? » (4 mots) ✔ |
| 4 | 3 marches d'enjeu dont une émotion qui active | 3 | essuyer ne sert à rien → c'est ton souffle, piégé par le recyclage, chaque respiration en rajoute → le manuel : ça embue le pare-brise (anxiété : ne plus voir) ✔ |
| 5 | 1re phrase-solution | ≥ 70 % | « Dad's trick » à 22,95 s / 31,6 s = 72,6 % ✔ |
| 6 | Relance visuelle | ≤ 2 s | 0,3 buée · 1,0 souffle · 2,2 essuyage · 4,3 regard baissé · 4,9 tableau de bord · 5,5 molette · 6,65 RECIRC · 7,5 ✓? · 8,6 coupe · 9,0 souffle · 9,6 gouttes · 11,2 FOG · 13,3 habitacle · 13,8 anneau · 14,1 souffle · 15,8 essuyage · 17,8 le rond se rembue (lent, 4 s) · 22,95 papa · 24,45 clic · 25,35 clic · 25,7 la vitre se dégage · 27,9 face · 28,4 carton ; écart max 2,2 s (15,8 → 17,8 → 19,8 : le rond se rembue sans événement net) ✘ léger |
| 7 | La réponse reprend un mot du hook et se voit sans le son | oui | hook « fogged up » → carton « Fog gone, even in winter. » ; le geste se voit (LED RECIRC s'éteint, LED A/C verte, la vitre se dégage) ✔ |
| 8 | Partage ≤ 2 s après la réponse | ≤ 2 s | réponse finie à 27,67 s, partage à 28,05 s = 0,4 s ✔ |

**Moments sonores conçus** (Mixkit réels, `son.py` imprime les dB vs voix) : moteur au ralenti dehors dès 0 s ; crans de la molette (5,55-6,06) et ventilateur
qui monte ; clic RECIRC (6,65, −9 dB) ; tic de case cochée sur le « ✓? » (7,5, −13,6 dB) ; frottement de la patte (15,85) ; clics de papa (24,45 et 25,35, −9 dB)
puis ventilateur qui monte ; souffle quand la vitre se dégage (25,7 et 28,1) ; Vastness constant −31 dB, fin sur ventilateur + moteur, fondu 30,6-31,6.
Écoute Gemini (consultative, `tools/ecoute_mix.py`) : clics « nets et crédibles », ventilateur reconnaissable, pas d'envolée finale, voix claire ; frottement
inaudible (remonté de −24 à −16 dB en v1 finale), moteur extérieur « souffle plat » (remonté de −30 à −26 dB).

**Confondu assumé** : voix générée sur `gemini-2.5-flash-preview-tts` (quota gratuit 3.8 épuisé à 00:18Z), même voix Kore, timbre à juger par h ; si h veut
la même chaîne vocale que la pince, regénérer sur 3.8 après ~09 h Paris (`python3 tools/voix_gemini.py essais/buee/voix_grille`, puis refaire `poser.py` sur
les nouveaux silences).

**Hypothèse (écrite avant publication)** : si la structure est le moteur, ce Reel doit sortir du lot d'essai IG comme la pince (> 2 400 touchés et > 56 %
regardé à H+3) alors que le sujet, le dessin et la saison sont ceux d'un Reel qui, avec l'ancienne voix, n'a jamais été publié sur IG (donc pas de base propre :
la comparaison se fait à la médiane de la série, 50 % / 1 400-2 400 touchés). Échec : < 50 % ou ≤ 2 400 touchés à H+3.

Fil « Produire le 3e Reel auto du jour », 14/11/2026. Sujet choisi par Claude seul (consigne de h 14/11 00:15 et 00:16 : « 2 autres reels de ce niveau voire mieux »). Le fil parallèle a pris l'essence après le déclic.

## 1. Concept
- **Sujet** : pare-brise embué un matin froid. Le geste de papa : couper le recyclage et allumer la clim (A/C) avec l'air chaud, même en hiver.
- **Pourquoi** : tout conducteur a attendu, ou essuyé la vitre à la main, devant un pare-brise embué (il se reconnaît, et c'est la saison) ; beaucoup croient que la clim ne sert qu'en été (« je ne savais pas ») ; le mécanisme caché est montrable (l'évaporateur froid retient l'eau, elle coule dehors ; le chauffage rend l'air sec et chaud) ; il prolonge le Reel clim (même évaporateur).
- **Émotion** : agacement (la buée gagne, l'essuyage ne sert à rien) → curiosité (la patte de papa sur les boutons) → compréhension (coupe) → soulagement (la vitre se dégage du bas vers le haut, les visages reviennent).
- **Hook** : à 0 s, la voiture de face, deux visages derrière une vitre qui s'embue ; carton « Fogged up again? / The fix: a button you save for summer. » (attente, pas la réponse).

## 2. Faits et sources primaires
| Ce que le film montre ou dit | Source |
|---|---|
| A/C en désembuage = chauffage déshumidifié ; air extérieur ; ne jamais désembuer en position froide (buée dehors) | Manuel Mazda CX-5 2020, « Windshield Defrosting and Defogging » — https://www.mazdausa.com/static/manuals/2020/cx-5/contents/06010305.html |
| Le bouton de dégivrage allume l'A/C et l'air extérieur sur les voitures récentes | Manuel Hyundai (2026), « Windshield defrosting and defogging » — https://ownersmanual.hyundai.com/full_webhelp/NH2/2026/en_GN/id4d9e581b9bb.html |
| Chauffage prolongé en recyclage → buée sur le pare-brise et les vitres | Manuel Kia (CV1 2024), « Controlling air intake » — https://ownersmanual.kia.com/full_webhelp/CV1/2024/en_US/topics/t00319.html |
| L'eau retenue par l'évaporateur s'écoule sous la voiture | Physique de la clim (condensation sur l'évaporateur froid), déjà sourcée au Reel clim (Simmons 1997, manuel Kia) |

**Ce que le film ne dit pas** : aucun chiffre, aucun temps (« en une minute ») ; il ne dit pas que la buée vient uniquement du souffle (simplification « Fog is your breath » assumée : c'est la source principale dans l'habitacle). La légende précisera que beaucoup de voitures récentes allument l'A/C toutes seules en mode dégivrage.

## 3. Lieu, caméra, plans (24,6 s, film calé sur la voix)
| Plan | Temps | Image | Voix |
|---|---|---|---|
| P1 | 0-4,0 | De face, aube d'hiver givrée, moteur qui fume : la buée gagne, il essuie un rond, grimace ; papa sourit (il sait). | « Your windshield fogs up because of a button you save for summer. » |
| P2 | 4,0-9,2 | Tableau de bord vu du conducteur, vitre blanche : la patte de papa éteint RECIRC, allume A/C (voyant vert), tourne la molette au rouge ; l'air monte de la fente, la buée recule du bas. | « Turn recirculation off. » « Then turn the A/C on, with warm air. » |
| P3 | 9,2-19,4 | Coupe : souffle humide → gouttes sous la vitre froide ; gaine : évaporateur (l'eau tombe, WATER OUT), air DRY, chauffage, WARM + DRY sur la vitre, les gouttes repartent en vapeur. | trois phrases de mécanisme |
| P4 | 19,4-24,6 | De face : la vitre se dégage en arche du bas vers le haut, ils sourient, papa hoche la tête. Carton centré « A/C on. Recirc off. / Yes, even in winter. » | « A/C on, recirc off. Even in winter. » |

Faisabilité : voiture de face et têtes derrière le pare-brise (série), boutons et molette (objets), bras de papa qui entre dans le cadre (déjà fait au rétroviseur), coupe en schéma. Évité : corps en perspective, mains qui manipulent finement.

## 4. Identité
Aube d'hiver (ciel #24335E → #F5CFA6, soleil bas, arbres nus, givre qui scintille) ; voiture crème, raton et papa de la série ; buée = texture de gouttelettes ; coupe sur le fond marine de la série, froid bleu (#7EC8FF), chaud orange (#FF6B1A).

## 5. Hypothèse (écrite avant publication)
≥ 55 % regardé et ≥ 1 ‰ de partages à H+72 sur Instagram (série : médiane 50 %, 0,5 ‰). Échec : < 48 % ou 0 partage. Raison : saison (novembre), geste vérifiable le lendemain matin, contre-intuitif (« la clim en hiver »).
