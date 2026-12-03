# Contrôle · usine, gabarit vue conducteur · en_u004_aquaplaning · 03/12/2026

Sujet trié : « aquaplaning sous la pluie : freiner quand la voiture glisse sur l'eau » ; menace aquaplaning ; film 21.1 s, 30 i/s, 1080×1920, un seul plan. Écrit par tools/usine.py ; rien ici n'est publié par l'usine.

Procédés : trois-reponses-du-sujet, accroche-trois-fonctions, relance-mi-film

barre câbles-pince : en dessous : la glisse ne se lit pas sur une image fixe, loupe des pédales illisible, test aveugle raté sur 2 images sur 3

## Partition (temps lus dans la voix)
| temps | t (s) | phrase |
|---|---|---|
| ouverture | 0.0-2.2 | Water covers the whole road ahead. |
| croyance | 2.9-3.7 | So I hit the brakes. |
| contre_pied | 4.4-6.4 | The car keeps sliding on the water. |
| relance | 7.0-7.8 | I jerk the wheel. |
| relance2 | 8.5-10.1 | Now the back starts sliding too. |
| regle | 10.7-11.7 | Do not use the brakes. |
| geste | 12.4-13.5 | Slow down gradually. |
| detail | 14.2-16.8 | A slight change of direction can throw you into a skid. |
| fin | 17.4-19.5 | You slow down gradually without the brakes. |

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : gabarit vue conducteur, un seul plan à la place du conducteur ; le sujet (aquaplaning) est ce que voit le conducteur et où vont ses yeux, le regard est la caméra. |
| R02 | fait : comparaison_gagnants.jpg (pince 158 k, câbles 24 k, à côté du film) ; verdict : en dessous : la glisse ne se lit pas sur une image fixe, loupe des pédales illisible, test aveugle raté sur 2 images sur 3. |
| R03 | fait : à 0.5 s la menace est à l'image au-dessus du cinquième bas (images_cles.jpg) ; la question reste ouverte jusqu'au geste (12.4 s). |
| R04 | fait : orange seulement sur le repère du geste et sur les mots clés des sous-titres (water, brakes, sliding, wheel, skid) ; fond sombre. |
| R05 | fait : sous-titres et au plus un repère dessiné (compte ou anneau) ; aucune source à l'écran. |
| R06 | fait : California Driver's Handbook (DMV), Safe Driving, Hydroplaning, citation retrouvée mot pour mot dans la page lue le 2026-12-03 par le code (tools/usine.py) : « Slow down gradually. Do not use the brakes. ». |
| R07 | fait : porte du script par le code (aucun share, send, tag, comment, follow, subscribe, save) sur les phrases et la légende. |
| R08 | fait : narratrice en « je » (Kore, Gemini TTS, champ style), 54 mots, sans coupe ni accélération ; 100% des mots du script entendus par faster-whisper. |
| R09 | fait : témoins dessinés comme les vrais (pleins phares bleu, croisement vert, ABS ambre), compteur en mph ; aucune température. |
| R10 | fait : ni mascotte ni bruitage enfantin ; sons Mixkit enregistrés seulement (production/gabarit_conducteur/sons.json). |
| R11 | fait : tools/controle_film.py : sauts hors coupes : aucun ; images figées > 0,5 s : aucune ; secondes presque immobiles (< 35 % du mouvement médian) : aucune |
| R12 | fait : tools/ecoute_mix.py 0 bloquant (-14.2 LUFS, crête ? dBTP) ; fond -13.3 dB sous la voix ; Mixkit Sound Effects Free License, aucun média CC BY. |
| R13 | fait : la fin rejoue la même route, la menace passée ou à distance, l'objet du geste au centre (17.4-21.1 s). |
| R14 | fait : 1) sujet : {'qui': 'A driver caught in heavy rain this week.', 'perd': 'Tire traction on the road.', 'envoi': 'A friend who drives in the rain, with the note: Watch this.'} ; 2) moment : menace à 0 s, contre-pied 4.4-6.4 s ; 3) croyance 2.9-3.7 s jouée ; 4) relance 7.0-7.8 s (33 % de la durée) ; 5) geste 12.4-13.5 s, fin affirmative ; 6) un lieu, aucun titre. |
| R15 | fait : brouillon de l'usine, jamais programmé par elle ; la publication est une décision à part (statut.json reste hors video_validee). |
| R16 | sans objet : pas de pitch à part ; le sujet d'une ligne trié par h (« aquaplaning sous la pluie : freiner quand la voiture glisse sur l'eau ») tient lieu de pitch, script écrit par l'usine. |
| R17 | fait : le geste se voit dans le plan (regard qui se déplace, manette, mains sur le volant ou compte sur un repère), repère orange sur l'objet du geste. |
| R18 | fait : la menace (lumière, mur blanc, distance, glisse) évolue avec l'enjeu et donne le point focal pendant la preuve. |
| R19 | sans objet : aucune pièce à nommer, les témoins et le compteur se lisent sans étiquette. |
| R20 | sans objet : rien de caché à ouvrir ; le sujet est ce que fait le conducteur. |
| R21 | fait : tools/attention.py 0 bloquant ; tools/contraste_pic.py et spectateur.py non lancés par l'usine. |
| R22 | fait : couverture dans publication.json (lignes écrites par l'usine, image à choisir à la validation) ; hors série. |
| R23 | fait : une prise Kore par film (quota gratuit), reprise seulement si sa durée sort de 15-24 s ; Claude n'entend pas l'intonation. |
| R24 | fait : images_cles.jpg (pince et câbles à côté de l'ouverture, du temps fort et du geste) ; verdict : en dessous : la glisse ne se lit pas sur une image fixe, loupe des pédales illisible, test aveugle raté sur 2 images sur 3. |
| R25 | RATÉ : aveugle.json, tools/lisibilite_aveugle.py sur 3 images sans texte (0.5 s, 5.2 s, 13.6 s) ; au moins une image ratée. |
| R26 | fait : tools/attention.py 0 bloquant. |
