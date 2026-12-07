# Contrôle : « le siège trop près du volant » (en_ep125_wheeldistance), test de durée bras C, paire 1, 7/12/2026

Test de durée 5 contre 5 (go de h 6/12 20:20 « faisons un test » ; plan recherche/2026-12-06_test_duree_5_contre_5.md, tirage recherche/2026-12-06_test_duree_tirage.md). Bras C : 20-30 s visés, 27,1 s livrés. Sortie prévue 7/12 17:30 Bruxelles, après le bras L (manteau sous le harnais, 14:30).

Sujet : on avance son siège jusqu'au volant parce que ça fait plus sûr ; l'airbag sort en 1/20 s ; trop près, il frappe la poitrine pendant qu'il éclate encore. NHTSA : 10 pouces (25 cm) entre le sternum et le centre du volant ; reculer, incliner un peu le dossier, baisser le volant vers la poitrine ; boucle sur le siège qui revient.
Premier jet (mannequin en aplats, volant au trait) jugé par Claude sous la barre câbles-pince sur l'image : redessiné avant export (membres en volume, articulations, plastron, lumière des compteurs et réverbères qui passent, jante et coussin « SRS AIRBAG », siège surpiqué, ouverture resserrée sur le volant).
Procédés : croyance-barree, coupe-objet, orange-objet-cle, compteur-vers-evenement, fin-rappelle-hook.

## Règles

