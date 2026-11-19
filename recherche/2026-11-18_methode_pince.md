# La méthode de la période pince (14-16/11) : ce qu'on faisait, ce qui a dérivé, échantillons proposés

Fil « Retrouver la recette de la période pince », 18-19/11/2026. Demande de h (18/11 23:38Z) : « retrace les méthodes qu'on
avait après le reel de la pince, c'est la période où on a eu le plus de succès, on avait un début de recette, essayons des
échantillons comme la pince ». Rien n'est produit ni publié : les sujets du § 5 attendent le choix de h.

Sources lues : `essais/demarrage/PREPRODUCTION.md` (pince), `essais/garage/PREPRODUCTION.md`, `essais/cle/PREPRODUCTION.md`,
`essais/pare_brise/PREPRODUCTION.md`, scripts `essais/*/voix/script.json`, `episodes/en_ep4*/statut.json` et
`publication.json`, `mesures/stats_reels.csv` (relevé du 18/11 23:32Z), `journal.md` du 14/11 19:50 au 16/11 01:55,
`editorial/gabarit_second_frein.md`, `editorial/selection/2026-11-17_format_papa_3_sujets.md`, `pitchs/2026-11-16_pot_neige.md`.

## 0. Le constat chiffré (vues Instagram, meilleur relevé)
| Période | Reels | > 10 k | Lesquels |
|---|---|---|---|
| **14/11 16:34Z → 16/11 11:43Z** (ép. 41-54) | 12 | **6** | clé morte 54,7 k (830 partages), **pince 156 k** (513), garage 96,5 k (703), pédale dure 15,5 k, essuie-glaces 11,8 k, eau chaude pare-brise 11,2 k |
| 16/11 12:54Z → 18/11 (ép. 55-76, sans le second frein) | 15 jugeables | 0 | meilleur : lavage d'hiver 7,7 k |
| Second frein (17/11 13:43Z) | 1 | 1 | 35,1 k IG + 60 k FB, 100 partages |

6 sur 12 contre 1 sur 17 : p ≈ 0,01 (Fisher, unilatéral). L'écart n'est pas un hasard ; ce qui l'explique, en revanche, n'est
pas prouvé (§ 3).

