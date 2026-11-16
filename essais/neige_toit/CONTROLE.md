# Contrôle · Reel « Do you really need to clear the snow off your roof? » (en_ep58_roofsnow) · 16/11/2026

Film : `film.html` (v3, 37,6 s, 30 i/s) · voix `voix/voix_montee.wav` (Kore « conteur », 92 mots, pauses resserrées, **×1,15**, décalée de 0,3 s ; texte vérifié par 3 transcriptions Gemini : Kore a dit « up to a thousand-dollar fine » au lieu de « a thousand dollars », gardé car exact) ·
son `son.py` (timeline.json) · exports `/mnt/project-files/videos/neige_toit/final/NeigeToit_{Instagram,YouTube_60fps,TikTok,Snapchat}.mp4`.
Pitch accepté par h le 16/11 18:14 UTC (`/mnt/project-files/pitchs/2026-11-16_neige_toit.md`, ouverture O3, voix v2, son v2). Variable par rapport à la pince : la structure (S1 ironie dramatique, sans compteur). 2e Reel A7-A9.

## Déroulé (temps du film)
| Temps | Image | Question ouverte |
|---|---|---|
| 0-2,7 s | O3 : vue depuis la voiture qui suit (montants de notre pare-brise, notre capot) ; la plaque déjà soulevée du toit de la berline crème, poudre qui s'échappe ; elle fonce sur nous ; CLEAR YOUR ROOF? ; arrêt sur image avant l'impact, ◀◀ | elle va nous toucher ? pourquoi ? |
| 2,7-6,6 s | THIS MORNING : l'allée, de face ; 4 coups de brosse dégagent le pare-brise, le raton apparaît ; WINDSHIELD ✓ ; la caméra monte sur la plaque : THE ROOF? | et le toit ? |
| 6,6-11,9 s | de profil en ville, feux suspendus 1, 2, 3 : à chaque freinage la plaque avance et pend un peu plus sur le pare-brise (repère orange à l'arête du toit) ; le raton sourit | quand est-ce qu'elle tombe ? (ironie dramatique : on voit, lui non) |
| 11,9-18,8 s | de face au carrefour, feu rouge : silence 0,45 s, la lèvre de neige pend ; l'avalanche couvre le pare-brise, le raton disparaît ; essuie-glaces qui forcent ; AAA ; BLIND ; les phares d'une voiture qui croise + klaxon | — |
| 18,8-24,7 s | retour au cadre de l'ouverture : quelques flocons (FLAKES?), puis la plaque part d'un bloc (CHUNKS), impact sur NOTRE pare-brise (THE CAR BEHIND YOU), nos essuie-glaces | — (la boucle de 0 s se ferme) |
| 24,7-26,6 s | l'allée : la brosse pousse la plaque du toit, elle tombe (ROOF ✓), puis deux coups sur le pare-brise (GLASS ✓) | — |
| 26,6-33,8 s | A8 : la plaque tombée à terre a la forme d'un chapeau (HAT) ; étiquette orange qui monte de $0 à $1,000 au mot « thousand » ; NEW JERSEY, « if it hits another car · N.J.S.A. 39:4-77.1 » ; la caméra s'approche | — |
| 33,8-37,2 s | A9 : carton Be honest: DO YOU CLEAR YOURS? YES / NO, TELL ME BELOW ↓ | (commentaires) |

## Mesures
| Point | Résultat |
|---|---|
| Sonie / crête vraie (Instagram) | −14,2 LUFS, crête vraie −1,5 dBTP |
| Musique « Vastness » | −19,7 dB sous la voix, −14,8 dB dans les respirations ; coupée de whump −0,45 s à whump +0,5 s, reprise en 0,9 s |
| Bruitages vs voix (dB, `son.py`) | autoroute 0 s −22 ; brosse −20 ; freinage 1 −22, freinage 3 −18 (crissement plus long et plus grave à chaque feu) ; silence avant l'avalanche −54 ; whump −7 ; essuie-glaces −28 (sous la voix) ; klaxon −18 ; impact −9 ; poussée du toit −19 ; étiquette −29 |
| Images quasi figées > 0,5 s (freezedetect n = 0,003) | 3 passages de 0,6-0,7 s (19,2 s autoroute avant les flocons, 26,8 s chapeau, 33,0 s étiquette arrivée) et le carton final (voix) ; aucun > 1 s hors carton (1re version : 1,4 s au carrefour et 2,4 s sur l'étiquette, corrigés par une poussée de caméra, des essuie-glaces plus amples et un compteur calé sur la voix) |
| Coupes (export, image avant / après) | 2,72 s ◀◀ → allée (retour en arrière signalé, THIS MORNING) ; 6,54 s plongée sur la plaque → profil en ville (la plaque reste le repère, même place dans le cadre haut) ; 11,86 s profil « Third » → face au carrefour (même feu rouge, même plaque qui pend) ; 18,82 s carrefour → autoroute (même cadre exact que 0 s) ; 24,61 s impact blanc → allée (franc, « Roof first ») ; 33,8 s carton |
| Lecture aveugle (Gemini 3 flash preview, 37 images sans texte ni son) | 1re passe **8/10** : histoire et geste compris, 1re image « a bit plain », impact blanc « crash ou transition ? » → plaque déjà soulevée à 0 s avec poudre, montants de notre pare-brise ajoutés → 2e passe **8/10** : 1re image « makes me curious… if it will cause an accident », impact plus listé comme flou ; reste non lu sans texte : l'étiquette orange (le prix), et l'impact sur la voiture de derrière n'apparaît pas dans son résumé |

## Fiche 9 points (skill film-canvas)
1. **Premières secondes** — fait : à 0 s la berline et sa plaque soulevée occupent ≈ 45 % de la largeur, au centre, hors du cinquième bas ; la plaque fonce sur la caméra pendant la question (voix à 0,3 s) ; CLEAR YOUR ROOF? dès la 1re image. Résultat d'abord (O3) sans réponse : on coupe avant l'impact.
2. **Sans son** — fait : lecture aveugle 8/10 (`lecture_aveugle.json`), problème (la neige du toit glisse au freinage et aveugle) et geste (dégager le toit) compris. Non lus sans texte : le prix, l'impact sur la voiture de derrière. Avis de lecture, pas oracle.
3. **Rythme** — fait : information neuve toutes les 1-3 s ; passage le plus lent 13,2-16,8 s (« That's why… », essuie-glaces et poussée de caméra seulement).
4. **Raccords** — fait sur l'export (planche des coupes) : la plaque relie toutes les coupes ; l'autoroute revient dans le cadre exact de l'ouverture ; l'allée garde cadrage et lumière (lampe du porche à droite) en B et F.
5. **Identité** — un seul langage : nuit #0E1621 à l'aube, crème, orange (brosse, étiquette, repères), sous-titres de la série ; berline crème et raton de `univers_canvas.js` (face, dos) ; profil dessiné ici.
6. **Récompense** — fait : l'impact attendu depuis 0 s arrive à 23,8 s ; le geste (ROOF ✓ puis GLASS ✓) à 24,9 s sur l'objet du sujet ; A8 à 26,7 s ; la question finale à 34,1 s.
7. **Son** — mesuré ci-dessus ; **non vérifié à l'oreille** (Claude n'entend pas) : h tranche sur le niveau de la musique, le whump, le crissement des freinages, les essuie-glaces (caoutchouc) et le silence avant l'avalanche.
8. **Lecture continue** — séquences à 10 i/s sur l'ouverture (0-2,9 s), à 5 i/s sur les trois feux (6,9-12,3 s), planches des coupes et des gestes (poussée du toit 25,2-25,7 s), détecteur d'image figée ; fluidité **à vérifier par h**.
9. **Accents** — A1 : « your roof » dès 0,3 s, puis « your driveway », « your windshield », « the car behind you » ; A2 : 5 maillons (ça tient ? → ça bouge → encore → l'avalanche → et sur l'autoroute ? → la voiture de derrière) ; A3 : « That's why roof snow lands on your windshield the moment you brake » (AAA) ; A4 : la plaque qui avance par étapes et l'étiquette qui monte à $1,000 ; **A7** : 1re phrase = titre YouTube = 1re ligne de légende ; **A8** : « Your car was wearing a hat » (la plaque à terre en forme de chapeau) ; **A9** : « Be honest: do you clear yours? » dite et écrite, YES / NO.

## Exactitude
- **Vérifié (relu le 16/11)** : AAA Western and Central New York, « Driving with snow on car: Don't risk it » (https://westerncentralnyaaa.com/node/37822) : « Snow left on your car's roof can suddenly slide forward onto your windshield while braking, instantly blocking your view of the road » ; « flying off to endanger vehicles behind you » ; « chunks of snow and ice flying off your vehicle » ; **« Begin with your car's roof… Clear from top to bottom »** (source de « Roof first. Then the glass. ») ; N.J.S.A. 39:4-77.1 (https://law.justia.com/codes/new-jersey/title-39/section-39-4-77-1/) : 25-75 $ par infraction ; 200-1 000 $ si la neige ou la glace délogée blesse ou cause des dégâts matériels.
- **New Jersey dit à l'écran** (NEW JERSEY, citation de la loi) et dans la voix ; la description et la légende disent « Rules differ by state ».
- **Simplifications dites ici** : les trois feux où la plaque avance par étapes sont une mise en scène (AAA dit qu'elle glisse au freinage, sans nombre de freinages) ; la plaque qui touche notre pare-brise ne casse rien et ne blesse personne ; aucune vitesse, distance ni masse n'est montrée.

## Écarts assumés
- Pas de juges flat2d (scène Canvas hors moteur). Pas de phrase d'envoi (A9 la remplace).
- 37,6 s (37,2 s avant la reprise de l'impact), plus long que le lavage (31,8 s) : la voix v2 du pitch fait 92 mots ; Kore à ×1,15, la limite fixée par h.
- 8 plans au lieu d'un plan unique : l'histoire est un trajet (autoroute → allée → ville → carrefour → autoroute → allée) ; la plaque est le repère commun, l'autoroute revient dans le même cadre.
- La plaque en vol est une boîte 3D simple à bords duveteux : elle se lit comme un bloc de neige (lecture aveugle), pas comme une vraie avalanche.

## Reprise de l'impact du carrefour (v3, 16/11 ~20:20 Bruxelles)

Retour de h sur la v1 : « l'impact est nul à 12 secondes », « c'est plat ! ». Mesures de l'autre fil sur la v2 : choc −1,3 dB sous la voix, mot « why » 0,24 s après le choc.

- Voix : écart avant « That's why… » passé de 1,15 à 1,6 s (`voix/montage.py`), toute la suite décalée de +0,4 s ; le plan D commence 0,15 s avant la fin de « Third. ».
- Image (`tools/impact_canvas.js`, palier « gros ») : gel de 0,12 s sur l'image du contact, secousse de tout le cadre (trauma 0,8, 30 px, rotation 0,025 rad, léger zoom pour ne pas montrer les bords), caisse qui s'enfonce de 42 px puis remonte en dépassant, éclat blanc de 2 images, chute de la plaque en 0,17 s qui accélère, 50 blocs plus gros.
- Son (`son.py`, v3b après les mesures des fils « skill émotions » et « oreilles ») : choc regroupé (chute de sable, couche grave 70 → 42 Hz, bois, craquement, corps > 300 Hz) puis saturé ensemble et refiltré sous 7 kHz ; claquement net 1-6 kHz (attaque 2 ms) sur l'image du contact ; coup sec 15 ms puis tassement. Raison : la 1re version mettait 76 % de l'énergie sous 120 Hz, donc presque muette au haut-parleur d'un téléphone. Craquements de la lèvre et souffle de la chute baissés de 7-8 dB pour que le silence d'avant s'entende.
- Mesuré sur l'export Instagram : `mesure_impact.py` tout OK : choc +5,0 dB sur la voix, creux avant 35 dB, 85 % de l'énergie au-dessus de 300 Hz, **0,93 s sans mot** après le choc, mouvement 130 × la médiane, 1 image figée (le gel). `ecoute_mix.py` : 0 bloquant ; bande téléphone : choc +8,7 dB sur la voix, contraste +40,9 dB, attaque 20 ms ; silence 11,79-12,21 s à −19,4 dB sous le film ; fond −17,5 dB sous la voix ; −14,4 LUFS, crête vraie −1,4 dBTP. Restent à revoir (hors critique de h) : brush4, ok_ws et brake2 décalés de 57-130 ms, attaques confondues avec le début de la voix (« Second. » commence à 9,28 s) ; chute de la plaque en F (attaque 80 ms).
- Carte du son : `/mnt/project-files/videos/neige_toit/carte_son_v3.png`.
- Planche 10 i/s de 11,6 à 12,8 s : `/mnt/project-files/videos/neige_toit/avalanche_v3_10ips.png`.
- **Non vérifié** : à l'oreille (la saturation peut sonner sale, h tranche) ; fluidité en lecture continue.
