# Caler la bibliothèque d'éléments sur les Reels qui ont percé (24/11/2026)

Demande de h (24/11 16:58-17:00 Bruxelles) : « compare aux reels qui ont percé pour te caler sur eux » ; « regarde tout, leur fluidité, leur storytelling PAR RAPPORT au film ».

Matériau : 6 de nos gagnants regardés en mouvement à 1,5 image/s, plan par plan (pince 155 k, garage > 100 k, volant v2 77 k, buée 43 k, rétro dégivrage 41 k, passager arrière 13,6 k), mesures d'image de 9 Reels > 10 k et de 5 gros comptes (howitactually, factsunfolded, road_ready, mralliot, passrank), analyses déjà faites (`/mnt/project-files/recherche/fluidite_mains_2026-11-24/`, `reel_Df7u0ZnFGun`, `reel_De167Hmhesj`). Planches à 1,5 i/s : `/mnt/project-files/recherche/calage_bibliotheque_2026-11-24/`.

Limite : 6 gagnants, aucun groupe témoin de flops regardé de la même façon. Les constats disent ce que font les gagnants, pas ce qui les sépare des flops (le codage aveugle du 23/11 le fait pour certains traits). Confiance indiquée à chaque constat.

## 1. Ce que font les six gagnants, par rapport au film

### 1.1 Un lieu-pivot, ouvert et refermé transformé (6/6, confiance haute sur le constat)
| Reel | Lieu-pivot à 0 s | Sortie (cause) | Retour au pivot, transformé |
|---|---|---|---|
| pince | baie moteur vue de dessus, pinces | coupe de la batterie, gaz | baie moteur, pince sur le métal nu |
| garage | garage de profil, voiture qui tourne | CO qui remplit le garage | dehors, neige, la voiture sort |
| volant v2 | volant + clé qui ne tourne pas | coupe de la colonne, goupille | volant, la clé tourne, cadrans s'allument |
| buée | pare-brise embué + panneau clim | coupe de l'évaporateur | pare-brise net, ville visible |
| rétro | rétroviseur givré, moufle qui gratte | grille chauffante derrière le miroir | rétroviseur dégivré, enfant visible |
| passager | rétroviseur intérieur, conducteur de nuit | collision vue de profil | rétroviseur, la ceinture est mise |

Le film ne se promène pas d'un lieu à l'autre : il part d'un lieu, en sort une fois pour montrer la cause, et y revient. La fin se lit parce que le spectateur reconnaît le lieu du début et voit ce qui a changé.
**Conséquence pour la bibliothèque** : un élément de décor doit exister en **deux états**, problème et résolu (embué/net, givré/dégivré, éteint/allumé, sans/avec ceinture). Le changement d'état est la paie du film. Aucun de nos six éléments n'a ce paramètre, sauf la couture du volant.

### 1.2 Le changement passe par la lumière ou une matière, rarement par un corps (6/6)
- Ce qui bouge : la goupille rougit et une jauge se remplit (volant), le CO se répand (garage), la buée s'efface (buée), la grille passe à l'orange (rétro), la ceinture devient orange (passager), le gaz monte (pince).
- Les corps : une moufle qui gratte (rétro), un bras-silhouette qui essuie (buée), un doigt qui appuie (rétro, buée), une main sur la boucle (passager). Un seul geste par apparition.
- Fluidité : ce qui paraît fluide est ce qui ne demande pas d'articulation (lueur, remplissage, particules). La caméra pousse lentement vers le pivot (garage, buée, rétro) puis coupe vers la coupe technique. Aucun corps ne fait une action à plusieurs articulations. Cela confirme `fluidite_mains_2026-11-24` (70 Reels).

### 1.3 Un seul objet éclairé, le décor en retrait (6/6 pour le retrait ; flou net dans 3/6)
- Buée (fin), passager, rétro : le décor est **hors mise au point**, avec quelques boules de lumière (bokeh) et peu de détails nets. Pince, garage, volant : décor net mais bas contraste et peu saturé.
- L'objet héros est la seule chose à la fois nette, claire et colorée (clé chromée, bouton orange, feux rouges, ceinture orange).
- La main, quand elle est là, **reste dans l'ombre** : moufle grise (rétro), silhouette noire (buée), gant (pince). Elle n'est jamais l'objet le plus clair ni le plus saturé. Elle entre par le bord du cadre, grande, coupée par le cadre, sans coude visible.
- La mesure (p95, % clair) ne sépare pas : garage clair, volant et passager sombres. Le critère est **où va la lumière**, pas combien il y en a.

