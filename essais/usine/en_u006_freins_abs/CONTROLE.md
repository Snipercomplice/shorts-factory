# Contrôle · usine, gabarit vue conducteur · en_u006_freins_abs · 04/12/2026

Sujet trié : « pomper la pédale de frein d'une voiture avec ABS » ; menace freins_abs ; film 24.3 s, 30 i/s, 1080×1920, un seul plan. Écrit par tools/usine.py ; rien ici n'est publié par l'usine.

Procédés : trois-reponses-du-sujet, accroche-trois-fonctions, relance-mi-film

barre câbles-pince : en dessous : image encore sous câbles-pince après la passe lumière (moins de détail et de matière, aplats) ; rythme et son au niveau mesuré

## Partition (temps lus dans la voix)
| temps | t (s) | phrase |
|---|---|---|
| ouverture | 0.0-2.6 | Traffic stops dead on slick roads. |
| croyance | 3.0-4.4 | So I pump the brake reflexively. |
| contre_pied | 5.0-7.7 | Inside, the ABS pumps the brakes. |
| relance | 8.0-9.3 | Much faster than my foot. |
| relance2 | 9.9-11.9 | My pumping just interrupts it. |
| regle | 12.8-15.0 | Never pump the brake pedal. |
| geste | 15.5-17.5 | Keep firm, steady pressure down. |
| detail | 18.0-19.9 | The pedal may pulsate slightly. |
| fin | 20.6-22.7 | I pump. ABS pumps faster. |

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : gabarit vue conducteur, un seul plan à la place du conducteur ; le sujet (freins_abs) est ce que voit le conducteur et où vont ses yeux, le regard est la caméra. |
| R02 | fait : comparaison_gagnants.jpg (pince 158 k, câbles 24 k, à côté du film) ; verdict : en dessous : image encore sous câbles-pince après la passe lumière (moins de détail et de matière, aplats) ; rythme et son au niveau mesuré. |
| R03 | fait : à 3.6 s la menace est à l'image au-dessus du cinquième bas (images_cles.jpg) ; la question reste ouverte jusqu'au geste (15.5 s). |
| R04 | fait : orange seulement sur le repère du geste et sur les mots clés des sous-titres (Traffic, brake, ABS, pedal, pressure) ; fond sombre. |
| R05 | fait : sous-titres et au plus un repère dessiné (compte ou anneau) ; aucune source à l'écran. |
| R06 | fait : Honda owner's manual, Anti-lock Brake System (ABS), citation retrouvée mot pour mot dans la page lue le 2026-12-04 par le code (tools/usine.py) : « You should never pump the brake pedal. Let the ABS work for you by always keeping firm, steady pressure on the brake pedal. ». |
| R07 | fait : porte du script par le code (aucun share, send, tag, comment, follow, subscribe, save) sur les phrases et la légende. |
| R08 | fait : narratrice en « je » (Kore, Gemini TTS, champ style), 48 mots, sans coupe ni accélération ; 100% des mots du script entendus par faster-whisper. |
| R09 | fait : témoins dessinés comme les vrais (pleins phares bleu, croisement vert, ABS ambre), compteur en mph ; aucune température. |
| R10 | fait : ni mascotte ni bruitage enfantin ; sons Mixkit enregistrés seulement (production/gabarit_conducteur/sons.json). |
| R11 | fait : tools/controle_film.py : sauts hors coupes : aucun ; images figées > 0,5 s : aucune ; secondes presque immobiles (< 35 % du mouvement médian) : 22-23 s, 23-24 s ; forme contre les virales (tools/porte_trois_secondes.py) : == FreinsAbs_brouillon.mp4 (24.3 s) : PASSE |
| R12 | fait : tools/ecoute_mix.py 0 bloquant (-14.3 LUFS, crête ? dBTP) ; fond -18.5 dB sous la voix ; Mixkit Sound Effects Free License, aucun média CC BY. |
| R13 | fait : la fin rejoue la même route, la menace passée ou à distance, l'objet du geste au centre (20.6-24.3 s). |
| R14 | fait : 1) sujet : {'qui': 'A driver braking hard on a slippery road', 'perd': 'Stopping distance and steering control', 'envoi': "A friend who still pumps their brakes, saying: 'Stop doing this.'"} ; 2) moment : menace à 0 s, contre-pied 5.0-7.7 s ; 3) croyance 3.0-4.4 s jouée ; 4) relance 8.0-9.3 s (33 % de la durée) ; 5) geste 15.5-17.5 s, fin affirmative ; 6) un lieu, une question en titre jusqu'à la règle. |
| R15 | fait : brouillon de l'usine, jamais programmé par elle ; la publication est une décision à part (statut.json reste hors video_validee). |
| R16 | sans objet : pas de pitch à part ; le sujet d'une ligne trié par h (« pomper la pédale de frein d'une voiture avec ABS ») tient lieu de pitch, script écrit par l'usine. |
| R17 | fait : le geste se voit dans le plan (regard qui se déplace, manette, mains sur le volant ou compte sur un repère), repère orange sur l'objet du geste. |
| R18 | fait : la menace (lumière, mur blanc, distance, glisse) évolue avec l'enjeu et donne le point focal pendant la preuve. |
| R19 | sans objet : aucune pièce à nommer, les témoins et le compteur se lisent sans étiquette. |
| R20 | sans objet : rien de caché à ouvrir ; le sujet est ce que fait le conducteur. |
| R21 | fait : tools/attention.py 0 bloquant ; tools/contraste_pic.py et spectateur.py non lancés par l'usine. |
| R22 | fait : couverture dans publication.json (lignes écrites par l'usine, image à choisir à la validation) ; hors série. |
| R23 | fait : une prise Kore par film (quota gratuit), reprise seulement si sa durée sort de 15-24 s ; Claude n'entend pas l'intonation. |
| R24 | fait : images_cles.jpg (pince et câbles à côté de l'ouverture, du temps fort et du geste) ; verdict : en dessous : image encore sous câbles-pince après la passe lumière (moins de détail et de matière, aplats) ; rythme et son au niveau mesuré. |
| R25 | fait : aveugle.json, tools/lisibilite_aveugle.py sur 3 images sans texte (3.6 s, 5.4 s, 16.7 s) ; toutes comprises. |
| R26 | fait : tools/attention.py 0 bloquant. |
