# La recette des Reels, V2 (validée par h le 8/12/2026 à 23:17 Bruxelles : « ok design », V2 sur films Canvas)

Elle remplace la recette en une chaîne du 21/11, révisée le 28/11 (`archive/recette_2026-11-21.md`). Elle vient du cahier de refonte de h du 8/12. Chaque décision, son niveau de preuve, ce que disent nos mesures et le résultat qui la ferait retirer sont dans `../docs/refonte_2026-12-08.md`. La chaîne de six étapes reste. Changent : le personnage, l'ouverture, le son, la fin, la durée et les tests.

> **Le verrou.** Les règles R01 à R31 (`regles_film.json`) sont appliquées par `tools/verrou_regles.py` à deux moments. **Avant l'encodage** (`tools/export.sh`) : les lignes de `CONTROLE.md`, les secondes déclarées dans `timeline.json`, la musique, le script et ses sources, la vidéo et le mix, les verdicts d'un fil séparé sur la voix et les images clés. **Avant la sortie** (les outils de publication) : les trois feux verts datés, le verdict du film par un fil séparé, le reçu de l'export, la série, le créneau, une sortie par jour. Passer outre demande les mots de h, la date et l'heure, et se compte dans `mesures/passages_outre.csv`. Huit règles restent des déclarations que le code ne juge pas : la liste et les autres limites sont en tête de `tools/verrou_regles.py`. Un film dont le pitch a été accepté avant le 8/12 à 23:17 ne passe ce verrou qu'une fois remis à la V2.

## La phrase directrice
**Un copain curieux, qui a fait la même erreur hier, te montre en 30 secondes pourquoi ta voiture fait ça, te fait deviner avant de te le prouver, et te donne une raison de revenir demain.**

C'est une série : un personnage, un rendez-vous, une promesse tenue à chaque fois.

## La phrase qui tient tout
**Un copain curieux vit un problème de voiture qui lui coûte quelque chose, il parie sur la mauvaise cause comme toi, l'objet lui montre sous ses yeux qu'il se trompe, il te fait deviner avant de te prouver, un geste simple règle le problème, et il te laisse une question pour demain.**

Chaque Reel se raconte en « d'abord, mais, alors » et en « il voulait, il a cru, il a découvert, il va ». Un Reel qui ne se raconte pas ainsi a un sujet pas prêt ou un mauvais angle.

**Chaque étape dit ce que le film doit faire au spectateur, jamais comment** (h 21/11 20:05 : « le conducteur n'est pas obligé d'être à sa place, faut être flexible »). Le lieu, le point de vue, la tournure et le nombre de plans se choisissent pour CE Reel.

## Le personnage : le raton
- **Il vit le problème.** Il a fait l'erreur, il en paie le prix à l'image (argent, temps, panne, honte douce), il teste, il se trompe une fois, puis il comprend. Son erreur fait la tension et rend le spectateur complice.
- **Il regarde le spectateur** quand il pose la question de prédiction et quand il livre le payoff. Il parle en « je » et en « you ».
- **Chaleureux dans le ton, compétent dans la démonstration.** Une seule blague au plus, liée au mécanisme, ton adulte (h 6/12 02:12 : « faut être subtil »).
- **Continuité.** Même voix, même apparence, même lieu de départ, même structure d'un Reel à l'autre. Il se dessine avec `tools/univers_canvas.js` (`raccoon()`, regard par `lookX` et `lookY`).
- **Voix.** Kore, prise enregistrée (`tools/voix_gemini.py`), sauf décision de h après écoute comparative. Kore est une voix de synthèse : elle se dirige phrase par phrase pour ne jamais sonner monocorde. `"style"` : un copain sûr de lui qui parle à un ami, environ 150 à 160 mots par minute hors pauses, appuis sur les mots forts, arrêts nets. Jamais de voix aiguë, jamais de ton de professeur.
- **Ton.** « I used to think… », « I made this mistake too », « Here's the trick I wish someone told me ». Jamais « You're doing it wrong », « Most people are too lazy to… », « If you don't do this, you'll regret it ».

