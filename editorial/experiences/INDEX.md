# Historique de nos expériences

Une ligne par contenu publié depuis la grille rétention (14/11). Fiche détaillée : `<id>.md` (gabarit `GABARIT.md`).
Mécanismes : numéros de `../mecanismes.md`. Comparer toujours **au même âge** (H+24, H+72) et dans la même unité.

| Reel | Sortie IG (Paris / NY) | Angle · mécanismes | Hook (1re phrase) | Hypothèse avant | Résultat | Lecture |
|---|---|---|---|---|---|---|
| [en_ep44_jumpstart](en_ep44_jumpstart.md) · dernière pince | 14/11 22:28 / 16:28 sam. | croyance renversée · 1 5 8 11 13 | « Think about where your last clamp went. » | ≥ 55 %, ≥ 1 ‰ (H+72) | ≈ H+13 : 95,6 k vues, ≈ 72 % de la durée, abandon 22,6 %, partages 0,4 %, enreg. 0,5 % | **succès** (≈ ×40) ; envois faibles |
| [en_ep45_frozendoor](en_ep45_frozendoor.md) · portière gelée | 15/11 04:17 / 22:17 | croyance renversée · 1 11 | « Car door frozen shut? You know the move… » | > 56 %, > 2 400 touchés (H+3) | ≈ H+9 : 2,6 k vues, ≈ 45 %, abandon 30,1 %, partages 0,1 % | **échec** : sujet sans doute réel, 0 s illisible |
| [en_ep46_garagewarmup](en_ep46_garagewarmup.md) · garage V2 | 15/11 14:55 / 08:55 | croyance renversée · 1 5 8 9 15 | « Garage door wide open… so it's safe… right? » | > 56 %, > 2 400 (H+3) ; enreg. > 1 %, partages > 0,5 % (H+24) | à relever 17:55 | — |
| [en_ep47_tireage](en_ep47_tireage.md) · âge des pneus | 15/11 16:45 / 10:45 | défi A/B · 2 3 10 11 15 | « Which of these tires is seven years older? » | > 56 %, > 2 400 (H+3) ; enreg. > 0,5 %, partages ≥ 1 ‰ | à relever 19:45 | — |

## Ce que le tableau dit à ce jour (15/11, n = 2 mesurés)
- **Observation** : le même mécanisme (croyance renversée) a donné le meilleur et un des pires résultats. Le sujet (doute
  réel, enjeu, situation vécue) et l'image à 0 s pèsent au moins autant que la structure.
- **Observation** : notre écart avec les comptes qui percent est sur l'**envoi** et l'**enregistrement**, pas sur
  l'accroche (pince 22 % d'abandon, au niveau d'un compte à 300 k vues).
- **Hypothèse à tester** : un angle qui n'est pas la croyance renversée (A/B, mystère visuel) sur un sujet à fort enjeu
  pour un proche fait monter les envois. Pneus = premier test.
- **À éviter dans la lecture** : trois Reels le 15/11, sortis à des heures différentes et peut-être concurrents dans le
  même lot d'essai ; comparer surtout H+24 et H+72.

## Avant la grille (repères)
Shorts EN ép. 25-33 : record ép. 29 (filet) 10 986 vues, 72 %, 1,55 ‰. Reels du 13-14/11 (clim, pression des pneus,
rétroviseur, clé morte, essence, freins, volant) : 1 600 à 2 900 vues, 44-56 % ; médiane IG 50 % regardé, 0,5 ‰ partages
(n = 27). Détail : `../../mesures/stats_reels.csv`, `/mnt/project-files/recherche/grille_retention_approfondie_2026-11-15.md` § 8.

## Refusés par h avant publication (contre-exemples)
- Pédale coincée (`essais/pedale/`, 15/11 00:42) : urgence rare non vécue, 11 plans hachés, scénario en liste de « pas ça ».
- Phares fantômes (`essais/phares_fantomes/`, 15/11 18:08, premier Reel en autonomie) : « le sujet est nul, il ne crée pas d'urgence » ; doublon de l'ép. 21 (2 113 vues) non vu.
- Bouchon du radiateur (`essais/radiateur/`, 15/11 01:09) : son bricolé, validation sur 3 images sautée.
- Portière v1-v4, garage V1 : voir leurs fiches.

## Où trouver les chiffres
- Automatique : `tools/stats_reels.py` (tournée du Mac, toutes les heures pendant 8 jours) → `mesures/stats_reels.csv`
  sur main ; à relire depuis le cloud après `git pull`. Si le Mac n'a rien poussé : demander à h la capture « Ce qui influe
  sur vos vues » et la courbe de rétention du Reel.
- Unités : le panneau IG compte en **% des comptes touchés** (pince : 304 enregistrements / 59 702 comptes ≈ 0,5 %) ;
  l'API et nos anciens seuils en **‰ des vues**. Écrire l'unité à chaque chiffre.
