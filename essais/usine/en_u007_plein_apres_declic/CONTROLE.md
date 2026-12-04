# Contrôle · usine, gabarit vue conducteur · en_u007_plein_apres_declic · 04/12/2026

Sujet trié : « remettre de l'essence après le déclic de la pompe » ; menace plein_apres_declic ; film 22.7 s, 30 i/s, 1080×1920, un seul plan. Écrit par tools/usine.py ; rien ici n'est publié par l'usine.

Procédés : trois-reponses-du-sujet, accroche-trois-fonctions, relance-mi-film

barre câbles-pince : en dessous : image encore sous câbles-pince après la passe lumière (moins de détail et de matière, aplats) ; rythme et son au niveau mesuré ; aveugle 2/3 à ce passage (raccrochage lu « pistolet entouré », passé au passage précédent)

## Partition (temps lus dans la voix)
| temps | t (s) | phrase |
|---|---|---|
| ouverture | 0.0-1.3 | The pump clicks off. |
| croyance | 1.9-3.5 | I squeeze a few more times. |
| contre_pied | 4.2-5.6 | Inside, the tank is full. |
| relance | 6.3-8.2 | The extra gas gets sucked back out. |
| relance2 | 8.9-10.5 | I pay for gas I don't get. |
| regle | 11.2-13.3 | When it shuts off, your tank is filled. |
| geste | 14.0-15.3 | Do not top off. |
| detail | 16.0-17.8 | A sensing hole stops the pump. |
| fin | 18.4-21.1 | First click fills it; the rest you lose. |

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : gabarit vue conducteur, un seul plan à la place du conducteur ; le sujet (plein_apres_declic) est ce que voit le conducteur et où vont ses yeux, le regard est la caméra. |
| R02 | fait : comparaison_gagnants.jpg (pince 158 k, câbles 24 k, à côté du film) ; verdict : en dessous : image encore sous câbles-pince après la passe lumière (moins de détail et de matière, aplats) ; rythme et son au niveau mesuré ; aveugle 2/3 à ce passage (raccrochage lu « pistolet entouré », passé au passage précédent). |
| R03 | fait : à 2.7 s la menace est à l'image au-dessus du cinquième bas (images_cles.jpg) ; la question reste ouverte jusqu'au geste (14.0 s). |
| R04 | fait : orange seulement sur le repère du geste et sur les mots clés des sous-titres (pump, nozzle, gas, tank, click) ; fond sombre. |
| R05 | fait : sous-titres et au plus un repère dessiné (compte ou anneau) ; aucune source à l'écran. |
| R06 | fait : U.S. EPA news release, June 28, 2004, Don't Top off Your Gas Tank, citation retrouvée mot pour mot dans la page lue le 2026-12-04 par le code (tools/usine.py) : « When the pump automatically shuts off, that’s the signal your gas tank is filled. Putting more gas into an already full tank can actually damage your car’s vapor recovery system. ». |
| R07 | fait : porte du script par le code (aucun share, send, tag, comment, follow, subscribe, save) sur les phrases et la légende. |
| R08 | fait : narratrice en « je » (Kore, Gemini TTS, champ style), 55 mots, sans coupe ni accélération ; 100% des mots du script entendus par faster-whisper. |
| R09 | fait : témoins dessinés comme les vrais (pleins phares bleu, croisement vert, ABS ambre), compteur en mph ; aucune température. |
| R10 | fait : ni mascotte ni bruitage enfantin ; sons Mixkit enregistrés seulement (production/gabarit_conducteur/sons.json). |
| R11 | fait : tools/controle_film.py : sauts hors coupes : 1.90 s (×15.5), 2.90 s (×15.9), 4.77 s (×14.2), 6.30 s (×16.5), 7.37 s (×16.1), 8.87 s (×17.8), 9.80 s (×17.8), 12.27 s (×13.9), 14.00 s (×15.2), 14.40 s (×8.2), 14.43 s (×9.3), 14.47 s (×10.6), 14.50 s (×10.2), 14.53 s (×10.6), 14.57 s (×10.7), 14.60 s (×10.0), 14.63 s (×8.8), 1 ; forme contre les virales (tools/porte_trois_secondes.py) : == PleinApresDeclic_brouillon.mp4 (22.7 s) : PASSE |
| R12 | fait : tools/ecoute_mix.py 0 bloquant (-14.1 LUFS, crête ? dBTP) ; fond -18.1 dB sous la voix ; Mixkit Sound Effects Free License, aucun média CC BY. |
| R13 | fait : la fin rejoue la même route, la menace passée ou à distance, l'objet du geste au centre (18.4-22.7 s). |
| R14 | fait : 1) sujet : {'qui': 'Any driver filling up at the gas station this week', 'perd': 'Money for fuel that never goes into the tank', 'envoi': 'A friend who always squeezes the handle a few extra times, with the text: Stop doing this.'} ; 2) moment : menace à 0 s, contre-pied 4.2-5.6 s ; 3) croyance 1.9-3.5 s jouée ; 4) relance 6.3-8.2 s (28 % de la durée) ; 5) geste 14.0-15.3 s, fin affirmative ; 6) un lieu, une question en titre jusqu'à la règle. |
| R15 | fait : brouillon de l'usine, jamais programmé par elle ; la publication est une décision à part (statut.json reste hors video_validee). |
| R16 | sans objet : pas de pitch à part ; le sujet d'une ligne trié par h (« remettre de l'essence après le déclic de la pompe ») tient lieu de pitch, script écrit par l'usine. |
| R17 | fait : le geste se voit dans le plan (regard qui se déplace, manette, mains sur le volant ou compte sur un repère), repère orange sur l'objet du geste. |
| R18 | fait : la menace (lumière, mur blanc, distance, glisse) évolue avec l'enjeu et donne le point focal pendant la preuve. |
| R19 | sans objet : aucune pièce à nommer, les témoins et le compteur se lisent sans étiquette. |
| R20 | sans objet : rien de caché à ouvrir ; le sujet est ce que fait le conducteur. |
| R21 | fait : tools/attention.py 0 bloquant ; tools/contraste_pic.py et spectateur.py non lancés par l'usine. |
| R22 | fait : couverture dans publication.json (lignes écrites par l'usine, image à choisir à la validation) ; hors série. |
| R23 | fait : une prise Kore par film (quota gratuit), reprise seulement si sa durée sort de 15-24 s ; Claude n'entend pas l'intonation. |
| R24 | fait : images_cles.jpg (pince et câbles à côté de l'ouverture, du temps fort et du geste) ; verdict : en dessous : image encore sous câbles-pince après la passe lumière (moins de détail et de matière, aplats) ; rythme et son au niveau mesuré ; aveugle 2/3 à ce passage (raccrochage lu « pistolet entouré », passé au passage précédent). |
| R25 | RATÉ : aveugle.json, tools/lisibilite_aveugle.py sur 3 images sans texte (2.7 s, 7.4 s, 15.0 s) ; au moins une image ratée. |
| R26 | fait : tools/attention.py 0 bloquant. |
