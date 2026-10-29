# Règles de style « hologramme » (série Under the Hood)

Ce que doit respecter chaque épisode rendu avec `holo3d`. Source : recherche HUD/hologramme du 28/10/2026
(`/mnt/project-files/recherche/hud_hologramme_references_2026-10-28.md`), étude de 16 shorts viraux, leçons des
épisodes 3 à 6. Chaque règle est vérifiable sur les images clés avant tout rendu complet.

## 0. Mise en scène : expliquer d'abord (prime sur tout le reste)

Ajouté le 29/10/2026 après le verdict de h sur la v2 (« une vidéo qui montre ce qu'on sait faire, alors que le but
est de retenir l'attention et d'expliquer clairement »). Sources et raisonnement :
`/mnt/project-files/recherche/mise_en_scene_2026-10-29.md`.

Le spectateur voit chaque plan une seule fois, 2 à 3 s, sur un téléphone, souvent sans le son. Un plan est réussi
quand un inconnu qui le voit **sans le texte** peut dire ce qui se passe, et que c'est ce que dit la voix. Tout ce
qui ne sert pas la phrase du plan est retiré, même si c'est beau.

### 0.1 Les 15 règles

1. **Un plan = une phrase = un verbe visible.** Repérer le verbe physique de la phrase (*catches*, *goes up*,
   *burns*, *spins*). Le plan montre ce verbe **en train d'arriver** à un objet. « La voiture est là » n'est pas un
   verbe.
2. **Un seul point focal, au moins un tiers de l'image.** Le reste est plus sombre ou moins saturé (≤ 50 %). La
   voiture entière n'est le sujet que si la phrase parle de la voiture entière.
3. **Cause et effet dans le même cadre.** « A donc B » : A et B visibles ensemble, reliés par un mouvement (flux,
   flèche, courroie). Si la cause et l'effet sont dans deux plans, un objet passe de l'un à l'autre.
4. **Un indicateur qui persiste et change avec la voix.** Avant le découpage, choisir UN objet qui porte l'idée de
   l'épisode (balance A/B, jauge, flèche de force, barre). Il garde sa place d'un plan à l'autre, change quand la
   voix le dit, et la réponse finale se lit dessus. Pas de chiffre inventé sur lui : s'il n'a pas de source, il
   montre seulement « plus / moins ».
5. **Code couleur fixe, jamais décoratif.** Orange = ce qui coûte (traînée, carburant, chaleur, énergie perdue).
   Cyan = froid, clim. Blanc = neutre (air normal, texte). Gris = décor. **Une seule chose orange dans la scène par
   plan** ; le mot orange du titre désigne cette même chose.
6. **Nommer avant d'utiliser.** La première apparition d'une pièce (compresseur, courroie, disque) porte un
   `callout` posé sur elle, au moment où la voix la nomme.
7. **Une grandeur se compare à une référence visible.** +20 % = une flèche qui s'allonge à côté de sa longueur
   d'origine (fantôme blanc), pas seulement un nombre. Le nombre accompagne la forme.
8. **« A ou B ? » → A et B à l'écran ensemble à la fin**, empilés haut/bas (9:16), comparables d'un coup d'œil.
9. **La voix est l'horloge.** Rien n'apparaît avant d'être dit, sauf la question de l'accroche. Révéler sur la
   seconde moitié du plan. Aucune réponse affichée avant que la voix la donne.
10. **Une phrase-clé de 2 à 5 mots par plan**, qui dit la conséquence et ne recopie pas la phrase dite. Une seule
    zone de texte en évidence à la fois : phrase-clé en haut, sous-titres petits et discrets. Tenue ≥ 0,5 s + 0,3 s
    par mot ; la dernière ligne ≥ 2 s.
11. **Continuité.** Sens fixe pour toute la série : la voiture regarde vers la droite de l'écran, l'air arrive par la
    droite et file vers la gauche. Chaque coupe reprend un objet ou un mouvement du plan d'avant (raccord dans le
    mouvement, la flèche qu'on suit jusqu'au moteur). Pas de fondu enchaîné entre deux décors.
