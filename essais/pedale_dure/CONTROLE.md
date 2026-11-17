# Contrôle · Reel « la pédale de frein dure » (en_ep53_hardpedal) · 16/11/2026

## v2 (16/11 02:45, retour de h 02:34 : « la femme parle un peu trop vite »)
- Voix ×1,12 au lieu de ×1,253 (même prise, mêmes pauses : `voix/montage.py 28.645`) ; tout le film ralenti du même rapport (`KT` dans film.html), donc calage voix / image / sous-titres / sons inchangé. Durée 30,9 s.
- Mesures v2 : −14,0 LUFS, crête −2,9 → −3,4 dBFS ; image figée seulement sur le carton final (30,03-30,83 s) ; bruitages vs voix : pshh −6,3, butée −2,5, ralenti −18,1 dB. Les temps ci-dessous sont ceux de la v1 (× 1,119 pour la v2).

Film : `film.html` (27,6 s, 30 i/s, **un seul plan, aucune coupe**) · voix `voix/voix_montee.wav` (Kore « conteur », 83 mots, pauses resserrées, ×1,253, décalée de 0,45 s) ·
son `son.py` (timeline.json) · exports `/mnt/project-files/videos/pedale_dure/final/PedaleDure_{Instagram,YouTube_60fps,TikTok,Snapchat}.mp4`.

## Consignes de h (pitch accepté 16/11 01:01 UTC)
| Consigne | Réalisation |
|---|---|
| Plongée continue pédale → servofrein, sans coupe | 3,2-6,9 s : la caméra remonte le bras, suit la tige à travers le tablier, recule pour montrer le boîtier (« Behind it sits a big can »), puis plonge dedans ; la coque s'ouvre en coupe (5,5-6,4 s) |
| Vide bleu foncé / air orange ; la chambre orange se remplit et pousse la membrane d'un coup sec sur « outside air rushes in » | front de remplissage orange depuis l'entrée d'air autour de la tige (8,60-8,88 s), membrane qui claque avec rebond amorti à 8,86 s (« rushes ») ; chambres étiquetées VACUUM / AIR |
| « pshh » pneumatique à 0 s ; « thud » sourd, métallique, lourd sur « turns to stone » | pshh à 0,12 s (−5,8 dB vs voix) pendant que la pédale descend ; butée à 16,47 s (−2,5 dB vs voix), musique coupée dessous, tremblement de l'image, membrane immobile, NO ASSIST, pédale grise HARD |

## Mesures (`tools/controle_film.py`, `ebur128`)
| Point | Résultat |
|---|---|
| Sonie / crête vraie (Instagram) | −13,9 LUFS, crête −2,9 dBFS |
| Bruitages vs voix (dB) | pshh 0 s −5,8 ; air −9,0 ; claquement −7,5 ; 3e appui moteur coupé −14,2 ; butée −2,5 ; ralenti −18,6 ; pompe −14,5 ; appui tenu −10,2 ; musique −25 à −31, −59 sous la butée |
| Images figées > 0,5 s | 26,83-27,57 s : carton final immobile (voulu, 0,7 s avant le rebouclage) |
| Sauts hors coupes | aucun saut d'une image : les alertes sont des suites d'images pendant le voyage (3,4-4,0 s) et la plongée (5,9-6,7 s), mouvements de caméra continus, et les remplissages d'air voulus « d'un coup sec » |
| Secondes presque immobiles | aucune |
| Lecture aveugle (Gemini 3.6 flash, 27 images à 1 i/s **sans aucun texte ni son**, `lecture_aveugle.json`, 2,6 k tokens) | lit « pédale → piston → cylindre à deux chambres orange / bleue » ; lisibilité 7/10 ; ne sait pas nommer l'appareil, ni lire les blocs bleus ni le ✕ rouge. Dans le film réel ces trois points portent une étiquette (BRAKE BOOSTER, RESERVE, PUMP?) et les sous-titres : avis de lecture, pas oracle |

## Fiche 8 points (skill film-canvas)
1. **Premières secondes** — fait : à 0,05 s la chaussure et la pédale occupent ≈ 75 % de la largeur, bouton START allumé ; la pédale descend de ≈ 100 px à 0,12-0,5 s avec contour de départ et flèche ; question écrite WHY DOES IT SINK? sur le mot « sink » (1,35 s).
2. **Sans son** — fait (planche sans texte ci-dessus) ; avec sous-titres et étiquettes, chaque étape est nommée.
3. **Rythme** — fait : nouveauté toutes les 1-3 s ; le passage le plus calme est 0,6-3,2 s (pédale enfoncée, bandeau qui arrive à 1,35 s, léger travelling) et 17,7-19,4 s (moteur relancé puis coupé, route sous le bouton).
4. **Raccords** — sans objet (aucune coupe) ; continuité vérifiée à 10 i/s sur le voyage et la plongée.
5. **Identité** — un seul langage : fond nuit #0B111B, orange #FF6B1A, crème, mêmes encadrés que la pince et la neige.
6. **Récompense** — fait : la réponse pratique (ne pas pomper, appuyer fort et tenir) arrive à 23,5-26 s avec le retour arrière ◀◀, l'appui tenu (HOLD) et la route qui s'arrête ; carton « ENGINE DIED? DON'T PUMP. / PRESS HARD & HOLD ✓ ».
7. **Son** — mesuré ci-dessus ; **non vérifié à l'oreille** (Claude n'entend pas) : h tranche sur le pshh synthétique, la butée et le ralenti.
8. **Lecture continue** — non faite en continu ici : séquences à 10 i/s (ouverture, voyage, claquement, butée), détecteur d'image figée ; fluidité **à vérifier par h**.

## Exactitude
- **Vérifié (relu le 16/11)** : Kia SG2 2024 « Power brakes » : « you can still stop your vehicle by applying greater force to the brake pedal than you normally would. The stopping distance, however, will be longer. » ; « When the engine is not running, the reserve brake power is partially depleted each time the brake pedal is applied. » ; « Do not pump the brake pedal when the power assist has been interrupted. » Subaru (manuel d'atelier, manualslib p. 317) : pédale enfoncée, démarrer : « The pedal should move slightly down ». Nissan Qashqai 2025 (relu par le fil précédent) : « engine vacuum or vacuum from an engine-driven pump ».
- **Écarts au pitch pour l'exactitude** : « Every time you start your car, the brake pedal sinks » → « Ever felt your brake pedal sink when you start the car? » (elle ne s'enfonce que pied sur la pédale et réserve entamée) ; carton : « Takes more force, stops longer · vacuum-assisted brakes » (Kia : distance plus longue ; limite aux freins à dépression).
- **Simplifications dites ici** : 3 blocs RESERVE (aucun nombre dans les manuels : « partially depleted each time ») ; au relâchement, l'air de la chambre arrière passe dans la chambre avant (principe du servofrein à dépression, schématisé) ; « turns to stone » est une image (le manuel dit « greater force »).
- Ép. 10 (ABS, « faut-il pomper ? ») : même conseil, autre mécanisme ; pas un doublon (pitch, ligne doublon).

## Écarts assumés
- Pas de juges flat2d (scène Canvas hors moteur). Pas de phrase d'envoi (facultative, règle 11).
- Souffles pneumatiques en synthèse numpy : Mixkit répondait 429 aux recherches ce soir ; la butée part d'un enregistrement Mixkit (1564) filtré + résonance métallique maison.
- Durée 27,6 s (plus long que la neige, 22 s) : le pitch annonçait ~25 s ; la voix Kore est lente (35 s brut), accélérée à ×1,253 comme la neige (×1,25).
