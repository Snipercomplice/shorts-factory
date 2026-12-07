# La recette des Reels, en une seule chaîne (EN TEST depuis le 21/11/2026 20:06 Bruxelles, h : « ok , go test comme ca » ; révisée le 28/11/2026)

Demande de h (21/11 20:03 Bruxelles) : « tu peux pas tout allier pour en faire justement une recette et pas des ingrédients séparés ? »
Elle remplace la recette du 17/11 (`archive/recette_2026-11-17.md` : R1-R5, T1-T7, gabarit du pitch, annexes chiffrées), résumée dans `en_vigueur.json`. Une règle nouvelle entre dans une étape ou n'entre pas.

**Révision du 28/11** (h 13:06 Bruxelles : « Je te fais confiance pour concocter la meilleure recette , et applique tes vvérifications sur le prochain reel , pour vérifier. » ; 13:07 : « il faut aussi le triple hook , les relances , jouer avec le cereau du spectateur »). La chaîne et la phrase qui tient tout restent. Le contenu des étapes suit maintenant le recalcul du 27/11 sur nos chiffres bruts (`../recherche/2026-11-27_bon_sujet_recit_montage.md`) ; le triple hook entre à l'étape 2, le pari du spectateur à l'étape 3, la relance à l'étape 4 ; la ligne « Mesure » devient une suite de vérifications écrites sur chaque Reel. Le niveau de preuve de chaque ajout est donné plus bas : la plupart sont faibles, et c'est le prochain lot de Reels qui tranche.

