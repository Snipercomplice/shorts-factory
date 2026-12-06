# Méta-audit : toutes les trouvailles du projet, vérifiées contre les chiffres (6/12/2026)

Texte collé par h le 6/12 à 19:59 Bruxelles ; appliqué par le fil « Appliquer le méta-audit du 6/12 ». Recalcul sur `mesures/stats_reels.csv` (commit aa79fd8, relevé du 6/12 17:00 UTC). Les scripts annoncés (`meta_audit_2026-12-06/`) n'étaient pas dans les fichiers du projet : les repères principaux sont refaits par `python3 tools/double_lecture.py --verif` (et `--retro`).

## Verdict
Sur 24 trouvailles : 8 tiennent, 5 contredites par les Reels sortis depuis, 11 non prouvées. Ce qui tient concerne la mesure (lire un Reel tôt, Facebook qui décide, taux de percée stable) ; ce qui ne tient pas concerne la fabrication (saison, image envoûtante, montage en 7 plans, durée, règles d'écriture).

## Ce qui tient (confiance de l'audit : 85 % pour 1 à 6)
1. Taux de percée IG constant depuis le 14/11 : 0/27 avant, 11/43 (26 %) du 14 au 22/11, 3/11 (27 %) depuis le 23/11. Aucune règle ajoutée après le 14/11 ne l'a déplacé.
2. 4 000 vues IG à H+3 : bon indicateur (9/10 au-dessus, 3/61 en dessous), pas une règle (prospectif 7/9 ; levier 6 938 → 9 260 ; bouteille 2 654 → 10 692).
3. Croissance H+3 → H+6 sous 1,10 : 0 percée sur 36.
4. IG à H+1,5 sous 2 000 : 1 percée sur 41 ; AUC 0,89.
5. Facebook : H+3 ne dit rien (AUC 0,52), H+12 prédit (0,97 annoncé).
6. Facebook fait les abonnés (23/11-4/12 : FB +1 011, IG +141 ; 4-6/12 : FB +653, IG +8) et choisit d'autres Reels (rho IG-FB 0,29).
7. Nos jugements avant sortie ne prédisent pas (bouteille « pas au niveau » : 65 294 FB ; canette « on tient quelque chose » : 1 993 IG) ; juge Gemini noté 8-9 partout.
8. La rétention ne suffit pas (rho part regardée-vues 0,47 ; canette 85 % regardé, 1 993 vues).

## Contredit
Saison (hiver 1/6 depuis le 28/11) ; image envoûtante (pleins phares 1 707) ; montage canette (1 993) ; « sous le standard câbles-pince, inutile de tester » (bouteille 65 294 FB) ; copier la forme d'une virale (duel en plan-séquence, sous 2 000 à H+1,5 deux fois).

## Non prouvé
Gros plan et lumière de l'objet (fondent à période égale), 4 Reels/jour sans coût, mouvement 0-3 s (rétention seulement), règles de l'oreille, durée 40-60 s, triple hook / pari / relance, geste ordinaire, décor pauvre, créneau FB 14-20 h (5/25 contre 0/36, choisi après coup), série, doctrine changeante.

## Contre-vérification du fil (6/12, `tools/double_lecture.py`)
- Confirmés à un Reel près : taux par période 0/26, 12/44, 2/10 (frontière de jour UTC contre Bruxelles) ; IG H+1,5 : 1/41 sous 2 000, AUC 0,89 sur 67 ; FB H+3 AUC 0,52 ; durées 3/13, 9/37, 1/8, aucun au-delà de 45 s.
- **Nuance sur Facebook H+12** : AUC 0,90 ici (0,97 dans l'audit), mais sur 3 percées FB seulement. Surtout, aucun seuil à H+12 ne sépare : les phares d'en face avaient 807 vues FB à H+12, 25 042 à H+24, 87 007 au final. Une règle « raté si IG < 2 000 à H+1,5 et FB faible à H+12 » aurait jeté la meilleure percée FB du mois. FB H+24 sépare mieux (AUC 0,98 ; seuil 3 000 : 3 percées sur 4 au-dessus, 0 raté sur 31). Appliqué : FB lu à H+12 comme signal, décidé à H+24.
- **Nuance sur le critère de l'action 1** (« ces lectures annoncent juste le verdict H+24 dans 9 cas sur 10 ») : hors d'atteinte par construction. En rétrospectif sur 42 Reels, la double lecture classe 12 ratés sans erreur (0 percée parmi eux), mais ses 30 « percée possible » ne percent qu'à 13. Critère retenu : aucun Reel classé raté ne perce sur les 10 prochains.

## Actions et où elles sont appliquées
1. Deux lectures écrites, raté seulement si les deux ratent : `editorial/recette.md` (« Les vérifications »), `tools/double_lecture.py`.
2. Plus de blocage sur avis de forme : `tools/verrou_regles.py` (R02, R24, R25, comparaison aux gagnants en avertissements), barre câbles-pince maintenue BLOQUANTE par h (carte du 6/12 20:20 « Fusionner, barre câbles-pince bloquante » ; R29 dans le verrou). Restent bloquants : voix Kore, Mixkit, source vérifiée, défauts techniques (R26 `tools/attention.py`).
3. Créneau 14-20 h Bruxelles par défaut, heure notée : R28 (`editorial/regles_film.json`).
4. Sortis des obligations : saison comme tri, 4 000 à H+3 comme décision, durée 40-60 s (`recette.md`, `tools/style_script.py`).
5. Test de durée 5 contre 5 : plan `2026-12-06_test_duree_5_contre_5.md`, non lancé (attend h).
6. Traits codés avant la sortie : R27, `tools/codage_prealable.py`, `mesures/codage_prealable.csv`.
