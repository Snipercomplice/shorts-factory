# Contrôle : le bouton qui dégivre aussi tes rétroviseurs (en_ep101_mirrordefrost), v1 du 23/11

Pitch accepté par h le 23/11 à 10:58 Bruxelles (« Hahaha vasy top »). Export : `exports/en_ep101_mirrordefrost/RetroDegivrage_Instagram.mp4` (34,2 s).
Ce contrôle est exigé par `tools/verrou_regles.py` (règles `editorial/regles_film.json`).

Procédés : geste-de-la-semaine, objet-du-spectateur (étape 1-2) ; gros-plan-objet-0s, nuit-eclairee-par-objet (ouverture) ; coupe-objet, transformation-en-direct (preuve et résultat). Ressort gardé du passager arrière : le spectateur cherche (3-2-1).

## Plans et raccords (C = continu, X = coupe)

| Plan | Temps | Contenu | Raccord d'entrée et raison |
|---|---|---|---|
| A | 0-10,0 s | rétro gelé, la moufle racle à la carte, son visage dans la bande grattée ; poussée lente | — |
| B | 10,0-18,0 s | tableau de clim : « Find the button. » + 3-2-1, croix sur la commande des rétros, le doigt appuie sur la lunette arrière, la caméra va au voyant | X : la rupture est le défi (on quitte le geste pour chercher) |
| R | 18,0-20,1 s | lunette arrière vue de l'habitacle, les fils s'allument, le givre recule | X : la croyance se montre là où elle croit que ça chauffe |
| H | 20,1-25,1 s | retour au même rétro (bande grattée identique), le verre devient transparent, résistance + fil vers le bouton | X : retour au lieu du geste ; puis C dans l'objet (le trajet du courant est l'info) |
| P | 25,1-26,0 s | insert du doigt qui appuie, le voyant s'allume | X : insert, ponctuation sur « One press » |
| M | 26,0-34,2 s | le givre fond depuis le centre, elle apparaît surprise, plan tenu | X : retour au rétro ; puis plan tenu = le résultat |

Planche avant/après de chaque coupe relue sur le brouillon monté : un défaut trouvé (la bande grattée disparaissait au plan M), corrigé avant le rendu final.

## Tableau des règles

