# Test de durée : 5 Reels longs contre 5 Reels courts (plan, 6/12/2026) — LANCÉ le 6/12 sur le go de h (tirage : `2026-12-06_test_duree_tirage.md`)

> **ARRÊTÉ le 8/12/2026 à 23:17 Bruxelles, à 1 paire sur 5 (h, « ok design » de la V2).** Aucun verdict : voir `2026-12-06_test_duree_tirage.md`.

Action 5 du méta-audit du 6/12 (collé par h le 6/12 19:59 Bruxelles ; `2026-12-06_meta_audit.md`). Rien ne se lance sans un « go test durée » écrit de h.

## Pourquoi
La règle « 40 à 60 s » (recette, 6/12) vient seulement des comptes des autres. Chez nous : aucun Reel au-delà de 45 s ; percées IG à H+24 par durée (`mesures/durees_reels.csv`, recalcul `python3 tools/double_lecture.py --verif`) : moins de 25 s 3/13, 25-32 s 9/37, 32-45 s 1/8 ; rho durée-vues 0,14. On ne sait donc rien de la plage 45-55 s, et la plage 32-45 s ne fait pas mieux. Un seul test franc tranche, au lieu d'une règle.

## Protocole
- **Bras L** : 5 Reels de 45 à 55 s. **Bras C** : 5 Reels de 20 à 30 s. Durée mesurée sur l'export (`ffprobe`), notée dans CONTROLE.md.
- **Appariement** : 5 jours, un Reel de chaque bras le même jour, tous deux dans le créneau 14-20 h Bruxelles, à au moins 2 h d'écart ; l'ordre L/C tiré à pile ou face chaque jour (noté avant la sortie), pour ne pas donner toujours la meilleure heure au même bras.
- **Sujets** : 10 sujets tirés d'un même lot accepté, affectés au hasard aux bras (tirage noté au pitch), pour que la durée ne suive pas le sujet. Pas deux versions du même sujet (deux Reels quasi identiques le même jour se cannibalisent).
- **Le reste égal** : recette du jour, voix Kore, sons Mixkit, même DA. Le bras L ne remplit pas avec du vide : la matière en plus vient du sujet (seconde révélation, conséquence, mesure) ; un Reel L qui ne tient pas 45 s sans remplissage change de sujet avant production.
- **Traits codés avant la sortie** (`tools/codage_prealable.py ajouter`), comme pour tout Reel.

## Mesure et verdict
- Par Reel : vues IG à H+24, vues FB à H+24 et au dernier relevé, part regardée, durée moyenne regardée (`tools/double_lecture.py <id>` et `mesures/stats_reels.csv`).
- **Critère principal** : somme des rangs (Mann-Whitney) des vues FB à H+24, puis IG à H+24, bras L contre bras C. Avec 5 contre 5, seul un écart net se verra : L gagne si ses 5 Reels ont une médiane au moins 2 fois celle de C sur les deux plateformes, ou 4 duels du jour sur 5.
- **Annoncé avant** (pronostic de Claude, confiance 60 %) : pas d'écart net ; si écart, plutôt en faveur du court sur IG (l'abandon pèse plus sur 50 s). Ce qui me ferait changer : L gagne 4 duels sur 5 sur FB.
- **Conséquence** : L gagne → durée 45-55 s par défaut ; C gagne ou pas d'écart → durée libre, celle que l'histoire demande, sans repère de mots.
- Coût : 10 Reels qui seraient sortis de toute façon au rythme actuel ; aucun outil nouveau.
