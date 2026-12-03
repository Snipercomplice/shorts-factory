# Contrôle · usine, gabarit vue conducteur · en_u005_phares_en_face · 03/12/2026

Sujet trié : « phares d'en face qui aveuglent la nuit » ; menace phares_en_face ; film 22.6 s, 30 i/s, 1080×1920, un seul plan. Écrit par tools/usine.py ; rien ici n'est publié par l'usine.

Procédés : trois-reponses-du-sujet, accroche-trois-fonctions, relance-mi-film

barre câbles-pince : en dessous : image plus pauvre que les câbles et la pince (moitié basse sombre et vide, peu de détail et de lumière chaude), rythme et son au niveau sur les mesures ; contrôles automatiques passés

## Partition (temps lus dans la voix)
| temps | t (s) | phrase |
|---|---|---|
| ouverture | 0.0-1.9 | His brights stay on. |
| croyance | 2.6-3.9 | I stare right at him. |
| contre_pied | 4.4-5.2 | My lane disappears. |
| relance | 6.2-7.5 | I flash my high beams. |
| relance2 | 8.1-9.4 | Now we're both blind. |
| regle | 10.1-12.6 | Do not look directly into the oncoming headlights. |
| geste | 13.1-15.2 | Look toward the right edge of your lane. |
| detail | 15.7-17.6 | Watch him out of the corner of your eye. |
| fin | 18.2-21.0 | His lights blind you. The white line guides you. |

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : gabarit vue conducteur, un seul plan à la place du conducteur ; le sujet (phares_en_face) est ce que voit le conducteur et où vont ses yeux, le regard est la caméra. |
| R02 | fait : comparaison_gagnants.jpg (pince 158 k, câbles 24 k, à côté du film) ; verdict : en dessous : image plus pauvre que les câbles et la pince (moitié basse sombre et vide, peu de détail et de lumière chaude), rythme et son au niveau sur les mesures ; contrôles automatiques passés. |
| R03 | fait : à 0.5 s la menace est à l'image au-dessus du cinquième bas (images_cles.jpg) ; la question reste ouverte jusqu'au geste (13.1 s). |
| R04 | fait : orange seulement sur le repère du geste et sur les mots clés des sous-titres (brights, lane, edge, eye, lights) ; fond sombre. |
| R05 | fait : sous-titres et au plus un repère dessiné (compte ou anneau) ; aucune source à l'écran. |
| R06 | fait : California Driver's Handbook (DMV), Safe Driving, Darkness, citation retrouvée mot pour mot dans la page lue le 2026-12-03 par le code (tools/usine.py) : « Do not look directly into the oncoming headlights. Look toward the right edge of your lane. Watch the oncoming vehicle out of the corner of your eye. ». |
| R07 | fait : porte du script par le code (aucun share, send, tag, comment, follow, subscribe, save) sur les phrases et la légende. |
| R08 | fait : narratrice en « je » (Kore, Gemini TTS, champ style), 55 mots, sans coupe ni accélération ; 100% des mots du script entendus par faster-whisper. |
| R09 | fait : témoins dessinés comme les vrais (pleins phares bleu, croisement vert, ABS ambre), compteur en mph ; aucune température. |
| R10 | fait : ni mascotte ni bruitage enfantin ; sons Mixkit enregistrés seulement (production/gabarit_conducteur/sons.json). |
| R11 | fait : tools/controle_film.py : sauts hors coupes : 19.50 s (×9.6) ; images figées > 0,5 s : aucune ; secondes presque immobiles (< 35 % du mouvement médian) : aucune |
| R12 | fait : tools/ecoute_mix.py 0 bloquant (-14.0 LUFS, crête ? dBTP) ; fond -19.4 dB sous la voix ; Mixkit Sound Effects Free License, aucun média CC BY. |
| R13 | fait : la fin rejoue la même route, la menace passée ou à distance, l'objet du geste au centre (18.2-22.6 s). |
| R14 | fait : 1) sujet : {'qui': 'drivers commuting at night on dark two-lane highways', 'perd': 'their visibility and night vision temporarily', 'envoi': "a friend who always drives late, with the text 'never look straight at them'"} ; 2) moment : menace à 0 s, contre-pied 4.4-5.2 s ; 3) croyance 2.6-3.9 s jouée ; 4) relance 6.2-7.5 s (27 % de la durée) ; 5) geste 13.1-15.2 s, fin affirmative ; 6) un lieu, aucun titre. |
| R15 | fait : brouillon de l'usine, jamais programmé par elle ; la publication est une décision à part (statut.json reste hors video_validee). |
| R16 | sans objet : pas de pitch à part ; le sujet d'une ligne trié par h (« phares d'en face qui aveuglent la nuit ») tient lieu de pitch, script écrit par l'usine. |
| R17 | fait : le geste se voit dans le plan (regard qui se déplace, manette, mains sur le volant ou compte sur un repère), repère orange sur l'objet du geste. |
| R18 | fait : la menace (lumière, mur blanc, distance, glisse) évolue avec l'enjeu et donne le point focal pendant la preuve. |
| R19 | sans objet : aucune pièce à nommer, les témoins et le compteur se lisent sans étiquette. |
| R20 | sans objet : rien de caché à ouvrir ; le sujet est ce que fait le conducteur. |
| R21 | fait : tools/attention.py 0 bloquant ; tools/contraste_pic.py et spectateur.py non lancés par l'usine. |
| R22 | fait : couverture dans publication.json (lignes écrites par l'usine, image à choisir à la validation) ; hors série. |
| R23 | fait : une prise Kore par film (quota gratuit), reprise seulement si sa durée sort de 15-24 s ; Claude n'entend pas l'intonation. |
| R24 | fait : images_cles.jpg (pince et câbles à côté de l'ouverture, du temps fort et du geste) ; verdict : en dessous : image plus pauvre que les câbles et la pince (moitié basse sombre et vide, peu de détail et de lumière chaude), rythme et son au niveau sur les mesures ; contrôles automatiques passés. |
| R25 | RATÉ : aveugle.json, tools/lisibilite_aveugle.py sur 3 images sans texte (0.5 s, 5.0 s, 14.5 s) ; au moins une image ratée. |
| R26 | fait : tools/attention.py 0 bloquant. |