| Règle | Ce qu'elle demande | Statut et observation sur l'export |
|---|---|---|
| R01 | plans tirés de l'histoire | fait : le geste raté se passe sur le rétro (A, gros plan, c'est là qu'elle gratte) ; la solution est un bouton, donc le tableau de bord à hauteur de doigt (B) ; la croyance porte sur la lunette, donc on la montre (R) ; la preuve est cachée derrière le verre du même rétro, donc coupe d'objet sur ce rétro (H) ; le résultat se voit là où le geste avait raté (M) |
| R02 | dessin comparé à 2-3 gagnants, jugé par Claude | fait : `comparaison_gagnants.jpg` met pince (155 k), garage (91 k), volant v2 (78 k) et buée (43 k) à côté de 4 images du film (0,5 / 15,6 / 22,5 / 28,5 s). Même langage (nuit, lumière d'objet, aplats détaillés), tableau de clim au niveau de la buée, rétro plus chargé que le garage. Ce qui reste plus faible : le tiers bas des plans du rétro est une portière presque vide. verdict : au niveau |
| R03 | lisible à 0,5 s, question ouverte | fait : à 0,5 s le rétro gelé occupe 80 % de la largeur au centre, la moufle et la carte bleue raclent, le clignotant orange pulse ; question ouverte « pourquoi elle gratte encore ? », la réponse (le bouton) n'arrive qu'à 15 s |
| R04 | orange sur l'objet clé seulement | fait : orange sur le voyant du bouton, la résistance et le fil, les fils de la lunette ; mots orange : « defroster », « heater », « button », « middle ». Le clignotant du rétro est ambre réel |
| R05 | deux textes au plus | fait : pendant le 3-2-1 (10,1-13,4 s) la question et son anneau seuls, sous-titres coupés ; ailleurs un sous-titre plus au plus une étiquette (REAR DEFROST, HEATER) |
| R06 | chiffre sourcé | fait : aucun chiffre ; le fait (bouton arrière = rétros chauffants aussi) vient des manuels Honda, Kia, Mazda CX-30, Lexus RX300 (cités dans publication.json). La limite « si tes rétros sont chauffants » est dite à la voix (29,4 s) et dans la légende, sans renvoi au manuel |
| R07 | aucune consigne d'envoi | fait : aucune phrase ni carton d'envoi, de partage ou d'abonnement ; aucun destinataire nommé |
| R08 | voix | fait : narratrice en « je » (« I'm scraping », « I thought »), Kore, prise A ; blancs voulus : 2,4 s après « Find it. » pour le 3-2-1, clic dans le blanc après « This one. » |
| R09 | voyants réels, °C | fait : panneau de clim type réel (deux molettes, commande des rétros L/R, A/C, recyclage, dégivrage avant, dégivrage arrière, AUTO), icône de lunette arrière normalisée (rectangle + ondes), voyant orange sur le bouton. « Minus ten » à la voix : °C ; pas de température écrite |
| R10 | animation adulte, objets en gros plan | fait : pas de mascotte ; gros plans du rétro, du bouton, de la résistance. Sons réels Mixkit |
| R11 | regardé en mouvement | fait : planches autour de chaque coupe (avant/après) et de la fonte (26,7-29,2 s) ; caméra en `spline()` ; la fluidité en lecture continue reste à juger par h |
| R12 | son mesuré, licences | fait : `tools/ecoute_mix.py` : 0 bloquant, 0 écrêtage, −14,7 LUFS, crête vraie −3,8 dBTP, fond −15 dB sous la voix ; 3 points à revoir non corrigés : le clic de 15,4 s reste peu contrasté au téléphone (+5,8 dB, il suit « one. »), l'attaque du second clic est molle (130 ms mesurés, le grave du fond s'y mêle). Sons Mixkit (licence sans crédit), Vastness à −22 dB sous la voix |
| R13 | récompense finale | fait : de 26,6 à 29 s le givre recule depuis le centre et son visage surpris apparaît net, sur le même rétro qu'à 0 s ; la carte ne revient pas |
| R14 | six étapes de la recette | fait : 1 sujet, le bouton arrière dégivre aussi les rétros (15-17 s) ; 2 moment, nuit de gel, elle gratte à la carte (0-4 s) ; 3 croyance « I thought it only heated the back glass » (18,2-20 s) ; 4 preuve, la résistance derrière le verre reliée au même bouton (20,6-25 s) ; 5 résultat, la fonte depuis le centre (26,6-29 s) ; 6 peau, nuit, orange sur le bouton et la résistance seulement, 34,2 s |
| R15 | montré avant programmation | fait : brouillon v1 envoyé à h dans le fil le 23/11 vers 11:40 ; feu vert écrit de h le 23/11 11:50:06 Bruxelles (10:50:06Z) : « Ok go publié » |
| R16 | pitch tel quel, écarts signalés | fait : première phrase dite mot pour mot (0-3,8 s), puis « My car had a button for this the whole time. Find it. » et le 3-2-1. Écarts signalés à h dans l'envoi : la croyance montrée sur la lunette arrière (plan R) ; numéro de série fixé au feu vert selon l'ordre réel de publication |
| R17 | geste en gros plan | fait : la moufle et la carte sur le verre (0-6 s), le doigt sur le bouton (14,9-15,4 s et insert 25,1-26 s) |
| R18 | repère visuel qui évolue | fait : l'anneau du 3-2-1 qui se vide (10,1-13,1 s) ; puis le courant orange qui court du bouton à la résistance (22,7-24,4 s) ; puis le trou de fonte qui s'agrandit (26,6-29 s) |
| R19 | étiquettes sur les pièces | fait : REAR DEFROST sur le bouton (16-18 s), HEATER sur la résistance (21-25 s) |
| R20 | coupe de l'objet | fait : le givre et le verre deviennent transparents (20,6-21,5 s), la résistance en serpentin et son fil apparaissent |
| R21 | contraste_pic et spectateur | fait : les deux outils passés sur le brouillon monté, résultats et points à revoir dans la section « Contrôles du spectateur » ci-dessous |
| R22 | couverture et série | fait : `episodes/en_ep101_mirrordefrost/images/couverture.jpg` (« SCRAPING YOUR MIRROR? / THERE'S A BUTTON », image à 1,2 s) ; logo WHAT YOUR CAR HIDES #N posé par `tools/repere_serie.mjs` après l'export, N fixé au feu vert selon l'ordre de publication |
| R23 | trois prises, choix de h | fait : prises A, B, C ; `spectateur.py prises` classe A en tête (0 mot manquant, 4,2 syll/s, éveil 0,64 ; C : 1 manquant ; B : 2 manquants). Montage sur A ; les trois envoyées à h, qui a donné son feu vert sans changer de prise : A gardée |
| R24 | images clés jugées avant d'animer | fait : `images_cles.jpg` (ouverture, bouton, fonte) à côté de garage et buée ; décor détaillé et éclairé, visage et geste, un événement par image. Test à l'aveugle : 1 et 2 comprises 3/3, la fonte 1/2 en image fixe puis comprise en séquence animée (`aveugle_fonte.json`, 23/11 : « frost on a car side mirror is cleared away… to reveal the reflection of a person », doute noté : chaleur ou grattage). verdict : au niveau |
| R25 | geste visible, 3 images comprises sans texte | fait : accord de h écrit le 23/11 11:50 Bruxelles (« Ok go publié ») après avoir vu le film avec ce défaut. Détail : images du film sans texte (`aveugle.json`, 23/11) : grattage à 1,2 s et bouton à 15,6 s compris à chaque passe ; la fonte (séquence 26,7-29,2 s) comprise une passe sur deux, l'autre la lit comme un grattage. Image fixe de la fonte : jamais comprise. Deux essais faits, envoyé à h avec ce défaut |

## Contrôles du spectateur (R21)

- `contraste_pic.py` (pic = début de la fonte, 26,6 s) : luminance ×1,26 sur la médiane (repère ≥ ×1,4), mouvement ×1,98 (repère ≥ ×15), son +3,7 dB. 2 points à revoir, non corrigés : la fonte est une transformation lente, pas un éclair ; le pic se lit sur le visage qui apparaît, pas sur un changement du plan entier. Défaut assumé et signalé à h.
- `spectateur.py` (brouillon monté, sans événements) : 12 phrases transcrites ; un mot mal entendu, « back glass » lu « back lap » à 19,4 s (phrase la plus rapide, 6 syll/s) ; « ten » transcrit « 10 ». 5 coupes, plan médian 6,5 s ; à 0-2 s l'objet détaché occupe 23-36 % de l'image, contraste ~100, mouvement 4,4 (médiane du film 2,5).

## Défauts connus

- Tiers bas des plans du rétro : portière presque vide.
- L'insert P montre le voyant éteint puis allumé alors qu'il était allumé à la fin de B : c'est un rappel du geste, pas une suite.
- « back glass » mal articulé dans la prise A (19,4 s) : à trancher par h avec le choix de prise.
- Le pic (fonte) s'éclaire peu (×1,26) : transformation lente.
- La lunette (plan R) dure 2 s : la fonte en bandes peut se lire comme des stores avant que les fils ne rougissent.
