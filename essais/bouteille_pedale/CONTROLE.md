# Contrôle · « la bouteille sous la pédale » (en_ep114_bottlepedal) · 4/12/2026

Fait main (h 4/12 22:45 : « Arrêter l'usine, refaire à la main »). Pitch : `editorial/selection/2026-12-04_bouteille_pedale.md`.
Film : `film.html` (21,4 s, 30 i/s, 1080×1920). Un monde : la coupe de côté de la berline crème de nuit (pédale, basket, bouteille, raton au volant), le souvenir en plein jour dans le même cadre, trois contrechamps de face depuis le coffre de la voiture arrêtée au feu.
- Voix : Kore, prise B, style « calm, low, steady storytelling… never alarmed » (consigne de h du 4/12 : pas de voix en alerte) ; `voix/montage.py B` resserre seulement les silences, sans accélération. 52 mots. Prise C gardée.
- Son : `son.py`, uniquement des enregistrements Mixkit (13 sons, provenance `episodes/en_ep114_bottlepedal/sons.json`). Aucun son de synthèse. -14,3 LUFS, crête -2,8 dBFS sur l'aperçu.
- Aperçu montré à h : `/mnt/project-files/videos/bouteille_pedale/Bouteille_v1.mp4` (multiplexage simple, pas l'export officiel `tools/export.sh`, qui attend l'accord de h et le CONTROLE complet).

**État : film v1 vu par h (5/12 08:50 Bruxelles : « Publié c'est +- bien mais beaucoup mieux que les autres ») ; feu vert de sortie sur la carte du 5/12 19:19 Bruxelles : « Oui, publie maintenant », en passant outre R02 (dessin jugé en dessous des câbles par Claude) et R25 (test à l'aveugle non passé).**

Procédés : trois-reponses-du-sujet, geste-de-la-semaine, gros-plan-objet-0s, relance-mi-film

## Partition (prise B)
| t (s) | voix | image |
|---|---|---|
| 0-1,7 | « Red light. I hit the brake. » | coupe de côté, la route file sous le plancher, lueur rouge ; la basket appuie, la pédale bute sur la bouteille (1,73 s), lueur orange au contact |
| 2,0-3,0 | « It stopped halfway. » | la pédale tremble, ne descend plus |
| 3,0-3,6 | — | contrechamp : le raton derrière le pare-brise, les feux stop d'en face au premier plan |
| 3,7-5,4 | « My water bottle, stuck under it. » | retour sur la pédale, la caméra entre sur la bouteille éclairée |
| 5,7-8,4 | « Dropped it last week. It rolled under my seat. » | le souvenir en plein jour : elle tombe, rebondit, roule sous le siège |
| 8,7-10,6 | « Each time I braked, it slid closer. » | plan moyen, le raton au volant : trois freinages, elle avance à chaque fois jusqu'à la pédale |
| 11,1-12,9 | « I stomped. It wouldn't budge. » | le pied écrase, rien ne bouge ; contrechamp 2, plus près |
| 13,3-14,0 | « Then it popped loose. » | elle saute vers l'arrière, la pédale va au plancher |
| 14,4-16,9 | « I stopped inches from his bumper. » | contrechamp 3 : la berline plonge et s'arrête au ras du coffre, le raton ferme les yeux, klaxon d'en face |
| 17,2-21,4 | « Reach under your seat tonight. You'll find something. » | sous le siège, lampe du téléphone : canette, stylo, pièces, ticket ; la patte ressort une deuxième bouteille |

## Limites connues (dites à h)
- Image : dessin plat lisible, moins riche en matière que les câbles (pas d'équivalent de la neige et de la lampe sur l'objet) ; le haut du contrechamp de face reste vide.
- La coupe de côté est un schéma (porte enlevée) ; la position de la bouteille sous le patin est dessinée pour être lue, pas mesurée.
- Pas encore passés : test à l'aveugle, relecteur séparé, `ecoute_mix.py`, `oeil.py`, comparaison côte à côte aux câbles. Claude n'entend pas le mix : l'oreille de h juge la voix et les sons.

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : coupe de côté parce que l'histoire se joue entre la semelle, le patin et la bouteille, à 20 cm, et qu'on doit voir la route filer sous le plancher ; plan moyen pour la relance (la bouteille avance du siège à la pédale) ; contrechamp de face pour la menace (le coffre d'en face) et l'arrêt ; dessous du siège pour le geste final. |
| R02 | fait : comparaison_gagnants.jpg (pince, garage, rétro, puis 0,3 / 2,2 / 9,5 / 15,9 / 19,8 s). Verdict de Claude : en dessous des câbles sur la matière (dessin plus plat), lisible. accord de h : carte du 5/12 19:19 Bruxelles « Oui, publie maintenant », question « en passant outre deux règles du verrou ? ». |
| R03 | fait : à 0,3 s la basket, la pédale et la bouteille occupent le milieu du cadre, au-dessus du cinquième bas ; la question (pourquoi la pédale bloque ?) reste ouverte jusqu'à 3,7 s. |
| R04 | fait : orange seulement sur la lueur de contact patin-bouteille et les mots clés des sous-titres ; fond de nuit. |
| R05 | fait : un seul texte incrusté, les sous-titres mot à mot ; aucune source à l'écran. |
| R06 | fait : manuel Kia MV1 2024 « General precautions » lu le 4/12 (citation dans le pitch et la légende) ; récit à la première personne, « it popped loose » n'est pas un conseil. |
| R07 | fait : aucune consigne d'envoi ni d'abonnement ; la fin demande un geste (regarder sous son siège). |
| R08 | fait : Kore en « je », style posé (h 4/12 contre la voix en alerte), silences resserrés seulement, aucune accélération. |
| R09 | sans objet : aucun voyant ni écran dans le film, aucune température. |
| R10 | fait : sons Mixkit enregistrés, rien d'enfantin ; objets en gros plan ; le raton de la série au volant. |
| R11 | fait : planche à 2 i/s de tout le film (planche_2fps.jpg) et images autour de chaque coupe lues ; h a vu le film en continu. |
| R12 | fait : ecoute_mix.py sur l'aperçu : 0 bloquant, 7 à revoir (le coup de suspension à 15,0 s presque muet au téléphone) ; -14,3 LUFS ; licence Mixkit Sound Effects Free License ; pas de musique. |
| R13 | fait : la fin ouvre sur la voiture du spectateur (ce qui traîne sous le siège, une deuxième bouteille), centrée sur la bouteille. |
| R14 | fait : trois réponses dans le pitch ; ouverture 0 s ; contre-pied 3,7 s ; relance 8,7 s (41 %) ; geste final 17,2 s ; coupe 2,2 s après le dernier mot. |
| R15 | fait : film montré à h le 4/12 au soir ; feu vert écrit le 5/12 19:19 Bruxelles. |
| R16 | fait : pitch écrit après coup (règle AUTONOMIE, h 3/12 17:58), sujet annoncé à h dans le fil avant la voix, sans refus. |
| R17 | fait : la basket agit sur la pédale en gros plan dès 0,3 s ; la patte fouille sous le siège à la fin. |
| R18 | sans objet : pas de preuve chiffrée ; le repère est la bouteille, qui avance d'un freinage à l'autre. |
| R19 | sans objet : objets lisibles par leur silhouette (bouteille, basket, pédale). |
| R20 | fait : la coupe de côté montre le dessous du siège et le pédalier, cachés dans la vraie voiture. |
| R21 | fait : contraste_pic.py à l'arrêt (15,0 s) : son +5,9 dB, luminance ×1,04, mouvement ×3,9 (sous les repères) ; spectateur.py non passé (module parselmouth absent du conteneur). |
| R22 | fait : couverture par tools/couverture.mjs (episodes/en_ep114_bottlepedal/images/couverture.jpg) ; pas de repère de série. |
| R23 | fait : deux prises Kore (B, C) seulement, quota gratuit ; prise B retenue ; h a entendu le film avant son feu vert. |
| R24 | sans objet : décor neuf mais images non posées avant l'animation ; jugement fait sur le film (R02) et accord de h. |
| R25 | fait : geste visible (le pied, la pédale, la bouteille). Test à l'aveugle non passé ; accord de h : carte du 5/12 19:19 Bruxelles « Oui, publie maintenant », question « en passant outre deux règles du verrou ? ». |
| R26 | fait : attention.py : 0 bloquant (passage calme de 1,2 s dans les 3 dernières secondes, image figée 0,57 s). |
