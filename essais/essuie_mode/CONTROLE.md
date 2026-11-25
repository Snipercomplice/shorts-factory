# Contrôle : le mode caché des essuie-glaces (en_ep107_wipermode), v1 du 25-26/11

Demande de h, 25/11 22:51 Bruxelles : « Go faire un reel pour voir, tout tout seul […] comme la pince ». Pitch accepté par Claude seul (`editorial/selection/2026-11-25_essuie_glaces_mode.md`) ; rien n'est programmé : le film est montré à h le 26/11 au matin pour son go.
Ce contrôle est exigé par `tools/verrou_regles.py` (règles `editorial/regles_film.json`).

Procédés : geste-de-la-semaine, enjeu-corps-panne-argent (étape 1) ; objet-du-spectateur, main-dans-le-geste (étape 2) ; coupe-objet (la racine vue à travers le capot), transformation-en-direct (les balais qui montent) ; geste-arme (le levier tenu 2 s) ; nuit-eclairee-par-objet. Piège évité : aucun titre écrit à 0 s.

## Plans et raccords (C = continu, X = coupe)

| Plan | Temps | Contenu | Raccord d'entrée et raison |
|---|---|---|---|
| A | 0-16,6 s | dehors, nuit de neige : la voiture entière (toit enneigé, montants, capot entre les ailes, maison et porche derrière) ; la moufle soulève le bras ; poussée vers le pied du bras ; le capot devient transparent (racine sous le bord, liseré orange) ; elle tire fort : le coude frappe la tôle, éclair, éclat qui saute ; les deux anciens éclats cerclés ; le bras retombe, la main repart | — ; à l'intérieur du plan, C (le trajet du regard vers la racine est l'info) |
| B | 16,6-25,3 s | habitacle : START pressé, combiné qui s'éteint, le doigt pousse le levier vers MIST et le tient, anneau orange qui se remplit en 2 s, à travers le pare-brise enneigé les balais montent | X : saut de lieu (dehors → dedans) sur « My car had a hidden wiper mode » |
| C | 25,3-30,6 s | dehors, plan large : le bras, sorti de sous le capot, se relève libre ; les trois éclats cerclés l'un après l'autre | X : retour au lieu du geste raté, le résultat se voit là où le geste avait raté |

Planche des raccords : `tools/controle_film.py --coupes 16.58,25.3` : sauts ×88 et ×97 aux deux coupes voulues ; hors coupes, seulement la secousse du choc (11,5-11,7 s, voulue) ; aucune image figée.

## Tableau des règles