## Méta-audit du 6/12 : ce qui trie et ce qui ne trie pas (h a collé l'audit le 6/12 19:59 Bruxelles)
Recalcul de 24 trouvailles sur `../mesures/stats_reels.csv` (relevé du 6/12 17:00 UTC) ; repères refaisables par `python3 tools/double_lecture.py --verif`. Ce qui tient décrit la diffusion ; ce qui est contredit ou non prouvé décrit la fabrication. Conséquences dans cette recette :
- **Juger sur deux lectures écrites** : Instagram à H+1,5 (seuil 2 000 vues : 1 percée sur 41 en dessous, AUC 0,89) et Facebook à H+12 puis H+24. Un Reel n'est raté que s'il rate les deux plateformes. Voir « Les vérifications ».
- **Les avis de forme ne bloquent plus une sortie** : verdicts « au niveau » (R02, R24), lisibilité à l'aveugle (R25), avis à chaud. Ils se notent et servent au film suivant. **Exception choisie par h (6/12 20:20, carte) : la barre câbles-pince reste bloquante** (R29). Restent bloquants : voix Kore enregistrée, sons Mixkit (licence lue), source primaire vérifiée, défauts techniques mesurables.
- **Sortie entre 14 h et 20 h Bruxelles par défaut**, heure notée (R28).
- **Sortent des obligations** : la saison comme argument de tri (« 7 sur 14 en hiver » : depuis le 28/11, sujets d'hiver 1 sur 6), la règle des 4 000 vues à H+3 comme règle de décision (indicateur seulement), la durée 40-60 s. Restent des outils : triple hook, pari, relance, règles de l'oreille.
- **Traits codés au pitch, avant la sortie** (R27, `tools/codage_prealable.py`) : gros plan, lumière, geste ordinaire, mouvement 0-3 s ; bilan de Fisher au 20e Reel codé.
- **Test de durée** préparé, lancé seulement sur le go de h : `../recherche/2026-12-06_test_duree_5_contre_5.md`.

## Le défaut qu'elle corrige
La recette du 17/11 était une pile : R1-R5, T1-T7, envoi sans consigne, assemblage en 4 points, puis les six fonctions Kallaway. Chaque
couche est juste, mais on les coche une par une, et un film qui coche tout peut rester plat (frein à main et portes, 21/11).
Une recette est un ordre : chaque étape fabrique ce dont la suivante a besoin, et on ne passe pas à la suivante tant que
l'étape n'a pas réussi son test.

## La phrase qui tient tout
**Quelqu'un est en plein dans un problème de voiture qu'il croit savoir régler ; l'objet lui montre sous ses yeux qu'il se
trompe ; un geste règle tout ; on coupe.**
Tout le reste est une conséquence de cette phrase. Un Reel qu'on ne peut pas raconter avec elle n'est pas dans la recette.

**Chaque étape dit ce que le film doit faire au spectateur, jamais comment (h 21/11 20:05 : « le conducteur n'est pas obligé d'être à sa place, faut être flexible »).** Le lieu, le point de vue, la tournure, le nombre de plans se choisissent pour CE Reel. La pince se passe sous le capot, le garage dehors devant la porte, la buée au volant, la clé partie sur un parking d'aéroport : quatre lieux, la même chaîne.

## Écrire et monter pour l'oreille (h 6/12/2026, « à intégrer »)
Demande de h (6/12 16:17-16:19 Bruxelles) : « c'est les phrases, ça fait trop IA », « la manière de tourner l'histoire c'est tout un art », « comment ils ont orienté leur editing face au script ». Appui : `../recherche/2026-12-06_recit_phrases_montage.md` (65 Reels d'autres comptes transcrits, nos 72 scripts, 6 viraux alignés phrase par image). Ces sept règles (complétées le 7/12 par les skills d'écriture content-skills : liste noire, vécu, fin, profil de voix) s'appliquent ensemble à toutes les étapes ; elles remplacent « l'explication tient en une image et une phrase, 20 % de la durée au plus » et « pas de source à l'écran ».

| # | Règle | Test avant la voix |
|---|---|---|
| 1 | Écrire comme on parle : phrases complètes, reliées par so, but, because, now | `python3 tools/style_script.py episodes/<id>` : repères ≤ 10 % de phrases de 3 mots ou moins, écart-type des longueurs ≥ 4 mots (repères, pas verrous) ; signaux à relire : phrase de plus de 25 mots (chez les autres : 6 ratées sur 27, 3 virales sur 29), « and then », mot savant ou mot d'IA (« utilize », « crucial »…), d'après dumbify, storytelling et anti-ai-writing (7/12) |
| 2 | Une chaîne de causes : chaque phrase est la conséquence ou le contre-coup de la précédente | « donc » ou « mais » se met devant chaque phrase sans changer le sens (relecture) |
| 3 | Aucun tic recopié d'un Reel à l'autre | `tools/style_script.py --strict` : 0 tic de la liste noire (« …, right? », « anyone would », « Same X. », « X. And X. », adjectifs en trois, « here's the thing », « it's not X, it's Y », récapitulatif en trois temps) ; le parallélisme négatif sous ses autres formes (« aren't X, they're Y », « everyone does X… but ») est signalé sans bloquer : il reste si Y est concret (h 7/12) |
| 4 | Du concret : une source nommée (marque, manuel), un chiffre converti en objet de la maison, une analogie du quotidien, gardée seulement si elle est exacte, plus courte que l'explication littérale et normale à dire à voix haute (test d'anti-ai-writing ; sinon on dit la chose littéralement) ; quand le récit est en « je », au moins un détail **vécu** (un moment daté, un endroit, ce qu'on a vu : « Dropped it last week. It rolled under my seat. »), le dernier barreau de l'échelle vague → précis → concret → vécu du skill anti-ai-writing (h 7/12) | les trois sont dans le script ; un « je » sans détail vécu se réécrit au « you » |
| 5 | Le dispositif construit le récit (cascade de réflexes qui échouent ; mythe, on ouvre, la peur, ce qui se passe vraiment ; toi contre ton ami mesuré ; un être vulnérable et une conséquence ; contre-pied sourcé) : virages annoncés à voix haute, mécanisme raconté en événements, une phrase d'évaluation (ce que ça change pour quelqu'un) | le Reel se résume en « d'abord… mais… alors… » et la réponse arrive dans le dernier tiers |
| 6 | Le montage se découpe sur le script : une phrase, une image de ce qu'elle nomme ; étiquettes de chapitre sur les panneaux parlés ; la source à l'écran quand la voix la cite | tableau phrase → image écrit avant de dessiner ; aucune image ne tient plus de deux phrases |
| 7 | Durée : celle que l'histoire demande (le « 40 à 60 s » n'est plus une règle, méta-audit 6/12 : aucun de nos Reels au-delà de 45 s, 32-45 s : 1 percée sur 8 ; test 5 contre 5 en attente du go de h) ; fin = une consigne concrète, puis une phrase qui retourne l'ouverture ou une phrase coupée qui reboucle ; plus de récapitulatif en trois temps (« Pipe first, then engine, then kids. »), qui fait IA (h 7/12 : « ça fait IA donc le skill a raison » ; chez les autres, 6 ratées sur 27 contre 3 virales sur 29) | nombre de mots noté (`tools/style_script.py`), repère et non verrou |

