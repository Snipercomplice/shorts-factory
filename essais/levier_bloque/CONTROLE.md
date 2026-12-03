# Contrôle : le levier bloqué sur P (en_ep99_shiftlock), v2 du 22/11 soir

Premier film passé par les filtres de h du 22/11 soir : un geste visible, et les 3 images clés comprises à l'aveugle.

## Versions

- **Pitch v2 (22:45).** Accepté par h à 22:41 (« ok bien »). Il demandait aussi de vrais personnages : « des gens avec un gros oval en corps, c'est vraiment pas fou ». Les personnages ont été redessinés (`perso.js` : épaules, bras à coude, mains à doigts courbés).
- **v1 (23:30).** Vérifiée en mouvement. Corrections avant l'envoi :
  - sous-titres sur un fond sombre (ils se lisaient sur la lettre D) ;
  - avertissement de fin déplacé en haut ;
  - fond du gros plan étendu (bande noire en haut quand la caméra zoome) ;
  - doigts d'un seul trait (lus « robotiques » au test aveugle) ;
  - main gauche posée sur le pommeau ;
  - clac renforcé dans les aigus.

- **v2 (23:50).** Retour de h à 23:22 : « on a 0 contexte, les gens savent pas pourquoi tu te mets en N, pourquoi ça force ». J'avais écarté la vue en coupe (R20), à tort. Ajouts, sans toucher à la voix :
  - une vue en coupe en incrustation sur « pulled harder » (6,6-8,3 s) : la tige du levier cogne une goupille d'acier, l'électroaimant n'est pas alimenté, batterie vide (DEAD) ;
  - la même vue sous la console sur « push the key in » (14,3-15,7 s) : la pointe de la clé chasse la goupille ;
  - « IN P, THE WHEELS ARE LOCKED » à l'ouverture (3,6-5,4 s) et « IN N, IT CAN BE TOWED » quand la voiture roule (19,2-21,7 s).

- **v3 (23/11 10:50).** h : « ne dis plus check your manual, ça décrédibilise notre reel ». Bandeau de fin retiré.
- **v3b (23/11 12:40).** Relecture séparée (agent Claude neuf, Gemini en quota) : 0 défaut grave, 6 mineurs. Corrigé : pommeau invisible puis au niveau du R en plan large (liseré, course plus longue, plan recadré : le N allumé se lit au-dessus du sous-titre) ; vue en coupe tenue 2,3 s au lieu de 1,5 ; fin raccourcie de 0,7 s ; légende « Many automatics » au lieu de « Most ».

Relecture : réponse : défauts mineurs non corrigés, avec raison. Sous-titres à 77 % de la hauteur : c'est la position de toute la chaîne, au-dessus du cinquième bas. HANDBRAKE ON écrit sans frein montré : défaut connu, noté ci-dessous. « No power, no unlock » après le déblocage : voix gardée, la cause est déjà montrée par la vue en coupe à 6-8 s.

- **v3c.** Seconde relecture séparée (agent neuf) : 0 grave, 6 mineurs. Corrigé : « IN N, IT ROLLS » contredisait « Handbrake on » → « IN N, IT CAN BE TOWED » ; batterie « 0% » (style téléphone) → « DEAD » ; légende : pied sur le frein (Toyota).

Durée : 24,7 s.

Ce contrôle est exigé par `tools/verrou_regles.py` (règles `editorial/regles_film.json`).

Procédés : enjeu-corps-panne-argent, croyance-barree, coupe-objet, main-dans-le-geste, silence-avant-choc, orange-objet-cle

## Tableau des règles