| Règle | Ce qu'elle demande | Statut et observation sur l'export |
|---|---|---|
| R01 | plans tirés de l'histoire | fait : le geste raté se passe sur le bras, dehors, plan large puis gros plan sur la racine (A) ; la cause est cachée sous le capot, donc coupe d'objet sur ce bord (A, 7,5-12 s) ; la solution est un levier, donc l'habitacle à hauteur de main (B) ; le résultat se voit sur le même capot (C) |
| R02 | dessin comparé à 2-3 gagnants, jugé par Claude | fait : `comparaison_gagnants.jpg` met pince (155 k), garage (91 k), volant v2 (78 k) et buée (43 k) à côté de 4 images du film (0,5 / 11,6 / 21,8 / 28,5 s). Première comparaison (26/11 vers 0 h) : en dessous dehors (verre sans cadre, bras fin, tiers bas vide) ; refait : voiture entière (toit enneigé, montants, rétro, ailes, maison derrière), bras et balai épaissis, balayette posée dans la neige du capot. Même langage (nuit, lumière d'objet, orange sur l'objet clé seul) ; dehors au niveau du garage (voiture en aplats lisible d'un coup), habitacle au niveau du volant et de la buée ; plus simple que la pince (moins de détail mécanique). verdict : au niveau |
| R03 | lisible à 0,5 s, question ouverte | fait : à 0,5 s la voiture entière dans la neige, de nuit, une moufle rouge et grise sur le bras d'essuie-glace ; question ouverte « elle relève ses essuie-glaces, et alors ? » ; la réponse (le mode caché) n'arrive qu'à 17 s |
| R04 | orange sur l'objet clé seulement | fait : orange sur le liseré du bord du capot (vue transparente), les cercles des éclats, MIST et l'anneau de maintien, le contour du bouton START quand on appuie ; mots orange : « hood. », « chips », « hidden », « hold. ». Le clignotant du rétro extérieur est ambre réel |
| R05 | deux textes au plus | fait : un sous-titre à la fois ; en B, les marquages du levier (HI LO INT OFF MIST) et du bouton (ENGINE START STOP) sont les inscriptions réelles des objets, pas des textes ajoutés (spectateur.py les lit comme texte : à juger par le relecteur) |
| R06 | chiffre sourcé | fait : « within 20 seconds » / « more than 2 seconds » : manuels Kia KA4 et MQ4A 2026 ; « two seconds » à la voix = la durée de maintien Kia ; la variante Mazda (MIST deux fois en 30 s) va dans la légende, sans renvoi au manuel ; « three winters » = l'histoire de la narratrice, pas une statistique |
| R07 | aucune consigne d'envoi | fait : aucune phrase ni carton d'envoi, de partage ou d'abonnement ; aucun destinataire nommé |
| R08 | voix | fait : narratrice en « je » qui avoue l'erreur (« I pull, and the arm chips the paint. Three winters in a row. »), Kore, style vide, prise B ; blancs voulus : 0,62 s avant « chips » (l'éclat tombe seul), 0,45 s avant « So how », 0,55 s avant « My car » |
| R09 | voyants réels, °C | fait : combiné et bouton START/STOP type réel, levier d'essuie-glace avec ses crans réels (MIST au-dessus de OFF, comme chez Kia/Hyundai) ; aucune température |
| R10 | animation adulte, objets en gros plan | fait : pas de mascotte ; gros plans du pied du bras, de l'éclat, du levier ; sons réels Mixkit et moteur synthétisé |
| R11 | regardé en mouvement | fait : planches de tout le film (spectateur.py), des raccords et autour du choc ; caméra en `spline()` ; une seconde presque immobile (21-22 s, levier tenu, l'anneau seul avance : c'est le maintien) ; la fluidité en lecture continue reste à juger par h |
| R12 | son mesuré, licences | fait : `tools/ecoute_mix.py` : 0 bloquant, 0 écrêtage, −15,2 LUFS, crête vraie −5,7 dBTP ; le choc tombe dans un trou de voix : contraste au téléphone +26,8 dB (pince 10-16). Points à revoir non corrigés : l'attaque du choc est mesurée lente (170 ms, la voix « chips » repart 0,14 s après), la retombée du bras (15,0 s) lue molle (120 ms) ; le cran du levier est 60 ms en retard (2 images). Sons Mixkit (licence sans crédit), Vastness à −22 dB sous la voix |
| R13 | récompense finale | fait : de 25,9 à 26,6 s le bras se relève libre, plus rien ne touche la tôle ; puis les trois éclats cerclés : le prix des trois hivers |
| R14 | six étapes de la recette | fait : 1 sujet, le mode caché (17-23 s) ; 2 moment, neige annoncée, elle relève les essuie-glaces (0-4 s) ; 3 croyance « Smart. They won't freeze to the glass. » (4,7-6,6 s) ; 4 preuve, la racine sous le capot et l'éclat (7,5-12,5 s) ; 5 résultat, les balais montent puis se relèvent libres (22,6-26,6 s) ; 6 peau, nuit, orange sur l'objet clé seul, 30,6 s |
| R15 | montré avant programmation | sans objet : rien n'est programmé ; le film est montré à h le 26/11 au matin, il donne son go et l'heure ou non |
| R16 | pitch tel quel, écarts signalés | fait : première phrase dite mot pour mot (0-4,3 s) ; écart du pitch signalé : le geste montré est celui de Kia/Hyundai (MIST tenu), la variante Mazda est dans la légende |
| R17 | geste en gros plan | fait : la moufle sur le bras (1,8-15 s), le doigt sur START (19,6 s) et sur le levier tenu (20,9-23,1 s) |
| R18 | repère visuel qui évolue | fait : le liseré orange du bord du capot (7,5-12 s), puis l'anneau de maintien qui se remplit (21,1-23,1 s), puis les éclats cerclés un à un (27,7-28,3 s) |
| R19 | étiquettes sur les pièces | sans objet : aucune étiquette ajoutée ; les seules inscriptions sont celles du levier et du bouton (réelles) ; la racine cachée est montrée par la transparence et le liseré, la voix la nomme (« under the hood ») |
| R20 | coupe de l'objet | fait : le bord du capot devient transparent (7,5-12 s), on voit le pied du bras et son pivot couchés dessous |
| R21 | contraste_pic et spectateur | fait : les deux outils passés sur le brouillon monté, résultats dans « Contrôles du spectateur » |
| R22 | couverture et série | fait : `episodes/en_ep107_wipermode/images/couverture.jpg` (« HIDDEN / WIPER / MODE ») ; hors série pour l'instant (pas de logo), à confirmer par h comme les deux derniers |
| R23 | trois prises, choix de h | fait : prises A (33,2 s), B (28,6 s), C (30,0 s) ; `spectateur.py prises` : toutes complètes (« stalk » entendu « stock » dans les trois) ; montage sur B (la plus vive) ; les trois envoyées à h, qui choisit à l'oreille |
| R24 | images clés jugées avant d'animer | fait : `cles.html` jugées avant l'animation (premières images : `/mnt/project-files/pitchs/essuie_mode/`) ; après le premier test à l'aveugle raté, le dehors a été redessiné et `images_cles.jpg` refaite (0,5 / 11,6 / 21,8 / 28,5 s, sans texte) ; une image = un événement (la moufle sur le bras, l'éclat, le levier tenu, le bras relevé et les trois éclats). verdict : au niveau |
| R25 | geste visible, 3 images comprises sans texte | fait : premier test (`aveugle.json`, v1 du dehors) raté 0/4 : le juge se croyait dans la voiture et lisait « de la neige qui s'accumule ». Dehors redessiné (voiture entière, toit, montants, ailes, maison) ; second test de l'image d'ouverture : lieu compris (« a person stands outside a car covered in snow during a snowstorm »), geste pas encore lu à 0,3 s (la main n'a pas encore tiré). Les autres images n'ont pas pu être rejugées : quota Gemini épuisé (429 sur tous les modèles, 26/11 vers 0 h). Lecture à l'aveugle confiée au relecteur séparé ; résultat à reporter ici avant le go de h |
| R26 | toujours quelque chose à entendre ou voir | fait : `tools/attention.py` : 0 bloquant ; pas de pause vide |

