# Bon sujet, bon récit, bon montage : ce qui est prouvé

Demande de h, 27/11/2026 14:42 et 14:43 (Bruxelles) : « on a fait une recherche pour tout mais pas pour ce qui caractérise un bon sujet, un bon storytelling, un bon editing, un bon montage » ; « ne prends pas tout ce que le dépôt fait pour acquis, des fois il a des bonnes infos mais des mauvaises interprétations ». Aucune règle n'est changée ici : h décide.
Version lisible dans l'app : [Doc](https://claude.ai/artifact/GQQHutrnpue8ew1REd3Qr5). Calculs refaisables : [`calculs.py`](2026-11-27_bon_sujet_recit_montage/calculs.py) (sortie attendue dans ce document ; le codage des sujets y figure ligne par ligne).

## Réponse courte

Le dépôt contient de bonnes données et plusieurs lectures trop fortes. J'ai recalculé sur nos 79 Reels et ouvert 14 sources externes. Voici ce qui tient.

1. **Le sujet déplace les chances, il ne les fixe pas.** Sur 1 995 Shorts externes codés à l'aveugle, un bon trait de sujet ajoute 4 à 14 points. Chez nous, le même sujet (volant bloqué) a fait 2,4 k puis 80 k.
2. **Aucun critère de sujet du dépôt ne sépare nos 51 Reels Canvas**, sauf la saison : un sujet d'hiver passe 10 k dans 7 cas sur 14, les autres dans 6 cas sur 37.
3. **Aucun trait de forme codé à l'aveugle ne prédit la part regardée ni l'abandon à 3 s.** Deux traits d'image vont avec les vues : le gros plan d'un objet à 0 s et la scène sombre éclairée par l'objet.
4. **Pour le récit, la preuve externe est nette** : une question tenue, des retournements, de l'incertitude. Nos courbes montrent où l'on perd : entre 3 et 10 s.
5. **Pour le montage, le nombre de coupes est une mauvaise variable.** Ce qui compte : le spectateur ne doit jamais avoir à se réorienter.
6. **Pour le son, une seule chose est prouvée** : l'intelligibilité.
7. **Au moins la moitié du résultat échappe à toute prévision.** Les pronostics de Claude notés dans le dépôt étaient 3 à 4 fois trop hauts.

Conséquence : un filtre de sujet court, une forme claire, et beaucoup d'essais mesurés proprement. Les sept actions sont en fin de document.

## Comment un Reel obtient ses vues

Un Reel est montré à un premier groupe d'inconnus, puis à d'autres si ce groupe réagit bien. Instagram nomme trois signaux : durée regardée, j'aime, envois. Pour un contenu montré à des gens qui ne suivent pas le compte, les envois pèsent un peu plus ([Mosseri, janvier 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/)). Nous sommes dans ce cas : 320 abonnés.

Un inconnu prend donc trois décisions, et chaque métier en sert une.

| Décision du spectateur | Ce qui la sert | Mesure chez nous |
| --- | --- | --- |
| Rester à 0-3 s | image d'ouverture, première phrase, sujet reconnu | abandon avant 3 s |
| Regarder jusqu'au bout | récit, montage, son | part regardée (durée moyenne regardée ÷ durée du film) |
| Envoyer à quelqu'un | sujet | partages pour 1 000 vues |

Ce que disent nos chiffres bruts sur les 52 Reels Canvas publiés depuis le 13/11, dont 13 au-dessus de 10 k :

- **La distribution est très inégale.** Médiane 3,8 k. Les 5 premiers Reels font 60 % des vues, les 10 premiers 78 %.
- **Il existe un plancher.** Presque tout Reel reçoit environ 2 000 vues, quelle que soit sa qualité : c'est le groupe d'essai.
- **Le sort se joue en trois heures.** Avec 2 500 vues ou plus à H+3, 10 Reels sur 16 finissent au-dessus de 10 k. En dessous, 1 sur 31.
- **La part regardée à H+3 prédit peu** : corrélation de rang 0,30 avec les vues finales. Les partages à H+3 autant (0,31), sur des comptes de moins de dix partages.
- **Les partages font la traîne.** Après H+24, la clé morte a encore été multipliée par 4,6, le garage par 1,6, la buée par 1,5. Les gagnants peu partagés n'ont pris que 1,1 au plus.

Lecture : la part regardée et les envois comptent, mais nos mesures à H+3 n'expliquent qu'une petite part du résultat. Le tri se fait dans la première heure, que nos relevés ne voient pas. Confiance 70 %. Ce qui me ferait changer d'avis : des relevés à H+1 qui prédisent aussi mal que ceux de H+3.

