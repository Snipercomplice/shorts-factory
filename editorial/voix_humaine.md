# Profil de voix humaine (voice-dna), tiré de 65 Reels d'autres comptes (7/12/2026)

Demande de h (7/12, sur le carrousel « 5 Claude skills » de phanik.ig) : « applique tout ça ». Méthode : le prompt `voice-dna` du dépôt [artemnovitckii/content-skills](https://github.com/artemnovitckii/content-skills) (MIT), passé sur les 65 transcriptions mot à mot du 6/12 (`recherche/2026-12-06_recit_phrases_montage/transcriptions/`, 56 en anglais, 9 en français, 8 comptes, V = virale, F = ratée du même compte). Comptages : `tools/voix_humaine.py`.

**À lire avant d'écrire un script, puis à relire à côté du jet.** Le profil donne une façon de parler. On n'y copie pas de tournure : chaque compte a ses formules (« We ran it both ways », « Remember that, because one day… ») et les reprendre fait justement un tic (règle 3 de la recette).

**Limite connue :** plusieurs de ces comptes écrivent sans doute eux-mêmes avec une IA (factsunfoldedstudio vend un outil d'IA dans DfsKJ3op_Z8). Ce profil décrit donc les Reels qui passent dans notre créneau. Il ne prouve pas qu'un humain les a écrits. Juge final : l'oreille de h.

## Comment ils sonnent
Quelqu'un qui raconte une scène au présent et au « you », sans se presser, sûr de lui, et qui ne commente pas ce qu'il dit. On entre dans l'action dès la première phrase : « You hear the clunk at the pump but keep squeezing, chasing a round number. » (De0BiTANV_Y) ; « You're driving on the highway and a tire blows and the wheel jerks to the left. » (DfQB1XhoQIq). Le ton reste plat sur les faits graves (« And the cat has no time to wake up. », DfcBBwdtNZ-, ×147) : le fait suffit, sans adjectif pour le grossir.

## Forme des phrases
- Une phrase porte un événement ou un mécanisme, avec un verbe physique : « it pulls air through that pinhole up a skinny channel into the handle », « the strip bends and bends until it pulls away from its contact ».
- Longueurs mêlées : une longue phrase de mécanisme, puis une courte qui tranche (« Suction builds instantly. »). Les fragments servent de didascalies (« Watch. », « Click, the lamp goes dark. »). On n'en enchaîne jamais trois.
- Les questions servent de pivots et posent le problème suivant : « So what are you actually pressing? », « But how do you turn a push into a speed? ». Ce ne sont pas des appels au spectateur.
- Les chiffres arrivent avec leur unité et un objet de comparaison : « Seven kilowatts, five room heaters, gone. », « About one shot glass. », « faster than a bullet train ».
- Adverbes en -ly deux fois plus fréquents que chez nous (10 contre 4 pour 1 000 mots) : « slowly lets water into tanks », « It sinks inch by inch ». Le geste est décrit, il n'est pas résumé.

## Ce qui revient (à reconnaître, pas à recopier)
- Le virage annoncé à voix haute : « The catch. », « Here's the clever part. », « Now comes the clever bit. », « Then comes the twist. ». Une fois par Reel au plus.
- La peur nommée, puis démontée : « So, here's the fear. … But look at what's actually happening. » (DfcgcUHMzPG, ×1 223 ; DgGXFOnI2cU, ×178).
- La source citée comme un témoin, avec un nom propre : « Ram's owner's manual says the opposite », « GM calls it torque lock », « Dr. Gordon Giesbrecht, a scientist who sinks real cars ».
- Une dernière phrase qui retourne l'ouverture : « The one thing you'd expect to destroy this tunnel is the thing keeping it dry. », « Because the most dangerous thing near that tube isn't a storm. It's a wasp looking for a home. »

## Comment ils ouvrent
Les cinq ouvertures les plus fortes du corpus (rapport aux vues médianes du compte) :
1. « Pull your handbrake without pressing the button and you'll destroy it. At least, that's what you were told. » (×1 223)
2. « Park first or parking brake first? » (×469)
3. « Should your side mirror show your own car? » (×189)
4. « On the nose of your plane, there's a tube about the size of your finger. Block it, and the pilots lose their airspeed. » (×178)
5. « Why should you tap the hood before starting the car in winter? Because there might be someone sleeping in there. » (×147)
Point commun : un geste ou un objet que le spectateur connaît, et une conséquence qu'il n'attendait pas, dans les dix premiers mots.

## Comment ils ferment
Une consigne concrète (« Check them cold, or … add three tenths of a bar extra. »), puis une phrase qui retourne l'ouverture, ou une phrase coupée qui reboucle (« So next time… »). Les récapitulatifs en liste (« Seatbelt, window, out. ») apparaissent dans 6 ratées sur 27 et 3 virales sur 29 : ils ne portent pas les virales.

## Anti-voix : ce que ce corpus ne fait presque jamais (et nous si)
| Trait | Eux, pour 1 000 mots | Nous (20 scripts ep100-129) |
|---|---|---|
| « I », « my » : la narratrice qui parle d'elle | 0,5 | 29,4 |
| « Same X. » | 1,0 | 4,9 |
| répétition « X. And X. » (« The can swells. And swells. ») | 0 | 1,8 |
| « …, right? » | 0,7 | 1,2 |

Plus, d'après la lecture des 65 textes : aucun récapitulatif en trois temps symétrique pour finir quand le Reel explique un mécanisme ; aucune morale ajoutée après la consigne (« It costs you two seconds. It saves his life. » est le maximum) ; aucun gag appuyé ni onomatopée en majuscules (« POP! ») ; aucun adjectif d'émotion à la place d'un fait (« terrifying », « scary »).

Nuance sur le « je » : notre bouteille sous la pédale, seule percée récente (17 805 vues FB), est écrite en « je » avec un détail vécu (« Dropped it last week. It rolled under my seat. »). Le « je » n'est donc pas interdit. Ce qui sonne faux, c'est le « je » sans détail vécu, posé pour faire récit.

## Parallélisme négatif (« isn't X, it's Y »)
Présent dans 12 virales sur 29 et 7 ratées sur 27. Il ne trahit donc pas un raté. Il passe quand Y est concret (« In an automatic, park isn't a brake. It's a transmission lock », ×469). Il sonne creux quand Y est vague. `tools/style_script.py` le signale, sans bloquer : on relit Y.
