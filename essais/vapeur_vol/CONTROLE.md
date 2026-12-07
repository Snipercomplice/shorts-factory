# Contrôle : « la vapeur qui dit aux voleurs que la clé est dedans » (en_ep140_warmuptheft), essai du 7/12/2026

Demande de h (7/12 20:48 Bruxelles) : « essaie un reel avec ce qu'on a appliqué ». Le film sert d'essai pour les règles d'écriture du 7/12 (skills content-skills, PR #682) : il est montré à h et n'est pas programmé. Il est hors du test de durée.

Sujet : par grand froid, on laisse la voiture tourner et on rentre chercher son café. Le nuage du pot est le seul de la rue, et c'est justement ce que les voleurs cherchent. Source NICB : 84 267 voitures volées avec la clé dedans en 2023, soit environ 230 par jour. L'assurance peut refuser de payer pour négligence. Le bon geste : rester près de la voiture, ou démarrer à distance portes verrouillées. La fin reprend l'ouverture.

## Règles d'écriture du 7/12 (ce que l'essai teste)
- `python3 tools/style_script.py episodes/en_ep140_warmuptheft --strict` : 0 tic, 0 signal, 146 mots, 0 % de fragments, écart-type 4,8.
- Profil `editorial/voix_humaine.md` : scène au présent et au « you », pas de « je », verbes physiques, source citée comme un témoin (« The National Insurance Crime Bureau says… »), chiffre converti (230 par jour), aucun récapitulatif en trois temps. La dernière phrase retourne l'ouverture : « That little cloud tells you the car is warming up, and it tells everyone else the key is inside. »
- Accroche relue par défaut nommé : le sujet est posé dès la phrase 1, il concerne le spectateur (« you »), et le contre-pied tombe à 5,0 s (« But… that little cloud… is exactly what thieves look for »). Phrase 1 barrée pour test : sans elle, on ne sait plus qu'on a laissé la voiture seule. Elle reste.
- Analogie : aucune. Le seul mot imagé est « breathing », court et normal à dire à voix haute.

## Fabrication
- Voix : Kore, prise A (prise B disponible), montée à 48,0 s par `voix/montage.py`. Débit lent (2,7 mots/s dans la prise brute).
- Sons : Mixkit seulement (provenance dans `episodes/en_ep140_warmuptheft/sons.json`), `son.py`. `ecoute_mix.py` : −14,0 LUFS, crête −3,1 dBTP, fond à −17,8 dB sous la voix, 0 bloquant, 1 point à revoir (la traîne de la dernière seconde).
- `attention.py` : 0 bloquant (une image tenue 0,8 s à 26,4 s, sur le compteur).
- Procédés : croyance-barree, consequence-visible-audible, orange-objet-cle, fin-rappelle-hook, connu-puis-chiffre.

## Barre câbles-pince (R29)
`barre_cables_pince.jpg` (câbles en haut, vapeur en bas, à 0,5 / 4 / 9 / 15 s). Premier rendu jugé **en dessous** : moitié basse du cadre vide (neige unie), voitures trop petites dans les plans 2 et 4. On a resserré les cadrages (voitures à 0,8-1,3 au lieu de 0,5-0,6), ajouté des traces de pneus et de la neige tassée au premier plan, et rendu la vapeur dense mais douce. Verdict après reprise : voir la fin du fichier.

| Axe | Câbles | Vapeur (après reprise) | Verdict |
|---|---|---|---|
| Image | objet riche qui remplit le cadre, textures, lumière chaude locale | cadres pleins, bas du cadre habité, vapeur éclairée par les feux et le porche, givre qui scintille ; voitures et maisons en formes simples, sans matière | **en dessous** sur la matière du dessin ; au niveau sur la composition |
| Son | −14,2 LUFS, LRA 5,0 | −14,0 LUFS, LRA 2,7, Kore + Mixkit | au niveau sur les mesures ; plus plat |
| Rythme | 0,8 à-coups, 2,0 sauts /10 s | 9 plans en 48 s, une coupe par virage du texte | au niveau |

Barre câbles-pince : **en dessous sur l'image** (dessin des voitures et des maisons trop géométrique). Le film est envoyé à h comme essai d'écriture, et pas comme candidat à la sortie. Avant toute sortie, il faudrait redessiner les voitures en volume (reflets, joints, jantes détaillées) et les façades (matière, neige sur les rebords).

## Sortie
h 7/12 22:02 Bruxelles : « OK!!!! PUBLIE TESTONS », puis 22:03 carte « Oui, publie en passant outre » : verrou R29 levé en son nom (export `SANS_VERROU`). `attention.py` relancé sur le film final : 0 bloquant. Traits codés avant sortie (R27) : gros plan o, lumière o, geste o, mouvement o, hiver o. Heure hors créneau (R28) : demandée tout de suite par h. Couverture : `episodes/en_ep140_warmuptheft/images/couverture.jpg`.