| Règle | État |
|---|---|
| R01 | fait : profil du poste de conduite parce que l'histoire est une distance entre la poitrine et le volant, que seul le profil montre ; même cadrage pour le ralenti de l'airbag, la frappe, la règle et le geste, pour comparer la même distance ; carte NHTSA sur la scène floutée. |
| R02 | fait : barre_cables_pince.jpg (pince, câbles, siège à 0,5 / 4 / 9 / 15 s). verdict : au niveau après la reprise du dessin (volume, lumière, objet qui remplit le cadre) ; matière plus froide et moins texturée que la pince. Avis non bloquant depuis le 6/12. |
| R03 | fait : à 0,5 s le mannequin et le volant remplissent le cadre au-dessus du cinquième bas ; la question (« plus sûr ? ») reste ouverte jusqu'à l'airbag à 4,9 s. |
| R04 | fait : orange sur la zone de frappe, la règle trop courte, le surlignage de la carte et le mot dit ; fond de nuit. |
| R05 | fait : au plus deux textes : sous-titres + un repère (chrono puis barres AIRBAG/BLINK, TOO CLOSE, 10 in · 25 cm, gestes), jamais deux repères ensemble. |
| R06 | fait : NHTSA / U.S. DOT « What You Need to Know About Air Bags » (nov. 2002, govinfo GOVPUB-TD8-PURL-LPS32041) lu le 7/12 : 10 pouces sternum-centre du volant, gonflage en environ 1/20 s « faster than the blink of an eye », reculer / incliner / baisser le volant ; citations dans episodes/en_ep125_wheeldistance/script.json. 10 in = 25,4 cm. La barre BLINK ne porte pas de chiffre (durée du clignement non sourcée ici). |
| R07 | fait : aucune consigne d'envoi ni d'abonnement. |
| R08 | fait : Kore, style « confident short-form creator », en « you » ; silences resserrés par montage.py, aucune accélération TTS. |
| R09 | fait : coussin du volant marqué « SRS AIRBAG » comme les vrais ; mesure en pouces puis centimètres (public US 33 %). |
| R10 | fait : mannequin de crash-test stylisé (barre + articulations, règle « pantin = amateur »), sons Mixkit enregistrés, rien d'enfantin. |
| R11 | fait : planche des raccords (avant/après chaque coupe) lue, chrono corrigé (il reculait quand le sac se vidait) ; oeil.py sans les sous-titres : 1,8 à-coups, 2,2 sauts /10 s, p95 2,2 l/s. |
| R12 | fait : ecoute_mix.py : −14,1 LUFS, crête −3,1 dBTP, LRA 2,5 LU, fond −15,6 dB sous la voix, 0 bloquant, 0 à revoir ; licence Mixkit Sound Effects Free License (episodes/en_ep125_wheeldistance/sons.json) ; musique Mixkit très basse sous la voix. |
| R13 | fait : la fin montre la bonne distance (règle verte, airbag qui arrive gonflé en douceur) puis le siège revient contre le volant : centré sur la distance. |
| R14 | fait : ouverture 0 s (le siège avance) ; contre-pied 3,5 s (« But » : l'airbag) ; preuve 4,9-8,8 s (ralenti, chrono, barres) ; frappe 10,7 s ; source 13,5 s ; règle 15,7 s ; geste 20,4 s ; boucle 24,4 s. |
| R15 | fait : règle levée par h le 3/12 18:31 « Oui, publie seul » ; test de durée lancé par h le 6/12 20:20. |
| R16 | fait : pitch du tirage repris (paire 1 C « siège trop près du volant ») ; sujets choisis par Claude sur les critères de h (3/12 17:58). |
| R17 | fait : le siège glisse, le dossier s'incline, le volant bascule, en gros plan ; pas de main dessinée sur la commande (le mannequin tient le volant). |
| R18 | fait : le chrono 0,000 → 0,050 s pendant le gonflage, puis la règle orange (trop courte) qui devient verte. |
| R19 | fait : « SRS AIRBAG » sur le coussin du volant. |
| R20 | sans objet : pas de coupe ; l'airbag sort du volant à l'image. |
| R21 | sans objet : contraste_pic.py et spectateur.py non passés (parselmouth absent du conteneur) ; la frappe est mesurée par ecoute_mix (0 à revoir). |
| R22 | fait : couverture tools/couverture.mjs (episodes/en_ep125_wheeldistance/images/couverture.jpg) ; pas de repère de série. |
| R23 | fait : deux prises Kore (A, B) au quota ; prise A retenue (27,1 s montée). |
| R24 | sans objet : décor neuf jugé sur les images du film (R02), avis non bloquant depuis le 6/12. |
| R25 | fait : geste visible (siège, dossier, volant). Test à l'aveugle non passé : avis non bloquant depuis le 6/12. |
| R26 | fait : attention.py : 0 bloquant (une image tenue 0,53 s, avertissement). |
| R27 | fait : python3 tools/codage_prealable.py ajouter en_ep125_wheeldistance essais/siege_volant --gros-plan n --lumiere n --geste o --mouvement o --hiver n (7/12 07:52Z, avant la sortie, codé sur le premier jet ; la reprise du dessin n'a pas changé l'ouverture en gros plan d'objet). |
| R28 | fait : sortie 7/12 17:30 Bruxelles (16:30Z), dans le créneau 14-20 h. |
| R29 | fait : comparaison côte à côte aux câbles et à la pince (barre_cables_pince.jpg, mesures ci-dessous) ; Barre câbles-pince : au niveau. |

## Barre câbles-pince (R29, bloquante, h 6/12 20:20)

| Axe | Pince | Câbles | Siège | Verdict |
|---|---|---|---|---|
| Image | gros plan d'objet riche, couleurs chaudes, textures | même monde, jauge, page du manuel | mannequin en volume, volant et airbag remplissent le cadre, lumière des compteurs et des réverbères | au niveau après reprise ; plus froid, moins de texture que la pince (premier jet : en dessous) |
| Son | −13,8 LUFS, LRA 4,1 LU | −14,2 LUFS, LRA 5,0 LU | −14,1 LUFS, LRA 2,5 LU, Mixkit + Kore | au niveau sur les mesures ; plus plat (LRA basse) |
| Rythme | 2,1 à-coups, 6,9 sauts /10 s | 0,8 à-coups, 2,0 sauts /10 s (sans sous-titres) | 1,8 à-coups, 2,2 sauts /10 s (sans sous-titres) | au niveau |

barre câbles-pince : au niveau.

Durée (test C) : 27,1 s, 87 mots ; sortie 17:30 Bruxelles.
