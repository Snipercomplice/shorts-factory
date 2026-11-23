# La base des procédés : où le moteur pioche, étape par étape (plan et mode d'emploi, 22/11/2026)

Demande de h (22/11 22:40-22:43 Bruxelles) : « tout ça doit être dans une giga base de données, avec le moteur qui peut piocher ce qu'il faut pour chaque reel » ; « le but est de tout organiser pour que le moteur pioche ce dont il a besoin au bon moment ».

## 1. Le problème à résoudre
Le savoir du projet est en prose : 15 pages de bibliothèque, ~40 analyses dans `recherche/`, la mémoire, le journal (620 Ko), `regles_film.json`. Un humain peut le lire ; un moteur ne peut pas en tirer, au moment d'écrire l'étape 4 d'un Reel, les trois choses qui ont servi à l'étape 4 avec leur preuve. Résultat observé : on relit tout (cher), ou on oublie (régression du 21-22/11), ou on empile tout (la « bouillie » du 20/11).

Il faut donc trois choses : une **unité** (la fiche), une **adresse** (l'étape de la recette et le type de sujet), et une **boucle** qui dit si la fiche a marché (les stats à H+24).

## 2. Qui est « le moteur »
Aujourd'hui, les Reels qui sortent sont faits à la main par un fil Claude (skill `film-canvas`, recette en dix règles du 23/11), pas par `moteur_scripts.py` ni `moteur_realisateur.py` (peu utilisés depuis le 19/11). La base sert donc d'abord **le fil Claude qui produit**, et ensuite les scripts :
- **fil Claude** : au pitch et à chaque étape, `python3 tools/procedes.py brief --sujet …` (ou `etape N`) ; il lit 2 à 3 Ko par étape (une quinzaine pour le brief entier) au lieu de relire la bibliothèque et le journal ;
- **moteur à scripts** : ses prompts reçoivent les fonctions des fiches des étapes 2 à 5 (`bloc_procedes`, d'après `"types"` du pitch) ;
- **moteur réalisateur** : ses règles sont du code (R-coupe, R-creux…) ; les fiches `coupe-objet` et `creux-puis-pic` en portent la preuve. Rien à brancher tant qu'il ne sert pas.

## 3. Trois sortes d'entrées, jamais mélangées
| Sorte | Où | Rôle | Le moteur… |
|---|---|---|---|
| **Obligation** | `editorial/regles_film.json` (R01…R25) | ce que tout film tient | les rappelle à leur étape ; `tools/verrou_regles.py` bloque l'export |
| **Procédé** | `editorial/procedes/<id>.json`, `"type": "procede"` | un choix possible, prouvé ou non | en propose **3 au plus** par étape ; on en garde 0 à 2 |
| **Piège** | même dossier, `"type": "piege"` | ce qui a raté chez nous ou qu'on sait faux | les affiche toujours à leur étape |

Une fiche peut porter la preuve d'une obligation (`"regle": "R20"`) : elle s'affiche alors avec l'obligation, pas dans les choix.
Une fiche dont l'effet est mesuré nul (`"effet": "neutre"`, ex. « Dad's trick ») n'est jamais proposée : elle est listée « ne compte pas dessus ».

## 4. Une fiche
Un fichier JSON par fiche (un fil qui ajoute une fiche ne touche pas aux autres : peu de conflits entre fils).
```json
{
 "id": "main-dans-le-geste",                 // = nom du fichier
 "nom": "À 0,3 s, une main agit sur l'objet, la décision encore ouverte",
 "type": "procede",                           // procede | piege
 "etapes": [2, 5],                            // 1 sujet … 6 peau, 7 publication (editorial/recette.md)
 "fonction": "Le spectateur est mis à sa place, au moment de décider…",   // ce que ça FAIT au spectateur, une phrase
 "quand": "…", "eviter": "…",
 "exemples": ["volant v2 : la main sur la clé…"],   // comment on l'a fait, jamais une tournure à recopier
 "sujets_pour": ["geste_quotidien", "bouton"],      // vocabulaire fermé : SUJETS dans tools/procedes.py
 "sujets_contre": [],
 "preuve": {"niveau": "nous",                 // nous (nos chiffres) | ailleurs (vu chez d'autres) | idee
            "effet": "positif",               // positif | neutre | negatif
            "confiance": 0.5, "resume": "5 films sur 9…", "sources": ["recherche/2026-11-20_assemblage_gateau.md"]},
 "reels": {"avec": ["en_ep44_jumpstart", …], "sans": […], "complet": true},
 "regle": "R20",                              // facultatif : preuve d'une obligation
 "decision_h": "h 22/11 …",                   // facultatif : la décision de h qui l'a installée
 "statut": "actif",                           // actif | en_test | retire
 "maj": "2026-11-22"
}
```
**La règle d'honnêteté** (`reels.complet`) : les chiffres d'un groupe de Reels ne sont calculés que si le groupe est codé **en entier** (tous les Reels qui ont le trait, pas seulement les gagnants). Une liste de gagnants choisis après coup donne toujours « 5/5 > 10 k » : elle s'affiche comme exemples, et la vraie proportion reste dans `resume`. Les Reels notés **avant publication** dans `CONTROLE.md` comptent toujours : c'est la seule mesure sans biais.

## 5. Comment le moteur interroge la base
```
python3 tools/procedes.py brief --sujet geste_quotidien,enjeu_panne --sortie essais/<film>/PROCEDES.md
python3 tools/procedes.py etape 4 --sujet bouton
python3 tools/procedes.py fiche coupe-objet        # tout, avec chiffres recalculés
python3 tools/procedes.py chercher jauge
```
Classement des procédés d'une étape : niveau de preuve (nous 3, ailleurs 2, idée 1) × confiance, + 0,5 par type de sujet en commun. Écartés : `sujets_contre` qui touche le sujet, `statut` retiré, effet neutre. Plafond : 3. Les chiffres (vues Instagram au premier relevé ≥ 24 h, partages ‰ de la portée) sont recalculés depuis `mesures/stats_reels.csv` à chaque appel : rien n'est recopié à la main.

## 6. La boucle : la base apprend de chaque Reel
1. Au pitch, le fil lance `brief` et choisit ; il écrit dans `essais/<film>/CONTROLE.md` une ligne `Procédés : id1, id2, id3` (ou `Procédés : aucun`). `verrou_regles.py` avertit si elle manque (non bloquant ; bloquant seulement si h le décide).
2. À H+24, `python3 tools/procedes.py bilan` relie chaque fiche à ses Reels (id `en_epNN` lu dans le CONTROLE.md) et compare à la médiane du compte (2,6 k au 22/11). Il signale « À REVOIR » quand une fiche positive tombe sous la médiane sur 3 Reels ou plus, ou qu'un piège fait plus du double.
3. Une alerte ne change rien seule : un fil relit, puis change `confiance`, `effet` ou `statut` dans la même PR que sa ligne au journal.
4. Toute nouvelle analyse (`recherche/…`) finit par ses fiches : un procédé = une fiche, avec sa source. La bibliothèque reste l'index des documents ; la base est l'index des **choses apprises**.

Limite à connaître : ~75 Reels en tout, 1 sur 4 au-dessus de 10 k. Une fiche ne sera « prouvée » qu'après une dizaine d'usages notés. La base sert d'abord à ne pas oublier et à ne pas empiler ; elle ne prédit pas un Reel.

## 7. Ce qui n'y entre pas
Les décisions de rythme, de publication, de droits et de secrets (lecons_actives, CLAUDE.md) ; les faits d'un sujet (sources dans le pitch) ; les tournures toutes faites (règle « fonctions, pas formules », h 19/11). Une fiche sans source n'entre pas ; `valider` la refuse.

## 8. Remplissage et suite
- 22/11 (PR #584) : 38 fiches tirées des analyses des gagnants (17/11), de l'assemblage (20/11), de la période pince, de McKeaveney, des décortiquages du 20/11, de la vidéo Pentiminax, de la recette et des filtres du 22/11.
- 22/11 soir : les 17 mécanismes et 7 anti-mécanismes de `editorial/mecanismes.md` (+19 fiches), puis les ~25 Reels décortiqués `recherche/reel_*/analyse.md` (+10 fiches, 4 fiches enrichies). **67 fiches.**
- Tension à connaître, gardée telle quelle : à l'étape 1, `enjeu-corps-panne-argent` (nos gagnants : la perte) et `gain-ressenti-mesure` (@howitactually : le gain) proposent deux angles opposés pour le même objet. Le pitch choisit l'un des deux ; la base dira lequel tient chez nous.
- 23/11 : recodage **en entier et à l'aveugle** fait (`tools/codage_aveugle.py`, `recherche/2026-11-23_codage_aveugle_reels.md`) : 72 Reels, 20 traits ; 10 fiches recalibrées (listes de Reels complètes), `gros-plan-objet-0s` et `piege-titre-ecrit-0s` ajoutées. **69 fiches.** Le test suivant est prospectif : noter les traits AVANT publication.
- Reste à faire (ancien) : recoder **en entier et à l'aveugle** (tous les Reels, planches sans chiffres) les traits dont on n'a que les gagnants : coupe, nuit, un seul lieu, fausse solution jouée ; passer `bibliotheque/viralite.md`, `montage_mise_en_scene.md` et le son en fiches quand un fil y touche.