## Les lectures que les chiffres ne soutiennent pas

Tu avais raison : sept lectures du dépôt dépassent leurs données, et deux des miennes aussi.

| Ce qui est affirmé | Ce que disent les chiffres bruts | Ma lecture | Confiance |
| --- | --- | --- | --- |
| « Le sujet pèse plus que le script » (corpus du 18/11, confiance 75 %) | Écarts de 4 à 14 points sur 671 titres. La forme n'a été codée que sur 100 Shorts, trop peu pour voir un écart de moins de 25 points. | Le sujet déplace les chances d'un tiers environ. La comparaison avec la forme n'a pas été faite à armes égales. | 70 % |
| « Un geste de tous les jours où l'adulte se trompe, plus une conséquence grave » sépare les gagnants (17/11) | Tiré de 3 Reels contre 3. Sur 51 Reels : vécu chaque saison, 27 % contre 24 % ; vécu + réflexe faux + enjeu, 33 % contre 20 % (p = 0,34). | Non soutenu comme critère de tri. 41 de nos 51 sujets ont déjà le réflexe faux : c'est un ticket d'entrée. | 65 % |
| « Coupe de l'objet : 7 gagnants sur 7 » ; « nuit + coupe + pas de mascotte : 0 flop sur 20 » (17/11) | Recodage à l'aveugle du 23/11 : 9 sur 12, et 8 flops. | Le dépôt s'est déjà corrigé. Chaque motif trouvé en regardant les gagnants s'est affaibli ou a disparu une fois codé à l'aveugle. | 85 % |
| « Main à 0,3 s », « fausse solution jouée », « question à 0-3 s », « danger à 0 s » | À l'aveugle, aucun ne sépare les vues. Aucun ne change la part regardée (écarts de 3 points au plus) ni l'abandon à 3 s. | À retirer des obligations. | 75 % |
| « Un changement de plan par réplique » (20/11), puis « zéro coupe franche » (22/11) | Deux règles opposées, chacune tirée d'un ou deux Reels d'autres comptes. Chez nous, plus de lieux va avec moins de part regardée (corrélation −0,34). | La variable utile est la réorientation du spectateur. Voir Montage. | 60 % |
| La forme « transformation en direct » a fait 31 fois les vues du volant (19/11) | Vrai sur une paire. Date, heure de sortie, durée (22,5 s contre 28,6 s) et décor de nuit ont changé en même temps. | La paire prouve qu'un sujet ne fixe pas le résultat. Elle ne dit pas lequel des changements a joué. | 80 % |
| « Menace pour le corps dès 0 s : réfutée » (17/11), puis soutenue dans le sens inverse (23/11) | Les deux passages à l'aveugle se contredisent. Sur nos sujets : enjeu pour le corps, 23 % contre 28 %. | Aucune conclusion possible, dans aucun sens. | 80 % |
| Mon premier calcul d'aujourd'hui : la part regardée finale sépare les gagnants (9 sur 17 contre 3 sur 34) | La part regardée monte de 6 points chez les gagnants entre H+3 et la fin, de 2 points chez les autres. Mesuré à H+3, le même seuil ne sépare plus (3 sur 9 contre 8 sur 38). | J'avais pris en partie l'effet pour la cause : une diffusion large trouve un public mieux assorti. | 75 % |
| Mon schéma du 26/11 : « publication isolée » | Isolé à ± 6 h : 3 sur 7 au-dessus de 10 k, contre 10 sur 45. Écart non significatif. | Non établi. À garder comme précaution, sans le compter comme trait. | 50 % |

## Bon sujet

Un bon sujet est une situation où beaucoup de spectateurs se trouvent cette semaine, avec quelque chose à perdre, et qui leur fait penser à quelqu'un. Voici la preuve, trait par trait.

