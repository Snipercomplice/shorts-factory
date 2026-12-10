# Contrôle : « la bouteille d'eau qui fait loupe sur le siège » (en_ep141_bottlelens), 7/12/2026

Demande de h (7/12 22:15 Bruxelles), après la sortie de la vapeur : « fais en un autre, cette fois avec les finitions ». Le film garde les règles d'écriture du 7/12 et monte le dessin d'un cran : matières (cuir grainé, perforé et surpiqué, PET transparent, bois, inox brossé, givre), lumière du soleil (rayons, poussière, ombre du montant), rayons tracés par la vraie réfraction de l'eau (n = 1,33).

Sujet : une bouteille d'eau claire laissée au soleil sur le siège concentre la lumière comme une loupe et brûle le cuir. Témoin : Dioni Amuchastegui, technicien chez Idaho Power, à Boise (deux marques de brûlure). Les pompiers de Midwest City (Oklahoma) l'ont refait et ont percé une feuille de papier. Le vinyle commence à brûler vers 455 °F (235 °C) et la température de l'air ne compte pas. Le bon geste : ranger la bouteille sous le siège. La fin reprend l'ouverture.

## Écriture (règles du 7/12)
- `python3 tools/style_script.py episodes/en_ep141_bottlelens --strict` (version de la branche claude/skills-ecriture comprise) : 0 tic, 168 mots, 0 % de fragments, écart-type 4,5.
- Profil `editorial/voix_humaine.md` : scène au présent et au « you », pas de « je », témoin nommé avec son lieu, chiffre avec son unité et une comparaison (« as hot as an oven turned all the way up »), aucun récapitulatif en trois temps. Fin qui retourne l'ouverture : « The one thing you keep in the car to cool down is the one thing that can light it. »
- Exactitude : les pompiers disent eux-mêmes que le risque est faible (« probably very small ») ; le script dit « can », jamais « will ». « Fire marshal » retiré faute de titre vérifié : « they say ».

## Fabrication
- Voix : Kore, deux prises (A 56,1 s, B 51,7 s), prise B retenue (débit 3,25 mots/s, plus proche de la consigne), montée à 47,9 s par `voix/montage.py B`.
- Sons : Mixkit seulement (provenance `episodes/en_ep141_bottlelens/sons.json`), `son.py`. `ecoute_mix.py --voix` : 0 bloquant, 0 point à revoir. Musique « Just Chill » (m16) sous la voix.
- `attention.py` : 0 bloquant.
- `contraste_pic.py` au temps fort (29,3 s, la feuille percée) : 2 points à revoir (luminance ×1,15, mouvement ×2,5) ; le film tient par la lumière continue du point chaud, pas par un éclair.
- Procédés : croyance-barree, consequence-visible-audible, orange-objet-cle, fin-rappelle-hook, connu-puis-chiffre.