| Règle | Ce qu'elle demande | Statut et observation sur l'export |
|---|---|---|
| R01 | plans tirés de l'histoire | fait : elle est coincée et le dépanneur attend, donc vue depuis le siège passager, qui montre son visage, ses mains sur le levier et la dépanneuse dans le pare-brise (0-5,4 s). Pour l'effort, plan serré sur elle (5,4-8,3 s). La solution est petite, donc gros plan de la console : le gant montre le cache, la clé s'enfonce, le levier passe en N (8,3-18 s). Retour au large pour le soulagement et la voiture qui roule (18-21,8 s). La fin montre ce qu'il faut chercher chez soi (21,8-25,4 s) |
| R02 | dessin comparé à 2-3 gagnants, jugé par Claude | fait : `comparaison_gagnants.jpg` met 5 images du film à côté de garage, volant v2 et buée. Verdict : au niveau du volant v2, gros plan sombre de même famille ; plus vivant grâce aux mains. Réserve : la console du gros plan est plus nue que la buée et le garage (peu de matière, moitié basse vide) |
| R03 | lisible à 0,5 s, question ouverte | fait : à 0,5 s, son visage crispé, ses deux mains sur le levier, la dépanneuse et le dépanneur dans le pare-brise, avec le sous-titre « My battery died in a parking garage. ». Question : pourquoi le levier ne bouge pas ? La réponse arrive à 9,6 s |
| R04 | orange sur l'objet clé seulement | fait : le liseré orange du cache (9,9-13,5 s), puis la fente orange. Mots clés en orange : « wouldn't leave park », « tiny cover », « key », « neutral », « manual way out ». Étiquette finale SHIFT LOCK RELEASE. Fond nuit |
| R05 | deux textes au plus | fait : un sous-titre au plus, avec un repère : IN P, THE WHEELS ARE LOCKED (3,6-5,4 s), la vue en coupe et son LOCK PIN (6,6-8,3 s et 14,3-15,7 s), HANDBRAKE ON (12,4-13,3 s), IN N, IT CAN BE TOWED (19,2-21,7 s) ou, sur le plan final, SHIFT LOCK RELEASE (22-25,4 s) |
| R06 | chiffre sourcé | fait : aucun chiffre. Les faits sont tirés des manuels : Mazda MX-30 (batterie à plat, levier bloqué en P), Honda (frein de parking, clé dans la fente « shift lock release », passer en N), Toyota et Mazda CX-5 (cache, tournevis). Aucun renvoi au manuel (h 23/11 10:44 : « ça décrédibilise notre reel ») ; la légende précise que sur certaines voitures la fente est sous un cache qu'on soulève avec un petit outil plat. Sources dans publication.json, lues le 22/11 |
| R07 | aucune consigne d'envoi | fait : aucune phrase d'envoi, de partage ni d'abonnement, ni à l'écran ni dans la légende |
| R08 | voix | fait : narratrice en « je », Kore, prise C (mot pour mot), 4,6 syllabes/s sans accélération TTS. Les pauses longues sont ramenées à 0,15-0,7 s (`voix/montage.py`) ; aucun mot mangé (spectateur : 0 manquant, « Hand brake » en deux mots) |
| R09 | voyants réels, °C | fait : grille P R N D, pommeau à bouton latéral, cache à verrou et fente comme les vrais (Honda, Toyota). Aucune température |
| R10 | animation adulte, objets en gros plan | fait : pas de mascotte ; personnes avec anatomie (épaules, coudes, mains). Gros plan de la console 10 s sur 25. Sons réels Mixkit et faits maison |
| R11 | regardé en mouvement | fait : planche de 24 images autour de chaque coupe et de chaque geste (0,5-24,5 s) et planche `spectateur.py` à 1 i/s. Défauts vus puis corrigés : sous-titre sur la lettre D, bande noire en haut, bandeau sur le pommeau, main qui flottait à côté du pommeau |
| R12 | son mesuré, licences | fait : `ecoute_mix.py` donne 0 bloquant et un fond à −12,3 dB sous la voix. Le clac, trop grave, est complété d'un éclat 1-5 kHz : 68 % de son énergie passe au téléphone (contre 26 %), et il ressort de +7,9 dB sur les 0,4 s d'avant (seuil provisoire 8, couvert par « neutral »). « pop » est mesuré 70 ms avant l'image, mais le son a été décalé de +70 ms sans changer la mesure, qui prend sans doute la plosive du mot « pop » dit au même instant. Mixkit (licence sans crédit) et sons maison ; Vastness à −24 dB, effacée sous le clac |
| R13 | récompense finale | fait : le levier tombe en N (16,9 s), seul le clac sonne, la musique s'efface juste avant, et un éclair chaud passe. Ensuite son soulagement en plan large et la voiture qui roule vers la dépanneuse. Pour finir, la fente nommée : ce que le spectateur peut aller chercher dans sa voiture |
| R14 | six étapes de la recette | fait : 1 sujet, une fente cachée à côté du P débloque le levier (9,6 s) ; 2 moment, batterie à plat dans un parking avec la dépanneuse qui attend (0-4,8 s) ; 3 croyance, « I thought it was jammed. So I pulled harder. » (5,5-7,5 s) ; 4 preuve, le geste en direct : cache, clé, P→N (12,4-16,9 s) ; 5 geste, frein de parking, clé, N (12,4-17 s), fente nommée en fin (22-25,4 s) ; 6 peau, orange sur le seul cache, 25,4 s |
| R15 | montré avant programmation | fait : envoyé à h dans le fil le 22/11 au soir ; aucun statut de publication créé, rien de programmé |
| R16 | pitch tel quel, écarts signalés | fait : la première phrase et l'image d'ouverture sont celles du pitch v2. Écarts signalés à h dans l'envoi : la phrase « Then the tow guy points at this tiny cover » (le dépanneur montre, au lieu que la narratrice trouve seule) et « Handbrake on » (exigé par Honda et Toyota) |
| R17 | geste en gros plan | fait : 12,4-17 s, sa main pousse la clé dans la fente, puis l'autre main prend le pommeau et le fait passer de P à N |
| R18 | repère visuel qui évolue | fait : la lettre allumée de la grille passe de P à R puis à N pendant la preuve (16-17 s), et le cache passe du liseré orange à la fente ouverte |
| R19 | étiquettes sur les pièces | fait : HANDBRAKE ON (12,4-13,3 s), SHIFT LOCK RELEASE sur la fente (22-25,4 s), grille P R N D toujours lisible |
| R20 | coupe de l'objet | fait : vue en coupe du verrou, la goupille d'acier (orange) dans le cran de la tige, l'électroaimant et la batterie vide (DEAD) (6,6-8,3 s), puis la pointe de la clé qui chasse la goupille (14,3-15,7 s). En v1, j'avais mis « sans objet » ; h a montré à 23:22 que sans elle il n'y avait aucun contexte. Compris à l'aveugle 2/2 (« jammed lever caused by the lock pin, the low battery ») |
| R21 | contraste_pic et spectateur | fait : `contraste_pic.py` au clac (16,92 s) mesure une luminance ×2,41, un mouvement ×17,1 et un son +2,5 dB, 0 point à revoir. `spectateur.py`, lancé sans émotion ni événements (torch et transformers absents du conteneur), entend 7 phrases sans mot manquant (4,6 syll/s) et lit le texte à l'écran correctement |
| R22 | couverture et série | fait : `episodes/en_ep99_shiftlock/images/couverture.jpg` (« STUCK IN PARK? / IT'S RIGHT THERE », image à 3,6 s). Logo de série #2 posé (le rétro dégivrant sort en #1, 23/11 12:00) par `tools/repere_serie.mjs` (bloc `serie` de publication.json, sans phrase de suite) |
| R23 | trois prises, choix de h | fait : prises A, B et C envoyées à h. Le montage suit C, la seule mot pour mot (B ajoute « And then » et répète « right next to the P » ; A lit le texte deux fois). Si h préfère A ou B à l'oreille, le montage est refait sur elle |
| R24 | images clés jugées avant d'animer | fait : `images_cles.jpg` montre l'ouverture, le cache et le levier en N (images posées au pitch, avant l'animation) à côté de garage et volant v2. Verdict : au niveau sur l'ouverture (scène vivante, personnages, décor reconnu) ; gros plans comparables au volant v2 |
| R25 | geste visible, 3 images comprises à l'aveugle | fait : le sujet est une main qui pousse une clé dans une fente puis bouge un levier. Sur les 3 images du film v2 (3,6, 14,9 et 17,3 s), deux passes. Passe 1 (`aveugle_passe1.json`) : 2/3, l'image 3 refusée parce que le juge prend des mains dessinées pour « une illustration ». Passe 2 (`aveugle.json`) : 3/3. Échecs avant correction : « robotic hands » (doigts segmentés, refaits) et « being towed » (intention reformulée : la dépanneuse est là) |

## Défauts connus

- La moitié basse du gros plan (rainure du levier) est vide, comme sous le rétroviseur du passager arrière.
- Le gant du dépanneur reste schématique (pouce et doigts en blocs gris).
- Le frein de parking n'est pas montré : un repère écrit et un cliquet sonore le remplacent.

## Vérifications de la recette révisée (ajout du 28/11, h : « Les deux : levier puis câbles »)

Le film date du 22-23/11 : il n'a pas été écrit avec la recette révisée. Sa sortie teste les lectures à H+3 et H+6, pas l'écriture.

- Trois réponses du sujet, écrites après coup : (1) qui le vit cette semaine : le conducteur d'une automatique dont la batterie lâche au froid et qu'il faut déplacer ou remorquer, soit une part plus étroite que les câbles ; (2) ce qu'il perd : la voiture reste bloquée en P, le dépannage s'allonge ; (3) à qui il l'envoie : à quelqu'un qui roule en automatique.
- Pronostic de Claude, inchangé depuis le 22/11 : médiane vers 4 000 vues à H+24, P(> 10 k) = 20 %.
- Pronostic de h : à écrire avant la sortie (moins de 3 k, 3 à 10 k, plus de 10 k).
- Relevés : vues vers H+3 (4 000 ou plus = percée probable), vues à H+6 divisées par vues à H+3 (sous 1,10 = fini), verdict à H+24 avec abandon à 3 s, part regardée, partages pour 1 000 vues. Les deux lectures précoces se notent comme pronostics avant de lire H+24.
- Relevés (lus le 3/12, fil à l'arrêt du 28/11 au soir au 3/12) : Instagram 7 237 vues à H+3,1, 8 238 à H+6,2 (croissance 1,14), **9 273 à H+24,4**, 9 451 à H+105 ; portée 6 789, 16,6 s regardées sur 24,7 (67 %), abandon à 3 s 24,4 %, 6 partages (0,88 pour 1 000 touchés), 9 enregistrements, 146 j'aime. Facebook 3 255 vues. Verdict : sous 10 k à H+24. Pronostic de h juste (5 k, tranche 3 à 10 k) ; pronostic de Claude juste sur la tranche, médiane trop basse (4 000). Lecture à H+3 fausse de peu : 7 237 annonçait une percée, le Reel finit à 9 273. La croissance H+3 à H+6 (1,14) ne disait pas « fini » et le Reel n'a pris que 12 % ensuite.
- Repère de série : `publication.json` dit #3, l'export porte #2 ; à reposer avec `tools/repere_serie.mjs` avant de programmer.
