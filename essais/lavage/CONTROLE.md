# Contrôle · Reel « Should you wash your car in winter? » (en_ep57_winterwash) · 16/11/2026

Film : `film.html` (v1, 31,8 s, 30 i/s) · voix `voix/voix_montee.wav` (Kore « conteur », 87 mots, pauses resserrées, **×1,12**, décalée de 0,4 s ; texte vérifié par transcription Gemini 3 flash preview, aucun mot manquant ni doublé) ·
son `son.py` (timeline.json) · exports `/mnt/project-files/videos/lavage/final/Lavage_{Instagram,YouTube_60fps,TikTok,Snapchat}.mp4`.
Pitch accepté par h le 16/11 16:21 UTC (`editorial/selection/2026-11-16_laver_hiver.md`). Variable par rapport à la pince : la structure (bloc A7-A9). 1er Reel A7-A9.
Consigne de h pendant la production (17:22 Bruxelles) : musique et sons d'ambiance satisfaisants présents, sans saturer.

## Déroulé (temps du film)
| Temps | Image | Question ouverte |
|---|---|---|
| 0-4,0 s | gros plan, bas de portière crème couvert de croûte blanche, gerbe de neige salée à 0,1 s ; WASH IT IN WINTER? dès 0 s ; « dirty again » : coup d'éponge, CLEAN ✓, nouvelle gerbe, TOMORROW | ça sert à quelque chose ? |
| 4,0-7,3 s | la caméra plonge dans la croûte ; loupe : cubes de sel ; NOT DIRT barré → ROAD SALT | et alors, du sel ? |
| 7,3-13,8 s | deux gouttes sur une tôle, thermomètre 40 → 32 °F : WATER gèle et craque (ICE) ; 32 → −6 °F : SALT WATER reste liquide (STILL LIQUID), halo de rouille dessous | où va cette eau ? |
| 13,8-17,4 s | la caméra plonge sous le bas de caisse : plancher, longeron, conduite de frein clipsée, étrier orange ; gouttes salées pendues à la conduite ; BRAKE LINE, TO YOUR BRAKES | c'est grave ? |
| 17,4-22,2 s | barres NHTSA 3,0 (OTHER STATES) contre 43,0 (SALT STATES) qui montent, ×14 ; source en petit | que faire ? |
| 22,2-24,0 s | jet du nettoyeur : la croûte part derrière le jet, ruissellement, la portière brille ; WASH IT ✓ | — |
| 24,0-25,2 s | sous la voiture : le jet chasse les gouttes salées ; RINSE UNDERNEATH ✓ | — |
| 25,2-28,3 s | A8 : portière propre qui brille ; « It's seasoned » : une salière géante la ressale | — |
| 28,3-31,8 s | A9 : carton centré Be honest: DO YOU WASH YOURS IN WINTER? YES / NO, TELL ME BELOW ↓ | (commentaires) |

