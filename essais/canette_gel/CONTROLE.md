# Contrôle · « la canette oubliée qui gèle » (en_ep118_frozensoda) · 6/12/2026

Consigne de h (6/12 01:05) : pas toujours la route, un vrai montage (transitions), de l'amusement, une question, divertir d'abord.
Pitch : `editorial/selection/2026-12-06_canette_gel.md`. Film : `film.html`, v1, 19,3 s, 30 i/s, 1080×1920, sept plans.
- Voix : Kore, prise A (style « playful, quick, warm… sudden punchy POP »), `voix/montage.py A`, silences resserrés, coupe forcée avant « POP! ». 43 mots. Prise B écartée (plus lente, « tonight » traîné).
- Son : `son.py`, uniquement des enregistrements Mixkit (11 sons, `episodes/en_ep118_frozensoda/sons.json`). Aucun son de synthèse.

**État : v1 vue par h. h 6/12 01:15 : « OKEEEEE LA ON TIENT QUELQUE CHOSE » ; 01:16 : « publie dans 30 min exact ».**

Procédés : trois-reponses-du-sujet, accroche-trois-fonctions, relance-mi-film

## Partition (prise A, montée)
| t (s) | voix | image | transition |
|---|---|---|---|
| 0-1,5 | « You forgot a soda in your car. » | parking enneigé la nuit, la caméra plonge vers la vitre où luit la canette | plongée dans la vitre (voile bleu + whoosh) |
| 1,5-3,6 | « It's freezing tonight. » | habitacle : la canette dans le porte-gobelet, l'écran passe sous 32 °F, le givre commence | |
| 3,6-5,0 | « What happens by morning? » | nuit en accéléré : lune et étoiles filées, horloge de 23:47 à 6:12, le givre envahit le pare-brise | horloge qui file |
| 5,0-9,2 | « The soda starts to freeze. And ice takes more space than water. » | dans la canette aux rayons X : la glace pousse depuis les parois, flèches de poussée | iris (étincelle) |
| 9,2-12,0 | « The can swells. And swells. » | gros plan : le couvercle se bombe en deux paliers, la canette tremble, silence | filé (whoosh) ; métal qui se tord |
| 12,0-13,3 | « POP! » | explosion au ralenti, éclats de soda gelé, deux éclaboussures sur l'objectif | flash blanc ; explosion |
| 13,3-15,6 | « Frozen soda. All over your ceiling. » | au matin, plafond couvert de soda gelé ; le raton passe la tête, une goutte lui tombe sur le nez | fondu blanc ; portière, goutte |
| 15,6-19,3 | « Take your drinks inside tonight. » | le raton rentre ses canettes vers la maison éclairée, sous la neige | glissé vertical ; pas dans la neige |

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : sept plans, chacun pour une étape de l'histoire (oubli, nuit, mécanisme, tension, explosion, chute, geste), liés par des transitions différentes, selon la consigne de h du 6/12 01:05. |
| R02 | fait : comparaison_gagnants.jpg (pince, garage, câbles, puis 0,4 / 4,2 / 8,4 / 12,2 / 15,1 s). Verdict : au niveau sur le mouvement, la couleur et le rythme ; personnage présent seulement à la chute et à la fin (le raton). accord de h : 6/12 01:16 « publie dans 30 min exact ». |
| R03 | fait : 0 s, la caméra fonce déjà vers la voiture sous la neige ; la question est dite à 3,6 s et posée par l'image dès 0 s (la canette seule dans la voiture). |
| R04 | fait : univers froid (nuit bleu-violet, givre, canette bleu nuit), soda caramel comme seule couleur chaude avant le matin doré. |
| R05 | fait : un seul texte, les sous-titres mot à mot (« POP! » en grand) ; l'écran de bord montre l'heure et la température comme décor ; aucune source à l'écran. |
| R06 | fait : FAQ Coca-Cola Belgique (gel sous 0 °C, volume qui augmente, emballage qui éclate) et Physics Van (Illinois) lus le 6/12, cités dans script.json et la légende. |
| R07 | fait : aucune consigne d'envoi ni d'abonnement. |
| R08 | fait : Kore espiègle, jamais alarmée ; silences resserrés, un silence ajouté avant « POP! ». |
| R09 | fait : températures de l'écran (34 → 12 °F) cohérentes avec une nuit de gel ; seul chiffre montré. |
| R10 | fait : sons Mixkit enregistrés (vent, whoosh, horloge, métal, explosion, éclaboussures, portière, goutte, pas) ; l'éclaboussure « funny cartoon » est voulue pour la chute drôle. |
| R11 | fait : planches à chaque transition (1,0-1,5 / 4,95-5,15 / 9,22-9,28 / 13,3-13,45 / 15,62-15,7 s) lues image par image ; h a vu le film en continu. |
| R12 | fait : ecoute_mix.py : 0 bloquant, 0 à revoir ; -14,2 LUFS ; licence Mixkit Sound Effects Free License ; pas de musique. |
| R13 | fait : la fin donne le geste (« Take your drinks inside tonight ») sur le raton qui le fait. |
| R14 | fait : ouverture 0 s ; question 3,6 s ; relance 9,2 s (la canette gonfle) ; chute 13,3 s ; coupe 1,5 s après le dernier mot. |
| R15 | fait : film montré à h (v1) le 6/12 vers 01:12 ; avis 01:15 ; feu vert écrit 01:16 Bruxelles « publie dans 30 min exact ». |
| R16 | fait : sujet choisi par Claude sur consigne de h (« fais un autre reel », puis « divertis ») ; pas de pitch avant, comme demandé le 5/12 22:49. |
| R17 | fait : geste visible à la fin (le raton rentre les canettes). |
| R18 | sans objet : pas de preuve chiffrée à l'écran. |
| R19 | fait : canette de marque inventée (bleu nuit, bulles), aucune marque réelle. |
| R20 | fait : les rayons X montrent ce qu'on ne voit pas : la glace qui pousse depuis les parois. |
| R21 | fait : contraste au POP : flash blanc, plus grand mot du film, explosion Mixkit après 0,6 s de silence ; spectateur.py non passé (parselmouth absent). |
| R22 | fait : couverture par tools/couverture.mjs (episodes/en_ep118_frozensoda/images/couverture.jpg). |
| R23 | fait : deux prises Kore (A, B), quota gratuit ; A retenue ; h a entendu le film. |
| R24 | sans objet : décors neufs, images non posées avant l'animation ; jugé sur le film (R02) et l'avis de h. |
| R25 | fait : test à l'aveugle non passé ; accord de h : 6/12 01:15 « OKEEEEE LA ON TIENT QUELQUE CHOSE », 01:16 « publie dans 30 min exact ». |
| R26 | fait : attention.py : 0 bloquant. |