| Trait du sujet | Preuve externe (1 995 Shorts de 20 chaînes, succès contre échecs) | Chez nous (51 Reels, au-dessus de 10 k avec le trait contre sans) | Verdict |
| --- | --- | --- | --- |
| Dans la saison | non mesuré | hiver : 50 % contre 16 % (7 sur 14, 6 sur 37 ; p = 0,03) | soutenu chez nous, à confirmer |
| Un enjeu existe (panne, argent, corps) | titres sans enjeu : 33 % contre 47 % (p < 0,001) | 3 Reels sans enjeu, 0 gagnant : trop peu pour conclure | soutenu dehors |
| Problème que tout conducteur rencontre | 42 % contre 33 % (p = 0,006) | vécu chaque saison : 27 % contre 24 % | soutenu dehors, invisible chez nous |
| Un geste à faire soi-même | « comment faire » 11 % contre 5 % ; réparation 28 % contre 19 % | 46 Reels sur 51 l'ont : non testable | soutenu dehors |
| Croyance ou réflexe contredit | 15 % contre 10 % (p = 0,05) | 29 % contre 10 % (p = 0,42) | faible |
| Danger pour le corps | 14 % contre 10 % (p = 0,11) | 23 % contre 28 % | non soutenu |
| Avis, actualité, conseil d'achat | 28 % contre 39 % (p < 0,001) : pénalisant | non produit | à éviter |

Trois remarques.

