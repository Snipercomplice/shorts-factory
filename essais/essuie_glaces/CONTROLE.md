# Contrôle · Reel « essuie-glaces collés par le givre » (en_ep54_frozenwipers) · 16/11/2026

Film : `film.html` (24,3 s, 30 i/s, **un seul plan, aucune coupe**) · voix `voix/voix_montee.wav` (Kore « conteur », 61 mots, pauses resserrées, **×1,12**, décalée de 0,4 s) ·
son `son.py` (timeline.json) · exports `/mnt/project-files/videos/essuie_glaces/final/EssuieGlaces_{Instagram,YouTube_60fps,TikTok,Snapchat}.mp4`.
Pitch accepté par h le 16/11 10:38 UTC (« go voir »), sans consigne de réalisation. Variable par rapport à la pince : le sujet.

## Déroulé (temps du film)
| Temps | Image | Question ouverte |
|---|---|---|
| 0-3,0 s | gros plan sur la lame dans le givre (≈ 65 % de la largeur), loupe : la commande passe de OFF à ON (patte, clic) ; le moteur bourdonne, le bras se cambre et tremble, des miettes de givre sautent ; bandeau WIPERS ON? | pourquoi elle ne bouge pas ? |
| 3,0-5,9 s | plongée dans la lame : coupe armature / caoutchouc / verre ; l'eau de la veille au pied de la lèvre devient glace sous un croissant de lune (RUBBER, ICE, GLASS) | qu'est-ce qui va se passer quand ça tire ? |
| 5,9-9,8 s | la caméra ressort, glisse le long du bras jusqu'au pivot et passe sous l'auvent (radiographie) : moteur, manivelle, tringlerie ; MOTOR ; flèche d'effort ; le moteur chauffe (halo orange) | qu'est-ce qui va céder ? |
| 9,8 s | déchirure : les lames s'arrachent, le caoutchouc reste collé sur la vitre, un lambeau pend ; les lames balaient mal (traînées) | — |
| 10,6-15,3 s | manuel Mazda (citation surlignée sur « damage ») ; RUBBER ✕ sur le caoutchouc arraché, MOTOR ✕ sur le moteur | alors comment faire ? |
| 15,3-17,6 s | ◀◀ : tout revient (lames collées, moteur qui force) ; loupe : la commande repasse sur OFF (clic), MOTOR OFF ✓ | — |
| 17,7-21,2 s | pare-brise entier : bouches de dégivrage, air chaud, le givre fond du bas vers le haut, ~10 MIN (aiguille en accéléré), la croûte des lames fond, gouttes | — |
| 21,5-22,7 s | commande sur ON, un seul coup d'essuie-glace propre (aller-retour), la caméra s'approche, reflet sur la vitre nette | — |
| 22,9-24,3 s | carton centré FROZEN WIPERS? / 1 LEVER OFF / 2 DEFROST / 3 THEN WIPE ✓ | — |

## Mesures
| Point | Résultat |
|---|---|
| Sonie / crête vraie (Instagram) | −14,3 LUFS, crête −1,5 dBFS (24,29 s) |
| Bruitages vs voix (dB, `son.py`) | moteur qui force à 0 s −12,0 ; moteur juste avant la déchirure −9,2 ; déchirure −7,8 ; raclement de la lame déchirée −11,8 ; clic OFF −11,2 ; souffle du dégivrage −19,8 ; coup final −7,6 ; musique −23 à −33, −53 sous la déchirure |
| Images figées > 0,5 s | aucune ; aucune seconde presque immobile (le carton bouge en léger zoom) |
| Sauts hors coupes | suites d'images pendant la plongée (3,3-3,5 s), la sortie de la coupe (5,7-6,5 s) et l'élargissement vers le pare-brise entier (17,7-18,0 s) : mouvements de caméra continus et fondus, aucun saut d'une seule image |
| Lecture aveugle (Gemini 3.6 flash, 24 images à 1 i/s **sans aucun texte ni son**, `lecture_aveugle.json`, 2,7 k tokens) | comprend seul : essuie-glaces collés, moteur qui force et chauffe, commande sur OFF, dégivrage, puis coup propre ; lisibilité 8/10 ; la coupe « de nuit » (3-6 s) est « brève et dure à lire » sans les étiquettes ni la voix ; ne mentionne pas la déchirure. Avis de lecture, pas oracle |

