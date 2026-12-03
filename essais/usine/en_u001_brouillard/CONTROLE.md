# Contrôle · usine, gabarit vue conducteur · en_u001_brouillard · 03/12/2026

Sujet trié : « le brouillard la nuit : allumer ses pleins phares pour mieux voir » ; menace brouillard ; film 23.7 s, 30 i/s, 1080×1920, un seul plan. Écrit par tools/usine.py ; rien ici n'est publié par l'usine.

Procédés : trois-reponses-du-sujet, accroche-trois-fonctions, relance-mi-film

barre câbles-pince : en dessous : image (mur blanc plat, peu de détail) et test aveugle raté sur 2 images sur 3

## Partition (temps lus dans la voix)
| temps | t (s) | phrase |
|---|---|---|
| ouverture | 0.0-1.9 | Thick night fog hides the road. |
| croyance | 2.6-4.1 | I turn my high beams on. |
| contre_pied | 4.8-6.7 | Everything turns into a white wall. |
| relance | 7.9-9.7 | Red taillights appear right in front. |
| relance2 | 10.5-11.4 | I never saw him coming. |
| regle | 11.4-14.7 | High-beam headlights will reflect back and cause glare. |
| geste | 15.5-16.9 | Use your low-beam headlights. |
| detail | 17.4-20.0 | Make sure you can stop within the space you can see ahead. |
| fin | 20.5-22.1 | Low beams keep the glare away. |

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : gabarit vue conducteur, un seul plan à la place du conducteur ; le sujet (brouillard) est ce que voit le conducteur et où vont ses yeux, le regard est la caméra. |
| R02 | fait : comparaison_gagnants.jpg (pince 158 k, câbles 24 k, à côté du film) ; verdict : en dessous : image (mur blanc plat, peu de détail) et test aveugle raté sur 2 images sur 3. |
| R03 | fait : à 0.5 s la menace est à l'image au-dessus du cinquième bas (images_cles.jpg) ; la question reste ouverte jusqu'au geste (15.5 s). |
| R04 | fait : orange seulement sur le repère du geste et sur les mots clés des sous-titres (fog, high beams, low-beam headlights, glare) ; fond sombre. |
| R05 | fait : sous-titres et au plus un repère dessiné (compte ou anneau) ; aucune source à l'écran. |
| R06 | fait : California Driver's Handbook (DMV), Safe Driving, Fog or Heavy Smoke, citation retrouvée mot pour mot dans la page lue le 2026-12-03 par le code (tools/usine.py) : « High-beam headlights will reflect back and cause glare. Use your low-beam headlights. Make sure you can stop within the space you can see ahead. ». |
| R07 | fait : porte du script par le code (aucun share, send, tag, comment, follow, subscribe, save) sur les phrases et la légende. |
| R08 | fait : narratrice en « je » (Kore, Gemini TTS, champ style), 59 mots, sans coupe ni accélération ; 97% des mots du script entendus par faster-whisper. |
| R09 | fait : témoins dessinés comme les vrais (pleins phares bleu, croisement vert, ABS ambre), compteur en mph ; aucune température. |
| R10 | fait : ni mascotte ni bruitage enfantin ; sons Mixkit enregistrés seulement (production/gabarit_conducteur/sons.json). |
| R11 | fait : tools/controle_film.py : sauts hors coupes : 14.90 s (×8.4), 14.93 s (×9.8), 14.97 s (×11.9), 15.00 s (×13.1), 15.03 s (×13.3), 15.07 s (×12.9), 15.10 s (×12.3), 15.13 s (×11.4), 15.17 s (×10.7), 15.20 s (×10.0), 15.23 s (×8.5), 23.47 s (×11.2), 23.50 s (×17.3), 23.53 s (×20.8), 23.57 s (×20.5), 23.60 s (×18.7) ; images fig |
| R12 | fait : tools/ecoute_mix.py 0 bloquant (-14.0 LUFS, crête ? dBTP) ; fond -18.5 dB sous la voix ; Mixkit Sound Effects Free License, aucun média CC BY. |
| R13 | fait : la fin rejoue la même route, la menace passée ou à distance, l'objet du geste au centre (20.5-23.7 s). |
| R14 | fait : 1) sujet : {'qui': 'A commuter driving late at night through unexpected heavy fog.', 'perd': 'Visibility, reaction time, and safety.', 'envoi': 'A friend who frequently drives late at night, with the message: "Watch out for this in the fog."'} ; 2) moment : menace à 0 s, contre-pied 4.8-6.7 s ; 3) croyance 2.6-4.1 s jouée ; 4) relance 7.9-9.7 s (33 % de la durée) ; 5) geste 15.5-16.9 s, fin affirmative ; 6) un lieu, aucun titre. |
| R15 | fait : brouillon de l'usine, jamais programmé par elle ; la publication est une décision à part (statut.json reste hors video_validee). |
| R16 | sans objet : pas de pitch à part ; le sujet d'une ligne trié par h (« le brouillard la nuit : allumer ses pleins phares pour mieux voir ») tient lieu de pitch, script écrit par l'usine. |
| R17 | fait : le geste se voit dans le plan (regard qui se déplace, manette, mains sur le volant ou compte sur un repère), repère orange sur l'objet du geste. |
| R18 | fait : la menace (lumière, mur blanc, distance, glisse) évolue avec l'enjeu et donne le point focal pendant la preuve. |
| R19 | sans objet : aucune pièce à nommer, les témoins et le compteur se lisent sans étiquette. |
| R20 | sans objet : rien de caché à ouvrir ; le sujet est ce que fait le conducteur. |
| R21 | fait : tools/attention.py 0 bloquant ; tools/contraste_pic.py et spectateur.py non lancés par l'usine. |
| R22 | fait : couverture dans publication.json (lignes écrites par l'usine, image à choisir à la validation) ; hors série. |
| R23 | fait : une prise Kore par film (quota gratuit), reprise seulement si sa durée sort de 15-24 s ; Claude n'entend pas l'intonation. |
| R24 | fait : images_cles.jpg (pince et câbles à côté de l'ouverture, du temps fort et du geste) ; verdict : en dessous : image (mur blanc plat, peu de détail) et test aveugle raté sur 2 images sur 3. |
| R25 | RATÉ : aveugle.json, tools/lisibilite_aveugle.py sur 3 images sans texte (0.5 s, 5.4 s, 16.9 s) ; au moins une image ratée. |
| R26 | fait : tools/attention.py 0 bloquant. |