- **Ton jugement sur la vitre (« sujet pas fort ») va dans le sens de la preuve externe** : son enjeu est un agacement. Nos propres chiffres ne permettent ni de le confirmer ni de l'infirmer.
- **Ce qui fait envoyer.** Sur 6 956 articles du New York Times, l'utilité pratique, la surprise et les émotions qui activent (admiration, colère, inquiétude) augmentent le partage ; la tristesse le baisse ([Berger et Milkman 2012](https://faculty.wharton.upenn.edu/wp-content/uploads/2011/11/Virality.pdf)). Sur des publicités vidéo, l'information seule fait moins partager, sauf quand un risque est en jeu ([Tellis et collègues 2019](https://www.ama.org/2019/06/07/the-hidden-secrets-of-creating-a-viral-youtube-ad/)).
- **Nos Reels les plus envoyés sont de deux sortes** : une fonction cachée qui règle un problème (clé morte 17 ‰, rétro dégivrant 13 ‰, buée 4 ‰) et un danger pour un proche (passager arrière 9 ‰, garage 9 ‰). Nos avertissements du type « ne fais pas ceci » restent à 0,2-0,5 ‰ (eau chaude, essuie-glaces, pédale dure). Cinq cas choisis après coup : hypothèse, confiance 40 %.

## Bon récit

Un bon récit ouvre une question dans les trois premières secondes, la tient presque jusqu'à la fin, et change la situation plusieurs fois en route.

| Critère | Preuve | Niveau |
| --- | --- | --- |
| Des retournements nombreux et amples | Environ 30 000 films, épisodes, romans et appels aux dons : plus de retournements, plus de succès. Du moins au plus de retournements, environ 1,4 étoile IMDb de plus pour un film ([Knight, Rocklage, Bart 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11421681)). Corrélation, avec contrôles. | fort dehors, non mesuré chez nous |
| L'incertitude retient | 600 000 sessions de lecture : un texte facile à suivre, inquiet, excitant ou plein d'espoir fait continuer ; le triste fait décrocher ([Berger, Moe, Schweidel 2023](https://www.ama.org/2023/03/21/the-challenge-of-keeping-an-audience-engaged-how-language-shapes-attention/)). | fort dehors |
| La certitude fait partager | Même étude : un langage sûr de lui augmente j'aime et partages, et retient moins. | moyen |
| Une question tenue longtemps | Nos 7 courbes : on perd 20 à 34 points entre 3 et 10 s, puis la courbe s'aplatit. La pince tient sa question jusqu'à 74 % du film et garde 68 % des spectateurs à 10 s, le meilleur score. | faible (7 Reels, lu après coup) |
| Une question au spectateur sur sa situation, en première phrase | Corpus externe : 15 % des succès contre 9 % des échecs (p = 0,014). Chez nous, à l'aveugle : 23 % contre 28 %. | contradictoire |
| « …right? But », chiffre, « je », liste, fausse solution jouée | Corpus externe : aucun écart. Chez nous, fausse solution jouée : 22 % contre 29 %. | sans effet mesuré |

Ce que j'en tire, et c'est mon assemblage : **incertitude dans le corps, certitude à la fin**. Le corps garde la réponse ouverte et la retarde par des actions. La dernière phrase donne un fait net, celui que le spectateur redira en envoyant le Reel. Confiance 55 %. Ce qui me ferait changer d'avis : trois Reels construits ainsi qui perdent autant que les autres entre 3 et 10 s.

Le dépôt demande à la fois de faire comprendre le sujet en 2 s et de retenir la réponse. Les deux tiennent ensemble si l'ouverture montre le problème et cache sa cause.

## Bon montage, bonne image

Un bon montage évite au spectateur toute réorientation. Le nombre de coupes ne prédit rien.

| Critère | Preuve | Niveau |
| --- | --- | --- |
| Une coupe passe inaperçue si elle tombe sur un déplacement d'attention déjà amorcé (mouvement qui démarre, regard, son hors champ) et si le sujet réapparaît où l'œil l'attend | Théorie de la continuité par l'attention, appuyée sur des suivis du regard ([Smith 2012](https://ualresearchonline.arts.ac.uk/id/eprint/21187/)). Sinon le spectateur doit reconstruire la scène, et la coupe se voit. | fort dehors (cinéma) |
| Changer de cadre à l'intérieur d'une même scène éveille et aide à retenir | Plus de changements de caméra dans la même scène : plus d'éveil et de mémoire, sur toute la plage testée ([Lang et collègues 2000](https://scholars.cityu.edu.hk/en/publications/the-effects-of-edits-on-arousal-attention-and-memory-for-televisi/)). | moyen (télévision ; résumé seul relu) |
| Le rythme des coupes | Hollywood est passé de 10 s à moins de 4 s par plan en 75 ans ([Cutting et collègues 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803)) ; l'étude mesure des films et aucun spectateur. Corpus du dépôt, 100 Shorts : coupes, musique, bruitages et débit ne séparent rien. | sans effet mesuré |
| Peu de lieux | Chez nous : plus de lieux, moins de part regardée (−0,34 sur 46 Reels). « Un seul lieu » au sens strict : 1 gagnant sur 5. | faible |
| Gros plan d'un objet à 0 s | À l'aveugle : 10 sur 27 contre 1 sur 17 depuis l'ép. 41. Seul trait qui résiste à la correction pour 20 tests. Aucun effet sur l'abandon à 3 s (31,7 % contre 32,1 %). | soutenu, mécanisme inconnu |
| Scène sombre éclairée par l'objet | Hors sujets d'hiver : 6 sur 18 au-dessus de 10 k, contre 0 sur 15 pour les scènes claires. Aucun effet sur la part regardée. | soutenu, mécanisme inconnu |
| Titre écrit à 0 s | Moins de gagnants (3 sur 25 contre 8 sur 19), mais abandon à 3 s un peu meilleur (30,5 % contre 34,1 %). | contradictoire |

Les deux traits d'image qui vont avec les vues n'agissent ni sur l'abandon ni sur la part regardée. Deux explications restent : ils agissent avant nos mesures (la première demi-seconde), ou ils marquent autre chose, l'époque ou le type de sujet. Je ne sais pas trancher. Confiance que le gros plan aide réellement : 55 %.

Règle proposée à la place des deux règles opposées du dépôt : changer de cadre aussi souvent qu'on veut dans le même espace, toujours sur un mouvement ; changer de lieu une fois au plus, quand le récit l'exige.

## Son et voix

Le son a la preuve la plus mince des quatre. Un seul fait est établi : à contenu identique, un son difficile à entendre fait juger le propos moins bon et celui qui parle moins intelligent ([Newman et Schwarz 2018](https://dornsife.usc.edu/news/stories/norbert-schwarz-research-links-sound-quality-belief/), deux expériences, 97 et 99 personnes).

- Le corpus du dépôt (100 Shorts) ne trouve aucun écart pour la musique, les bruitages ou le débit de voix. Une voix qui commence avant 0,5 s donne un signal faible (p = 0,08).
- Le son sert le montage : un son hors champ déplace l'attention et prépare une coupe (Smith 2012).
- Rien, chez nous ou dehors, ne montre qu'un son plus travaillé apporte des vues.

Conséquence : tenir le plancher (voix nette, fond à 15 dB ou plus sous la voix, −14 LUFS) et ne pas y passer plus de temps avant qu'une comparaison à l'aveugle montre un gain. Confiance 60 %.

## La part de hasard

Même un Reel bien fait reste un tirage. Trois faits.

- **Expérience contrôlée.** 14 341 personnes, 48 chansons, huit mondes parallèles : « The best songs rarely did poorly, and the worst rarely did well, but any other result was possible » ([Salganik, Dodds, Watts 2006](https://pdodds.w3.uvm.edu/research/papers/years/2006/salganik2006a.pdf)).
- **Prévision à grande échelle.** Sur des centaines de millions de tweets, les meilleurs modèles expliquent moins de la moitié de la variance du succès. Le contenu seul n'explique presque rien ; le succès passé du compte porte l'essentiel ([Martin et collègues 2016](https://ar5iv.arxiv.org/html/1602.01013)). Sur TikTok, le nombre d'abonnés est le prédicteur le plus fort ([Ling et collègues](https://ar5iv.labs.arxiv.org/html/2111.02452)).
- **Chez nous.** Le même sujet a fait 2,4 k puis 80 k. Les pronostics de Claude étaient 3 à 4 fois trop hauts sur 11 Reels (note du dépôt). Tes pronostics écrits avant les vues sont trop peu nombreux pour être jugés ; l'un donnait 3 à 10 k au Reel qui a fait 80 k.

Ce que ça change :

1. Un critère se juge sur 20 Reels au moins. Un Reel seul ne prouve rien, dans aucun sens.
2. Avec 25 % de chances par Reel, quatre Reels donnent 68 % de chances d'en avoir un au-dessus de 10 k. Le coût par Reel compte autant que sa finition.
3. Le compte lui-même est un levier : 320 abonnés est un départ bas, et chaque percée améliore probablement les chances des suivantes. Confiance 50 % pour Instagram, où je n'ai pas de mesure directe.

## Actions, dans l'ordre

Les actions 1, 3, 5 et 6 changent la recette : je ne touche à rien avant ton accord.

> **Suite du 28/11** (h 13:06 Bruxelles : « Je te fais confiance pour concocter la meilleure recette , et applique tes vvérifications sur le prochain reel , pour vérifier. » ; 13:07 : « il faut aussi le triple hook , les relances , jouer avec le cereau du spectateur »). Les actions 1, 2, 3, 5 et 6 sont entrées dans `editorial/recette.md` le 28/11 ; 4 et 7 restent à faire. L'action 3 est corrigée : le seuil de 2 500 vues à H+3 a raté son premier cas (vitre au gel : 2 707 vues à H+3, 2 971 à H+20, 60 % regardé, 25 % d'abandon, 1 partage). Sur 48 Reels, 4 000 vues ou plus vers H+3 donnent 9 percées sur 9 (2 sur 39 en dessous), et une croissance de H+3 à H+6 sous 1,10 donne 0 percée sur 22 (10 sur 25 au-dessus) ; ces seuils sont choisis après coup et se vérifient sur les 10 prochains Reels. Trois points que cette recherche n'avait pas traités, comptés le 28/11 : le pari explicite du spectateur (7 Reels, 1 au-dessus de 10 k, part regardée médiane 49 % contre 56 %) ; les mots de retournement dans 37 scripts (aucun lien avec les vues, rho +0,01, ni avec la part regardée, −0,03 ; comptage qui ignore l'image) ; le triple hook (une seule source externe, aucun test chez nous). Calculs à la fin de `calculs.py`.

| N° | Quoi faire | Comment savoir si ça marche |
| --- | --- | --- |
| 1 | Au pitch, noter trois réponses avant tout dessin : combien de spectateurs sont dans cette situation cette semaine ; ce qu'ils y perdent ; à qui ils l'enverraient, avec la phrase d'envoi. Sujet sans enjeu ou hors saison : refusé. | Sur les 20 prochains Reels, 35 % ou plus au-dessus de 10 k (base 25 %). À 20 % ou moins, le filtre ne vaut rien. |
| 2 | Écrire ton pronostic et le mien avant chaque sortie, en une tranche : moins de 3 k, 3 à 10 k, plus de 10 k. | Au bout de 20 Reels, on sait lequel de nous deux bat le taux de base, ou si aucun ne le bat. |
| 3 | Décider à H+3. À 2 500 vues ou plus, préparer une suite sur le même sujet. En dessous, passer au sujet suivant sans retouche. | Sur 20 Reels, au moins la moitié des « 2 500 à H+3 » finit au-dessus de 10 k, et 2 au plus parmi les autres. |
| 4 | Refaire trois flops d'hiver dans la forme actuelle, à la même heure de sortie que l'original. Candidats : portière gelée (3,8 k), lave-glace (6 k), neige sur le toit (2 k). | La forme est prouvée à sujet égal si 2 sur 3 dépassent 10 k. À 0 sur 3, la paire du volant tenait à la date ou à la chance. |
| 5 | Retirer des obligations de la recette : main à 0,3 s, fausse solution jouée, question à 0-3 s, danger à 0 s, un seul lieu au sens strict. Garder : gros plan d'objet à 0 s, scène éclairée par l'objet. | Rien à mesurer : on cesse de payer des règles sans preuve. |
| 6 | Écrire le corps en incertitude et la dernière phrase en certitude ; compter les retournements et en viser 3 ou plus. | Perte entre 3 et 10 s sous 20 points sur 3 Reels de suite (aujourd'hui 20 à 34). |
| 7 | Faire coder les sujets des 51 Reels par un juge qui ignore les vues. L'autre projet a ces juges. | Si la saison garde son écart à l'aveugle (50 % contre 16 %), elle entre dans la recette. |

## Méthode, limites, sources

**Données.** `mesures/stats_reels.csv` (79 Reels Instagram, relevés horaires), `durees_reels.csv`, `accroche_ig.csv`, `codage_aveugle/codes.csv` (46 Reels Canvas codés par des modèles qui ignorent les vues). Seuil : plus de 10 000 vues au dernier relevé. Tests exacts de Fisher et corrélations de rang, sans correction : sur une trentaine de tests, un ou deux p < 0,05 sont attendus par hasard.

**Limites.**

- 13 gagnants. Un écart de moins de 25 points reste invisible.
- J'ai codé les sujets en connaissant les résultats. Ce biais pousse à trouver des écarts ; je n'en trouve qu'un, la saison.
- L'abandon à 3 s et la part regardée finale sont mesurés sur le public final, qui diffère d'un Reel à l'autre.
- Le corpus externe du dépôt porte sur des chaînes de démonstration filmée, avec le titre comme image du sujet.
- Les études sur le partage, le récit et le montage portent sur des articles, des films et la télévision. Aucune ne porte sur des Reels de 30 s.
- Lectures partielles : pour Lang et Newman, le résumé seul ; pour Smith, Martin, Ling et Berger et Milkman, la première moitié du texte, la suite par résumé. Les chiffres cités ici viennent des passages lus mot pour mot, sauf les détails de Martin.

**Documents du dépôt relus.** `recherche/corpus_shorts/RESULTATS.md`, `2026-11-18_methode_pince.md`, `2026-11-17_patterns_reels_perces.md`, `2026-11-23_codage_aveugle_reels.md`, `2026-11-19_fonctions_corps_fin_reel.md`, `2026-11-20_synthese_decortiquages.md`, `reel_De167Hmhesj/analyse.md`, `voiture_expliquee_ecarts_2026-11-19.md`, `editorial/experiences/en_ep78_wheellock2.md`, `docs/moteur_realisateur.md`.

**Sources externes ouvertes le 27/11/2026.**

- [Mosseri, signaux de classement, cité par Social Media Today (22/01/2025)](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/)
- [Mosseri, envois par personne touchée, cité par Search Engine Journal (03/07/2024)](https://www.searchenginejournal.com/instagram-algorithm-shift-why-sends-matter-more-than-ever/521389/)
- [Aide YouTube : part des spectateurs qui restent après les premières secondes d'un Short](https://support.google.com/youtube/answer/12220281?hl=en)
- [Berger et Milkman 2012, What Makes Online Content Viral?](https://faculty.wharton.upenn.edu/wp-content/uploads/2011/11/Virality.pdf)
- [Tellis et collègues 2019, résumé du Journal of Marketing](https://www.ama.org/2019/06/07/the-hidden-secrets-of-creating-a-viral-youtube-ad/)
- [Berger, Moe, Schweidel 2023, What Holds Attention?, résumé des auteurs](https://www.ama.org/2023/03/21/the-challenge-of-keeping-an-audience-engaged-how-language-shapes-attention/)
- [Knight, Rocklage, Bart 2024, Narrative reversals and story success](https://pmc.ncbi.nlm.nih.gov/articles/PMC11421681)
- [Smith 2012, The Attentional Theory of Cinematic Continuity](https://ualresearchonline.arts.ac.uk/id/eprint/21187/)
- [Lang et collègues 2000, effets des changements de plan, résumé](https://scholars.cityu.edu.hk/en/publications/the-effects-of-edits-on-arousal-attention-and-memory-for-televisi/)
- [Cutting et collègues 2011, Quicker, faster, darker](https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803)
- [Newman et Schwarz 2018, communiqué de l'USC](https://dornsife.usc.edu/news/stories/norbert-schwarz-research-links-sound-quality-belief/)
- [Salganik, Dodds, Watts 2006](https://pdodds.w3.uvm.edu/research/papers/years/2006/salganik2006a.pdf)
- [Martin et collègues 2016, Exploring limits to prediction](https://ar5iv.arxiv.org/html/1602.01013)
- [Ling et collègues, indicateurs de viralité sur TikTok](https://ar5iv.labs.arxiv.org/html/2111.02452)
