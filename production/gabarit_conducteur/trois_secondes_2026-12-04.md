# Les 3 premières secondes contre les virales du créneau (4/12/2026)

Demande : h 4/12 18:34 (« pas mal pour facebook. mais sur instagram ça n'a clairement pas le level face à la
concurrence ») ; phares publiés : 24 615 vues Facebook, 2 050 Instagram. Comparer image par image les 0-3 s de nos films
avec celles des virales du même créneau, en tirer les écarts, ne sortir aucun film qui ne les comble pas.

Planche : `/mnt/project-files/usine_2026-12-03/trois_premieres_secondes_2026-12-04.jpg` (0-3 s à 4 images/s : trois
virales, la pince, les phares publiés, les quatre essais de l'usine). Virales : planches et mesures de l'étude du 3/12
(PR #635, `/mnt/project-files/recherche_virales_auto_2026-11-28/cine_2026-12-03/`, 26 virales et 30 ratées de six comptes du créneau) ; les vidéos ne sont
plus sur disque, les sauts de regard des virales ne sont donc pas mesurés.

## Ce que font les virales dans les 3 premières secondes, et pas les phares
| écart | virales (planches) | phares publiés | ce que fait le gabarit depuis le 4/12 |
|---|---|---|---|
| question en titre | 4 sur 6, et la pince (« WHERE DOES THIS GO? ») : un dilemme en haut dès l'image 0 | aucun titre | `QUESTIONS` : une question par menace, en haut jusqu'à la règle |
| objet plein cadre à l'image 0 | crémaillère en macro, pince, capot : l'objet remplit l'écran | un point lumineux à l'horizon | caméra collée à la menace à l'image 0, recul en 1,6 s ; la voiture d'en face part plus près |
| un changement d'image à chaque bout de phrase | nouveau plan ou nouvel élément toutes les 0,25 à 1 s | un seul plan qui bouge peu (0,30 changement/s) | poussée de 10 % à chaque ligne de sous-titres ; gros plan du geste pendant la règle et le geste |
| image claire | luminosité médiane 0,39 | 0,23 | nuit et crépuscule éclaircis, vignette allégée |
| regard qui ne saute pas | (non mesuré) | 21,4 sauts / 10 s (câbles 7,5) | tremblement rapide de l'image retiré |

## Porte mesurée (`tools/porte_trois_secondes.py`, branchée dans `tools/usine.py controles`)
Seuils = quartile bas des virales du créneau ; un échec = bloquant, `valider` refuse l'export même « au niveau ».

| film | mouvement 0-3 s (≥ 0,69) | changements/s (≥ 0,65) | luminosité (≥ 0,33) | part d'arrêt (≤ 0,11) | sauts de regard /10 s (≤ 8) | porte |
|---|---|---|---|---|---|---|
| phares publiés (3/12) | 0,66 | 0,30 | 0,23 | 0,03 | 21,4 | **échoue (4 sur 5)** |
| câbles (23 857) | 0,46 | 0,63 | 0,35 | 0,00 | 7,5 | échoue (2 sur 5) |
| usine : phares | 1,61 | 0,88 | 0,36 | 0,01 | 4,9 | passe |
| usine : brouillard | 1,66 | 0,89 | 0,41 | 0,05 | 2,1 | passe |
| usine : aquaplaning | 2,62 | 1,18 | 0,34 | 0,00 | 0,9 | passe |
| usine : freinage | 1,75 | 1,24 | 0,40 | 0,00 | 4,1 | passe |

Les câbles, notre meilleur Reel récent, échouent eux aussi : la porte place la barre au-dessus de nos gagnants, ce qui
est voulu (« on doit faire mieux »), mais elle est nécessaire, pas suffisante (confiance 60 %) : sur 79 de nos Reels le
mouvement 0-3 s suit la rétention, pas les vues (étude du 3/12).

## Ce qui ne passe pas encore
- **Test à l'aveugle** (Gemini flash-lite, juge instable à ±1) : brouillard 2/3, phares 1/3, aquaplaning 0/3, freinage 0/3.
  Une partie des échecs vient des consignes écrites avant le recul d'ouverture (elles exigent « un conducteur » sur des
  images qui ne montrent plus l'habitacle) ; les vrais défauts : le freinage brutal ne se lit pas sur une image fixe, la
  glisse non plus, et le gros plan du geste est lu sans son sens (« une main règle une manette »).
- **À l'œil**, nos images 0 restent des vues de route : les virales ouvrent sur un objet en macro, texturé. Le recul
  d'ouverture comble la mesure, pas encore l'impression.

Rien n'est publié ; les quatre brouillons restent en `refuse_barre` / bloqués par le test aveugle.
