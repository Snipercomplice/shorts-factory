# Contrôle · Reel « statique à la pompe » (en_ep55_pumpstatic) · 16/11/2026

Film : `film.html` (v1, 31,3 s, 30 i/s) · voix `voix/voix_montee.wav` (Kore « conteur », 85 mots, pauses resserrées, **×1,12**, décalée de 0,4 s ; texte vérifié par transcription Gemini, aucun mot manquant ni doublé) ·
son `son.py` (timeline.json) · exports `/mnt/project-files/videos/statique/final/Statique_{Instagram,YouTube_60fps,TikTok,Snapchat}.mp4`.
Pitch accepté par h le 16/11 12:00 UTC, sans consigne de réalisation. Variable par rapport à la pince : le sujet. 1er Reel avec les accents A1-A6.

## Déroulé (temps du film)
| Temps | Image | Question ouverte |
|---|---|---|
| 0-2,4 s | gros plan côté pompe, de nuit : pistolet dans la trappe, chiffres qui défilent, vapeurs légères au goulot ; la patte range le téléphone ; l'autocollant « téléphone barré » s'allume sur « that sign » ; bandeau WHAT STARTS PUMP FIRES? | alors qu'est-ce qui met le feu ? |
| 2,5-5,9 s | registre « PUMP FIRES ON RECORD » (PEI) : PHONE **0** ; la caméra recule, le raton apparaît | quoi, alors ? |
| 6,2-9,2 s | STATIC qui compte de 0 à **~200**, la case s'allume en orange sur « Static. » | d'où vient la statique ? |
| 9,5-10,9 s | « From you. » : poussée sur le raton, des + orange pétillent sur son sweat | comment je me charge ? |
| 10,9-14,5 s | **coupe** : de face, la berline crème à la pompe (chiffres qui tournent encore) ; il se glisse dans le siège, grelotte puis sourit au chaud ; la caméra entre dans le pare-brise | — |
| 14,7-19,1 s | il se tortille ; loupe JACKET / SEAT (+ sur la veste, − sur le siège) ; compteur YOU 0 → 1 500 V ; AIR 80 % → 20 % sur « dry winter air » ; 1 500 → 18 000 V sur « thousands of volts » ; « Example: foam chair (ESD Association) » | où va cette charge ? |
| 19,3-21,4 s | souvenir encadré EVERY WINTER : la patte approche une poignée de portière, étincelle, recul | — |
| 21,5-24,0 s | **coupe** : retour côté pompe, il ressort chargé (18 000 V, + sur le sweat) et tend la patte vers le pistolet ; les vapeurs montent, pastille FUMES | ça va sauter ? |
| 24,1-25,4 s | étincelle patte → pistolet, compteur à 0, feu éclair au goulot, il recule | comment l'éviter ? |
| 25,4-26,0 s | ◀◀ : le feu rentre, la patte revient | — |
| 26,0-27,2 s | il reste dehors : YOU **0 V** en vert, STAY OUT ✓ | — |
| 27,3-29,2 s | variante : le compteur remonte à 18 000 V ; il touche la portière à main nue (petite étincelle loin du goulot), 0 V, TOUCH METAL ✓, puis prend le pistolet sans arc | — |
| 29,7-31,3 s | carton centré FILLING UP IN WINTER? / 1 STAY OUT WHILE IT PUMPS / 2 OR TOUCH METAL FIRST ✓ / then grab the nozzle | — |