## Contrôles du spectateur (R21)

- `contraste_pic.py` (pic = le choc, 11,5 s) : luminance et mouvement au-dessus des repères après l'ajout de l'éclair (0,2 s) et de la secousse ; mouvement ×28,6 sur la médiane (pince ×36) ; 0 point à revoir.
- `spectateur.py` (brouillon monté, sans émotion ni événements : modèles HF non disponibles dans le cloud) : 30 tranches transcrites, un mot mal entendu, « stalk » lu « stock » (20,9 s) ; deux coupes (16,6 et 25,3 s) ; marquages du levier lus comme texte dans tout le plan B.
- `oeil.py` : à-coups 1,3/10 s (le choc et les deux coupes), sauts de regard 7,9/10 s, concentrés dans l'habitacle (bouton → levier → pare-brise).

## Relecture séparée (`/mnt/project-files/relectures/essuie_mode/RELECTURE_precedente.md`, 26/11 ~0 h) : 3 graves, 7 mineurs ; contre-relecture v2 (`RELECTURE.md`) : 0 grave, 6 mineurs

| Défaut relevé | Réponse |
|---|---|
| grave · 9,5-12,5 s : le bras ne bouge pas, un flash remplace le geste | corrigé : levée jusqu'à la butée nettement visible (0,5 rad, bras incliné depuis sa racine, main qui tire), caméra élargie (×1,6) pour voir tout le bras et la racine sous le bord ; éclair réduit (0,3) ; l'écaille de peinture saute et glisse sur le capot |
| grave · 0-7 s : aucun essuie-glace levé, le connu n'est pas montré | corrigé : l'essuie-glace passager est déjà dressé dans la neige au plan large d'ouverture (le geste que tout le monde fait) ; le conducteur est tiré (levée visible dès 2 s) |
| grave · 23-25,5 s : aplat noir entre les bras à l'intérieur | corrigé : la montée s'arrête plus bas (0,75 au lieu de 1,15) ; après contre-relecture (voile gris triangulaire encore illisible), le balai ne dégage plus qu'un mince sillage au bout du bras |
| mineur · moufle lue comme une tête (contre-relecture : les étoiles font des yeux, le pli une bouche) | corrigé : une seule étoile, pli des doigts retiré, pouce dressé sur le côté |
| mineur · éclats lus comme des flocons | corrigé : éclats agrandis, apprêt gris clair et rouille au centre, bord sombre ; ils restent présents dès 0 s (trois hivers d'avant, voulu) |
| mineur · la ligne pointillée ne montre pas le bras caché | en partie : la racine et son pivot sont dessinés sous le bord ; la butée se voit maintenant au choc |
| mineur · « push the stalk up » vaut pour certaines marques, d'autres poussent vers le bas | corrigé dans la légende (« on some brands the stalk goes down instead, and some cars put it in the settings screen »), sans renvoi au manuel ; la voix garde le geste Kia/Hyundai sourcé |
| mineur · 2e essuie-glace qui sort du cadre à 27 s | corrigé : caméra du plan C recadrée (fx 650-720) |
| mineur · logo UH #N absent | voulu : hors série pour l'instant, à confirmer par h |
| mineur · cinq phrases de connu avant la bascule | non corrigé : il faudrait réécrire et revoiceer (quota TTS) ; le connu est maintenant montré (essuie-glace dressé) dès 0 s, ce qui rend ces 7 s moins vides. Dit à h |

## Défauts connus

- Dehors plus simple que la pince (moins de détail mécanique) ; la moufle reste une forme simple.
- À 0-1,8 s la moufle tient le bras sans encore tirer : le geste se lit à partir de 2 s.
- « stalk » mal articulé dans les trois prises (lu « stock »).
- Sujet en partie connu (le mode « service » circule sur TikTok) ; enjeu = peinture.
- Le cran du levier sonne 2 images après l'image.
