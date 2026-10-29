# Règles de style « hologramme » (série Under the Hood)

> **Archivé le 29/10/2026** : remplacé par [BRIEF.md](BRIEF.md) (brief unique, arbitrages dans [BRIEF_annexe.md](BRIEF_annexe.md)). Gardé pour référence ; en cas de conflit, le brief gagne.


Ce que doit respecter chaque épisode rendu avec `holo3d`. Source : recherche HUD/hologramme du 28/10/2026
(`/mnt/project-files/recherche/hud_hologramme_references_2026-10-28.md`), étude de 16 shorts viraux, leçons des
épisodes 3 à 6. Chaque règle est vérifiable sur les images clés avant tout rendu complet.

## 1. L'image

1. **Une vraie voiture, pleine image.** Modèle glTF (jamais de primitives), 3/4 avant bas à ≈ 70 % de la largeur dans
   les plans « voiture », sol miroir sombre, contre-jour orange. La voiture reste graphite (sombre) : si elle paraît
   grise ou blanche, baisser `key` (0,6-0,8) ou `exposure`.
2. **Une seule chose brille.** Par plan : soit les phares, soit une pièce en rayons X (`focus`), soit un chiffre
   (`hud`), soit un flash. Jamais deux. Le fond (ville, soufflerie, mur) reste sous 50 % d'opacité.
3. **Du concret dès 0 s.** Image 1 = la voiture (balayage `scan_from: "xray"` de 0,9 s) + le titre de l'accroche.
   Pas d'écran vide, pas de logo, pas de fondu d'ouverture.
4. **Un plan toutes les 2 à 3 s**, jamais moins de 1,5 s, jamais plus de 4 s. Chaque coupe change au moins deux
   choses parmi : cadrage, rendu (`solid`/`xray`), effet (air, froid, chaleur), décor.
5. **La caméra bouge toujours, doucement.** `cam` → `cam_to` sur la durée du plan avec `move: "soft"` (freinage doux),
   `drift` 0,6 ; pas de coupe sans mouvement, pas de mouvement qui s'arrête net.
6. **Le moment clé a son flash et son ralenti.** Sur le chiffre : `slow` (facteur 0,15-0,25, 1,5-2 s) qui commence
   un demi-mot avant, `flash_at` (0,6-0,8) et `shake_at` (0,05) sur le mot, `hud.hit_at` sur le mot, `impact` dans le son.
7. **Imperfections légères seulement** : scanlines 3,5 %, aberration 0,006, ≤ 3 flashs par seconde, aucun chiffre
   ou coordonnée inventé à l'écran, pas de lettres qui défilent.
8. **Rayons X = coque Fresnel orange** (bords lumineux, faces transparentes) + arêtes des grands panneaux seulement.
   Les roues restent pleines. Une pièce `focus` au plus, sans `pulse` si elle est proche de la caméra (blob blanc).
9. **Macro interdit sur le moteur** (maillage « Engine » = boîte). Pour « le moteur travaille », montrer le capot en
   plan `hood` avec `heat: 1` et une étiquette `ENGINE`, pas de rayons X.

## 2. Le texte à l'écran

1. **Lisible tout de suite** : ≤ 6 mots par ligne, Inter Display 900, blanc ou orange, jamais plus de deux lignes de
   titre en même temps (y 280-560). Les sous-titres (y 1270, 14 caractères max) ne se superposent à rien.
2. **Zone sûre** : rien d'important dans les 230 px du haut, sous y = 1440, ni dans les 230 px de droite entre
   y 900 et 1440. Les étiquettes `callout` restent dans l'image (le code les y ramène, mais choisir `dx`/`dy` pour
   que le trait soit court).
3. **Le mot entendu est le mot lu** : chaque `pop`, `hud.hit_at`, `callout.at` est calé sur le mot de la voix
   (`{ "word": …, "line": … }`, offset −0,05 à −0,15 s pour arriver juste avant).
4. **Accroche** = question-titre en deux lignes à 0 s (ex. « A/C OR WINDOWS? / WHICH WASTES MORE GAS? »), le mot fort
   en orange (`**mot**`).
5. **Fin** = « NEXT: » + question-titre exacte de l'épisode suivant, sur le plan le plus spectaculaire (le choc).

## 3. Le son (charte)

Musique sombre qui monte sur tout le short, pic calé sur le dernier moment fort (`peak_at`), fondu 1,6 s à la fin.
Souffle sur chaque coupe (automatique). Impact sur le chiffre et sur le choc final. Riser (1,2-1,8 s) qui finit
exactement sur ces impacts. Zap + hum à l'allumage de l'hologramme (0 s). Vent sur les plans d'air, tic sur une
étiquette. Voix à −14 LUFS (export), musique −18 dB sous la voix.

## 4. Contrôle des images clés (avant tout rendu complet)

Tirer 6 images (`shoot.mjs`) : accroche (≈ 1 s), premier geste (vitre, 3 s), rayons X (5-6 s), le chiffre (sur
`hit_at`), la pièce clé (moteur, clim…), la fin (question suivante). Chaque image passe les 8 questions :

| # | Question | Si non |
|---|---|---|
| 1 | La voiture est-elle sombre, nette, avec son reflet au sol ? | `key`, `exposure`, `reflect` |
| 2 | Une seule chose brille ? | retirer un `focus`, baisser `lights`, `bloom` |
| 3 | Le titre tient-il en ≤ 6 mots et dans la zone sûre ? | couper le texte, `y` |
| 4 | L'étiquette pointe-t-elle la bonne pièce, trait court, dans l'image ? | `anchor`, `dx`, `dy` |
| 5 | Le chiffre tombe-t-il sur le mot (image à `hit_at`) ? | `hit_at`, `slow.at` |
| 6 | Rien de grossier à l'écran (moteur boîte, particules géantes, blob blanc) ? | reculer la caméra, `pulse: 0` |
| 7 | Le fond raconte-t-il le plan (soufflerie = tunnel, ville = fils, choc = mur) ? | `tunnel`, `city`, `wall` |
| 8 | L'image 1 montre-t-elle la voiture et le titre ? | `scan_at: 0`, `scan_from: "xray"` |
