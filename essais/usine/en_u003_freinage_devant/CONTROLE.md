# Contrôle · usine, gabarit vue conducteur · en_u003_freinage_devant · 03/12/2026

Sujet trié : « la voiture de devant pile sur l'autoroute : on la suit de trop près » ; menace freinage_devant ; film 19.3 s, 30 i/s, 1080×1920, un seul plan. Écrit par tools/usine.py ; rien ici n'est publié par l'usine.

Procédés : trois-reponses-du-sujet, accroche-trois-fonctions, relance-mi-film

barre câbles-pince : en dessous : image de jour plate, voiture de devant pas assez proche au contre-pied, compte lu comme un quiz au test aveugle

## Partition (temps lus dans la voix)
| temps | t (s) | phrase |
|---|---|---|
| ouverture | 0.0-1.9 | The car ahead slams on its brakes. |
| croyance | 2.4-3.4 | I was right on his bumper. |
| contre_pied | 4.0-5.0 | There's no room to stop. |
| relance | 5.5-6.6 | I jam my brakes down. |
| relance2 | 7.2-8.6 | The gap just keeps shrinking. |
| regle | 9.2-10.9 | Count seconds for following distance. |
| geste | 11.4-13.6 | Watch his bumper pass a pole and start counting. |
| detail | 14.1-16.2 | If you reach it in under four seconds you're too close. |
| fin | 16.6-17.7 | That's why I count seconds. |

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : gabarit vue conducteur, un seul plan à la place du conducteur ; le sujet (freinage_devant) est ce que voit le conducteur et où vont ses yeux, le regard est la caméra. |
| R02 | fait : comparaison_gagnants.jpg (pince 158 k, câbles 24 k, à côté du film) ; verdict : en dessous : image de jour plate, voiture de devant pas assez proche au contre-pied, compte lu comme un quiz au test aveugle. |
| R03 | fait : à 0.5 s la menace est à l'image au-dessus du cinquième bas (images_cles.jpg) ; la question reste ouverte jusqu'au geste (11.4 s). |
| R04 | fait : orange seulement sur le repère du geste et sur les mots clés des sous-titres (bumper, pole, seconds, stop) ; fond sombre. |
| R05 | fait : sous-titres et au plus un repère dessiné (compte ou anneau) ; aucune source à l'écran. |
| R06 | fait : Pennsylvania Driver's Manual (PennDOT), Chapter 3, Managing Space, 4-Second Rule, citation retrouvée mot pour mot dans la page lue le 2026-12-03 par le code (tools/usine.py) : « When the bumper passes a road marking or a roadside object like a telephone pole, start counting how many seconds it takes you to reach the same spot on the road. If you pass the marking or object in less than four seconds, you are following too closely. ». |
| R07 | fait : porte du script par le code (aucun share, send, tag, comment, follow, subscribe, save) sur les phrases et la légende. |
| R08 | fait : narratrice en « je » (Kore, Gemini TTS, champ style), 58 mots, sans coupe ni accélération ; 100% des mots du script entendus par faster-whisper. |
| R09 | fait : témoins dessinés comme les vrais (pleins phares bleu, croisement vert, ABS ambre), compteur en mph ; aucune température. |
| R10 | fait : ni mascotte ni bruitage enfantin ; sons Mixkit enregistrés seulement (production/gabarit_conducteur/sons.json). |
| R11 | fait : tools/controle_film.py : sauts hors coupes : aucun ; images figées > 0,5 s : aucune ; secondes presque immobiles (< 35 % du mouvement médian) : aucune |
| R12 | fait : tools/ecoute_mix.py 0 bloquant (-14.1 LUFS, crête ? dBTP) ; fond -18.1 dB sous la voix ; Mixkit Sound Effects Free License, aucun média CC BY. |
| R13 | fait : la fin rejoue la même route, la menace passée ou à distance, l'objet du geste au centre (16.6-19.3 s). |
| R14 | fait : 1) sujet : {'qui': 'A daily commuter on a busy highway.', 'perd': 'Their reaction time and safe stopping distance.', 'envoi': 'A friend who always drives too close, saying: watch the pole.'} ; 2) moment : menace à 0 s, contre-pied 4.0-5.0 s ; 3) croyance 2.4-3.4 s jouée ; 4) relance 5.5-6.6 s (29 % de la durée) ; 5) geste 11.4-13.6 s, fin affirmative ; 6) un lieu, aucun titre. |
| R15 | fait : brouillon de l'usine, jamais programmé par elle ; la publication est une décision à part (statut.json reste hors video_validee). |
| R16 | sans objet : pas de pitch à part ; le sujet d'une ligne trié par h (« la voiture de devant pile sur l'autoroute : on la suit de trop près ») tient lieu de pitch, script écrit par l'usine. |
| R17 | fait : le geste se voit dans le plan (regard qui se déplace, manette, mains sur le volant ou compte sur un repère), repère orange sur l'objet du geste. |
| R18 | fait : la menace (lumière, mur blanc, distance, glisse) évolue avec l'enjeu et donne le point focal pendant la preuve. |
| R19 | sans objet : aucune pièce à nommer, les témoins et le compteur se lisent sans étiquette. |
| R20 | sans objet : rien de caché à ouvrir ; le sujet est ce que fait le conducteur. |
| R21 | fait : tools/attention.py 0 bloquant ; tools/contraste_pic.py et spectateur.py non lancés par l'usine. |
| R22 | fait : couverture dans publication.json (lignes écrites par l'usine, image à choisir à la validation) ; hors série. |
| R23 | fait : une prise Kore par film (quota gratuit), reprise seulement si sa durée sort de 15-24 s ; Claude n'entend pas l'intonation. |
| R24 | fait : images_cles.jpg (pince et câbles à côté de l'ouverture, du temps fort et du geste) ; verdict : en dessous : image de jour plate, voiture de devant pas assez proche au contre-pied, compte lu comme un quiz au test aveugle. |
| R25 | RATÉ : aveugle.json, tools/lisibilite_aveugle.py sur 3 images sans texte (0.5 s, 4.5 s, 14.5 s) ; au moins une image ratée. |
| R26 | fait : tools/attention.py 0 bloquant. |