## Mesures
| Point | Résultat |
|---|---|
| Sonie / crête vraie (Instagram) | −14,2 LUFS, crête vraie −2,5 dBFS (31,27 s) |
| Bruitages vs voix (dB, `son.py`) | station (néons + air) −29,7 ; portière −15,3 ; frottement −19,9 ; crépitements à sec −18,1 ; zap de la portière −13,8 ; étincelle au pistolet −11,4 ; feu −10,5 ; décharge sur la portière −19,8 ; pistolet repris −18,7 ; musique −27 à −42 (−64 sous le feu) |
| Images figées > 0,5 s | aucune (freezedetect sur l'export Instagram) |
| Coupes (export, image avant / après) | 10,90 → 10,97 s (registre + raton chargé → berline de face à la pompe) ; 21,49 → 21,56 s (au volant, 18 000 V → côté pompe, 18 000 V) : compteur identique des deux côtés |
| Lecture aveugle (Gemini 3.6 flash, 31 images sans texte ni son) | 8/10, histoire et geste compris ; loupe +/− peu lisible sans texte |

## Fiche 9 points (skill film-canvas)
1. **Premières secondes** — fait : à 0,3 s le pistolet et la trappe occupent ≈ 60 % de la largeur, les chiffres de la pompe défilent en haut à gauche, la patte tient le téléphone à droite ; bandeau dès 0,25 s ; autocollant mis en valeur à 1,2 s. Plus chargé que la pince (4 choses dans le cadre) : risque à surveiller (H-A).
2. **Sans son** — fait : lecture à l'aveugle (Gemini 3.6 flash, 31 images à 1 i/s, **sans aucun texte ni son**, `lecture_aveugle.json`) : histoire comprise seule (il remonte dans la voiture, se charge, l'étincelle au pistolet allume les vapeurs ; il touche le métal de la voiture d'abord) ; lisibilité 8/10 ; seule difficulté : la loupe +/− sans texte (dans le film, elle porte JACKET / SEAT). L'option « rester dehors » n'est pas lue sans texte (pose immobile + pastille). Avis de lecture, pas oracle.
3. **Rythme** — fait : une information neuve toutes les 1-3 s ; passage le plus calme : 10,9-12,4 s (nouveau décor, il entre dans la voiture ; la voix porte « It's cold, so you slide back »).
4. **Raccords** — fait sur le fichier exporté (planche des coupes) : coupe 1 à 10,93 s (côté → face) : changement franc assumé, repères communs (berline crème, pompe aux chiffres qui tournent, auvent orange, nuit) ; coupe 2 à 21,52 s (face → côté) : on retrouve le cadrage du début du film, motivée par « You step out » ; le souvenir est encadré et posé sur l'image assombrie.
5. **Identité** — un seul langage : station de nuit, berline crème et raton de la série (`tools/univers_canvas.js`), fond nuit #0E1621, orange #FF6B1A, crème, mêmes pastilles, bandeau et sous-titres que la pince et les essuie-glaces.
6. **Récompense** — fait : le danger arrive à 24,1 s sur l'objet du sujet (pistolet, goulot), puis la réponse en deux gestes à 26-29 s et le carton ; dernière image sur le pistolet repris sans étincelle.
7. **Son** — mesuré ci-dessus ; **non vérifié à l'oreille** (Claude n'entend pas) : h tranche sur l'étincelle, le feu, le frottement (synthèse) et le bourdon de la station.
8. **Lecture continue** — séquences à 10 i/s autour de l'ouverture, des deux coupes, de l'entrée dans la voiture, du souvenir, de l'étincelle, du ◀◀, du geste ; détecteur d'image figée ; fluidité **à vérifier par h**.
9. **Accents du règlement (h 16/11)** — A1 : la voix parle au spectateur dès 1,4 s (« your phone »), puis « From you », « your warm seat », « Your jacket », « your car door » ; A2 : 4 maillons (téléphone ? → non ; alors quoi ? → la statique, toi ; comment ? → siège + air sec ; où ? → au pistolet, dans les vapeurs) ; A3 : « That's why your car door zaps you in winter » (ESDA : même geste, 1 500 V humide / 18 000 V sec ; Colorado : risque le plus haut par temps froid et sec) ; A4 : deux chiffres vivants (registre STATIC 0 → ~200 ; compteur YOU 0 → 1 500 → 18 000 V avec AIR 80 → 20 %, puis 18 000 → 0 à l'étincelle) ; A5 : accroche paradoxe « that sign blames your phone » ; A6 (objet-personnage) : non utilisé, facultatif.

## Exactitude
- **Vérifié (relu le 16/11)** : PEI « We have not documented a single incident that was caused by a cellular telephone » ; « Almost 200 incidents have been reported to PEI that appear to be related to static electrical discharge » ; « Never re-enter your vehicle while refueling ». Colorado OPS : « the highest during cool or cold and dry climate conditions » ; « A build-up of static electricity can be caused by re-entering a vehicle during fueling » ; « the static may discharge at the fill point, causing a flash fire » ; « touch a metal part of the vehicle with a bare hand, such as the door ». ESDA tableau 1 : « Chair with urethane foam » 18 000 V (10-25 % HR) / 1 500 V (65-90 % HR).
- **Écarts au pitch** : ouverture « At the pump, that sign blames your phone. » (accroche paradoxe) au lieu de « You hide your phone at the pump, because of that sign. » ; « rare » dit dans la voix (« Almost two hundred rare fires? »), comme le demandait le pitch ; 85 mots au lieu de ≈ 75, d'où 31,3 s au lieu de 25-30 s.
- **Simplifications dites ici** : la tension monte à l'image pendant le frottement, alors qu'elle grimpe surtout quand on se relève du siège ; 18 000 V affichés comme exemple ESDA (« Example: foam chair »), jamais comme mesure de siège ; « pump experts » = PEI (Petroleum Equipment Institute) ; vapeurs d'essence dessinées (invisibles en vrai) ; le PEI déconseille quand même un appareil qui distrait pendant le plein (non dit, la vidéo ne dit pas d'utiliser son téléphone) ; l'étincelle est dessinée entre la patte et le pistolet, le feu part du goulot (« at the fill point »).

## Écarts assumés
- Pas de juges flat2d (scène Canvas hors moteur). Pas de phrase d'envoi (facultative, règle 11).
- Deux coupes et un souvenir encadré au lieu d'un plan unique : l'histoire va de la pompe au siège puis revient (aller-retour), un seul lieu ne montrait pas le siège.
- Raton en buste de face avec jambes ajoutées (jean, chaussures) dans ce film ; l'univers n'avait pas de raton debout en pied.
- Bourdon des néons, frottement du tissu et froissement en synthèse numpy ; étincelles, crépitements, feu, portière Mixkit (`/mnt/project-files/son/statique/MANIFEST.md`).
