# Gabarit « geste + coupe » (usine à Reels, 4/12/2026)

Décision de h (4/12, carte « Réorienter l'usine vers geste du spectateur + vue de l'intérieur ? ») : « Oui, nouveau gabarit
geste + coupe ». Pourquoi : `recherche/2026-12-04_pourquoi_elles_explosent.md` (les virales du créneau montrent un geste
que le spectateur fait lui-même, puis l'intérieur de la machine qui lui donne tort ; il l'envoie pour clore une dispute).

## Ce que montre un film
Cinq plans coupés franc sur les phrases du script (mêmes neuf temps que le gabarit conducteur) :
A1 la main ou le pied fait le geste ordinaire, le mauvais (question en tête) · B1 coupe dans la machine : ce que ce geste
y fait · A2 le bon geste, cerclé d'orange · B2 retour dedans : la machine fait son travail · A3 fin.

## Fichiers
- `menaces.json` : un geste = quand il se produit, ce que dit chaque temps, la source officielle (page + passage entre
  `ancre` et `fin`, citation retrouvée mot pour mot par l'usine), les mots que la règle doit reprendre, la question en
  tête ; `_cadre`, `_exemple`, `_style` règlent l'écriture et la voix pour tout le gabarit.
- `geste.js` : moteur Canvas (dessins A et B de chaque geste, événements sonores, intentions du test à l'aveugle).
- `sons.json` : banque Mixkit (Sound Effects Free License) ; fichiers dans `/mnt/project-files/son/gabarit_geste/`.
- `tools/son_geste.py` : la bande-son (aucun son de synthèse).

## Gestes
| clé | geste | source |
|---|---|---|
| `freins_abs` | pomper la pédale d'une voiture à ABS contre appuyer et tenir | manuel Honda, Anti-lock Brake System : « You should never pump the brake pedal » |
| `plein_apres_declic` | remettre de l'essence après le déclic | EPA, communiqué du 28/6/2004 : « that extra gasoline will either be sucked into the vapor recovery tube or overflow » |

Ajouter un geste : une entrée dans `menaces.json` (source primaire lue), son dessin dans `geste.js` (`GESTES.<clé>` : A, B,
foyer, evenements, aveugle, instants), sa partition dans `tools/son_geste.py`.

## Premiers films (4/12)
`en_u006_freins_abs` et `en_u007_plein_apres_declic` : porte des 3 s passée sur les cinq mesures, test à l'aveugle 3/3,
aucun bloquant ; **en dessous de la barre câbles-pince sur l'image** (dessin plat, grands aplats, ni lumière ni matière),
donc pas d'export. Voix : le style « lively » faisait 26 s pour 61 mots ; `_style` rapide et consigne 46-54 mots depuis.

Passe lumière (4/12 soir) : soir et néons à la station, lueur des feux stop, essence qui luit. Le plein se rapproche de l'ambiance des gagnants ; l'ABS reste plat. Toujours en dessous : l'écart restant est la densité du dessin (pièces détaillées, matières), pas la lumière seule.