| Règle | Contrôle |
|---|---|
| R01 | fait : chaque plan sort de l'histoire : siège au soleil (le geste), cabine du témoin, coupe optique (le pourquoi), loupe (l'image connue), brûlures (la preuve), pompiers (le second témoin), four (le chiffre), pare-brise givré (l'hiver), la main (le geste), boucle. |
| R02 | fait : comparaison côte à côte dans barre_cables_pince.jpg (câbles en haut, bouteille en bas) ; verdict : au niveau sur la matière et la composition, plus clair et moins contrasté que les câbles. |
| R03 | fait : bouteille et point blanc lisibles dès 0,5 s au centre du cadre ; la question (pourquoi ça fume ?) reste ouverte jusqu'à la coupe optique. |
| R04 | fait : orange réservé au point chaud, aux brûlures, au repère du bouton et aux chiffres ; fonds sombres sur les plans d'explication. |
| R05 | fait : au plus sous-titre + un repère (BOISE, IDAHO ; MIDWEST CITY FIRE DEPT. ; VINYL STARTS TO BURN ; OUTSIDE −5 °C). |
| R06 | fait : CBS News 18/8/2017 et ABC7 7/7/2018 lus le 7/12 (citations dans script.json) ; 455 °F = 235 °C. |
| R07 | fait : aucune consigne d'envoi, de partage ni d'abonnement. |
| R08 | sans objet : règle d'écriture du 7/12 (profil voix humaine) : pas de « je » sans détail vécu, récit au « you ». |
| R09 | fait : température dite en °C et écrite °C puis °F (235 °C, 455 °F) ; extérieur −5 °C. |
| R10 | fait : ton adulte, aucune mascotte ni bruitage enfantin ; objets en gros plan (cuir, bouteille, bouton). |
| R11 | fait : planche 2 i/s du film entier relue (coupes, geste de la main, montée du bouton). |
| R12 | fait : ecoute_mix.py 0 bloquant ; musique sous la voix ; Mixkit seulement, licence lue (README). |
| R13 | fait : la fin rend l'image d'ouverture avec la phrase qui la retourne ; le vrai sujet (la bouteille) reste au centre. |
| R14 | fait : accroche 0-4 s (geste + conséquence), témoin 4,8 s, mécanisme 11,8 s, preuve 21,4 s, chiffre 30,9 s, geste 41,1 s, boucle 43,4 s. |
| R15 | fait : film montré à h avant toute programmation ; pas de statut.json. |
| R16 | sans objet : pas de pitch, h 5/12 « essaie direct avec un bon sujet » et 7/12 « fais en un autre ». |
| R17 | fait : la main glisse la bouteille sous le siège en gros plan (41-43 s). |
| R18 | fait : le compteur de température monte avec le bouton (20 → 235 °C). |
| R19 | fait : étiquette de la bouteille (SPRING WATER), graduations du four, repères de lieu. |
| R20 | fait : coupe de la bouteille : les rayons qui se plient dans l'eau jusqu'au point (tracé de réfraction réel). |
| R21 | fait : contraste_pic.py noté plus haut (2 points à revoir) ; spectateur.py non lancé (juge Gemini écarté le 4/12 par h comme preuve). |
| R22 | sans objet : couverture et légende préparées seulement si h décide la sortie. |
| R23 | fait : deux prises seulement (quota de voix gratuite), comparées sur le débit ; prise B. |
| R24 | fait : images clés jugées à côté des câbles (barre_cables_pince.jpg) avant le rendu complet ; trois reprises du siège et deux des brûlures avant de les garder. |
| R25 | sans objet : juge aveugle non lancé ; le geste (bouteille sur le siège) et l'objet sont dans le cadre dès 0 s. |
| R26 | fait : attention.py 0 bloquant. |
| R27 | fait : python3 tools/codage_prealable.py ajouter en_ep141_bottlelens essais/bouteille_loupe --gros-plan o --lumiere o --geste o --mouvement o --hiver n |
| R28 | sans objet : pas de sortie programmée ; heure à fixer avec h. |
| R29 | fait : barre_cables_pince.jpg ; image au niveau sur la matière, son et rythme au niveau ; voir ci-dessous. |

## Barre câbles-pince (R29)
| Axe | Câbles | Bouteille | Verdict |
|---|---|---|---|
| Image | objet riche qui remplit le cadre, textures, lumière chaude locale sur fond sombre | cadres pleins, cuir grainé perforé surpiqué, PET transparent qui laisse voir le cuir, rayons et poussière, brûlures avec braise | au niveau sur la matière et la composition ; plus clair et moins dramatique que les câbles ; cabine du pick-up et pare-brise givré un cran en dessous des autres plans |
| Son | −14,2 LUFS, LRA 5,0 | −14 LUFS, Kore + Mixkit, crépitement sous le point chaud | au niveau |
| Rythme | 0,8 à-coups, 2,0 sauts /10 s | 10 plans en 48 s, une coupe par phrase-pivot | au niveau |

Barre câbles-pince : au niveau (image au niveau sur la matière ; réserve : contraste de lumière plus faible, deux plans secondaires moins finis).

## v2 (8/12) : mouvement
h 8/12 16:17 : « si je vois ça je scroll ». Mesure de la v1 (`mesure_forme_reel.py`) : mouvement 0-3 s 0,31, figé 16 %, changements 0,29/s, loin des virales (1,12 / 5 % / 0,92).
v2 : la bouteille roule dans le cadre dès 0 s, fumée et brûlure dès 0,7 s ; caméra globale (dérive lente + à-coup de cadrage sur chaque mot appuyé et chaque coupe) ; repères dessinés hors caméra.
Mesure v2 : mouvement 0-3 s 1,48 · part en mouvement 0,95 · figé 0 % · changements 1,21/s · coupes 1,46/10 s. Les trois seuils passent.
Film : /mnt/project-files/videos/bouteille_loupe/Bouteille_v2.mp4 (47,9 s, même voix et même mix).

## v3 (8/12) : l'ouverture des hits
h 8/12 17:01 : « juste bouger les images… n'est pas la solution… creuse toi le cerveau ». Les câbles (101 k) ont un mouvement 0-3 s de 0,46 : le mouvement n'explique pas la percée.
Recalcul sur 77 scripts (`mesures/stats_reels.csv`) : 1re phrase ≤ 5 mots → 29 % des films passent 15 k, contre 7 % ; « je/my » dans les 12 premiers mots → 42 % contre 8 %. Les 10 hits ouvrent sur un geste du quotidien qui rate tout de suite, au « je », en 54-75 mots (21-34 s) ; nos films depuis le 6/12 ouvrent sur une mise en place ou un avertissement de 15-20 mots, en 87-182 mots.
v3 : script réécrit (68 mots, « Water bottle on the seat. Lunch break. Then I smell smoke. My seat is burning. »), voix Kore prise D (27,1 s, style « raconter à un ami » de la bouteille sous la pédale), plans réduits à 8 (cabine et four retirés), sous-titres au style des hits (mots blancs révélés, mots de l'échec en orange, sans pastille).
Mesures : mouvement 0-3 s 1,61 · figé 0 % · changements 1,10/s ; ecoute_mix 0 bloquant. Film : /mnt/project-files/videos/bouteille_loupe/Bouteille_v3.mp4.
