# Contrôle : le siège passager qui décide de l'airbag (en_ep97_airbagoff), v1 du 22/11

Pitch accepté par h 22/11 12:18 Bruxelles (« go tester ») ; essai « seconde révélation » + série WHAT YOUR CAR HIDES #1.
Export : `exports/en_ep97_airbagoff/SiegePassager_Instagram.mp4` (46,6 s). Contrôle exigé par `tools/verrou_regles.py`
(règles `editorial/regles_film.json`, PR #570).

| Règle | Ce qu'elle demande | Statut et observation sur l'export |
|---|---|---|
| R01 | plans tirés de l'histoire | fait : l'histoire se passe à la place passagère, vue par la conductrice → sa vue (0-7 s, 38,8-46,6 s) ; le verdict est un voyant → gros plan du voyant (7-15,5 s, 31,1-34,2 s) ; la cause est cachée dans l'assise → l'habitacle de côté, assise ouverte, seul angle qui montre la personne, les capteurs, l'airbag du tableau et le voyant ensemble (15,5-31,1 s, 34,2-38,8 s) |
| R02 | dessin comparé à 2-3 gagnants | fait : `comparaison_gagnants.jpg` (pince 3 s, garage 4 s, buée 6 s, clé partie 4 s contre 0,5 / 22,8 / 31,8 / 46,0 s). Reste en dessous : image plus sombre et moins de lumière chaude que la pince et le garage ; les personnages de la vue de côté (16-38 s) sont des silhouettes simples ; coin bas gauche de la vue conductrice sombre (volant) |
| R03 | lisible à 0,5 s, question ouverte | fait : à 0,5 s le voyant PASSENGER AIRBAG OFF est allumé en ambre dans le tiers haut (≈ 40 % de la largeur), l'enfant assis à droite ; question « airbag coupé avec mon enfant assis ? » ; rien d'important dans le cinquième bas |
| R04 | orange sur l'objet clé seulement | fait : orange = le voyant, les cellules de capteurs qui lisent, l'airbag du tableau prêt, les fils du coussin chauffant (la cause) ; fond nuit ; ON en vert discret (comme les vrais témoins) |
| R05 | deux textes au plus | fait : sous-titre seul en bas ; le voyant est un texte de la scène (témoin de la voiture) ; repère de série à poser après décision de h sur la PR #572 (alors 2 au plus) |
| R06 | faits sourcés | fait : capteurs de l'assise, enfant = airbag coupé, voyant au plafond, objets type couverture chauffante qui faussent le système : Volvo XC40 « Occupant Classification System » ; norme FMVSS 208 et voyant obligatoire S19.2.2 : NHTSA 007571rbm (2004) ; enfants à l'arrière : NHTSA. Aucun chiffre dit. À relire avant publication : texte même de FMVSS 208 S19-S20 |
| R07 | aucune consigne d'envoi | fait : aucune phrase ni texte d'envoi, de partage, d'abonnement ; pas de phrase de suite (aucun #2 accepté en production) |
| R08 | voix | fait : narratrice en « je » (Kore), prise brute sans coupe ni accélération (45,4 s, 121 mots mot pour mot, vérifié par faster-whisper) |
| R09 | voyants réels, °C | fait : témoin dessiné comme les vrais (pictogramme passager + airbag barré, PASSENGER AIRBAG / OFF ambre, ON séparé), dans la console de plafond près du rétroviseur comme le décrit Volvo ; aucune température |
| R10 | animation adulte, objets en gros plan | fait : pas de mascotte ; gros plans du voyant et de l'assise ouverte ; sons réels Mixkit (témoin, clic, glissement), pas de bruitage enfantin |
| R11 | regardé en mouvement | fait : planche 1 i/s et planche des 6 coupes avant/après sur l'export (7,0 ; 15,55 ; 27,6 ; 31,13 ; 34,18 ; 38,8 s) : coupes franches motivées par la voix (« There are sensors » → dans l'assise ; « Same light » → voyant ; « So now » → sa vue). Fluidité en lecture continue : à vérifier par h |
| R12 | son mesuré, licences | fait : `tools/ecoute_mix.py` sur l'export : −13,8 LUFS, crête vraie −4,3 dBTP, 0 écrêtage ; fond −14 dB sous la voix ; un point À REVOIR gardé : le clic du verdict à 22,8 s tombe sous « airbag off » (contraste +2,1 dB), voulu sous la voix ; OFF → ON à 45,2 s : +12 dB de contraste. Sons Mixkit (licence sans crédit lue le 12/11), musique Vastness ≈ −20 dB |
| R13 | récompense finale | fait : 44,7-46,6 s sa main tire le coussin, OFF s'éteint, ON s'allume (45,2 s) et tient 1,2 s : répond à la question du début sur le même voyant |
| R14 | six étapes de la recette | fait : 1 sujet « ton siège décide si l'airbag part » (0-7 s) ; 2 moment : nuit, l'enfant s'assoit, le voyant s'allume (0-4,5 s) ; 3 croyance « I thought something was broken » (7,3-8,3 s, elle tapote le voyant) ; 4 preuve : la nappe lit l'enfant, l'airbag se coupe (19-23,5 s), puis lit mal la mère sur le coussin (28,8-31 s, 35-38 s) ; 5 geste : « Move it », coussin tiré, ON (44,7-45,2 s), fin 1,4 s après ; 6 peau : rue de pluie, ambre du voyant seule couleur chaude, 46,6 s (essai seconde révélation : 40-55 s). Seconde révélation promise à 12,3-14,6 s (« wrong about my mom »), payée à 27,9-38 s |
| R15 | montré avant programmation | fait : envoyé à h dans le fil le 22/11 avant toute programmation ; aucun statut de publication créé |

Non vérifié : `tools/spectateur.py` (torch absent du conteneur) ; lecture à l'aveugle non lancée.
Défauts connus : plan B (7-15,5 s) long sur le même gros plan, seulement le tapotement, la pulsation et le vacillement ; silhouettes simples dans la vue de côté.
