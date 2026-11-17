# Identité de la chaîne FR : propositions du 15/11/2026

Suite de l'analyse `docs/chaine_fr/reference_cheat_codes_2026-11-15.md` (h, 15/11 : « ok go tous »). Propositions à
valider par h avant toute généralisation dans `studio/runtime/elements/flat2d_fr.js`.

| Fichier | Ce qu'il fait | Sortie (fichiers du projet) |
|---|---|---|
| `perso.html` + `shot.js` | 3 personnages en papier découpé (A Paul, B Léa, C Bob), 5 expressions et 3 situations : `node shot.js $PWD/perso.html A B C` | `identite_fr/personnage/perso_{A,B,C}.png` |
| `mini.html` + `shotm.js` | 3 miniatures de l'ép. 1 sur la règle « un seul élément tranche » : `node shotm.js $PWD/mini.html` | `identite_fr/miniatures_ep1/mini_{1,2,3}.png` |
| `duel_debit.py` | même paragraphe (c3p3) à 2,7 / 3,0 mots/s et nouvelle prise à 3,0 | `voix/_duel_debit/` |

Dessins originaux du dépôt (aucune image générée) ; palette et ombre portée reprises de `flat2d_fr.js`.
