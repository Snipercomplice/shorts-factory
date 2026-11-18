# Contrôle · Reel 2 du gabarit second frein · roues droites (en_ep77_wheelsstraight)

Export : `essais/roues/moteur/export/Roues_Instagram.mp4` (copie `/mnt/project-files/videos/roues/`), 29,5 s, image montée par le moteur verrouillé, son `son_gabarit.py` (mix exact du second frein).

## Règles du moteur
R-coupe 11,99 s · R-nuit · R-cran · R-creux 3,0 s · R-fin 82 %, fin 0,60 s après · R-jauge · R-textes · chef : tout passe.
Recette durée 29,5 s : hors 24-27 (règle T suspendue par le gabarit ; gabarit 28,5 ± 0,5 : écart de 0,5 s, gardé).
Contraste du pic (14,55 s) : luminance ×6,1, mouvement ×58 sur la médiane ; 0 point à revoir.

## Six questions (film-canvas phase 4 point 10)
1. **Sans le son, à 2 s** : carrefour de nuit vu du siège, feu vert, phares d'en face, rétroviseur où des phares grossissent (étiquette NOT SLOWING DOWN à 1,8 s), volant tourné à gauche, jauge IF YOU'RE HIT. Problème et enjeu lisibles ; la réponse (les roues) n'est pas donnée.
2. **Destinataire sans consigne** : écart voulu, phrase d'envoi figée par le gabarit (« just started driving », mot pour mot le second frein).
3. **Avant 8 s** : trou de curiosité « Where you end up depends on one thing. Your hands are on it. » (4,4-7,5 s), croyance à 8,7 s.
4. **Couleur** : orange sur les mots clés seulement (Your hands are on it, early, oncoming traffic, straight, Wheels straight, just started driving). Rouge = file d'en face et pic, vert = feu et témoin de clignotant, bleu = roues droites.
5. **Changement d'état** par fenêtre de 5 s : 0-5 phares qui grossissent dans le rétro ; 5-10 mains éclairées, roues qui braquent ; 10-15 coupe vue de dessus, la voiture de derrière arrive, flèche rouge, choc ; 15-20 poussée dans la file d'en face, manuel ouvert, volant qui se redresse, jauge qui retombe ; 20-25 roues droites, attente, on tourne ; 25-29 virage dans la voie dégagée, carton.
6. **0-1,5 s** : voix à 0,0 s, situation au « you » et menace dans le rétro ; pas de rupture forte avant 1,8 s (point faible).

## Son (`tools/ecoute_mix.py`, sans Gemini)
−14,4 LUFS, crête −3,0 dBTP, 0 échantillon écrêté, 0 bloquant, 0 point à revoir. Niveaux par rapport à la voix : pic −3,8 dB, clic du geste −1,1, gant −16,4, résultat −4,4 ; route −20 dB, musique −18 à −19 dB.

## Spectateur (`tools/spectateur.py`)
Premier mot à 0,0 s ; 7 mots en 2 s ; étendue 10,8 demi-tons. Pauses longues : 1,7 s après le pic (15,7 s), 1,32 s à 20,8 s, 1,0 s à 23,5 s. Compte rendu : `spectateur/compte_rendu.md`.

## Corrections après la 1re planche
- Le rétroviseur était à moitié caché sous la jauge : descendu sous elle et agrandi ; ses phares grossissent pendant toute l'ouverture (« isn't slowing down »).
- La jauge restait sur ONCOMING LANE pendant « Wheels straight » : elle retombe quand le volant se redresse (act_keep), c'est le changement d'état du geste.
- L'étiquette DRIVER'S MANUALS pointait une flèche : un manuel ouvert, ligne surlignée, est dessiné dans le coin du pare-brise pendant la phrase d'autorité.

## Écarts au gabarit et au pitch
- Voix : pauses ramenées à 0,55 s puis ×1,07 (prise Kore plus lente que celle du second frein).
- « Turn when it's clear. » rattaché à la phrase d'envoi pour tenir R-fin (82-88 %), comme « Pull over. » dans l'air recyclé.
- Le pitch prévoyait de rejouer le choc roues droites ; le résultat montre plutôt l'attente roues droites puis le virage une fois la voie libre (le film ne dit pas qu'un choc roues droites est sans danger).
- Fluidité vue sur planches seulement ; lecture continue par h.

## v2 · ouverture en scène (h 18/11 22:41Z « tu ne montres pas la conséquence du tout au début » ; « une vraie voiture… des phares qui approchent, un bruit d'accident, une voiture qui bouge avec des voitures qui viennent en face, puis un écran noir »)
- Essai écarté : la collision vue de dessus de 0 à 1,8 s (un schéma, pas une scène).
- Retenu : la jauge IF YOU'RE HIT est rouge (ONCOMING LANE) dès 0 s, tant que les roues sont braquées ; les phares foncent dans le rétro jusqu'à « down » (3,5 s) ; choc (secousse, éclair, rétro aveuglé), le pare-brise glisse vers les phares d'en face qui remplissent l'écran, voile rouge ; 0,35 s de noir et de silence ; retour au volant sur « Where you end up depends on one thing ». La cause (les roues) reste cachée jusqu'au « But ».
- Son : coup sourd 2150 −6 + verrou 2858 + verre 1693 + klaxon 718, coupés au noir ; route et musique coupées pendant le noir. −14,4 LUFS, crête −1,3 dBTP, 0 bloquant.

## v3 · choc plus montré (h 23:07Z « il faut plus le montrer, là on dirait il est timide »)
Le choc durait 0,5 s. Il dure ~1,4 s, de « down » à « Where you end up » (on finit dans la file d'en face) : la cabine encaisse (coup vers l'avant, secousse forte, lacet), pare-brise fendu, volant arraché, les phares de derrière inondent la cabine ; une voiture d'en face entière (carrosserie, calandre, phares durs) grossit jusqu'à remplir l'écran ; second impact (éclair), puis 0,35 s de noir et retour au volant sur « depends on one thing ». Son : deux impacts, verre plus fort, klaxon tenu ~1,3 s. −14,4 LUFS, crête −1,9 dBTP, 0 bloquant ; contraste du pic 0 point.