### 1.4 Des pièces récurrentes que la bibliothèque n'a pas
- **Coupe technique** (5/6) : fond très sombre, pièce métallique claire au centre, une partie qui s'allume, petite étiquette en capitales avec trait de rappel (« STEERING COLUMN · CUTAWAY », « LOCK PIN »).
- **Jauge en haut d'écran liée au geste** (volant « PRESSURE ON THE PIN », passager « HIS WEIGHT ON YOUR SEAT ») et **compte à rebours** « Find … 3-2-1 » (rétro, passager).
- **Panneau de clim** (buée et rétro : 2 gagnants à plus de 40 k).
- **Un personnage qui réagit** (raton laveur pince et garage, enfant dans le rétro, visages du passager) : tête ronde, plate, une expression.
La bibliothèque actuelle est faite des pièces d'un seul film (main à midi) : main, volant, combiné, habitacle, voiture, airbag. Elle couvre mal ce que les gagnants réutilisent.

### 1.5 Les gros comptes
howitactually (3,8 M) : clair, crépuscule violet, contours lumineux, mot surligné en jaune. factsunfolded (547 k) : plan technique ambre sur noir. Deux styles opposés, une règle commune : une seule source de lumière sur l'objet dont on parle, le reste plat. Clim d'howitactually : gain ressenti tout de suite, mécanisme montré de l'intérieur, puis retour au geste. C'est la même structure pivot, cause, retour.

## 2. Ce que ça change, élément par élément
La planche compare désormais chaque élément à **l'image du gagnant qui montre le même genre d'objet**, avec un sous-titre posé de la même façon (`elements/registre.json` : `references`, `sous_titre`, `role` ; `tools/elements.py planche`). Avant, tout était comparé au garage à 1 s et au volant v2 à 6 s, sur fond plat, ce qui ne disait rien.

| Élément | Rôle chez les gagnants | Verdict | Changement |
|---|---|---|---|
| habitacle (à valider) | décor-pivot (passager, buée) | v2 trop net : 400 fenêtres nettes disputent l'œil à la voiture de devant | **v3 faite** : ville floue (5 px), 34 % de fenêtres au lieu de 58 %, lampadaires en bokeh, le seul objet net et rouge est la voiture de devant |
| main (figée) | un geste, entre par le bord, dans l'ombre | bon dessin, mauvais usage : peau claire saturée = l'objet le plus clair de l'image | usage : grande, coupée par le cadre, `lumiere` basse. **À proposer à h** : une variante `gant`/`ombre` (moufle ou silhouette sombre) ; le fichier changera, h devra revalider |
| volant (figé) | décor qui encadre le héros (clé) | bas contraste = juste pour ce rôle | aucun ; ne jamais le prendre comme héros sauf couture qui s'allume |
| combiné (figé) | paie : les cadrans s'allument | toujours allumé, pas d'état éteint | **À proposer à h** : paramètre `allume` 0-1 (cadrans éteints → lumineux, aiguilles qui balaient) |
| voiture arrière (figée) | lumière rouge dans la nuit (buée) | conforme | aucun |
| airbag (à valider) | secondaire, se lit grâce au corps qu'il arrête (passager) | seul à l'écran, c'est un disque blanc : lisibilité non garantie | le juger en situation (volant + tête), jamais seul ; dessin inchangé en attendant l'avis de h |
| **à créer** | coupe technique, jauge + compte à rebours, panneau clim, personnage | absents | à dessiner un par un, planche, puis validation de h |

## 3. Règles pour les films (fiches `editorial/procedes/`)
- `decor-en-retrait-heros-net` : le décor flou ou bas contraste, un seul objet net, clair et coloré.
- `main-dans-lombre` : la main entre par le bord, grande, dans l'ombre ; la lumière reste sur l'objet qu'elle touche.
- Déjà en base et confirmés ici : `nuit-eclairee-par-objet`, `voyager-dans-objet`, `jauge-liee-au-geste`, `une-chose-bouge`, `fin-rappelle-hook`.

## 4. Ce qui ferait changer ces constats
Les regarder sur 6 flops du même format (frein à main, portes, clé partie, jauge, boîte noire, siège passager). Si les flops ont eux aussi un pivot à deux états et un décor en retrait, ces traits ne séparent rien et deviennent de la simple hygiène.