12. **Caméra motivée.** Elle bouge entre deux idées ou pour suivre le flux (air, énergie) ; un seul mouvement par
    plan. Pendant une révélation (chiffre, pièce nommée), elle se fige (`drift` ≤ 0,3). Jamais de rotation autour
    de la voiture « pour faire joli ».
13. **Un effet = une information.** Dans la fiche, chaque effet (flash, ralenti, bloom, secousse, particules) porte
    l'information qu'il souligne ; sans réponse, il saute. Au plus deux flashs par short : la révélation et le choc
    final.
14. **Abstraire quand le mécanisme est caché.** Coupe, capot ôté, rayons X ou schéma 3D simple plutôt que la
    voiture réaliste entière. Le détail s'arrête là où l'objet est reconnaissable. La 3D n'est pas un gain en soi.
15. **Varier la valeur de plan.** Jamais deux plans de suite au même cadrage. Alterner large (où on est) → serré
    (le mécanisme) → indicateur (le résultat).

### 0.2 La fiche de plan (remplie AVANT `episode.json`)

Une ligne par plan, dans le tableau de découpage de PROCEDURE.md §1. Une case vide = le plan n'est pas prêt.

| # | Temps | Phrase dite | Verbe visible | Point focal | Cause → effet à l'écran | Indicateur | Orange sur | Phrase-clé | Raccord avec le plan d'avant | Caméra (motif) | Effets (info portée) |
|---|---|---|---|---|---|---|---|---|---|---|---|

### 0.3 Contrôle de chaque image clé (avant le contrôle §4)

Noter chaque défaut `t=4,2 s · où · problème → correction`, classé P0 (casse la compréhension), P1 (affaiblit),
P2 (finition). Tous les P0 sont corrigés avant le rendu sur le Mac.

| # | Question (oui attendu) | P0 si non |
|---|---|---|
| A | **Test de l'inconnu** : texte caché, je décris l'image en une phrase en nommant chaque objet ; c'est le verbe de la voix, sans objet qu'il faudrait expliquer. | oui |
| B | **Images seules** : les images clés sans texte, dans l'ordre, racontent l'histoire ; deux images voisines ne se ressemblent pas. | oui |
| C | En 0,5 s, l'œil va à un seul endroit, et c'est le point focal de la fiche. | oui |
| D | Une seule chose orange dans la scène, et c'est ce qui coûte. | P1 |
| E | L'indicateur est là, à sa place, dans l'état que la voix vient de dire. | oui |
| F | Rien n'est affiché que la voix n'a pas encore dit (sauf la question d'accroche). | oui |
| G | La phrase-clé se lit sur une vignette de 360 px de large. | oui |
| H | Chaque effet visible a son information dans la fiche. | P1 |
| I | Aucun défaut « fait par IA » : voiture qui flotte ou tourne sans raison, titre qui bouge après s'être posé, tout qui entre en fondu-glissé, lueur et particules partout, même cadrage répété. | P1 |

### 0.4 Exemple appliqué : ép. 6 (YouTube, 29,9 s)

Indicateur : **la balance « GAS COST »**, deux barres empilées sous le titre, `WINDOWS` et `A/C`, sans chiffre
(la source dit seulement « vitres pires sur autoroute, clim pire en ville »). La flèche de traînée orange est l'objet
physique de la scène 3D. Détail et variante TikTok : note de recherche.

| # | Temps | Phrase | Verbe visible | Point focal | Indicateur | Phrase-clé | Raccord / caméra |
|---|---|---|---|---|---|---|---|
| 1 | 0,0-1,6 | Watch what happens to this car | l'air glisse sur la voiture fermée | 5 filets d'air blancs épais sur le toit | balance vide, « ? » sur les deux barres | A/C OR WINDOWS? | `side` dans la soufflerie, poussée lente |
| 2 | 1,6-3,1 | when the windows go down. | la vitre descend, l'air s'y engouffre | la vitre ; 2 filets deviennent orange et entrent | inchangé | (titre gardé) | même plan, pas de coupe ; léger avancement vers la vitre |
| 3 | 3,5-6,9 | the open cabin catches air like a parachute. | l'habitacle se remplit, une flèche de traînée pousse vers l'arrière | remous orange dans l'habitacle en rayons X | inchangé | THE CABIN CATCHES AIR | coupe en suivant l'air (`rear34_high`, `xray`) ; flèche orange qui naît sur « parachute » |
| 4 | 7,5-9,6 | Engineers tested it in a wind tunnel, | la soufflerie mesure | la voiture de profil dans le tunnel entier | inchangé | WIND TUNNEL TEST | recul large (`side` 11 → 12) : on découvre le tunnel |
| 5 | 9,6-11,5 | and drag went up by twenty percent. | la flèche s'allonge de 20 % | flèche orange + son fantôme blanc d'origine | inchangé | +20% DRAG (`hud` sur « twenty ») | caméra figée, `slow` + flash 1 sur « twenty » |
| 6 | 11,5-14,4 | So your engine burns more gas just to hold your speed. | le moteur chauffe, le flux d'essence grossit | capot ôté, chaleur orange | barre WINDOWS grandit (orange) sur « gas » | MORE GAS, SAME SPEED | la caméra suit la flèche vers l'avant jusqu'au `hood` ; `callout` ENGINE |
| 7 | 15,0-16,9 | But in town, the air barely matters, | l'air ralentit, la flèche rétrécit | flèche qui rapetisse, 2 filets blancs lents | barre WINDOWS rétrécit (grise) | IN TOWN: LITTLE DRAG | changement de décor par la couleur : `city`, `hero` large, voiture lente |
| 8 | 16,9-19,1 | and your A/C wastes more fuel. | la courroie entraîne le compresseur, l'air froid entre | compresseur nommé (`callout` A/C COMPRESSOR sur « A/C ») | barre A/C grandit (orange) sur « fuel », dépasse WINDOWS | A/C = EXTRA ENGINE WORK | `hood` → `hood_macro`, `ac: 1`, `cold: 1` (cyan dans l'habitacle) |
| 9 | 19,7-23,0 | So roll the windows down in town, and use the A/C on the highway. | les deux cas côte à côte | moitié haute ville vitres ouvertes, moitié basse autoroute clim | la balance devient le verdict | TOWN → WINDOWS / HIGHWAY → A/C | image fixe ≥ 2 s (l'image qu'on enregistre) |
| 10 | 23,0-29,9 | And next time, why does a thirty mile an hour crash hit like a three-story fall? | la voiture fonce vers le mur | le mur et l'impact | balance retirée | NEXT: 30 MPH CRASH = 3-STORY FALL? | `wall`, `drive` ; flash 2 + secousse sur « hit » |