## Mesures
| Point | Résultat |
|---|---|
| Sonie / crête vraie (Instagram) | −14,0 LUFS, crête vraie −2,0 dBTP |
| Musique « Vastness » | −19,7 dB sous la voix pendant qu'elle parle, −14,4 dB dans les respirations (avant : ≈ −34) ; carton −9,6 dB |
| Bruitages vs voix (dB, `son.py`) | gerbe 0 s −19 ; éponge −26 ; cristaux −27 ; glace qui craque −22 ; gouttes sous la voiture −22 ; ×14 −17 ; jet −13 ; jet sous la voiture −14 ; salière −21 |
| Images quasi figées > 0,5 s (freezedetect n = 0,003) | 9 passages de 0,5-0,9 s (neige et gouttes seules bougent : fin du thermomètre 12,9 s, dessous 15,1-17,3 s, ×14 21,4 s, portière propre 25,6 s) et le carton final (voix) ; aucun > 1 s hors carton |
| Coupes (export, image avant / après) | 7,30 s loupe → gouttes (changement franc, la voix enchaîne « And it's freezing ») ; 13,79 s plongée continue de 0,45 s sous le bas de caisse ; 22,20 s ×14 → portière (retour au plan d'ouverture) ; 23,98 s portière → dessous (« rinse underneath ») ; 25,24 s dessous → portière propre ; 28,32 s carton |
| Lecture aveugle (Gemini 3 flash preview, 32 images sans texte ni son) | 1er export 7/10, solution non lue (jet pris pour un faisceau de lumière) → jet redessiné (filets d'eau, gouttes, embruns, ruissellement) → **8/10**, histoire et geste compris (sel → rouille sous la voiture → laver au jet) ; salière jugée « métaphore » sans texte |

## Fiche 9 points (skill film-canvas)
1. **Premières secondes** — fait : à 0 s la portière crème et la croûte occupent toute la largeur (sujet = 100 % de la largeur), la gerbe frappe à 0,1 s avec un vrai son d'éclaboussure, WASH IT IN WINTER? dès la 1re image, voix « Should you wash your car in winter? » à 0,4 s. Question posée avant toute réponse.
2. **Sans son** — fait : lecture aveugle 8/10 (`lecture_aveugle.json`), problème et solution compris ; incertitudes : le rôle du thermomètre (gel ou vitesse de réaction), la salière (métaphore). Avis de lecture, pas oracle.
3. **Rythme** — fait : une information neuve toutes les 1-3 s ; passage le plus lent : 9,7-12,5 s (le thermomètre descend, la goutte salée bouge ; compteur qui égrène au son).
4. **Raccords** — fait sur l'export (planche des coupes) : la portière garde cadrage, lumière (lampadaire au sodium en haut à gauche) et taille aux trois retours (0 s, 22,2 s, 25,2 s) ; la plongée sous le bas de caisse est un mouvement continu ; le dessous garde le même cadrage entre 13,8 s et 24,0 s.
5. **Identité** — un seul langage : fond nuit #0E1621, crème, orange (étrier, barres, bandeau), pastilles et sous-titres de la série ; la berline crème de la série en gros plan de profil (dessinée ici, bas de caisse et roue).
6. **Récompense** — fait : la réponse (laver, et dessous) arrive à 22,3 s sur l'objet du sujet, la chute A8 à 26,5 s, la question A9 à 28,6 s ; dernière image = la question.
7. **Son** — mesuré ci-dessus ; **non vérifié à l'oreille** (Claude n'entend pas) : h tranche sur le niveau de la musique, le jet (bruit large bande), la salière et le craquement de glace (synthèse).
8. **Lecture continue** — séquences à 10 i/s autour de l'ouverture (0-1,6 s) et de la salière (26,4-28 s), planche des coupes, planche 1 i/s, détecteur d'image figée ; fluidité **à vérifier par h**.
9. **Accents** — A1 : « your car » dès 0,4 s, puis « your car », « your brake lines » ; A2 : 4 maillons (inutile ? → c'est du sel ; il gèle donc pas de rouille ? → l'eau salée reste liquide ; où ? → sur les freins ; grave ? → ×14) ; A3 : la croûte blanche sur la voiture = le sel (vu par tout conducteur d'État salé ; AAA « salt residue ») ; A4 : thermomètre 40 → −6 °F et barres 3,0 → 43,0 qui comptent ; A5 non utilisé ; A6 (facultatif) non utilisé ; **A7** : 1re phrase « Should you wash your car in winter? » = titre YouTube = 1re ligne de légende IG, rien avant ; **A8** : « Your car isn't dirty. It's seasoned. » (26,5-28,1 s, ≈ 1,5 s pour « It's seasoned ») ; **A9** : « Be honest: do you wash yours in winter? » dite et écrite, YES / NO, à la place de « send this to ».

## Exactitude
- **Vérifié (relu le 16/11)** : NHTSA PE10-010 (résumé de clôture) : « complaint rates per 100,000 vehicles for Salt Belt States is 43.0 and Non-Salt Belt is 3.0 » (43/3 = 14,3) ; NHTSA EA11-001 : pannes surtout après 10 ans, usure du revêtement « in severe corrosion states » ; AAA 21/02/2017 : « Frequently wash your vehicle, paying particular attention to the undercarriage » ; FHWA-RD-95-202 : saumure de NaCl « freezes at about -21°C (-6°F) ».
- **Simplifications dites ici** : « 14 times » = une enquête (camions et SUV GM 1999-2003, plaintes) ; la voix dit « one federal probe » et « reported » ; l'image montre la rouille qui pique pendant la phrase (raccourci de temps, la corrosion prend des années, dit dans la description « most failures on vehicles more than 10 years old ») ; « STEEL » sous les gouttes = tôle, la conduite de frein réelle est en acier revêtu ; −6 °F est la limite basse de la saumure, le sel de route reste efficace jusqu'à ≈ 15 °F (FHWA), non dit.
- Laver par grand froid peut geler les joints : description et légende conseillent un jour au-dessus de zéro et de sécher les joints.

## Écarts assumés
- Pas de juges flat2d (scène Canvas hors moteur). Pas de phrase d'envoi (A9 la remplace, décision de h).
- Musique et ambiances nettement plus présentes que dans les Reels précédents (consigne de h 17:22) : variable supplémentaire signalée dans la fiche d'expérience.
- 8 plans au lieu d'un plan unique : l'histoire va de la portière au thermomètre puis sous la voiture et revient (aller-retour) ; la portière sert de repère commun.