## 1. La méthode exacte du Reel de la pince (`en_ep44_jumpstart`, IG 14/11 21:28Z)
| Poste | Ce qui a été fait | Source |
|---|---|---|
| **Sujet** | choisi par Claude seul ; geste que le spectateur a déjà fait de ses mains (brancher des câbles), le geste « logique » (noir sur la borne −) est celui que les manuels interdisent ; danger physique (hydrogène + étincelle) ; mécanisme caché montrable en coupe ; saison (batteries qui lâchent au froid) ; aucune preuve de demande au million exigée | PREPRODUCTION § 1 |
| **Méthode d'écriture** | grille hook / buildup / payoff tirée du Reel @robertmckeaveney (DfrEJGFTZ7J), appliquée « intelligemment » : question dès 0 s, question qui se resserre, réponse le plus tard possible | journal 14/11 19:50, PREPRODUCTION § 3 |
| **Script** (6 phrases + envoi, ≈ 70 mots) | « Ever jump-started a car? Think about where your last clamp went. / Red, red, black… and the last black clamp goes on the dead battery, right? / But a battery gives off hydrogen gas, right around those posts. / And that last connection is the one that sparks. / Car manuals warn that spark can make the battery explode. / Dad's trick: clip that last clamp on bare metal, away from the battery. / Now send this to someone with jumper cables. » | `essais/demarrage/voix/script.json` |
| Structure | ouverture = **question sur un souvenir du spectateur** (pas un problème en cours) ; il s'engage sur sa propre réponse ; sa croyance est **jouée comme sa propre checklist** et validée (« right? » + « ✓? » qui vacille) puis renversée par « But » ; réponse à 21,6 s / 29 s (74 %) ; envoi 2,3 s après | PREPRODUCTION § 3 |
| **Image** | film fait main (`essais/demarrage/film.html`, univers commun `tools/univers_canvas.js`), un lieu neuf : compartiment moteur **vu de dessus**, nuit, neige, lampadaire au sodium ; une caméra (gros plan → large → retour) + 2 inserts (coupe de la batterie, page de manuel) ; texte de 4 mots en haut dès la 1re image « WHERE DOES THIS GO? » ; patte du raton à 0 s (pas de visage), visage du raton 2,3 s à 19,3 s, patte de papa à la réponse ; carton final « LAST CLAMP: BARE METAL. » ; relance visuelle ≤ 2 s, toutes dans l'histoire | PREPRODUCTION § 4 |
| **Son** | claquement de pince + crépitement réels (Mixkit 2858, 2595) **à 0,00 s** avec une étincelle de 3 images ; un « moment sonore » conçu (« ✓? » + effet) ; démarreur réel à la fin ; vent coupé dans les inserts ; « Vastness » (Mixkit 292) constant tout du long | `essais/demarrage/son.py` ; journal 15/11 01:15 (h : « un petit V avec un bel effet sonore ») |
| **Voix** | Gemini TTS Kore « conteur », débit naturel (pas de ralenti), voix d'abord puis film calé ; phrase d'envoi en prise séparée | PREPRODUCTION, intro |
| **Durée** | 29,0 s | statut.json |
| **Créneau** | 21:28Z IG (16:28 à New York, samedi), **6e Reel IG de la journée** ; posé « à la place du suivant » par h | statut.json, journal 14/11 21:00 |
| **Légende** | explicative en 5 lignes (situation 🦝 / l'ordre des pinces / pourquoi : hydrogène, étincelle, « manuals warn » / Dad's trick + « check your manual ») + « Did you know this? Yes or no 👇 » + « Source: owner's manuals » + 5 hashtags ; même question en commentaire | `episodes/en_ep44_jumpstart/publication.json` |
| Validation | h a vu le film entier : « ok go test! » | statut.json |

