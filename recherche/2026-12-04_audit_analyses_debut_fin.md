# Audit de toutes les analyses, du premier épisode (19/10) au 4/12/2026

Demande de h, 4/12 22:44 Bruxelles : « fais un audit de toutes les analyses déjà faites, les avancées, du début à la fin ».
Chiffres recalculés ce soir sur `mesures/stats_reels.csv` (dernier relevé 4/12 21:28 Bruxelles), Instagram et Facebook, pic de vues de chaque Reel.
Sources lues : journal, leçons, mémoire du projet, `recherche/` (35 documents, 37 décorticages de Reels tiers), les audits du 2/11, 16/11, 17/11, 19/11 et la revue critique du 27/11 (`recherche/2026-11-27_bon_sujet_recit_montage.md`), `editorial/en_vigueur.json`, `CHANGELOG.md`.
Ce document ne change aucune règle : h décide.

## Verdict en huit points

1. **Une seule avancée a fait bouger les chiffres : le passage, le 13-14/11, aux Reels Canvas 2D (scène sombre, objet en gros plan, situation d'hiver vécue).** Médiane Instagram 2,1 k → 4,0 k ; Reels au-dessus de 10 k : 1 sur 26 → 13 sur 48 (p ≈ 0,01). Elle est venue de la production en volume (4 à 11 Reels par jour), pas d'une analyse qui l'aurait prévue. Confiance 80 % que le format a compté ; la part de la saison (premier gel américain) n'est pas séparable.
2. **Depuis le 24/11, le volume s'est effondré et les percées Instagram aussi** : 9 Reels en 11 jours (contre 48 dans les 11 jours précédents), 1 au-dessus de 10 k (les câbles). L'écart de taux (27 % → 11 %) n'est pas significatif (p ≈ 0,29) ; l'écart de nombre de percées (13 → 1) l'est en pratique, parce qu'il vient surtout du nombre d'essais.
3. **Cette baisse de volume vient des analyses elles-mêmes.** Chaque analyse a ajouté des règles obligatoires (R01-R26, verrous, relecteur séparé, calibrage 17/20, barre minimale câbles et pince), presque toutes tirées de 3 à 10 Reels regardés après coup. Aucune n'a été montrée prédictive ; plusieurs ont été contredites à l'aveugle. Le gel de production du 26/11 au 3/12 reposait sur un calibrage dont le propre résultat disait que la lisibilité ne sépare pas gagnants et ratés.
4. **Ce qui a tenu face aux chiffres** : le plancher d'audition (~2 000 vues quoi qu'on fasse) ; le tri dans les trois premières heures ; la saison (sujet d'hiver 7 sur 14 au-dessus de 10 k contre 6 sur 37) ; le gros plan d'objet à 0 s ; les partages qui font la traîne ; juges IA et pronostics non prédictifs ; le volume sans coût par Reel.
5. **Ce qui n'a pas tenu** : la grille de partage S/E/D/I, les juges IA, « coupe 7/7 », « nuit + coupe + pas de mascotte : 0 flop », main à 0,3 s, question à 0-3 s, danger à 0 s, un plan par réplique puis zéro coupe, « publication isolée », l'effet série, la lisibilité comme filtre, les pronostics (3 à 4 fois trop hauts).
6. **Le plus gros angle mort : Facebook.** Depuis le 24/11, Facebook a donné 117 k vues contre 55 k sur Instagram. Les câbles : 76 k sur Facebook (record du compte) pour 25 k sur Instagram ; les phares d'en face : 31,7 k sur Facebook pour 2,1 k sur Instagram. Aucune analyse n'a encore porté sur Facebook, et ses statistiques détaillées sont bloquées (jeton sans `read_insights`).
7. **L'objectif écrit (« 90 % > 100 k ») est hors de portée des données** : 2 Reels sur 84 ont passé 100 k (2,4 %). La cible de travail (1 sur 5 au-dessus de 10 k) a été atteinte sur la période du 13 au 23/11 (27 %), puis perdue.
8. **La documentation coûte plus qu'elle ne rapporte** : journal 679 Ko, leçons 131 Ko, 160 fiches de mémoire, 104 fiches de procédés, recette de 20 Ko, 122 outils, pour 84 Reels. Le journal n'a pas été tenu du 28/11 au 3/12 ; `episodes/A_FAIRE_H.md` porte encore une vingtaine d'actions datées du 12 au 24/11.

## 1. Les chiffres, phase par phase

| Phase | Ce qu'on faisait | Reels IG | Médiane IG | > 10 k | > 30 k | Vues IG | Vues FB |
|---|---|---|---|---|---|---|---|
| A · 19/10-5/11 | Shorts EN à voix, 3D, FLUX, flat2d, personnage raton ; YouTube + IG + FB + TikTok | 26 | 2 124 | 1 (filet, 11,4 k) | 0 | 65 k | non relevé |
| B · 6-12/11 | Pause production : jasmin, hors niche, 3D, chaîne FR longue, Higgsfield | 1 | 1 818 | 0 | 0 | 2 k | ~0 |
| C · 13-23/11 | Reels Canvas 2D, 4 à 11 par jour, moteurs, recettes successives | 48 | 4 004 | 13 | 7 | 780 k | 97 k |
| D · 24/11-4/12 | Règles, verrous, relecteur, calibrage, gel, recette révisée ; reprise le 3/12 | 9 | 3 099 | 1 (câbles, 25 k) | 0 | 55 k | 117 k |

Les 15 Reels au-dessus de 10 k sur Instagram : pince 158 k, garage 103 k, volant v2 80 k, buée 69 k, clé morte 64 k, rétro dégivrage 60 k, second frein 37 k, câbles 25 k, compteur 18 k, flocon ABS 17 k, pédale dure 16 k, passager arrière 16 k, essuie-glaces 12 k, filet 11 k, eau chaude 11 k. Neuf sur quinze sont des sujets de froid.
Sur Facebook, quatre Reels sortent du plancher (~350 vues) : câbles 76 k, second frein 61 k, phares d'en face 32 k, roues droites 19 k. Ils ne sont pas les mêmes que sur Instagram (pince : 1,3 k sur Facebook).
Abonnés au 4/12 : Instagram 393 (13 le 2/11), Facebook 1 214. Ordre de grandeur : 0,2 à 0,8 abonné pour 1 000 vues.

## 2. Chronologie des analyses et ce qu'il en reste

| Date | Analyse ou avancée | Ce qu'elle disait | Verdict au 4/12 |
|---|---|---|---|
| 19-28/10 | Chaîne de production (pycairo, HyperFrames, FLUX, 3D hologramme, voix Kore, publication API) | La qualité d'image fera la différence | Technique acquise et réutilisée (voix, publication, export). Effet sur les vues : nul, la médiane est restée à 2 k. |
| 28/10 | Recherche viralité (deux coupes par épisode, fin question) | Règles de rythme et de fin | Non vérifiée ; abandonnée avec le format. |
| 29/10 | Grille de partage S/E/D/I, produire à ≥ 9/12 | Prédit les partages | Contredite : notes hautes à 2 k vues ; abandonnée le 5/11 (ép. 33 refusé). |
| 29-31/10 | Juges IA (sujet, texte, planche, vidéo) | Filtre de qualité | Corrélation ≈ 0 avec les vues, confirmée chaque matin par `analyste.py` jusqu'au 4/12. Bonne décision : les juges ne bloquent plus. |
| 30/10 | Rafale (une sortie toutes les 2 h) | Volume sans perte | Seul relevé sur l'intervalle ; compatible avec l'analyse du 3/12. |
| 1-2/11 | Diagnostic clarté, écart viral, audit de l'ami de h | Le plafond vient de l'écriture et de la clarté | Partiellement juste (la clarté compte), mais le plafond a cédé au changement de format, pas à la réécriture. |
| 3-5/11 | Ordre sujet → hook → script, procédés visibles (filet, soudage) | Le sujet d'abord | Juste dans le sens : le filet (11 k) est la seule percée de la phase A. |
| 6-12/11 | Jasmin, hors niche (moustique, yeux), médias réels, 2e chaîne | Diversifier | Aucun résultat (1,8-2 k). Une semaine sans Reel auto. |
| 13-16/11 | Passage au Canvas 2D, mandat « 5 Reels radicalement différents », recette « first click », fiche rétention | Tester beaucoup de formes | **La percée du projet** : pince, garage, clé morte, eau chaude, pédale dure, essuie-glaces en trois jours. |
| 16/11 | Algorithme IG, motif « habitude qui coûte cher », règlement en 14 règles | Audition puis élargissement | L'audition (plancher 2 k) est confirmée. Le motif n'a pas résisté au recodage. |
| 17/11 | Patterns de 7 gagnants contre 20 flops ; partages à deux étages ; recette « transformation en direct » | Coupe 7/7 ; nuit + coupe + sans mascotte = 0 flop | Contredit à l'aveugle le 23/11 (9 sur 12, 8 flops). La transformation a donné le second frein (37 k IG, 61 k FB) et le volant v2 (80 k). |
| 18/11 | Données inexploitées ; corpus de 1 995 Shorts ; moteurs sujets, scripts, réalisateur ; sonde Meta | Partages = ampleur, pas déclencheur ; sujet > script ; public US 33 %, 18-34 ans 81 % | Partages = traîne : tenu. Sujet > forme : surestimé (forme codée sur 100 Shorts seulement, voir 27/11). Public : mesuré, pas exploité. Moteurs : un test aveugle gagné 2/3, puis plus utilisés. |
| 19/11 | Audit complet ; méthode pince ; « effondrement après le 16/11 midi » | Le taux tombe (6/13 → 1/16) | Puis buée 69 k, rétro dégivrage 60 k, compteur 18 k, flocon 17 k, passager 16 k : l'effondrement n'en était pas un. Lire un taux sur 13 Reels est trop tôt. |
| 20/11 | Assemblage « gâteau », partage « c'est fou », même forme que la buée, effet série | Une forme gagnante se reproduit | Même forme, sujets différents : buée 69 k, jauge 3 k. Le sujet fait l'écart dans une forme donnée. Effet série : réfuté. |
| 21/11 | Recette unifiée en six étapes (chaîne à un test chacune) | Remonter le niveau, confiance 55 % | Point d'étape : 2 sur 7. Non concluant. |
| 22/11 | Compte McKeaveney (72 Reels), images clés avant montage, relecteur séparé | Le spectateur cherche + 3-2-1 | Passager arrière (16 k, 9,5 ‰) puis rétro dégivrage (60 k, 14,5 ‰) : les deux meilleurs taux d'envoi après la clé morte. Le procédé a tenu deux fois sur deux. |
| 23/11 | Codage aveugle de 72 Reels ; dix règles ; manques (voix, humour, récit) | Gros plan d'objet à 0 s (11/12), lumière d'objet | **L'analyse la plus solide du projet** : elle a corrigé les lectures du 17/11. Les dix règles qui en sont sorties allaient au-delà de ce qu'elle prouvait. |
| 24/11 | Pièces fixes, contrôle vidéo, pantin stylisé, panel de 10 géants | Fluidité et finition | Main à midi 3,4 k, puis 20 ou 30 5,6 k, voyant bleu 2,4 k, un seul rétro 2,2 k : les quatre Reels passés par tous les contrôles restent entre 2,2 k et 5,6 k. |
| 25/11 | R26 attention ; « je savais pas comme ça » | Bloquer l'export sans relance | Pas de percée sur les Reels qui l'appliquent. |
| 26/11 | Ce qui fait percer (25 Reels, non aveugle) ; calibrage de l'œil (20 images) ; beauté (3 références) | Toi à ta place quand ça va mal à 0 s ; aucun film sous 17/20 d'accord | Le calibrage a donné 8/20 d'accord et surtout : h comprend 8 gagnants sur 10 et 6 ratés sur 10. **La lisibilité ne sépare pas.** La règle « aucun film sous 17/20 » a pourtant gelé la production jusqu'au 3/12. |
| 27/11 | Revue critique : bon sujet, récit, montage | Sept lectures du dépôt dépassent leurs données | Juste. Elle recommandait « un filtre de sujet court, une forme claire, beaucoup d'essais ». Ce n'est pas ce qui a suivi. |
| 27-28/11 | Test des freins (vitre au gel) ; recette révisée (triple hook, relances) | Recette révisée : > 35 % sur 20 Reels, confiance 30 % | Vitre 3,1 k, câbles 25 k IG + 76 k FB, levier 9,5 k : 1 sur 3 au-dessus de 10 k sur Instagram, 2 sur 3 sur l'une des deux plateformes. Trop tôt. |
| 3/12 | Rythme et taux ; lot 04 de sujets ; autonomie ; barre minimale câbles et pince | 4 par jour ne coûte rien par Reel | Juste avec la réserve écrite (rythme confondu avec la période). Eau 1,7 k, pot supprimé par h (sons), phares 2,1 k IG mais 31,7 k FB. |

## 3. Ce qui a tenu (à garder comme acquis)

| Acquis | Preuve | Confiance |
|---|---|---|
| Plancher d'audition ~2 000 vues IG, ~350 FB | 84 Reels, aucun ne descend nettement plus bas sauf incidents | 90 % |
| Le sort se joue en 3 h : ≥ 2 500 vues à H+3 → 10 sur 16 au-dessus de 10 k ; en dessous, 1 sur 31 | 27/11, 47 Reels | 75 % |
| Saison : sujet de froid 7/14 au-dessus de 10 k contre 6/37 | 27/11, p = 0,03, codage après coup | 65 % |
| Gros plan d'un objet à 0 s, scène sombre éclairée par l'objet | Codage aveugle 23/11 | 65 % |
| Les partages font la traîne (clé morte × 4,6 après H+24), pas le démarrage | 18/11 et 27/11 | 70 % |
| Deux familles envoyées : fonction cachée qui règle un problème, danger pour un proche ; les « ne fais pas ça » restent à 0,2-0,5 ‰ | 5 cas, après coup | 40 % |
| Un même sujet peut faire 2,4 k ou 80 k (volant v1/v2) : la forme compte, le sujet ne fixe pas le résultat | Une paire | 80 % sur le principe |
| Juges IA, part regardée à H+3, j'aime : ne prédisent pas | Chaque matin depuis le 31/10 | 85 % |
| Le volume ne coûte rien par Reel | 3/12, effectifs petits, confondu avec la période | 60 % |
| Technique : publication automatique IG + FB, relevés automatiques, voix Kore, export, couverture | Fonctionne depuis début novembre | 90 % |

## 4. Ce qui n'a pas tenu (à retirer des obligations s'il y est encore)

| Affirmation | Pourquoi elle tombe |
|---|---|
| Grille S/E/D/I, juges IA comme filtre | Corrélation ≈ 0 |
| Coupe de l'objet 7/7 ; nuit + coupe + sans mascotte = 0 flop | 9/12 et 8 flops à l'aveugle |
| Main à 0,3 s, fausse solution jouée, question à 0-3 s, danger à 0 s | Aucun ne sépare les vues ni l'abandon à 3 s à l'aveugle |
| Un plan par réplique (20/11), puis zéro coupe franche (22/11) | Deux règles opposées tirées de 1-2 Reels tiers |
| Effondrement du taux après le 16/11 | Démenti par cinq percées dans les quatre jours suivants |
| Effet série (3 Reels faibles réduisent l'audience) | Pas visible dans nos données |
| Lisibilité de l'image 0 comme filtre (calibrage 17/20) | h comprend 8/10 gagnants et 6/10 ratés |
| Finition et contrôles complets = niveau des gagnants | Quatre Reels « tout passé » du 24-25/11 entre 2,2 k et 5,6 k ; vitre sortie contre le relecteur au même niveau |
| Pronostics de Claude | 3 à 4 fois trop hauts ; lecture à H+3 juste 1 fois sur 2 |
| Objectif « 90 % > 100 k » | 2,4 % observés |

## 5. Les erreurs de méthode qui reviennent

1. **Lire les gagnants après coup, puis en faire une règle obligatoire.** Le schéma s'est répété au moins huit fois (17/11, 20/11, 22/11, 24/11, 26/11 deux fois, 3/12). Chaque fois que le motif a été recodé à l'aveugle, il s'est affaibli ou a disparu. La revue du 27/11 l'a écrit noir sur blanc ; la barre minimale du 3/12 reprend pourtant le même geste (comparer à deux gagnants choisis).
2. **Additionner les règles au lieu de les remplacer.** La règle « une règle nouvelle remplace une ligne ou n'entre pas » existe depuis le 21/11. La recette fait 20 Ko, les verrous R01-R26 bloquent l'export. Résultat mesurable : de 4,4 Reels par jour (phase C) à 0,8 (phase D).
3. **Conclure sur 3 à 13 Reels.** « Effondrement » sur 13 Reels, « transformation × 31 » sur une paire, « test des freins » sur un film. Avec un taux de base de 1 sur 5 et une variance énorme (les 5 premiers Reels font 60 % des vues), il faut une vingtaine de Reels pour voir un écart de taux de 20 points.
4. **Confondre la période et la méthode.** Les percées tombent toutes entre le 14 et le 23/11 : premier froid américain, compte neuf, volume maximal. Aucune analyse n'a pu séparer ces trois causes, et plusieurs ont attribué le succès à la forme seule.
5. **Optimiser la mauvaise plateforme.** Toutes les analyses portent sur Instagram ; la moitié des vues récentes vient de Facebook.
6. **Tenue du dépôt qui décroche.** Journal muet du 28/11 au 3/12, panneau `A_FAIRE_H.md` périmé, mémoire déjà ménagée deux fois. Le coût de lecture au démarrage de chaque fil monte, le temps de production baisse.

Position minoritaire que je défends (confiance 55 %) : depuis le 23/11, le projet aurait eu plus de percées en ne faisant **aucune** nouvelle analyse et en produisant 3-4 Reels de saison par jour dans la forme du 13-23/11. Ce qui me ferait changer d'avis : 20 Reels produits ainsi qui restent sous 1 sur 10 au-dessus de 10 k.

## 6. Ce qu'on n'a pas analysé

- **Facebook** : quels Reels y percent, pourquoi ils diffèrent d'Instagram (câbles 76 k contre pince 1,3 k), à quelle heure, quel public. Bloqué en partie par le jeton sans `read_insights` (seules les vues remontent).
- **La première heure** : le tri se fait avant H+3 et nos relevés ne la voient pas.
- **La saison qui revient** : décembre-février est la période où nos sujets de froid ont marché ; aucune liste de sujets d'hiver n'a été préparée pour cette fenêtre.
- **Coût par percée** : tokens et heures de fil par Reel, rapportés aux vues ; seul le début (octobre) est mesuré dans `mesures/chaine.csv`.
- **Abonnés** : 393 sur Instagram après 900 k vues ; aucune analyse de ce qui convertit (le mini-guide « comment GUIDE » est resté en attente).

## 7. Actions, dans l'ordre

| # | Action | Qui | Comment savoir si ça marche |
|---|---|---|---|
| 1 | Lever le lien entre le gel de production et le calibrage 17/20 (son résultat montre que la lisibilité ne sépare pas) ; garder la pause « pas de film sans voix ni sons Mixkit » décidée le 3/12 | h décide | Une phrase de h ; la routine du matin produit à nouveau |
| 2 | Préparer un lot de 20 sujets d'hiver (froid, neige, batterie, buée, dégivrage), filtrés par trois questions seulement : saison, enjeu (panne, argent, corps, proche), vécu cette semaine | Claude, soumis en lot à h | h accepte au moins 8 sujets sur 20 |
| 3 | Produire 3-4 Reels par jour dans la forme du 13-23/11 (objet en gros plan à 0 s, scène sombre, voix Kore, sons Mixkit), sans ajouter de règle | Claude | Sur 20 Reels : 4 ou plus au-dessus de 10 k sur IG ou FB = la cible tient ; 1 ou moins = la forme ou la saison ne suffit plus |
| 4 | Lire H+3 de chaque Reel ; sous 2 500 vues, ne pas y revenir et passer au suivant | Claude | La règle est déjà mesurée (1 sur 31 remonte) |
| 5 | Geler toute nouvelle règle obligatoire : une observation entre comme conseil ; elle ne devient obligatoire qu'après un codage à l'aveugle sur au moins 30 Reels | h décide | Aucune ligne ajoutée aux verrous pendant les 20 Reels |
| 6 | Première analyse Facebook (60 Reels relevés) : comparer IG et FB par Reel, heure, sujet | Claude | Un document d'une page ; une décision de h sur l'heure ou le format FB |
| 7 | Refaire le jeton de Page Facebook avec `read_insights` | h (geste à la main, déjà décrit dans `A_FAIRE_H.md`) | Les relevés FB ne renvoient plus 403 |
| 8 | Nettoyer `episodes/A_FAIRE_H.md` (garder les 3-4 actions encore vivantes) et reprendre le journal à chaque avancée | Claude | Le panneau montre ≤ 6 actions toutes datées de la semaine |

Révision : refaire ce bilan après les 20 prochains Reels, pas avant.