Ce qui manque au studio pour cet exemple (à coder par le fil holo3d) : la flèche de traînée avec son fantôme,
l'élément 2D `balance` (deux barres, sans chiffre), l'image partagée haut/bas du plan 9 (à défaut : deux mini-balances
« TOWN » et « HIGHWAY » sur la voiture figée).

## 1. L'image

1. **Une vraie voiture, pleine image.** Modèle glTF (jamais de primitives), 3/4 avant bas à ≈ 70 % de la largeur dans
   les plans « voiture », sol miroir sombre, contre-jour orange. La voiture reste graphite (sombre) : si elle paraît
   grise ou blanche, baisser `key` (0,6-0,8) ou `exposure`.
2. **Une seule chose brille.** Par plan : soit les phares, soit une pièce en rayons X (`focus`), soit un chiffre
   (`hud`), soit un flash. Jamais deux. Le fond (ville, soufflerie, mur) reste sous 50 % d'opacité.
3. **Du concret dès 0 s.** Image 1 = la voiture (balayage `scan_from: "xray"` de 0,9 s) + le titre de l'accroche.
   Pas d'écran vide, pas de logo, pas de fondu d'ouverture.
4. **Un plan toutes les 2 à 3 s**, jamais moins de 1,5 s, jamais plus de 4 s. Chaque coupe change au moins deux
   choses parmi : cadrage, rendu (`solid`/`xray`), effet (air, froid, chaleur), décor.
5. **La caméra bouge toujours, doucement.** `cam` → `cam_to` sur la durée du plan avec `move: "soft"` (freinage doux),
   `drift` 0,6 ; pas de coupe sans mouvement, pas de mouvement qui s'arrête net. Exception : pendant une révélation, la
   caméra se fige (§0, règle 12).