## Les six étapes, dans l'ordre
| # | On fabrique | Le test | Raté = | Qui rend le test |
|---|---|---|---|---|
| 1 | **Le sujet et l'enjeu** : un truc que fait la voiture et que le conducteur ignore, avec une source primaire et trois réponses écrites. **Qui** vit cette situation cette semaine ; **ce qu'il perd** s'il l'ignore (corps, panne sur place, argent : chiffré et sourcé, ou dit en mots si le chiffre ne se vérifie pas) ; **à qui** il l'enverrait, avec la phrase qu'il écrirait | « Est-ce que je montrerais mon téléphone à quelqu'un pour ça ? » et « Est-ce que le raton en paie le prix à l'image ? » | une info sans histoire : on retourne le sujet ou on le tue. Faux, sans source ou sans enjeu : tué | juge sujet (`tools/juges.py sujet`), puis « ok ép. » de h |
| 2 | **Le moment, ouvert en trois fonctions.** **Contexte** : à 0 s, l'objet en cause en gros plan dans un vrai lieu, le problème déjà en cours, compris son coupé, texte du hook à l'écran. **Raison de rester** : la première phrase en donne une (douleur reconnue, preuve ou chiffre, bénéfice, surprise). **Contre-pied** : avant 5 s, l'image ou la phrase contredit ce que le spectateur attend, et la question s'ouvre | L'image d'ouverture et les deux premières phrases, lues seules : on sait de quoi il s'agit, on a une raison de rester, quelque chose vient d'être contredit, et la réponse reste cachée | on change de moment, de point de vue ou de famille, pas de sujet | lisibilité à l'aveugle (`tools/lisibilite_aveugle.py`), juge texte |
| 3 | **La croyance, qui est le pari du spectateur** : ce que le raton a fait pendant des années, dit en « je ». Le spectateur aurait fait pareil : il parie avec lui avant la preuve. Le pari est implicite, sans quiz ni compte à rebours, sauf si l'image le porte | Le spectateur se dit « moi aussi » ; personne ne lui prête une faute. Au pitch, la question est posée à h sans la réponse et h écrit son pari : s'il trouve du premier coup, on tourne l'angle | le spectateur dit « je sais » et rien ne bascule : retour à 1 | h, au pitch |
| 4 | **La preuve, lente** : on entre dans l'objet, il change d'état au moins deux fois (la fausse solution échoue, le vrai mécanisme apparaît). Aucune phrase ne donne la réponse avant le geste. **Relance 1** entre 9 et 11 s : une information neuve ou un changement de registre visuel. **Relance 2** entre 19 et 21 s : la question de prédiction, une pause de 0,5 à 1 s, le regard du raton vers le spectateur | Son coupé, chaque tranche de 5 s se décrit par un verbe (monte, gèle, serre, lâche), et l'enjeu à mi-film est plus haut qu'à 5 s | explication trop dense : on coupe une idée, on n'ajoute pas de texte | verrou (fenêtres de `timeline.json`), relecteur séparé |
| 5 | **Le geste et le payoff** : un seul geste, le résultat se voit tout de suite, puis coupe en moins de 1,5 s. La dernière phrase s'écrit en premier : affirmative, sans conditionnel inutile, citable telle quelle | La boucle principale se ferme entre 20 et 26 s, avec une démonstration visible : détail précis, émotion, action | boucle fermée avant 20 s : on retarde le payoff ou on ajoute une micro-boucle | verrou (événement `payoff`), relecteur séparé |
| 6 | **La peau et la fin** : la voix (repère 65-80 mots, 27-30 s), le décor (le lieu de l'étape 2), la lumière (la scène est éclairée par l'objet ou par sa source, le reste dans l'ombre), le montage (on change de cadre librement dans le même espace, sur un mouvement ; un changement de lieu au plus), le son (une ambiance, 2 ou 3 sons nets, musique de 0 à 3 s seulement), l'orange sur le seul objet clé, deux textes à l'écran au plus, texte du hook dès 0 s et disparu vers 4 s. **Fin** : promesse de série, boucle de phrase, ou question de prédiction pour la vidéo suivante | Planche côte à côte avec trois gagnants de formes différentes, choisis parce qu'ils ressemblent à CE Reel : il tient à côté d'eux, sans les copier. La fin n'annonce pas la fin | on redessine avant de montrer ; fin qui annonce la fin : on la réécrit | fil séparé (barre R29), verrou (liste noire de fin) |

**Sujet et récit se compensent** (h 21/11 23:54 : « plus le sujet est moyen, plus la manière de le raconter compte »). Le sujet se note fort ou moyen à l'étape 1. Sujet moyen : le pitch montre en plus ce qui le rendra bien raconté (le moment, la croyance, la preuve dessinée).

**Du « je sais » au « je savais, mais pas comme ça »** (h 25/11). Un sujet connu n'est pas tué d'office. On reconnaît d'abord ce que le spectateur sait, en une phrase, puis on amène tôt l'angle qu'il ne connaît pas : un chiffre, une conséquence, une mesure. Pitch : écrire le « je sais » attendu et la phrase qui le fait basculer. Fiche `procedes/connu-puis-chiffre.json`.

**Critères de sujet de h, inchangés** : pas de niche, image comprise tout de suite (3/12) ; un geste ordinaire qui tourne mal plutôt qu'un accident rare (3/12) ; un univers, un cadrage et un ressort neufs à chaque Reel (6/12 : « faut innover à chaque fois »).

## La structure type, 27 à 30 s
| Secondes | Ce qui se passe | Montage et son |
|---|---|---|
| 0 à 3 | **Hook** : le bruit ou le problème, la question, la promesse. Texte du hook à l'écran dès 0:00 | rapide ; le plan le plus chargé ; la voix démarre tout de suite ; musique ; ni logo ni salut |
| 3 à 10 | **Cadre** : ce qu'on va découvrir, la croyance en « je » | rythme moyen ; la musique s'efface à 3 s ; le texte du hook sort vers 4 s ; le repère de série entre à 4,5 s |
| 9 à 11 | **Relance 1** : information neuve ou changement de registre | changement visuel net |
| 10 à 20 | **Explication** : le mécanisme en deux étapes au plus, une idée à la fois | lent : plans tenus 3 à 5 s, schéma qui reste à l'écran, voix claire, aucune musique, coupe seulement quand l'information visuelle change |
| 19 à 21 | **Relance 2** : la question de prédiction | pause de 0,5 à 1 s, regard du raton, l'image continue de bouger |
| 20 à 26 | **Payoff** : cause, test, solution, avec démonstration visible | le rythme remonte ; un sting d'une seconde au plus ; pause courte après le payoff |
| 26 à 30 | **Ouverture** : promesse de série, boucle de phrase ou question | fin sur le visage du raton ou sur le schéma ; retour du repère de série sur les 2 dernières secondes |

Budget : 65 à 80 mots, soit 5 ou 6 phrases courtes. Une idée, deux étapes au plus, un seul chiffre. Si l'idée tient en moins de 27 s, une vidéo plus courte bien finie vaut mieux que 8 s de remplissage : elle se justifie par écrit et h la valide (R31).

## Écrire et monter pour l'oreille (h 6/12/2026, gardée)
Demande de h (6/12 16:17-16:19 Bruxelles) : « c'est les phrases, ça fait trop IA », « la manière de tourner l'histoire c'est tout un art », « comment ils ont orienté leur editing face au script ». Appui : `../recherche/2026-12-06_recit_phrases_montage.md`. Ces sept règles s'appliquent à toutes les étapes.

| # | Règle | Test avant la voix |
|---|---|---|
| 1 | Écrire comme on parle : phrases complètes, reliées par so, but, because, now | `python3 tools/style_script.py episodes/<id>` : repères ≤ 10 % de phrases de 3 mots ou moins, écart-type des longueurs ≥ 4 mots |
| 2 | Une chaîne de causes : chaque phrase est la conséquence ou le contre-coup de la précédente | « donc » ou « mais » se met devant chaque phrase sans changer le sens (relecture) |
| 3 | Aucun tic recopié d'un Reel à l'autre | `tools/style_script.py --strict` : 0 tic de la liste noire |
| 4 | Du concret : une source nommée (marque, manuel), un chiffre converti en objet de la maison, une analogie du quotidien | les trois sont dans le script |
| 5 | Le dispositif construit le récit : virages annoncés à voix haute, mécanisme raconté en événements, une phrase d'évaluation (ce que ça change pour quelqu'un) | le Reel se résume en « d'abord, mais, alors » et la réponse arrive dans le dernier tiers |
| 6 | Le montage se découpe sur le script : une phrase, une image de ce qu'elle nomme ; la source à l'écran quand la voix la cite | tableau phrase vers image écrit avant de dessiner ; aucune image ne tient plus de deux phrases |
| 7 | Durée : celle que l'histoire demande, dans la fenêtre 27-30 s, sauf justification écrite validée par h | nombre de mots et durée lus dans `en_vigueur.json` → `reperes.film` |

