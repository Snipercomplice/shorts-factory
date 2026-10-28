---
name: analyse-shorts
description: Analyser les chiffres des shorts publiés (bilan à 2 semaines, point hebdomadaire) ou diagnostiquer pourquoi un short a fait moins que les autres, et en tirer des actions testables une par une. À utiliser pour « bilan », « analyse la chaîne », « pourquoi ce short a flop ».
---

# analyse-shorts

Idée reprise du « pack YouTube » de La Fabrik (skill `youtube-analyse-chaine`), réécrite pour nos Shorts et branchée sur notre bilan ; leur texte n'est pas copié. Ne publie et ne modifie rien sur les chaînes : on écrit un rapport.

## Entrées
- `production/chaine.md`, puis `strategie/bilan_2_semaines.md` (/mnt/project-files/) : indicateurs et seuils fixés avant de publier.
- `production/suivi_shorts.csv` : une ligne par short, par plateforme et par relevé (`J+2`, `J+7`). L'utilisateur envoie ses chiffres de YouTube Studio (captures ou texte) : les recopier dans le fichier, colonne `source` = « studio » ou « capture du JJ/MM ». Une case non relevée reste vide, jamais estimée.
- Pour chaque short : `episodes/<id>/script.json` (accroche, type d'accroche) et `statut.json` (créneau).

## Règles
- **Les calculs viennent de `tools/analyse_suivi.py`**, jamais d'un calcul de tête. Recopier sa sortie dans le rapport.
- La chaîne se compare à elle-même : médiane de nos shorts, multiple « vues ÷ médiane » (outlier ≥ 3, en retrait ≤ 0,5). Les seuils de `bilan_2_semaines.md` sont des points de départ, à recaler sur nos chiffres.
- **Moins de 5 shorts comparables : aucune conclusion**, seulement des constats. Un groupe (créneau, thème, type d'accroche) ne se compare à un autre que si chacun a au moins 5 shorts.
- Pas de décision sur un short avant J+7 ; pas de bilan avant 14 jours et 10 shorts.
- Séparer **fait** (cité avec son chiffre) et **hypothèse** (écrite « probablement »).
- **Une variable à la fois** : chaque action ne change qu'une chose, pour qu'on sache ce qui a joué.
- Ne pas comparer les multiples de TikTok à ceux de YouTube.

## A. Bilan (à 2 semaines, puis chaque semaine)
```
python3 tools/analyse_suivi.py --jour J+7
python3 tools/analyse_suivi.py --jour J+7 --plateforme tiktok    # si relevé
```
1. **Données** : nombre de shorts, ce qui manque.
2. **Classement** : médianes, outliers, shorts en retrait.
3. **Diagnostic** par étape, avec le seuil du bilan :
   - « choisi de regarder » faible : l'accroche (première image, titre affiché, première phrase) ;
   - « pourcentage regardé » faible : le rythme ou la voix (où ça décroche, si la courbe de rétention est fournie) ;
   - beaucoup de vues mais peu d'abonnés : la promesse de la chaîne n'est pas visible ;
   - partages et commentaires : ce qui fait voyager le short.
4. **Ce que les outliers ont en commun** (accroche, thème, premier visuel, créneau) et ce qui n'est pas transférable (un sujet d'actualité, un hasard de diffusion).
5. **5 actions** au plus, classées par effet attendu puis par effort, chacune avec : ce qu'on change, sur quels shorts, l'indicateur qui tranche, et quand on le relit.
6. **Décision** selon `bilan_2_semaines.md` (monter le volume, changer l'accroche, changer le rythme, changer de format).

## B. Diagnostic d'un short (« pourquoi il a flop »)
À partir de J+2, mieux à J+7 :
```
python3 tools/analyse_suivi.py --jour J+7 --episode <id>
```
1. Trouver **l'étape qui casse** en comparant le short à la médiane des autres : choisi de regarder, puis pourcentage regardé, puis partages et abonnés. La première étape nettement sous la médiane (écart d'au moins 25 %) est la cause n°1 ; s'il n'y en a pas, le dire (souvent la distribution, pas le short).
2. Relire ce qui pilote cette étape dans le short : accroche et première image pour la première ; script et rythme (`check_script.py`) pour la deuxième ; question de fin et sujet pour la troisième.
3. **Une cause, un correctif d'une ligne**, appliqué au prochain short qui le permet (noter lequel), jamais aux deux shorts du jour à la fois.
4. Ajouter une ligne à `production/analyses/journal_corrections.md` : date, short, cause, correctif, short qui le teste, résultat (rempli au relevé suivant).

## Rendre
`production/analyses/AAAA-MM-JJ.md` (bilan) ou `production/analyses/AAAA-MM-JJ_<id>.md` (diagnostic), avec la sortie de `analyse_suivi.py`, puis une entrée dans `/mnt/project-files/journal.md`. Si le bilan change une règle de la chaîne, proposer la modification de `production/chaine.md` à l'utilisateur ; ne pas l'écrire sans son accord.

Contrôle : chaque conclusion cite son chiffre ; hypothèses marquées ; chaque action a son test et son indicateur.