Avant d'écrire, et à côté du jet : `editorial/voix_humaine.md`, profil de voix tiré des 65 Reels d'autres comptes (prompt voice-dna du dépôt content-skills, h 7/12 « applique tout ça ») : scène au présent et au « you », verbes physiques, virage annoncé une fois, anti-voix chiffrée (`python3 tools/voix_humaine.py episodes/<id>`). On y prend une façon de parler, jamais une tournure.

Voix : `"style"` = un créateur sûr de lui qui parle à un ami, environ 3,2 mots par seconde, appuis sur les mots forts, arrêts nets ; plus de « friendly explainer… never dramatic » (la confiance perçue est le levier de voix le mieux établi, Van Zant et Berger 2019). Le choix entre Kore créatrice et Puck attend l'écoute de h (prises dans `/mnt/project-files/voix_test_ton_2026-12-06/`).

Mesure : sur les 3 prochains Reels, h n'entend plus « IA » avant la sortie, et au moins un dépasse 2 800 vues Instagram à H+2 (médiane des 10 derniers : 2 010). Sinon, le style n'était pas le frein principal : retour au choix du sujet.

## Les six étapes, dans l'ordre
| # | On fabrique | Le test, un seul | Raté = | Ce que l'étape donne à la suivante |
|---|---|---|---|---|
| 1 | **Le sujet** : un truc que fait la voiture et que le conducteur ignore, avec une source primaire et trois réponses écrites. **Qui** vit cette situation cette semaine (saison, météo du public, part des conducteurs) ; **ce qu'il perd** s'il l'ignore (corps, panne sur place, argent) ; **à qui** il l'enverrait, avec la phrase qu'il écrirait | « Est-ce que je montrerais mon téléphone à quelqu'un pour ça ? » La réponse doit étonner même si l'objet est connu | le sujet se note, il ne meurt pas d'office : **fort** (oui net) ou **moyen** (oui tiède). Faux, sans source ou sans enjeu : tué. Hors saison : rangé avec la date où il revient. Un sujet moyen passe si l'on sait déjà comment le raconter (voir ci-dessous) | la phrase « regarde, ta voiture fait ça », la note fort / moyen, la phrase d'envoi (elle ne se dit jamais dans le film) |
| 2 | **Le moment, ouvert en trois fonctions (triple hook)** : la seconde où le problème arrive, vue de là où on le vit le mieux (au volant, sous le capot, dehors, à la pompe, sur le siège passager). **Contexte** : à 0 s, l'objet en cause en gros plan dans un vrai lieu, le problème déjà en cours, compris son coupé. **Raison de rester** : la première phrase en donne une, prise dans la famille qui sert ce Reel (douleur reconnue, preuve ou chiffre, bénéfice, surprise). **Contre-pied** : avant 5 s, l'image ou la phrase contredit ce que le spectateur attend, et la question s'ouvre | L'image d'ouverture et les deux premières phrases, lues seules : on sait de quoi il s'agit, on a une raison de rester, quelque chose vient d'être contredit, et la réponse reste cachée. Relecture (viral-hooks, 7/12) : on nomme le défaut s'il y en a un, en citant les mots fautifs (retard : le sujet arrive trop tard ; confusion : il faut relire ; « pas pour moi » : le spectateur ne s'y voit pas ; aucun écart : rien n'est contredit) ; on barre la première phrase, et si le film tient sans elle, elle était de trop | on change de moment, de point de vue ou de famille, pas de sujet | l'image d'ouverture et la question que le spectateur se pose |
| 3 | **La croyance, qui est le pari du spectateur** : ce que la narratrice a fait pendant des années, dit en « je ». Le spectateur aurait fait pareil : il parie avec elle avant la preuve, sans qu'on le lui demande | Le spectateur se dit « moi aussi » ; personne ne lui prête une faute. Au pitch, la question est posée à h sans la réponse et h écrit son pari : s'il trouve du premier coup, on tourne l'angle | le spectateur dit « je sais » et rien ne bascule : retour à 1 (sujet connu = tourner, voir ci-dessous) | la supposition que la preuve va démentir (la fausse solution se joue à l'image quand elle se dessine bien) |
| 4 | **La preuve** : on entre dans l'objet, il change d'état au moins deux fois (la fausse solution échoue, le vrai mécanisme apparaît). Aucune phrase ne donne la réponse avant le geste. **Relance** entre 40 et 55 % de la durée : un événement qui monte l'enjeu ou promet que la suite vaut plus, porté par l'image, ou par une phrase quand l'image ne peut pas le dire | Son coupé, chaque tranche de 5 s se décrit par un verbe (monte, gèle, serre, lâche), et l'enjeu à mi-film est plus haut qu'à 5 s | on redessine la preuve, on n'ajoute pas de texte | le geste devient évident |
| 5 | **Le geste et son résultat** : un seul geste, le résultat se voit tout de suite, puis coupe en moins de 1,5 s. La première et la dernière phrase s'écrivent avant le milieu (storytelling, 7/12) ; la dernière est affirmative, sans conditionnel inutile, citable telle quelle : entendue seule, on l'enverrait | La question de l'étape 2 se ferme ici et pas avant | on raccourcit ce qui précède | la dernière image |
| 6 | **La peau** : la voix (une amie ; repère 65-80 mots, 27-30 s, à ajuster au Reel), le décor (le lieu de l'étape 2, dessiné au niveau de nos Reels qui ont percé), la lumière (la scène est éclairée par l'objet ou par sa source, le reste dans l'ombre), le montage (on change de cadre librement dans le même espace, sur un mouvement ; un changement de lieu au plus), le son (une ambiance, 2-3 sons nets, rien de vide à voir ni à entendre), l'orange sur le seul objet clé, 2 textes à l'écran au plus, aucun titre écrit à 0 s | Planche côte à côte avec deux ou trois gagnants de formes différentes (pince, garage, volant v2, clé morte, buée), choisis parce qu'ils ressemblent à CE Reel : il tient à côté d'eux, sans les copier | on redessine avant de montrer | le film |

**Sujet et récit se compensent (h 21/11 23:54) : « tant que c'est bien amené, bien raconté, les gens regardent ; le sujet est important, mais plus le sujet est moyen, plus la manière de le raconter compte ; un bon sujet bien raconté, bien dessiné, perce avec plus de chance que les autres. »** Conséquence : la note de l'étape 1 règle l'exigence des étapes 2 à 6. Sujet fort : la chaîne suffit. Sujet moyen : le pitch doit montrer en plus ce qui le rendra bien raconté (le moment, la croyance, la preuve dessinée), et le film ne sort que si les tests 2 à 6 passent sans réserve. Le pronostic se dit avec la note.

Ce qui ne se dit jamais, à aucune étape : envoyer, partager, commenter. L'envie d'envoyer vient de l'étape 1.

**Du « je sais » au « je savais, mais pas comme ça » (h 25/11, sur le voyant bleu) : « Le sujet des phares est connu, il fallait l'amener de cette manière : tout le monde sait que… mais est-ce que tu savais que seulement 18 % » ; « en fait il faut toujours tourner la chose pour qu'un "je sais" passe à un "putain, je savais, mais pas comme ça" » ; « faut tourner le réel à notre avantage ! Si Inception n'avait pas été bien scénarisé, bien filmé, ce serait une histoire que personne n'écouterait ».** Conséquence : un sujet connu n'est pas tué d'office. On reconnaît d'abord ce que le spectateur sait (une phrase, sans faire comme s'il l'ignorait), puis on amène tôt l'angle qu'il ne connaît pas (un chiffre, une conséquence, une mesure). Pitch : écrire le « je sais » attendu et la phrase qui le fait basculer. Fiche editorial/procedes/connu-puis-chiffre.json.

## Où sont passés les ingrédients
| Ingrédient d'avant | Étape qui le contient |
|---|---|
| « c'est fou », « tiens, je dois voir ça », R1 (un adulte se tromperait), source primaire | 1 |
| règle des 2 secondes, une main ou un geste en cours à 0,3 s quand ça sert, un lieu réel plutôt qu'un schéma sur fond vide (assemblage 1-2) | 2 |
| R3 croyance en « je », réplique citable, narratrice amie | 3 |
| T1-T3 objet qui change d'état, jauge, coupe ; « chaque phrase change la situation » ; relance | 4 (depuis le 28/11, la relance est un événement de mi-film qui monte l'enjeu, en plus des deux changements d'état) |
| R4 geste dit simplement, T4 résultat puis fin courte, « fin qui paie puis coupe », creux puis pic | 5 |
| R5 animation pour adultes, sons nets, orange sur l'objet, 2 textes, voyants dessinés comme les vrais, « attente tenue » | 6 et la question ouverte de 2 à 5 |

Les six fonctions Kallaway ne sont plus une liste à part : « attente tenue » est la question ouverte de l'étape 2 à l'étape 5,
« chaque phrase change la situation » est le test de l'étape 4, « relancer avant que l'attention se vide » est la relance de
l'étape 4, « fin qui paie » est l'étape 5. Son triple hook (contexte, lean, snapback) est l'ouverture de l'étape 2, lu en trois
fonctions et jamais en tournures (h 19/11 : « il n'y a pas que cette tournure de phrase, il y en a des milliers »). Le reste
(structure annoncée, mot à commenter) vaut pour ses vidéos de 2 minutes face caméra et sort.

## Cinq gagnants, cinq formes, la même chaîne (h 21/11 22:37 : « la buée a percé mais c'est pas une bible »)
Aucun Reel ne sert d'étalon. On compare à plusieurs gagnants parce qu'ils ne se ressemblent pas : ce qu'ils ont en commun est la chaîne, tout le reste est libre.
| Reel (vues IG au 21/11) | Lieu et point de vue | Ce que le spectateur vit | Ce qui change d'état |
|---|---|---|---|
| Pince (157 k) | sous le capot, de nuit, gros plan sur la batterie | « je l'aurais branchée là aussi » | l'étincelle, puis la pince posée ailleurs |
| Garage (101 k) | dehors, devant la porte du garage | « je la laisse chauffer, comme tout le monde » | le gaz qui remplit, puis la voiture sortie |
| Volant bloqué v2 (78 k) | au volant, la clé qui ne tourne pas | « je force » | le verrou qui tient, puis qui lâche |
| Clé morte (63 k) | portière puis bouton de démarrage | « elle est morte, je suis coincée » | la voiture muette, puis qui démarre |
| Buée (49 k) | au volant, pare-brise qui se couvre | « je monte le chauffage et j'essuie » | la buée qui revient, puis qui part |

Chaque nouveau Reel se juge sur ce qu'il doit faire au spectateur, pas sur sa ressemblance avec l'un d'eux. Si une forme absente de ce tableau sert mieux le sujet, on la prend.

Le frein à main était un sujet moyen raconté sans rien de plus (étape 1 tiède, étapes 2 à 4 plates). La v1 des portes passait 1 à 5 et échouait à 6.

## Comment on s'en sert
- **Pitch** = étapes 1 et 2, plus la question du pari : les trois réponses du sujet, la phrase « regarde… », l'image d'ouverture dessinée, la première réplique, la question posée sans sa réponse. h écrit son pari, puis dit oui ou non.
- **Production** = étapes 3 à 6, sans retour vers h sauf si un test rate deux fois.
- **Mesure** : les vérifications ci-dessous, sur chaque Reel.

## Les vérifications, sur chaque Reel (h 28/11 : « applique tes vvérifications sur le prochain reel , pour vérifier »)
| Quand | Ce qui s'écrit | Repère tiré de nos chiffres | Ce que ça vérifie |
|---|---|---|---|
| Au pitch | les trois réponses du sujet, la note fort / moyen, le pari de h ; les traits codés (`tools/codage_prealable.py ajouter`) | aucun critère de sujet ou de forme n'est prouvé ; la saison ne trie pas (sujets d'hiver depuis le 28/11 : 1 sur 6) | au 20e Reel codé, `tools/codage_prealable.py bilan` dit si un trait compte |
| Avant la sortie | le pronostic de h et celui de Claude, une bande chacun (< 3 k, 3-10 k, > 10 k), dans `statut.json` | taux de base : 13 sur 53 au-dessus de 10 k (25 %) | que nos pronostics valent mieux que le taux de base |
| H+1,5 | **lecture 1** : vues Instagram (`python3 tools/double_lecture.py <id>`) | sous 2 000 : 1 percée sur 41 ; à partir de 2 000 : 10 sur 26 (AUC 0,89) | Instagram |
| H+3, H+6 | indicateurs seulement : vues IG à H+3, rapport H+6 / H+3 | 4 000 à H+3 : 9 sur 10 au-dessus, mais a manqué la bouteille (2 654 → 10 692) ; rapport sous 1,10 : 0 percée sur 36 | rien ne se décide là-dessus |
| H+12 puis H+24 | **lecture 2** : vues Facebook ; à H+12 le signal (3 000 ou plus = percée probable), à H+24 la décision | FB H+3 : AUC 0,52 (ne dit rien) ; H+12 : AUC 0,90 ; H+24 : AUC 0,98, seuil 3 000 : 3 percées sur 4 au-dessus, 0 raté sur 31 | Facebook, qui fait 88 % des abonnés depuis le 23/11 |
| H+24 | le verdict (au-dessus de 10 k ou non), part regardée, abandon à 3 s, partages pour 1 000 vues | médianes du compte : 55 % regardé, 32 % d'abandon, 1,0 partage ‰ | les étapes 2 à 5 (rétention) et l'étape 1 (partages) |

**Un Reel n'est raté que s'il rate les deux lectures** (IG < 2 000 à H+1,5 et FB < 3 000 à H+24) ; la percée se compte sur l'une ou l'autre plateforme (IG ≥ 10 000 à H+24, ou FB ≥ 10 000). Le Facebook se décide à H+24 et pas à H+12 : les phares d'en face avaient 807 vues FB à H+12, 25 042 à H+24, 87 007 au final ; un seuil à H+12 aurait jeté la meilleure percée FB du mois. Les deux lectures sont écrites dans CONTROLE.md ou au journal ; elles servent à classer un Reel raté, pas à annoncer une percée : sur les 42 Reels déjà sortis qui ont les deux lectures, 12 classés ratés et aucun n'a percé ; 30 « percée possible », 13 ont percé. Elles deviennent règle de décision si, sur les 10 prochains Reels, aucun Reel classé raté ne perce (`python3 tools/double_lecture.py --suivi`). Le critère de l'audit (« 9 verdicts justes sur 10 ») est révisé : la double lecture n'en fait que 25 sur 42 en rétrospectif, par construction. Limite : à peine 4 percées FB suivies 48 h, et les reprises très tardives (roues droites : FB 1 264 à H+48, 18 362 à H+190) échappent à toute lecture. La règle des 4 000 vues à H+3 (28/11) reste un indicateur : 7 justes sur 9 en prospectif, pas 9 sur 10.

**Verdict de la recette révisée** : sur 20 Reels ; au 3/12 : 1 sur 2 (vitre au gel 2 990 vues à H+24, câbles 23 857). 9 ou plus au-dessus de 10 k la confirment (au taux de base, cela arrive 5 fois sur 100). 5 ou moins : aucun gain montré. Entre les deux : indécis. Arrêt et révision si 1 ou moins sur les 10 premiers. La chaîne du 21/11 en est à 2 sur 7 (passager arrière, rétro dégivrage) ; son repère « 3 sur 8 » reste un point d'étape, sachant qu'au taux de base 3 sur 8 arrive une fois sur trois par hasard.

Confiance de Claude que la recette révisée dépasse 35 % de Reels au-dessus de 10 k sur ces 20 : 30 %. Ce qui la ferait monter : 3 des 5 prochains au-dessus de 10 k. Ce qui la ferait baisser : des Reels qui tiennent les repères de rétention (abandon sous 28 %, plus de 58 % regardé) et restent sous 5 k avec moins de 1 partage pour 1 000 vues, comme la vitre.

## Ce que la révision du 28/11 fait entrer, et sur quoi elle s'appuie
| Ce qui entre | Étape | Appui | Niveau de preuve |
|---|---|---|---|
| Les trois réponses du sujet ; la saison | 1 | saison CONTREDITE (méta-audit 6/12) : le « 7 sur 14 » venait d'un codage fait en connaissant les vues ; depuis le 28/11, sujets d'hiver 1 sur 6, autres 1 sur 3. Le froid reste un contexte, pas un filtre | aucun pour la saison |
| Gros plan de l'objet à 0 s, scène éclairée par l'objet | 2, 6 | codage à l'aveugle : gros plan 10 sur 27 contre 1 sur 17 ; mais à période égale (depuis le 14/11) p = 0,083 et 0,042 avant correction pour 20 traits : non prouvé ; recodé avant sortie (R27) | faible |
| Triple hook en trois fonctions | 2 | une seule source (Kallaway, sur son plus gros succès) ; chez nous, ni la question à 0-3 s ni le titre écrit à 0 s ne séparent les gagnants | faible |
| Pari du spectateur, implicite | 3 | Brod 2019 (N = 29) et Kang 2009 : prédire monte la curiosité ; chez nous, 7 Reels à pari explicite (âge des pneus, quiz des voyants, passager arrière, main à midi, 20 ou 30, voyant bleu, un seul rétro), 1 au-dessus de 10 k, part regardée médiane 49 % contre 55 % | faible |
| Réponse retenue jusqu'au geste, relance à mi-film | 4 | Berger 2023, Knight 2024 (textes et films longs) ; nos courbes perdent 20 à 34 points entre 3 et 10 s ; sur 37 de nos scripts, le nombre de mots de retournement ne suit ni les vues ni la part regardée (comptage grossier, la relance par l'image n'y est pas) | faible |
| Dernière phrase en certitude | 5 | Berger 2023 : la certitude fait partager, l'incertitude fait rester | faible |
| Un changement de lieu au plus | 6 | nombre de lieux contre part regardée : rho −0,34 sur 46 Reels | faible à moyen |

**Ce qui sort des obligations** (aucun de ces traits ne sépare nos Reels au codage à l'aveugle) : la main à 0,3 s, la fausse solution jouée à l'image, la question au spectateur à 0-3 s, le danger montré à 0 s, le lieu unique strict, le pari explicite avec compte à rebours. Chacun reste permis quand il sert ce Reel.

**La limite à garder en tête** : le triple hook, le pari et la relance agissent sur la rétention, et la part regardée à H+3 prédit peu les vues finales (rho 0,30, contre 0,86 pour les vues à H+3). La vitre au gel a tenu 60 % regardé et 25 % d'abandon pour 2 971 vues et 1 partage. L'étape 1 pèse plus que les cinq autres.

## Essai en cours : la seconde révélation (h 21/11 22:59 Bruxelles, « ok on peut test », sur un Reel)
Tirée du Reel @voiture.expliquee « lignes de la vitre arrière » (`../recherche/reel_Df9ogvMIPba/analyse.md`). Elle n'ajoute pas d'étape, elle durcit trois tests :
- **Étape 1** : l'objet porte deux « c'est fou », et le second, plus rare, se vérifie sur sa propre voiture dans les secondes qui suivent.
- **Étapes 2 à 5** : le second est promis tôt (avant 5 s) et payé tard, après le geste ou avec lui ; c'est lui qui tient l'attente.
- **Étape 6** : la durée suit les deux faits (40-55 s attendus) au lieu du repère 27-30 s.
Sujet élargi (h 21/11 23:00 : « pense large, pas uniquement conseil mécanique, la voiture c'est vaste ») : tout ce que la voiture cache de croustillant (fabrication, loi, physique, histoire d'un objet du quotidien), pas seulement un réflexe faux à corriger.
Mesure : ce Reel seul, à H+24, partages pour 1 000 vues contre la médiane (~1 ‰) ; il compte dans les 8 de la recette.

## Essai en cours : la série (h 22/11 01:22 Bruxelles, « Vas-y on peut ! », sur 8 Reels)
Tiré du Reel @nategaffney « 179k follows from ONE reel » (`../recherche/reel_DfgEoDshRhQ/analyse.md`). Problème visé :
1 abonné pour ~3 100 vues chez nous, alors que le niveau de départ d'un Reel dépend du compte. Fonction : donner au
spectateur une raison de revenir. Lecture de sa légende (h 01:24 « tu es sûr que c'est ça qu'il veut dire ? ») : une
série fait trois choses, un contenant fixe, dire ce qu'on y gagne, donner envie du prochain épisode ; on s'abonne pour
la suite, pas pour un Reel. Étapes 1 à 5 inchangées, sauf la dernière phrase.
- **Contenant** (h 22/11 12:17 : « un gros titre au-dessus c'est juste horrible ; une petite apparition avec notre
  logo qui repart vite ») : le logo UH (le capot s'ouvre) et « #N » apparaissent en haut à gauche après les 2 premières
  secondes (2,2 s par défaut), 1,6 s, puis repartent ; ils reviennent sur les 2 dernières secondes, avec l'annonce de
  la suite. Rien de fixe sur le film. Couverture : « WHAT YOUR CAR HIDES #N » en petit en bas (nom choisi par h
  22/11 01:24), là où la grille du profil montre une série. Posé par `tools/repere_serie.mjs` (`publication.json` →
  `"serie"`).
- **La suite** : la dernière phrase nomme concrètement l'objet du prochain épisode (une image, pas un titre : « next:
  the seat that decides if your airbag fires »). Seulement un sujet déjà accepté par h et en production : la promesse
  doit être tenue. Écrit dans `"serie" → "suite"`.
- **Pas de consigne** : ni « abonne-toi », ni « commente », ni « envoie » ; l'envie vient de la suite promise.
- **Mesure** : abonnés pour 1 000 vues, `python3 tools/conversion_abonnes.py` : les 8 Reels de la série contre les 8
  précédents (par jour pour le compte entier ; par Reel si l'API Instagram donne `follows`).
  Confirme : taux au moins doublé à vues comparables. Réfute : aucune hausse. Confiance de Claude : 35 %.

## Règles hors écriture, inchangées
Source primaire lue avant production ; droits (Mixkit, pas de CC BY) ; **depuis le 3/12 18:55 : aucun film sans voix enregistrée (Kore) ni avec des sons de synthèse maison (h 18:54, pot supprimé) ; seul un fil qui a la clé et Mixkit produit** ; **barre minimale (h 3/12 19:12), BLOQUANTE (maintenue par h le 6/12 20:20 malgré le méta-audit, R29)** : avant chaque sortie, comparaison côte à côte aux câbles (en_ep107_jumpwait) et à la pince (en_ep44_jumpstart) sur l'image, le son et le rythme ; CONTROLE.md porte la ligne « Barre câbles-pince : au niveau » (ou « en dessous », qui bloque) ; `tools/verrou_regles.py` refuse l'export sans elle. Rappel de l'audit : la bouteille, jugée sous ce niveau, a fait 65 294 vues FB ; **créneau par défaut 14-20 h Bruxelles, heure notée** (R28 ; Facebook : 5 percées sur 25 dans ce créneau, 0 sur 36 hors créneau, créneau choisi après coup : à vérifier sur 10 sorties dans le créneau et 10 hors créneau) ; à la reprise, un film qui passe le verrou, le contrôle du son et le test d'image à l'aveugle sort sans être montré à h (h 3/12 18:31 : « Oui, publie seul », qui lève la règle du 21/11) ; une sortie par heure au plus pendant la phase de test des formes (h 3/12 18:35), sujets choisis par Claude sur les critères de h (h 3/12 17:58) ; avant : 4 par jour (15:38, `recherche/2026-12-03_rythme_et_taux.md`) ; jamais juger avant H+24 ; pronostic de h avant publication.