## L'image, le texte, le son
**Image.** La nuit et l'orange restent la signature. Chaque Reel a une image d'ouverture qui ne ressemble à aucune autre : le gros plan de l'objet en action, dans un vrai lieu. Un décor, une lumière ou un plan neuf est permis quand le sujet le demande ; il passe alors par trois images au niveau final jugées par un fil séparé (R24).

**Texte.** Hook dès 0:00, en haut ou au centre, sorti entre 3,0 et 4,5 s. Sous-titres courts, un ou deux mots à la fois, calés sur la voix, apparition franche. Mots clés distincts (terme technique, chiffre, « Step 1 », « Step 2 ») qui ancrent la phrase sans la répéter. Jamais un paragraphe avant qu'il soit dit. Jamais en bas ni à droite, où l'interface recouvre. Noms propres, chiffres et jargon relus à la main.

**Son.** La voix au-dessus de tout. Musique de 0 à 3 s, puis fondu réel jusqu'au silence. Aucune musique pendant l'explication. Un sting d'une seconde au plus au payoff. Bruitages qui informent seulement : le vrai bruit d'un frein, d'un moteur, d'un cliquetis. Banque Mixkit, licence lue ; aucun son de synthèse maison (h 3/12 18:54).

**Silence.** Pause de 0,5 à 1 s avant la révélation, pause courte après le payoff. Elles se déclarent dans `timeline.json` et dans `CONTROLE.md` avec leur raison, et l'image bouge pendant la pause. Aucun silence avant la première phrase. Aucun « 3-2-1 » bipé par défaut.

