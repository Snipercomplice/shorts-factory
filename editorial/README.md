# Cerveau éditorial

Ce dossier sert à **décider quoi faire et pourquoi**, avant le moteur (film Canvas, voix, montage) et après la publication.
Mode d'emploi : skill `.claude/skills/cerveau-editorial/SKILL.md` (mandat de h du 15/11/2026).

```
        ┌────────────── apprendre (H+3, H+24, H+72) ──────────────┐
        ▼                                                          │
 audiences.md ─► mecanismes.md ─► selection/<date>.md ─► film-canvas ─► h évalue ─► publication ─► experiences/<id>.md
 (qui regarde)   (répertoire       (pitch 10 lignes,      (moteur fiable)  (feu vert          (hypothèses écrites avant,
                  d'angles)          accepté par h)                          avec heure)        stats après)
```

| Fichier | Rôle | Taille visée |
|---|---|---|
| [audiences.md](audiences.md) | ce que chaque chaîne sait de son spectateur : ce qu'il croit, vit, craint ; faits et suppositions séparés | 1 section par chaîne |
| [mecanismes.md](mecanismes.md) | bibliothèque créative : mécanismes vus chez des créateurs performants, ce qu'ils font dans la tête du spectateur, exemples, limites, statut chez nous | ≤ 25 mécanismes ; on fusionne plutôt qu'on empile |
| [recette.md](recette.md) | **la** règle d'écriture : une chaîne de six étapes (sujet, moment, croyance, preuve, geste, peau), un test chacune ; en test depuis le 21/11 (h) | verdict sur 8 Reels (3 > 10 k confirme, ≤ 1 réfute), avec h ; une décision de h s'y recopie avec `en_vigueur.json` |
| [archive/](archive/) | règlement du 16/11 et recette du 17/11 (six temps, R1-R5), remplacés par la recette en chaîne | ne se relit pas pour produire |
| [experiences/INDEX.md](experiences/INDEX.md) | tableau de tous nos essais publiés : angle, mécanismes, hypothèse, résultat | 1 ligne par contenu |
| [experiences/](experiences/) | une fiche par contenu publié (gabarit `GABARIT.md`) | ≤ 4 Ko par fiche |
| [selection/](selection/) | une fiche de sélection par contenu à produire (gabarit `GABARIT.md`) | 1 fichier, aucun rendu |

Principes :
- **Léger.** Pas de score, pas de base de données : des fichiers courts qu'on relit vraiment. Une fiche qui dépasse 4 Ko
  se résume.
- **Générique.** L'automobile est le premier terrain. Une autre chaîne ajoute sa section dans `audiences.md` ; tout le
  reste se réutilise tel quel.
- **Honnête.** Chaque affirmation porte son statut : *fait* (mesuré, sourcé), *observation* (vu sur nos chiffres, n petit),
  *hypothèse* (explication non testée). Une règle validée ne l'est que par h.
- Les recherches détaillées restent dans `recherche/` et `/mnt/project-files/recherche/` ; ici on n'en garde que le
  mécanisme et le lien.