Ce que h a dit aimer dans la pince (15/11 01:09, en refusant deux copies) : « éducatif, un petit V avec un bel effet sonore,
montage, production ». Leçon du même soir : situation **vécue**, mécanisme **visible** (pas d'étiquettes), **un lieu et une action
continue**, un personnage qui **veut** quelque chose.

## 2. Le « début de recette » après la pince (15/11), et ce qu'il a donné
1. **Fiche rétention 8 points** (15/11 00:15, PR #206) : croyance écrite, enjeu à 0 s, solution ≥ 70 %, partage ≤ 2 s. Les deux
   premiers films faits avec (pédale coincée, bouchon de radiateur) ont été **refusés par h** : la fiche ne mesurait pas ce qui
   faisait la pince (journal 15/11 01:10-01:15).
2. **Version « simple »** (garage, 15/11 12:59) : « simple, qu'on comprend direct » ; pas de titre fixe en haut, sous-titres parlés
   gros pendant l'accroche ; un seul plan. → 96 k.
3. **Filtre des succès** (15/11 18:40, n = 3) : **geste de tous + blocage ou dégât immédiat + geste utile** ; h : « il faut quelque
   chose dont tout le monde peut se servir », « le critère danger est plutôt urgence ». Sujets choisis par h sur carte. → eau chaude
   pare-brise 11,2 k, pédale dure 15,5 k, essuie-glaces 11,8 k.
4. Remplacé le 16/11 01:55 par le règlement de 14 règles (PR #247), puis A7-A9 le 16/11 : c'est là que la série s'arrête.

## 3. Ce qui sépare vraiment (et ce qui ne sépare pas)
**La forme seule ne suffit pas.** La structure exacte de la pince (question, « right? », « But », manuel, « Dad's trick »,
envoi) a été refaite au moins 5 fois sans succès : portière gelée 3,7 k, écrous 3,8 k, pneu qui éclate 4,1 k, bouchon de
radiateur 2,5 k, et la recette du 17/11 qui la reprenait. À l'inverse, deux gagnants n'ont pas la forme pince (clé morte :
solution dès la phrase 2 ; pare-brise : pas de « Dad's trick »). Confiance élevée que la forme seule ne suffit pas.

**Le type de sujet sépare, à l'intérieur même de la période** (mon codage après coup, n = 12, confiance moyenne) : les 6 gagnants
sont une situation que le spectateur va vivre **cette semaine** (matin froid, givre, pile de clé morte, batterie à plat), où
**son réflexe est le mauvais geste**, avec une conséquence **immédiate** et physique ou chère. Les perdants de la même période
sont rares dans la vie (descente longue, volant bloqué, pneu à plat, enlisé) ou sans conséquence immédiate (âge des pneus). Une
exception : la portière gelée (sujet de cette famille, 3,7 k), dont h a jugé la réalisation ratée sur 5 versions.

**Partages : le geste de tous les jours fait les gros partages.** Clé morte 15,2 ‰, garage 7,3 ‰, pince 3,3 ‰, second frein 2,8 ‰ ;
pare-brise, pédale, essuie-glaces ≤ 0,5 ‰ (ils ont percé par la vue, pas par l'envoi).

**Ce qui n'explique pas :**
- le rythme : le 14/11 et le 15/11, six Reels IG sortaient par jour ; la contrainte « 1 par jour, rien à ± 5 h » du gabarit second
  frein ne vient pas de la période pince ;
- l'heure : les gagnants sortent de 01:48Z à 21:28Z ;
- l'effet d'entraînement (le compte porté par la pince) : possible, mais les perdants des mêmes 36 h restent à 2-4 k. Confiance
  faible, non séparable avec nos données.

## 4. Ce qui a dérivé depuis, et en quoi la pince diffère du gabarit second frein
| Poste | Pince (14/11) | Aujourd'hui (règles en vigueur) | Gabarit second frein (test en cours) |
|---|---|---|---|
| Sujet | réflexe de la semaine qui est le mauvais geste, danger immédiat | portes du moteur à sujets (universel, surprise, 2 s) | fonction cachée d'un objet ou décision de trajet ; urgence possiblement rare (pédale au plancher) ; demande prouvée au million exigée |
| Ouverture | **question sur un souvenir** + question écrite de 4 mots à l'écran | règle des 2 s, problème montré | **problème en cours** (« Your brake pedal just went to the floor. »), sans question écrite |
| Croyance | **celle du spectateur**, jouée comme sa checklist, « right? » + « ✓? » | « je » (narratrice), puis T1-T7 | « Most people think… » |
| Réponse | « Dad's trick » à 74 % | papa ponctuel (critique 17/11) | geste à l'impératif à 71 %, sans papa |
| Image | scène faite main, un lieu neuf, patte du raton, visage du raton 2 s, patte de papa | sans mascotte (patterns 17/11), moteur réalisateur | sans mascotte, **moteur réalisateur** (`objet.js`) |
| Son | son réel à 0,00 s + un moment sonore conçu, Vastness constant | 2-3 sons nets, Vastness ≈ −20 dB sous la voix | roulement + 3 sons nets au mix du second frein |
| Voix | Kore conteur, débit naturel | Kore, styles variés | Kore conteur **ralentie à 0,92** puis ×1,05-1,07 |
| Envoi | dit en vidéo (« someone with jumper cables ») | retiré (envoi subtil 17/11 16:31) | dit en vidéo (rétabli) |
| Légende | explicative + « Did you know this? Yes or no 👇 » + « Source: owner's manuals » | moule second frein | 😶 / manuels / « check your manual » / envoi 🚗 |
| Rythme | 6 Reels par jour | 3 par jour au plus | 1 par jour, rien à ± 5 h |

Le gabarit second frein reprend déjà de la période pince : 6 phrases, ≈ 29 s, « But », manuel dit, envoi dit, nuit. Il en
diffère sur trois points qui comptent : **l'ouverture** (problème en cours au lieu de la question sur un souvenir + texte écrit),
**la croyance** (« most people » au lieu de la checklist du spectateur avec « right? »), et **le sujet** (urgence rare ou décision
au lieu du réflexe de la semaine). Plus le montage : moteur réalisateur au lieu d'une scène faite main.

## 5. Échantillons proposés « comme la pince » (à valider par h avant toute production)
Méthode figée pour ces échantillons : celle du § 1, poste par poste (sujet au filtre des succès, script au moule de la pince,
scène faite main avec un lieu neuf, patte de papa à la réponse seulement, son réel à 0,00 s + un moment sonore, Kore débit naturel,
envoi dit, légende au moule de la pince). Seule exception : rien d'enfantin (critique de h du 17/11), le visage du raton est
remplacé par un plan d'objet.

| # | Sujet | Réflexe qui est le mauvais geste | Danger immédiat, montré | Geste (Dad's trick) | Source primaire | Pronostic Claude P(> 10 k) |
|---|---|---|---|---|---|---|
| 1 | **Lave-glace à l'eau en hiver** | remplir le réservoir à l'eau du robinet | à 60 mph le jet gèle sur le pare-brise froid : écran blanc d'un coup | lave-glace antigel seulement quand il fait froid | Mazda CX-50 2026 « Replenishing Windshield Washer Fluid » : « use only washer fluid in cold weather to prevent it from freezing » ; sous 4 °C sans antigel « could cause impaired windshield vision and result in an accident » | ≈ 25 % |
| 2 | **Frein à main serré par nuit de gel** (pitch déjà écrit le 17/11) | serrer le frein à main comme toujours | la neige fondue soude les freins arrière la nuit : le matin la voiture ne roule plus | P + cale derrière la roue, frein desserré (terrain plat) | Mazda : « Do not use the parking brake in freezing weather » ; Hyundai | ≈ 20 % (demande faible : 42 k ailleurs) |
| 3 | **Laisser tourner le moteur pendant qu'on pelle, quelqu'un dedans** (frère du garage à 96 k) | balayer le pot ou entrouvrir la vitre | le monoxyde monte dans l'habitacle tant que la neige entoure le pot | dégager le pot jusqu'au sol | Griffin et al. 2004 (BMC Emerg Med), NWS, pitch `pitchs/2026-11-16_pot_neige.md` ; h l'avait passé le 17/11 01:35 (« pas le pot d'échappement ») | ≈ 25 % |
| 4 | **Démarrer aux câbles une batterie gelée** (frère de la pince) | brancher les câbles comme d'habitude | une batterie gelée peut exploser au branchement | ne pas brancher, la laisser dégeler | Hyundai Elantra (CN7) 2025 « Jump starting » : « Do not attempt to jump start your vehicle if your battery is frozen » | ≈ 15 % (situation rare, risque de redite) |

Écartés : manteau gonflant dans le siège auto (doublon ép. 23), pression lue sur le pneu (doublon ép. 36), déclic de la pompe
(doublon ép. 38). Tous les faits seront relus à la source le jour de la voix (règle A5).

**Avec le test du gabarit en cours** (Reel 2 sur 5) : un échantillon pince publié dans les 5 h d'un Reel du gabarit casserait sa
règle de rythme. Proposé : un échantillon par jour, le soir (≥ 5 h après le Reel du gabarit de 13:40Z), chacun sur le « publie »
de h. Verdict d'avance : sur 3 échantillons, ≥ 1 au-dessus de 10 k à H+24 = la méthode pince reste vivante ; 0 sur 3 = la période
pince tenait au moment (compte neuf, premiers froids), pas à la méthode. 3 essais ne départagent pas plus finement (confiance
faible sur n'importe quel verdict à n = 3).