**Éthique.** Aucun chiffre inventé : un coût ou un pourcentage sans source se dit en mots ou ne se dit pas. Une source citée à l'écran ou en description quand l'affirmation est chiffrée ou contre-intuitive ; sinon, une démonstration visible. La perte sert d'accroche, le gain et le « tu peux le faire » servent de moteur ; jamais la peur seule. Une erreur publiée se corrige en public dans le Reel suivant.

## La fin et la série « WHAT YOUR CAR HIDES »
- **Trois fins permises.** La promesse de série (« Tomorrow: … », « Next: … »), la boucle de phrase (la dernière phrase s'arrête et les premiers mots du film la complètent), la question de prédiction que le Reel suivant résout.
- **La promesse nomme l'objet du prochain épisode** par une image (« next: the seat that decides if your airbag fires »). Seulement un sujet accepté par h et en production, source notée. « Tomorrow: » seulement si le film promis a son « ok vidéo » ; « Next: » s'il a son « ok ép. » ; sinon, boucle de phrase. L'épisode suivant est celui qui a été promis (R30). Écrit dans `publication.json` de l'épisode → `serie` → `suite`.
- **Interdits de fin** : « follow for more », « in conclusion », « thanks for watching », tout générique.
- **Aucun appel générique** à s'abonner, commenter, envoyer ou partager, à aucun moment. Après le payoff, un « Save this » est permis s'il porte sa raison dans la même phrase (« Save this — you'll want it the next time your car makes that noise »). La question du public part seule en premier commentaire.
- **Contenant.** Logo UH (le capot s'ouvre) et « #N » en haut à gauche, entrée à 4,5 s après la sortie du texte du hook, 1,6 s, puis retour sur les 2 dernières secondes avec l'annonce de la suite. Couverture « WHAT YOUR CAR HIDES #N », lisible sur une case de la grille du profil. Posé par `tools/repere_serie.mjs` et `tools/couverture.mjs`.
- **Mesure.** Abonnés pour 1 000 vues, Instagram et Facebook, les 8 premiers Reels de la V2 contre les 8 d'avant (`tools/conversion_abonnes.py`). Confirme : taux au moins doublé à vues comparables. Réfute : aucune hausse ; l'ancienne règle « aucune consigne » revient alors telle quelle.

## Trois gagnants pour CE Reel (h 21/11 22:37 : « la buée a percé mais c'est pas une bible »)
Aucun Reel ne sert d'étalon. La barre compare le film à trois gagnants de formes différentes, choisis parce qu'ils ressemblent à ce Reel, sur l'image, le son et le rythme. Elle remplace la barre câbles-pince.
| Reel (vues IG au 21/11) | Lieu et point de vue | Ce que le spectateur vit | Ce qui change d'état |
|---|---|---|---|
| Pince (157 k) | sous le capot, de nuit, gros plan sur la batterie | « je l'aurais branchée là aussi » | l'étincelle, puis la pince posée ailleurs |
| Garage (101 k) | dehors, devant la porte du garage | « je la laisse chauffer, comme tout le monde » | le gaz qui remplit, puis la voiture sortie |
| Volant bloqué v2 (78 k) | au volant, la clé qui ne tourne pas | « je force » | le verrou qui tient, puis qui lâche |
| Clé morte (63 k) | portière puis bouton de démarrage | « elle est morte, je suis coincée » | la voiture muette, puis qui démarre |
| Buée (49 k) | au volant, pare-brise qui se couvre | « je monte le chauffage et j'essuie » | la buée qui revient, puis qui part |

Chaque Reel se juge sur ce qu'il doit faire au spectateur, pas sur sa ressemblance avec l'un d'eux.

## Comment on s'en sert
| Moment | Ce qui se fait | Feu vert |
|---|---|---|
| Pitch | étapes 1 et 2, la question du pari posée sans sa réponse, les traits codés (`tools/codage_prealable.py ajouter` : gros plan, lumière, geste, mouvement, pause de prédiction, type de hook, type de fin, promesse et sa source), la fin choisie et le sujet promis | juge sujet, puis **« ok ép. »** de h, écrit avec l'heure |
| Texte | script, `tools/style_script.py --strict`, source de chaque chiffre | juge texte, avant la voix |
| Images clés | ouverture, temps fort, fin, au niveau final | lisibilité à l'aveugle et verdict d'un fil séparé, puis **« ok planche »** de h |
| Voix | au moins trois prises, comparées et envoyées à h | juge voix ; h choisit à l'oreille |
| Film | étapes 3 à 6, verrou d'export | relecteur séparé et barre à trois gagnants, puis **« ok vidéo »** de h |
| Sortie | créneau, promesse tenue, pronostics écrits | verrou de sortie |

Aucun juge n'est rendu par le fil qui fabrique. Rien ne sort sans les trois feux verts de h (R15 ; « publie seul » du 3/12 est levé par h le 8/12 à 23:17).

## Les vérifications, sur chaque Reel
| Quand | Ce qui s'écrit | Repère tiré de nos chiffres |
|---|---|---|
| Au pitch | trois réponses du sujet, note fort ou moyen, pari de h, traits codés | aucun critère de sujet ou de forme n'est prouvé |
| Avant la sortie | pronostic de h et de Claude, une bande chacun (< 3 k, 3-10 k, > 10 k), dans `statut.json` → `pronostic_claude` et `pronostic_h`, la bande en tête du champ ; si h n'en donne pas : « non donné (demandé le <date> <heure>) ». Le verrou de sortie refuse un film sans ces deux champs | taux de base : 16 percées sur 64 Reels depuis le 14/11 (25 %) |
| H+1,5 | **lecture 1** : vues Instagram (`python3 tools/double_lecture.py <id>`) | sous 2 000 : 1 percée sur 41 ; à partir de 2 000 : 10 sur 26 |
| H+12 puis H+24 | **lecture 2** : vues Facebook ; à H+12 le signal, à H+24 la décision | seuil 3 000 à H+24 |
| H+24 | verdict (10 000 ou non, Instagram ou Facebook), part regardée, abandon à 3 s, partages et enregistrements, abonnés pour 1 000 vues ; capture de la courbe de rétention par h | médianes du compte : 55 % regardé, 32 % d'abandon, 1,0 partage pour 1 000 vues |
| H+72 | relevé final | |

**Un Reel n'est raté que s'il rate les deux lectures** (Instagram sous 2 000 à H+1,5 et Facebook sous 3 000 à H+24). Verdict officiel toujours à H+24.

**Lire la courbe** (capture de h, `tools/courbe_retention.py`) : falaise à 3 s, le hook ; entre 10 et 15 s, l'explication trop dense ou trop rapide ; dans les 3 dernières secondes, une fin qui annonce la fin ; courbe plate puis chute à une relance, la relance n'apporte rien de neuf. Sans capture, la case porte « non relevée ».

**Rétention tenue sans percée** (abandon sous 28 %, plus de 58 % regardé, moins de 5 000 vues, moins de 1 partage pour 1 000 vues) : le frein est le sujet ou la promesse. Retour à l'étape 1, sans nouveau filtre de montage.

## Verdict de la V2, sur 20 Reels
- 9 ou plus au-dessus de 10 000 vues à H+24, Instagram ou Facebook : confirmée.
- 5 ou moins : aucun gain montré.
- Entre les deux : indécis.
- Arrêt et révision si 1 ou moins sur les 10 premiers, ou si sur ces 10 aucun ne perce et aucun ne tient les repères de rétention. On ne publie pas plus pour compenser.
- Un film dont une plateforme n'a pas de relevé à H+24, 30 h après sa sortie (Reel que l'API ne laisse plus lire, relevés en panne), est **non jugeable** : la mesure manque, il compte comme une percée possible, jamais comme un raté. L'arrêt sur les 10 premiers n'est acquis que s'il tient même en comptant ces films percés ; sinon le journal écrit « arrêt à trancher par h ». Sur 20, le compte s'écrit en fourchette. Une percée venue après H+24, sur Instagram ou sur Facebook, se compte à part (« tardive ») et n'entre pas dans le verdict (9/12 : le siège trop près du volant, 1 935 vues Facebook à H+24, 24 782 à H+40 ; sur 88 Reels suivis au moins 64 h, 16 percées à H+24 et 17 à H+72).

Ce que ces seuils valent : au taux de base de 25 %, 9 sur 20 arrive 4 fois sur 100 par hasard ; si le taux vrai monte à 34 %, 21 fois sur 100 ; à 50 %, 75 fois sur 100. Le seuil confirme donc la V2 seulement si elle double à peu près le taux de percée. Pronostic de Claude (8/12) : 10 % d'atteindre 9 ; 30 % si 3 des 5 premiers passent 10 000 ; 3 % si aucun des 5 premiers ne passe 5 000.

**Variables du lot, une à la fois.** Films 1 à 8 : V2 fixe, fin en promesse de série (mesure de la série). Films 9 à 16 : boucle de phrase contre « Save this » intégré, 4 et 4 en alternance. Films 17 à 20 : aucune variable neuve. Le type de hook se code avant la sortie. Trois pilotes sortent avant le lot et n'en font pas partie. Détail : `../docs/refonte_2026-12-08.md`, section 6.

**Le journal du lot.** `mesures/journal_lot.md`, réécrit par `python3 tools/lot.py --ecrire` à chaque relevé : pour chaque film sa variable, les deux pronostics, le résultat à H+24, la rétention, et l'état du verdict (les seuils se lisent dans `en_vigueur.json` → `reperes.mesure`). Ce qui ne se calcule pas se note à la main, une fois, à H+24 : `python3 tools/lot.py --noter <ép> lecon="…" commentaires="…"` (la leçon du film, ce que disent les commentaires). La courbe s'y inscrit par `python3 tools/courbe_retention.py <capture> <durée> --episode <ép>`.

## Ce que la V2 fait entrer, et sur quoi elle s'appuie
Niveau selon le cahier de h du 8/12 (rapport de recherche absent du dépôt, sources non relues) ; « nos mesures » : recalcul du 8/12.

| Ce qui entre | Étape | Appui selon le cahier | Nos mesures |
|---|---|---|---|
| Le raton en personnage qui se trompe et regarde le spectateur | 1, 3, 4 | Hartmann 2011 (regard et adresse directe) ; aucune étude sur un raton ni sur ce public | n'appuient pas : raton héros du 1er au 13/11, 8 Reels, médiane 2 564 vues |
| Gros plan de l'objet à 0 s | 2 | conseil d'experts | appuient, sans prouver : 10 percées sur 27 avec, 1 sur 17 sans, à époque égale |
| Texte du hook dès 0:00 | 2, 6 | audits Videlyze | contredisent : 3 percées sur 25 avec un texte à 0 s, 8 sur 19 sans |
| Relances à 9-11 s et 19-21 s, explication lente | 4 | aucune étude contrôlée ; le double rythme vient d'un cas raconté | muettes |
| Pause de prédiction de 0,5 à 1 s | 4 | aucun test contrôlé | une pause muette de 2,6 s a coûté 13 points de rétention ; la pause courte n'est pas testée |
| Musique coupée à 3 s | 6 | Moreno et Mayer 2000 pour l'apprentissage ; contredit par un audit de vues | contredisent par un cas : la pince a de la musique tout du long |
| Promesse de série, « Save this » intégré | 6 | conseil de plateforme et d'experts | faibles : 0,82 abonné pour 1 000 vues sur 3 Reels repérés contre 0,54 sur les 8 d'avant |
| Durée 27-30 s | 6 | données tierces | 9 des 14 percées chronométrées sont hors de cette bande ; seule la bande au-delà de 35 s échoue |
| Triple hook, pari implicite, dernière phrase en certitude | 2, 3, 5 | inchangés depuis le 28/11 | faibles, voir l'archive |

**La limite à garder en tête** : ces leviers agissent sur la rétention, et la part regardée à H+3 prédit peu les vues finales (rho 0,30). L'étape 1 pèse plus que les cinq autres.

## Historique : ce que la V2 remplace
- **Méta-audit du 6/12** (collé par h le 6/12 à 19:59). Gardé : la double lecture, le créneau par défaut, le codage des traits avant la sortie, la saison sortie des critères de tri, les 4 000 vues à H+3 comme simple indicateur. Remplacé par la V2 : « les avis de forme ne bloquent plus une sortie » (R02, R24 et R25 retiennent de nouveau, sauf accord écrit de h) ; la barre câbles-pince (barre à trois gagnants) ; « la durée que l'histoire demande » sans fenêtre (27-30 s).
- **Test de durée 5 contre 5** (go de h du 6/12 à 20:20) : arrêté à 1 paire sur 5, illisible (Instagram : 1 834 vues à H+7,7 et 1 918 à H+4,7, derniers relevés avant que l'API ne trouve plus les deux Reels), `../recherche/2026-12-06_test_duree_tirage.md`.
- **Essai « seconde révélation »** (h 21/11 22:59, durée de 40 à 55 s) : arrêté, la durée est figée.
- **Essai « série »** (h 22/11 01:22) : devenu la règle de la V2 ; le repère passe de 2,2 s à 4,5 s.
- **Recette du 21/11** : « aucun titre écrit à 0 s », « ce qui ne se dit jamais : envoyer, partager, commenter » sans exception, relance unique entre 40 et 55 % de la durée, voix à 3,2 mots par seconde. Texte complet : `archive/recette_2026-11-21.md`.

## Règles hors écriture
Source primaire lue avant production. Droits : Mixkit, pas de CC BY. Aucun film sans voix enregistrée (Kore) ni avec des sons de synthèse maison ; seul un fil qui a la clé de voix et la banque Mixkit produit. Créneau par défaut 14-20 h Bruxelles, heure notée, raison écrite hors créneau (R28). Rythme : `../config/publication.json` → `rythme`. Jamais de verdict avant H+24. Pronostic de h et de Claude avant publication.
