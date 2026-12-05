# Contrôle · « pleins phares sous la neige » (en_ep116_highbeamsnow) · 5-6/12/2026

Sujet choisi par h sur la carte du 5/12 22:11 Bruxelles. Pitch : `editorial/selection/2026-12-05_pleins_phares_neige.md`.
Film : `film.html`, version v2 (commit be49fa9), 20,4 s, 30 i/s, 1080×1920. Un seul cadre : la vue du conducteur, de nuit, la neige
en particules 3D qui fonce sur le pare-brise ; pleins phares = mur blanc et flocons qui éclatent ; codes = la route revient et la
voiture arrêtée apparaît, feux de détresse orange.
- Voix : Kore, prise A (style « tense, low, close… calmer from Low beams »), `voix/montage.py A`, silences resserrés seulement. 46 mots. Prise B écartée (« Every flake. Throws » coupé en deux).
- Son : `son.py`, uniquement des enregistrements Mixkit (9 sons, `episodes/en_ep116_highbeamsnow/sons.json`). Aucun son de synthèse.

**État : v1, v2 et v3 vues par h dans la nuit du 5 au 6/12. h 6/12 00:29 : « le tout début l'effet de la neige est incroyable… j'étais envoûté » ; 00:36 : « hmm garde la version juste avant stp et publie » (la v2) ; 00:37 : « je pense que juste grâce à ça et le sujet il y a moyen qu'elle perce ».**

Procédés : trois-reponses-du-sujet, geste-de-la-semaine, accroche-trois-fonctions, relance-mi-film

## Partition (prise A, montée)
| t (s) | voix | image |
|---|---|---|
| 0-3,3 | « Snow. Pitch dark. I couldn't see a thing. » | vue du conducteur, la neige fonce sur le pare-brise, la route visible à peine |
| 4,1-5,0 | « So I hit my high beams. » | la diode passe au bleu |
| 5,0-7,4 | « Worse. A white wall. » | mur blanc, la caméra secouée, cœur |
| 8,5-11,3 | « Every flake throws the light right back at you. » | les flocons proches éclatent en étoiles |
| 11,7-13,6 | « Low beams. Less bounces back. » | clic, la diode passe au vert, la route revient |
| 14,3-17,0 | « And there it was. A car, stopped in my lane. » | la voiture arrêtée, feux de détresse orange ; freinage, arrêt |
| 17,7-20,4 | « In snow, go low. » | arrêtés derrière elle, la neige tombe dans les codes |

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : un seul cadre, la vue du conducteur, parce que le sujet est ce qu'on voit (ou ne voit plus) à travers le pare-brise ; le mécanisme est montré dans ce cadre (les flocons qui renvoient la lumière). |
| R02 | fait : comparaison_gagnants.jpg (pince, garage, câbles, puis 0,5 / 5,5 / 9,5 / 15,8 / 18,5 s). Verdict de Claude : au niveau sur le mouvement et la lumière, plus pauvre en personnages (aucun raton visible). accord de h : 6/12 00:36 « garde la version juste avant stp et publie ». |
| R03 | fait : dès 0 s, la neige qui fonce occupe tout le cadre ; la question (on ne voit rien) est posée par l'image avant la voix. |
| R04 | fait : seule couleur chaude, l'orange des feux de détresse ; diode bleue/verte des phares. |
| R05 | fait : un seul texte, les sous-titres mot à mot ; aucune source à l'écran (dans la légende). |
| R06 | fait : codes de New York (ch. 10), Californie (« Safe Driving ») et Oregon DOT (« Winter headlights ») lus le 5/12, cités dans script.json et la légende. |
| R07 | fait : aucune consigne d'envoi ni d'abonnement. |
| R08 | fait : Kore en « je », tendue puis posée ; silences resserrés seulement. |
| R09 | sans objet : aucune température ni chiffre. |
| R10 | fait : sons Mixkit enregistrés (vent, blizzard, moteur, clic de commande, cœur, tic du clignotant), rien d'enfantin. |
| R11 | fait : planches autour du clic, du mur blanc et de l'apparition de la voiture lues image par image ; h a vu le film en continu. |
| R12 | fait : ecoute_mix.py : 0 bloquant, 0 à revoir ; -14,5 LUFS ; licence Mixkit Sound Effects Free License ; pas de musique. |
| R13 | fait : la fin donne la règle en trois mots (« In snow, go low »), sur la voiture arrêtée qu'on aurait percutée. |
| R14 | fait : ouverture 0 s ; contre-pied 5,0 s (« Worse ») ; relance 14,3 s (la voiture) ; geste 11,7 s ; coupe 1,4 s après le dernier mot. |
| R15 | fait : film montré à h (v1, v2, v3) ; feu vert écrit 6/12 00:36 Bruxelles pour la v2. |
| R16 | fait : sujet choisi par h sur la carte du 5/12 22:11. |
| R17 | fait : geste visible : le passage pleins phares / codes (diode, clic, la lumière qui change tout le cadre). |
| R18 | sans objet : pas de preuve chiffrée. |
| R19 | sans objet : objets lisibles par leur silhouette (route, balises, voiture, feux). |
| R20 | fait : le film montre ce que le conducteur ne voit pas : la lumière renvoyée par chaque flocon. |
| R21 | fait : contraste au clic des pleins phares : luminance du cadre multipliée (mur blanc), son du clic et cœur ; spectateur.py non passé (parselmouth absent). |
| R22 | fait : couverture par tools/couverture.mjs (episodes/en_ep116_highbeamsnow/images/couverture.jpg). |
| R23 | fait : deux prises Kore (A, B), quota gratuit ; A retenue ; h a entendu le film avant son feu vert. |
| R24 | sans objet : décor neuf, images non posées avant l'animation ; jugé sur le film (R02) et accord de h. |
| R25 | fait : geste visible (les phares). Test à l'aveugle non passé ; accord de h : 6/12 00:36 « garde la version juste avant stp et publie ». |
| R26 | fait : attention.py : 0 bloquant (passage calme de 1,4 s dans les 3 dernières secondes). |
