# Contrôle · « les phares d'en face qui aveuglent » (en_ep111_glare) · 3/12/2026

Lot 04 n° 4 (`editorial/selection/2026-12-03_lot_04.md`), choisi par Claude sur la règle AUTONOMIE (h 3/12 17:58) ; pitch `editorial/selection/2026-12-03_phares_en_face.md`. Film `film.html` (20,1 s, 30 i/s, 1080×1920), un seul plan : la place du conducteur, de nuit.
- Voix : `voix/prise_B.mp3` (Kore, Gemini TTS, quota gratuit, enregistrée dans ce fil : la clé est injectée ici), sans montage, minutée par `voix/mots.py` (faster-whisper small, 62 mots entendus sur 62). Prises C et D en réserve.
- Son : `son.py`, enregistrements Mixkit seulement (1621 roulement, 1538 passage, 718 klaxon, 2582 clac, 786 tension ; provenance `episodes/en_ep111_glare/sons.json`). Aucun son de synthèse, après le retrait du Reel du pot par h (3/12 18:54 : « Ya pas de voix ? Les bruitages sont horribles? »). Une première bande en numpy a été jetée.
- Rendu de contrôle : `/mnt/project-files/videos/phares_en_face/v1/PharesEnFace_v1.mp4`.

**État : publié le 3/12 sur feu vert de h (19:03 Bruxelles : « ok essayons », « go publie mtn ») : Facebook 18:07Z, Instagram 18:08Z.**

Procédés : trois-reponses-du-sujet, geste-de-la-semaine, accroche-trois-fonctions, relance-mi-film, connu-puis-chiffre (lu en « connu puis bascule », sans chiffre).

## Partition (prise B ; chaque instant vient d'un mot)
| t (s) | voix | image |
|---|---|---|
| 0-2,0 | « His brights are on. And he's not dimming them. » | Route de nuit à deux voies, tirets qui défilent, poteaux qui filent ; les phares d'en face au loin, avec leur étoile, grossissent dès l'image 0. |
| 2,6-4,5 | « So I keep my eyes right on him. » | La vue glisse et se centre sur ses phares (le regard est la caméra) ; le halo grossit. |
| 5,2-6,2 | « And my lane is gone. » | Le pare-brise blanchit : lignes, bord et poteaux disparaissent ; la voiture dérive vers la ligne du milieu. Contre-pied à l'image dès 4,3 s. |
| 6,6-9,4 | « I flash my high beams back. Now he can't see either. » | Clac de la manette, témoin bleu allumé, ma lumière s'allonge ; ses phares se déportent vers ma voie et tremblent, klaxon. Relance 33-47 %. |
| 10,1-11,5 | « Don't look into the lights. » | Clac retour (croisement), le regard quitte ses phares. |
| 12,0-12,9 | « Look at the right edge of your lane. » | La vue descend vers la ligne blanche de droite : un trait orange court le long de la ligne, un anneau orange se pose dessus, ses phares passent flous sur le côté, la voie revient, je me recale. |
| 13,5-14,9 | « Watch him from the corner of your eye. » | Ses phares, flous, approchent sur la gauche. |
| 15,6-18,2 | « His lights blind you. The white line doesn't. » | Il nous croise (souffle à gauche, 16,8 s), le noir revient, la ligne blanche reste ; fondu sur les 0,25 dernières secondes. |

