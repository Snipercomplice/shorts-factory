# Contrôle · Reel « coincé dans la neige : l'antipatinage » (en_ep52_stucksnow) · 16/11/2026

Film : `film.html` (22,0 s, 30 i/s, blueprint de h du 16/11 00:39 suivi tel quel) · voix `voix/voix_montee.wav` (Kore, 80 mots, pauses resserrées, ×1,25 → 21,8 s) ·
son `son.py` (timeline.json) · exports `/mnt/project-files/videos/neige/final/Neige_{Instagram,YouTube_60fps,TikTok,Snapchat}.mp4`.

## Mesures (`tools/controle_film.py`, `ebur128`)
| Point | Résultat |
|---|---|
| Images figées > 0,5 s | aucune (v1 : 17,57-18,17 s, corrigé : la moufle se retire, le voyant TRAC OFF pulse, le dézoom commence à 18,15 s) |
| Sauts hors coupes | aucun (v1 : ×9 à 18,83 s pendant la sortie du moyeu, lissé) |
| Secondes presque immobiles | 13-14 s (silence voulu), 15-18 s : lecture du manuel, surlignage au feutre, moufle qui arrive ; voulu, à juger par h |
| Sonie / crête vraie (Instagram) | −14,0 LUFS, crête −1,9 dBFS (voir la ligne finale ci-dessous après le dernier export) |
| Bruitages vs voix (dB) | moteur 0 s −3 ; moteur étouffé −12 ; capteur −13 ; étrier −11 ; silence 13,8-14,1 s : −160 (rien) ; clic du bouton −7 ; sortie −5 ; fin −8 |
| Musique | Vastness −38 dB, coupée au silence, reprise sous le manuel |
| Lecture aveugle (Gemini 3.6, 24 images sans texte ni son, `lecture_aveugle.json`) | histoire comprise en entier (coincé, l'antipatinage bride, manuel, bouton, sortie, remettre) ; lisibilité 6/10 ; défaut cité : texte du manuel trop petit → phrase utile passée en 50 px ; « première image abstraite » = choix du blueprint (poste de conduite) |

## Exactitude
- **Vérifié (relu le 15-16/11)** : Toyota Tundra « If the vehicle gets stuck in fresh snow or mud, VSC and TRAC may reduce power from the engine to the wheels. You may need to turn the system off to enable you to rock the vehicle in order to free it. » (citation exacte à l'écran) ; Honda « regulating engine output and selectively applying the brakes », « Immediately after freeing your vehicle, be sure to switch VSA on again ».
- **Simplification dite** : « sensors see three dead wheels and one spinning fast, just like an icy highway spinout » (principe de la comparaison des vitesses de roue).
- **Écarts au blueprint, pour l'exactitude** : « cuts the engine » → « cuts your power » ; « Turn off TRAC to rock the vehicle free » → citation exacte ; « 35 MPH » sur le mini-châssis → « SPINNING » (aucune source pour un chiffre).

## Écarts assumés
- Pas de juges flat2d (scène Canvas hors moteur). Pas de phrase d'envoi (le blueprint finit sur le carton et le rebouclage).
- Trois « …right? » de suite évités : ouverture par contradiction (« gives you less power »).
- Claude n'entend pas : l'oreille de h tranche sur le moteur de synthèse, le silence, le clic et le double bip.

## v1.1 (16/11 ~01:30, retours de h 01:19)
- 0 s : tableau de bord réduit (×0,8) et remonté sous le bandeau : la roue dans la congère se voit dessous dès la première image (la lecture aveugle le trouvait « abstrait »).
- 6,0-16,5 s : tableau de bord masqué pendant la coupe du moyeu ; « WHEEL SENSOR » et le mini-châssis ne sont plus recouverts (étiquette déplacée sous le capteur, titre du châssis au-dessus des roues).
- Carton final : les deux encadrés sur fond opaque #090D16.
- « ENGINE CUT » → « POWER CUT » (collé à la voix « cuts your power »).
- Voix et mixage inchangés.