6. **Le moment clé a son flash et son ralenti.** Sur le chiffre : `slow` (facteur 0,15-0,25, 1,5-2 s) qui commence
   un demi-mot avant, `flash_at` (0,6-0,8) et `shake_at` (0,05) sur le mot, `hud.hit_at` sur le mot, `impact` dans le son.
7. **Imperfections légères seulement** : scanlines 3,5 %, aberration 0,006, ≤ 3 flashs par seconde, aucun chiffre
   ou coordonnée inventé à l'écran, pas de lettres qui défilent.
8. **Rayons X = coque Fresnel orange** (bords lumineux, faces transparentes) + arêtes des grands panneaux seulement.
   Les roues restent pleines. Une pièce `focus` au plus, sans `pulse` si elle est proche de la caméra (blob blanc).
9. **Macro interdit sur le moteur** (maillage « Engine » = boîte). Pour « le moteur travaille », montrer le capot en
   plan `hood` avec `heat: 1` et une étiquette `ENGINE`, pas de rayons X.

## 2. Le texte à l'écran

1. **Lisible tout de suite** : ≤ 6 mots par ligne, Inter Display 900, blanc ou orange, jamais plus de deux lignes de
   titre en même temps (y 280-560). Les sous-titres (y 1270, 14 caractères max) ne se superposent à rien.
2. **Zone sûre** : rien d'important dans les 230 px du haut, sous y = 1440, ni dans les 230 px de droite entre
   y 900 et 1440. Les étiquettes `callout` restent dans l'image (le code les y ramène, mais choisir `dx`/`dy` pour
   que le trait soit court).
3. **Le mot entendu est le mot lu** : chaque `pop`, `hud.hit_at`, `callout.at` est calé sur le mot de la voix
   (`{ "word": …, "line": … }`, offset −0,05 à −0,15 s pour arriver juste avant).
4. **Accroche** = question-titre en deux lignes à 0 s (ex. « A/C OR WINDOWS? / WHICH WASTES MORE GAS? »), le mot fort
   en orange (`**mot**`).
5. **Fin** = « NEXT: » + question-titre exacte de l'épisode suivant, sur le plan le plus spectaculaire (le choc).

## 3. Le son (charte)

Musique sombre qui monte sur tout le short, pic calé sur le dernier moment fort (`peak_at`), fondu 1,6 s à la fin.
Souffle sur chaque coupe (automatique). Impact sur le chiffre et sur le choc final. Riser (1,2-1,8 s) qui finit
exactement sur ces impacts. Zap + hum à l'allumage de l'hologramme (0 s). Vent sur les plans d'air, tic sur une
étiquette. Voix à −14 LUFS (export), musique −18 dB sous la voix.

## 4. Contrôle des images clés (avant tout rendu complet)

Tirer 6 images (`shoot.mjs`) : accroche (≈ 1 s), premier geste (vitre, 3 s), rayons X (5-6 s), le chiffre (sur
`hit_at`), la pièce clé (moteur, clim…), la fin (question suivante). Chaque image passe les 8 questions :

| # | Question | Si non |
|---|---|---|
| 1 | La voiture est-elle sombre, nette, avec son reflet au sol ? | `key`, `exposure`, `reflect` |
| 2 | Une seule chose brille ? | retirer un `focus`, baisser `lights`, `bloom` |
| 3 | Le titre tient-il en ≤ 6 mots et dans la zone sûre ? | couper le texte, `y` |
| 4 | L'étiquette pointe-t-elle la bonne pièce, trait court, dans l'image ? | `anchor`, `dx`, `dy` |
| 5 | Le chiffre tombe-t-il sur le mot (image à `hit_at`) ? | `hit_at`, `slow.at` |
| 6 | Rien de grossier à l'écran (moteur boîte, particules géantes, blob blanc) ? | reculer la caméra, `pulse: 0` |
| 7 | Le fond raconte-t-il le plan (soufflerie = tunnel, ville = fils, choc = mur) ? | `tunnel`, `city`, `wall` |
| 8 | L'image 1 montre-t-elle la voiture et le titre ? | `scan_at: 0`, `scan_from: "xray"` |