## Écarts et limites (à dire à h)
- Le regard est figuré par la caméra (fixer = la vue se centre et blanchit ; bord droit = la vue descend, flou sur le côté) : convention, pas une mesure optique.
- Sa dérive vers nous après mes pleins phares est une mise en scène de « harder for both of you to see » ; la source ne dit pas qu'il dérive.
- Récompense calme (le noir et la ligne qui reste) plutôt qu'un éclair : `contraste_pic.py` signale luminance ×1,27 et mouvement ×7,4 au croisement (repères ×1,4 et ×15).
- `oeil.py` : 21,9 sauts de regard pour 10 s (repère 4) : l'œil saute entre le halo et les sous-titres, voulu tant que le halo est la menace ; non corrigé.
- Source californienne seulement (manuel d'un État) ; elle va dans la légende, pas à l'écran.

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : un seul plan à la place du conducteur parce que tout le sujet est où vont les yeux ; le regard devient la caméra, ce qui permet de jouer le mauvais réflexe puis le bon sans coupe. |
| R02 | fait : `comparaison_gagnants.jpg` (pince 158 k, garage 103 k, buée 49 k à côté de 0,5 / 5,8 / 8,8 / 13,5 / 18,5 s). verdict : au niveau, avec une réserve : décor plus pauvre que les gagnants (habitacle sombre et vide, pas de personnage, une paire de mains seulement) ; lisibilité et mouvement au niveau. |
| R03 | fait : à 0,5 s, la route de nuit et les phares d'en face au-dessus du cinquième bas ; la question (que va-t-il se passer quand il arrive ?) reste ouverte ; la réponse arrive à 12 s. |
| R04 | fait : orange seulement sur la ligne blanche regardée (trait et anneau) et sur les mots clés des sous-titres (gone, right, edge, corner, white, line) ; fond de nuit. |
| R05 | fait : sous-titres seuls, aucun autre texte à l'écran (pas de source affichée). |
| R06 | fait : California Driver's Handbook, « Darkness », lue mot pour mot le 3/12, citée dans `script.json`, `publication.json` et le pitch ; aucun chiffre dit. |
| R07 | fait : aucune consigne d'envoi, de partage ni d'abonnement. |
| R08 | fait : narratrice en « je » (Kore, prise B), 62 mots, débit naturel, aucune coupe ni accélération. |
| R09 | fait : témoin des pleins phares dessiné comme le vrai (demi-disque, traits horizontaux, bleu), compteur en mph ; aucune température. |
| R10 | fait : ni mascotte ni bruitage enfantin ; sons Mixkit enregistrés (roulement, passage, klaxon, clac). |
| R11 | fait : `controle_film.py` : aucune image figée, aucune seconde presque immobile ; sauts voulus au croisement (16,7-16,8 s, ×8 à ×12). Planches regardées autour du voile, de la relance, du regard vers la ligne et du croisement. |
| R12 | fait : `ecoute_mix.py` 0 bloquant (−14,3 LUFS, crête −2,3 dBTP), fond −14,7 dB sous la voix ; 5 points à revoir (clac retour 40 ms tôt, croisement en souffle sans attaque, fond près de la voix à 18 s). Mixkit Sound Effects Free License, aucun média CC BY. |
| R13 | fait : la fin rejoue la même route, cette fois la voie reste visible et le danger est passé ; l'objet (la ligne blanche) est au centre. Contraste mesuré plus faible que les repères (voir Écarts). |
| R14 | fait : 1) sujet : trois réponses au pitch, note moyen ; 2) moment : phares qui grossissent à 0 s, raison de rester à 0-2 s, contre-pied à l'image 4,3 s et en mots 5,2 s ; 3) croyance « I keep my eyes right on him » jouée (la vue se centre) et ratée ; 4) preuve : voie perdue, relance 6,6-9,4 s (33-47 %, dans la fenêtre) ; 5) geste : regarder la ligne (12,0 s), il passe (16,8 s), dernière phrase affirmative ; 6) peau : un lieu, lumière des phares, aucun titre. |
| R15 | fait : film déposé pour h (`/mnt/project-files/videos/phares_en_face/v1/`) ; non programmé : sorties en pause, accord écrit de h attendu. |
| R16 | fait : pitch écrit par Claude sur la règle AUTONOMIE, repris tel quel (première phrase mot pour mot). |
| R17 | fait : le geste est un regard ; il se voit par la vue qui descend sur la ligne et l'anneau orange, et par les mains qui recalent le volant ; la main gauche ne lâche pas le volant (le clac de la manette s'entend et le témoin s'allume). |
| R18 | fait : le halo d'en face est le repère : il grossit tout le film, blanchit tout quand je le fixe, rétrécit et se floute quand je regarde la ligne. |
| R19 | sans objet : aucune pièce à nommer ; le témoin bleu et le compteur se lisent sans étiquette. |
| R20 | sans objet : rien de caché à ouvrir ; le sujet est où l'on regarde. |
| R21 | fait : `contraste_pic.py` au croisement : 2 points à revoir (luminance ×1,27, mouvement ×7,4) ; `attention.py` 0 bloquant ; `spectateur.py` non lancé. |
| R22 | fait : couverture réglée dans publication.json (image à 5,0 s, « HIS BRIGHTS ARE ON. / WHERE DO YOU LOOK? ») ; hors série. |
| R23 | fait : trois prises Kore (B 18,6 s, C 20,7 s, D) ; montage sur B, la plus vive, qui garde le film à 20 s ; C est plus posée (contre-pied à 6,2 s, trop tard). Claude n'entend pas l'intonation : à h de trancher à l'oreille. |
| R24 | fait : `images_cles.jpg` (0,5 / 5,8 / 18,5 s à côté de la pince et de la buée). verdict : au niveau, même réserve qu'en R02. |
| R25 | fait : `aveugle.json` ok, trois images sur trois comprises (0,5 s ouverture ; 5,8 s voie perdue dans le blanc ; 13,5 s regard sur la ligne de droite, après un premier échec corrigé par le flou sur ses phares et l'anneau orange). |
| R26 | fait : `attention.py` 0 bloquant ; entre les phrases, le roulement, la nappe de tension, les clacs, le klaxon et le passage portent le son. |

## Barre câbles-pince (règle de h du 3/12 19:11-19:12, PR #645), comparaison faite après la sortie
Planche `barre_cables_pince.jpg` (pince, câbles, phares à 0,5 / 4 / 9 / 15 s), mesures sur les trois exports Instagram.
| Axe | Pince | Câbles | Phares | Verdict |
|---|---|---|---|---|
| Image | gros plan d'objet riche (batterie, pinces, neige, patte), couleurs chaudes, textures | même monde, jauge, démarreur, page du manuel | route vectorielle simple, la moitié basse du cadre est une planche de bord vide ; seuls le halo et la ligne orange portent l'image | **en dessous** : pas d'objet en gros plan, peu de détail, pas de présence vivante au-delà des mains |
| Son | −13,8 LUFS, LRA 4,1 LU, enregistrements | −14,2 LUFS, LRA 5,0 LU, synthèse | −14,0 LUFS, LRA 3,6 LU, enregistrements Mixkit, voix Kore | au niveau sur les mesures ; plus plat (LRA la plus basse) ; à juger à l'oreille par h |
| Rythme | mouvement médian 0,59, 2 secondes presque immobiles, 6,9 sauts de regard / 10 s | 0,81, aucune, 7,5 | 0,59, aucune, **21,4** sauts de regard / 10 s | **en dessous** : l'œil fait l'aller-retour entre le halo (haut) et les sous-titres (bas, à 1 000 px) trois fois plus que sur les deux références |

barre câbles-pince : en dessous (image et rythme). Ce qui manque : un objet en gros plan dans un cadre rempli (réduire la planche de bord, entrer dans le pare-brise ou montrer le visage ou les yeux dans le rétroviseur), des sous-titres près de l'action, une matière plus riche (pluie, reflets, intérieur éclairé). Avec cette règle, ce film n'aurait pas dû sortir ; à garder pour la leçon après H+24.

## Relevés
- H+1,6 (relevé 3/12 19:41Z, `mesures/stats_reels.csv`) : Instagram 567 vues, 187 comptes touchés, 11,2 s regardées sur 20,1 (56 %, médiane du compte 55 %), 0 partage, 7 j'aime ; Facebook 292 vues. Rang 62 sur 70 Reels relevés entre H+1,2 et H+2,3. Sous 1 500 vues à cet âge : percée écartée (aucun des Reels sous ce seuil n'a passé 10 k à H+24). Pronostic de Claude (3 à 10 k, 25 %) trop haut. Lecture : la rétention tient, la distribution non ; cohérent avec la barre câbles-pince ratée sur l'image (couverture et premières images pauvres) et avec un sujet noté moyen.
- H+23,8 (relevé 4/12 17:54Z), verdict : **non** (sous 10 k). Instagram 2 050 vues, 1 347 comptes touchés, 13,1 s regardées sur 20,1 (65 %, médiane 55 %), 2 partages (1,0 pour 1 000 vues), 1 enregistrement, 22 j'aime ; rang 63 sur 80 Reels relevés entre H+21 et H+27. Facebook 24 615 vues, 260 j'aime, 10 commentaires. Lecture : rétention au-dessus du compte, distribution Instagram faible ; Facebook a porté le film.