## Fiche 8 points (skill film-canvas)
1. **Premières secondes** — fait : à 0,5 s la lame occupe ≈ 65 % de la largeur, au centre bas, hors du cinquième bas ; la commande vient de passer sur ON dans la loupe (ON orange) ; bandeau WIPERS ON? dès 0,2 s ; le moteur force dès 0,15 s.
2. **Sans son** — fait (lecture aveugle ci-dessus, 8/10) ; dans le vrai film, la coupe porte RUBBER / ICE / GLASS.
3. **Rythme** — fait : une information neuve toutes les 1-3 s ; passages les plus calmes : 10,6-12 s (manuel qui arrive, lames qui balaient) et 19-21 s (fonte).
4. **Raccords** — sans objet (aucune coupe) ; continuité vérifiée à 10 i/s sur la plongée, la sortie vers le moteur, la déchirure, le retour arrière, OFF et le coup final.
5. **Identité** — un seul langage : décor et berline du pare-brise, fond nuit #0E1621, orange #FF6B1A, crème, mêmes pastilles, bandeau et sous-titres que la pince, la neige et la pédale.
6. **Récompense** — fait : la réponse (OFF, dégivrer, puis essuyer) arrive à 15,3-22,7 s et finit sur l'image la plus nette du film (vitre propre, balayage, reflet), puis le carton.
7. **Son** — mesuré ci-dessus ; **non vérifié à l'oreille** (Claude n'entend pas) : h tranche sur le bourdon du moteur et la déchirure, tous deux en synthèse.
8. **Lecture continue** — non faite en continu ici : séquences à 10 i/s, détecteur d'image figée, mesure des mouvements ; fluidité **à vérifier par h**.

## Exactitude
- **Vérifié (relu le 16/11)** : Mazda CX-30 2024 « the wiper rubber may freeze to the glass » ; « If the wipers are operated while frozen to the glass, it could damage the wiper rubber and motor. » ; « When removing ice or snow, or cleaning the windshield, always make sure the wiper lever is in the OFF position. » Kia K5 2026 : « defrost the windshield for about 10 minutes or until the snow and/or ice is removed before using the windshield wipers » ; « it may damage the wiper and washer system ».
- **Écarts au pitch pour l'exactitude** : « Then a torn blade smears your view all winter » retiré (non sourcé) ; « Lift the blades free » → « Let the heat free the blades » (aucun manuel ne dit de soulever une lame gelée ; l'arracher peut déchirer le caoutchouc) ; « Defrost first » → « Defrost about ten minutes » (Kia).
- **Simplifications dites ici** : la déchirure et le halo du moteur mettent en image « could damage » (la voix dit « can damage ») ; « before you start the car » : Mazda dit OFF pour enlever la glace, le moment « avant de démarrer » vient de ce qu'une commande restée sur ON relance les balais au contact (non cité par ces manuels) ; tringlerie et moteur schématisés ; balais plus courts que sur une vraie voiture (le pare-brise du décor est plus haut qu'en vue de face réelle).

## Écarts assumés
- Pas de juges flat2d (scène Canvas hors moteur). Pas de phrase d'envoi (facultative, règle 11).
- Moteur bloqué, déchirure et craquements de glace en synthèse numpy ; clic, grincement, étirement, souffle, balayages Mixkit (`/mnt/project-files/son/essuie_glaces/MANIFEST.md`).
- Durée 24,3 s (le pitch annonçait ≈ 25 s).
