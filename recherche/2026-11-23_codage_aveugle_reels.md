# Traits des gagnants recodés à l'aveugle sur tous les Reels publiés (23/11/2026)

Demande : h, 22/11 (« tu es un expert, agis en tant que tel »), relayée par le coordinateur. Les traits des gagnants (coupe, nuit, un seul lieu, main à 0 s…) n'étaient « prouvés » que sur des gagnants choisis après coup. Ici, **tous** les Reels Instagram publiés sont codés sans que le codeur voie le titre, les chiffres ou l'identifiant. Les stats ne sont lues qu'ensuite.

## Méthode
- **72 Reels** (ép. 7 à 96, hors ép. 4 et 6 dont la vidéo publiée est introuvable). La vidéo publiée vient de la branche `tmp/export-<id>` (sinon `statut.json`). Pour chaque Reel : une planche de 12 images (0 ; 0,3 ; 0,6 ; 1 ; 1,5 ; 2 ; 3 s, puis 5 images jusqu'à la fin) et un mp4 réduit avec le son. Code anonyme R01…R74 tiré au sort. Planches : `/mnt/project-files/recherche/codage_aveugle_2026-11-22/planches/`.
- **Codeurs** : des modèles Gemini, qui ne connaissent pas nos stats. Claude n'a rien codé, parce qu'il connaît les gagnants. La grille (20 traits, définitions de ce qui se voit ou s'entend) a été écrite avant de lire les stats. Outil : `tools/codage_aveugle.py`.
- **Deux passages.**
  - v1 (22/11) : deux juges légers (3.1 et 3.5 flash-lite), vote unanime. Le quota des modèles forts était épuisé.
  - v2 (23/11) : la grille a été précisée sur 6 traits, parce que les deux juges v1 avaient raté ensemble la main gantée de la pince (ép. 44) et que 5 traits avaient un κ < 0,25. Code retenu : un juge fort complet (gemini-3-flash-preview, 72/72). Deux autres modèles forts (3.5 et 3.6 flash) ont codé 40 Reels et servent à mesurer l'accord (κ).
  - Les deux passages sont publiés : `mesures/codage_aveugle/` (v2) et `mesures/codage_aveugle/v1/`.
- **Mesure** : vues Instagram max > 10 000. 12 Reels sur 72 dépassent ce seuil (11 sur 44 depuis l'ép. 41).
- **Deux ensembles** :
  - tous les Reels ;
  - depuis l'ép. 41, premier Reel > 10 k (même compte, même époque). Avant l'ép. 41, aucun Reel ne dépasse 10 k, sauf l'ép. 29, et le format était différent : comparer à cette époque mesure l'époque, pas le trait.
- **Tests** : Fisher exact bilatéral, IC de Wilson, correction de Holm pour 20 traits.

## Ce qu'on peut dire (v2, recoupé avec v1)

| trait | κ | depuis ép. 41 : avec > 10 k / sans > 10 k | tous les Reels | lecture |
|---|---|---|---|---|
| **Gros plan d'un objet à 0 s** | 0,72 | 10/27 (37 %) contre 1/17 (6 %), p = 0,03 | 11 gagnants sur 12 ; p = 0,0004, **seul trait qui passe Holm** | Signal le plus net. Confondu avec l'époque : 5 Reels sur 28 l'ont avant l'ép. 41, 27 sur 44 après. Probable, pas prouvé. |
| **Transformation sous nos yeux** | 0,33 | 10/22 (45 %) contre 1/22 (5 %), p = 0,004 (Holm 0,08) | 11 gagnants sur 12 | Fort mais trait mal défini (κ faible) ; v1 va dans le même sens (+27 pts). |
| **Scène sombre éclairée par un objet** | 0,86 | 9/24 (38 %) contre 2/20 (10 %), p = 0,04 | +18 pts, p = 0,06 | Dans le sens de la fiche ; non prouvé après correction. La nuit seule fait +20 pts, p = 0,28. |
| **Coupe de l'objet** | 0,70 | 8/23 (35 %) contre 3/21 (14 %), p = 0,17 | 9 gagnants sur 12 ; +18 pts, p = 0,06 | Utile probable. **Pas nécessaire** : garage, frein de secours et flocon passent 10 k sans coupe. |
| **Titre écrit à l'écran à 0 s** | 0,80 | 3/25 (12 %) contre 8/19 (42 %), p = 0,035 | −14 pts | Même sens aux deux passages (v1 : 1/21 contre 10/23). Ces Reels sont groupés sur les ép. 51 à 64 (période creuse) : l'époque peut tout expliquer. La pince en a un. |

## Ce qui est réfuté ou affaibli
- **« Coupe : 7 gagnants sur 7 »** : à l'aveugle, 9 sur 12. La coupe n'est pas une condition nécessaire.
- **« Nuit + coupe + pas de mascotte : 5 gagnants sur 7, 0 flop sur 20 »** : à l'aveugle, 5 Reels > 10 k sur 13 qui ont la combinaison, contre 7 sur 59 (p = 0,03 sur tous ; 5/12 contre 6/32, p = 0,14 depuis l'ép. 41). Il y a **8 flops**, pas 0.
- **« Main à 0,3 s : 5/9 contre 2/29, p = 0,004 »** (codé après coup, non aveugle) : à l'aveugle, 8 Reels ont une main à 0,6 s, dont 2 > 10 k. Depuis l'ép. 41, c'est 29 % contre 24 %. **Pas de séparation.**
- **Fausse solution jouée** : 40 Reels la montrent. Depuis l'ép. 41, 22 % passent 10 k contre 29 % sans elle (v1 : 21 % contre 27 %). **Ne sépare pas.**
- **Un seul lieu** (définition stricte : aucun insert de manuel, de schéma ou de pièce sur fond) : 5 Reels l'ont, 1 passe 10 k. En version stricte, non soutenu. La version large (« une scène, pas un exposé ») n'est pas mesurée par cette grille.
- **Mascotte ou décor de jour à 0-3 s, « 0 gagnant sur 7 »** : 3 gagnants sur 12 ont une mascotte (13 % contre 18 %) et 1 sur 12 un décor de jour (6 % contre 20 %, p = 0,27). Le sens tient, l'absolu est faux.
- **Danger montré dès 0 s (piège)** : les deux passages se contredisent. v1 : 5 Reels, 0 au-dessus de 10 k. v2 : 17 Reels, 6 au-dessus (p = 0,03 dans le sens **inverse**). Le trait est mal défini et la fiche n'est pas soutenue.

## Non mesurables par ce codage
- schéma sur fond (κ 0,17) ;
- orange sur l'objet clé (κ 0,02) ;
- titre fixe (κ 0,0).

Ces fiches gardent leur niveau d'origine et portent la mention « non mesuré ». Les visages ne sont presque jamais présents (4 Reels, 0 gagnant) : rien à dire.

## Limites (à lire avant de citer un chiffre)
- 12 gagnants en tout. Un écart de 20 points est à peine détectable, et avec 20 traits on attend un p < 0,05 par hasard.
- Le temps est le grand confondeur : algorithme, abonnés et saison changent entre l'ép. 7 et l'ép. 96. D'où l'ensemble « depuis l'ép. 41 ». Il ne neutralise pas les sous-périodes (la période pince des ép. 41-55, le creux des ép. 56-75).
- Codeurs IA :
  - κ mesure l'accord, pas la justesse. En v1, deux juges ont raté ensemble la même main gantée.
  - Un juge fort fait foi en v2. Sur les 40 Reels triplement codés, l'unanimité dépasse 85 % pour 15 traits sur 20.
- Les traits sont liés entre eux : gros plan, lumière d'objet et coupe forment le style « film Canvas nuit » des ép. 44 et suivantes. On ne peut pas séparer leurs effets avec 44 Reels.
- **Combinaison trouvée ici après coup, à ne pas citer comme preuve** : gros plan à 0 s + lumière d'objet = 8 Reels > 10 k sur 14, contre 3 sur 30 depuis l'ép. 41. C'est une hypothèse à tester sur les prochains Reels, notée avant publication.

## Ce que ça change pour le moteur
1. Fiches mises à jour le 23/11 (`editorial/procedes/`), avec leurs listes de Reels complètes (`reels.complet: true`) quand le trait est mesuré : la base recalcule les chiffres à chaque appel.
2. Nouvelle fiche `gros-plan-objet-0s` (procédé, étape 2) et nouveau piège `piege-titre-ecrit-0s` (étapes 2 et 6), tous deux à confiance moyenne.
3. Pour sortir de l'après-coup : chaque nouveau Reel est codé par `tools/codage_aveugle.py` (preparer, coder, croiser) et son pronostic est écrit avant publication. Le test décisif est prospectif : 8 Reels de plus où le gros plan et la lumière d'objet sont notés AVANT publication.
