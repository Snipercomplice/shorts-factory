# holo3d : la scène 3D de la série (three.js dans HyperFrames)

Fond 3D de tout l'épisode : une seule scène three.js (vraie voiture glTF, sol miroir, lumières de studio,
rayons X, air, décor) rendue image par image dans la page HyperFrames, sous les calques 2D habituels
(sous-titres, `text`, `pop`, `hud`, `callout`). Chaque image est une fonction pure du temps `t` : le rendu
est reproductible, HyperFrames attend la scène (événement `hf-seek` + `waitUntil`) et ne capture jamais
une image vide.

Exemple complet : [`episodes/en_ep06_holo/episode.json`](../../episodes/en_ep06_holo/episode.json)
(YouTube, 29,9 s) et [`episodes/en_ep06_holo/tiktok/episode.json`](../../episodes/en_ep06_holo/tiktok/episode.json)
(TikTok, 39,7 s). **Brief de production (tout nouvel épisode) : [BRIEF.md](BRIEF.md).** Anciennes règles archivées : [STYLE.md](STYLE.md), [PROCEDURE.md](PROCEDURE.md).

## Fichiers

| Fichier | Rôle |
|---|---|
| `src/index.js` | Élément `HF.el.holo3d` : scène, état d'un plan à l'instant t (`stateAt`), rendu (`draw`), ancres 2D des pièces |
| `src/car.js` | Chargement et normalisation du modèle (avant vers +x, sol y=0, longueur 4,6 m), variante de peinture, vitres qui descendent, phares, rayons X (coque Fresnel + arêtes), balayage, compresseur de clim |
| `src/camera.js` | Cadrages nommés (`PRESETS`), mouvement amorti entre deux cadrages, flottement, secousse |
| `src/env.js` | Sol + reflet miroir, flaque de lumière, lumières (clé, contre-jours, panneaux), soufflerie, ville, mur + immeuble, plateforme |
| `src/air.js` | Filets d'air (GPU), remous d'habitacle, air froid, chaleur moteur |
| `src/post.js` | Bloom, puis (en espace écran) aberration, scanlines, vignette, flash |
| `src/util.js` | Courbes (`soft` = freinage doux, `slowmo`…), ralentis (`remap`), décroissances (`decay`) |
| `bundle.mjs` | Empaquette `src/` en un seul fichier (`esbuild`) dans `build/<id>/runtime/elements/zz_holo3d.js` ; lancé par `build.mjs` |
| `shoot.mjs` | Images clés d'un projet construit : `node studio/holo3d/shoot.mjs build/<id> dossier_sortie 1.0,3.1,5.5 [--scale 0.5]` |
| `get_models.sh` | Télécharge le modèle (hors git, `models/` est ignoré) |

Dépendances (toutes à usage commercial libre) : three.js r171 (MIT), esbuild (MIT), puppeteer-core (Apache 2.0),
modèle **CarConcept** de Khronos glTF Sample Assets (CC-BY 4.0, Eric Chadwick / DGG) : crédit obligatoire en
description, plaque et emblème (logos Khronos, marques déposées) retirés au chargement.

## Dans `episode.json`

```json
"background": {
  "type": "holo3d", "variant": "Torched Graphite", "bloom": 0.4,
  "shots": [ { "id": "accroche", "at": 0, "cam": "hero", "cam_to": { "preset": "hero", "dist": 8.4 }, "lights": 1, "lights_at": 0.8 }, … ]
}
```

Paramètres du fond : `model` (`CarConcept.glb`), `variant` (peinture : `Torched Graphite` par défaut, autres variantes
du modèle : voir `KHR_materials_variants` du fichier), `length` (4,6 m), `exposure` (1,1), `fog` (0,018), `env` (0,55),
`bloom` (0,35 ; l'épisode 6 utilise 0,4), `bloom_radius` (0,2), `bloom_threshold` (1,25), `aberration` (0,006),
`scanlines` (0,035), `vignette` (0,55).

Les plans 3D (`background.shots`) sont indépendants des plans 2D (`shots`) : ils peuvent couper à d'autres instants.
Toute clé `at`, `*_at`, `from` accepte les mêmes heures que le reste du studio (`2.5`, `{ "line": … }`,
`{ "word": …, "line": …, "nth": 0, "offset": -0.1 }`), y compris dans les listes (`flash_at`, `shake_at`, `slow[].at`).

### Clés d'un plan 3D (valeur par défaut entre parenthèses)

**Caméra**
- `cam` : nom d'un cadrage, ou `{ "preset": "hero", "dist": 8.4, "yaw": 40 }` (cadrage + réglages), ou un objet brut `{ yaw, pitch, dist, tx, ty, tz, fov }`.
- `cam_to` : cadrage d'arrivée ; la caméra y va en `move_dur` s (durée du plan par défaut) avec la courbe `move` (`soft` = freinage doux ; aussi `out3`, `inout`, `expo`, `linear`, `slowmo`), après `move_delay` s.
- `drift` (0,6) : flottement lent (0 = figé). `shake_at` : liste d'instants de secousse, amplitude `shake` (0,06).

**Rendu de la voiture**
- `look` (`solid`) : `solid` (peinture, reflets) ou `xray` (coque Fresnel orange + arêtes des grands panneaux ; roues toujours pleines).
- `focus` ([]) : pièces rendues pleines et lumineuses en rayons X (`engine`, `dash`, `seats`, `hood`, `steering`, `wheels`, `window_r`, `window_l`, `ac`). `pulse` (0) : la pièce pulse. Une seule pièce allumée par plan.
- `scan_at`, `scan_dur` (0,9), `scan_from` (`solid`) : balayage hologramme du bas vers le haut ; `from solid` révèle les rayons X, `from xray` matérialise la voiture.
- `window` (0) : vitres de portes descendues (0 fermées, 1 ouvertes), vers la cible à `window_at` (début du plan) en `window_dur` (0,7) s, depuis `window_from` (valeur du plan précédent).
- `lights` (0,35) : phares et feux, montée en 0,3 s à `lights_at`. `ac` (0) : compresseur de clim visible et en rotation (rayons X). `drive` (m/s) à partir de `drive_at` : la voiture avance vers +x, le décor reste fixe. `wheels` : rotation des roues (sinon suit `air_speed` ou `drive`).

**Air et effets**
- `air` (0), `air_speed` (11) : filets d'air sur la caisse, intensité et vitesse. `swirl` (0) à partir de `swirl_at` : remous dans l'habitacle par les vitres. `cold` (0) : air froid cyan depuis le tableau de bord. `heat` (0) : chaleur qui monte du capot. `exhaust` (0) : fumée du pot d'échappement ; `exhaust_hot` (0) la fait passer du blanc à l'orange (ép. 9). `fx_in` : montée progressive de ces effets au début du plan (s).
- `slow` : ralentis `[{ "at": …, "dur": 1.9, "factor": 0.18 }]` (particules et roues ; la caméra et le texte continuent).
- `flash_at` : liste d'instants de flash blanc, intensité `flash` (0,9), décroissance 60 ms. `fade_in`, `fade_out` (s) : fondu au noir.

**Décor et lumière**
- `tunnel` (0) : soufflerie (anneaux, lignes, grille). `city` (0) : ville en fil de fer au loin. `wall` (0) : mur hologramme devant la voiture (x = 6 m) + immeuble de trois étages. `grid` (0,5) : grille au sol. `platform` (1) : plateforme graduée. `pool` (0,7) : flaque de lumière orange sous la voiture. `reflect` (0,32) : force du reflet dans le sol.
- `key` (1) : lumière clé (baisser à 0,6-0,8 quand la caméra est près du capot). `rim` (1) : contre-jours orange. `exposure` (1), `bloom` (valeur du fond).

**Coupe et mannequins (ép. 7, 29/10)**
- `hide` : pièces masquées (`roof`, `hood_all`, `cage` = arceaux + hayon + montants, `door_r` = portière droite).
- `cut_z` : coupe longitudinale, retire tout ce qui dépasse z = cut_z côté caméra (roues gardées). 0,68 montre les places droites de profil.
- Fond `"dummies": true` : deux mannequins de crash-test articulés (pièce simple, `src/dummy.js`), places droites avant (gris) et arrière (accent).
  Par plan : `dummy` (1 = visibles), `lunge` 0..1 (le corps arrière part vers le dossier avant), `push` 0..1 (le passager avant est poussé),
  `belt` 0..1 (ceinture blanche du mannequin arrière : 0 absente, 0,3 fantôme, 1 bouclée et le corps reste à sa place).
  Chacun va vers sa cible depuis `<clé>_from` (sinon la valeur du plan précédent) à `<clé>_at` en `<clé>_dur` s. Ancres : `dummy`, `dummy_head`, `dummy_front`.
- Fond `wall_solid` (bloc de béton devant la grille, face à x = 5,8 : voiture arrêtée à `x` ≈ 3,5), `wall_color`, `building_color`.

### Cadrages (`cam`)

Repère : voiture centrée, avant vers +x, sol y = 0. `yaw` = angle autour de la verticale depuis l'avant (0 face à la
calandre, 90 côté droit, 180 arrière), `pitch` = hauteur de la caméra (°), `dist` = distance à la cible, `tx/ty/tz` = cible.

| Nom | yaw | pitch | dist | cible | Sert à |
|---|---|---|---|---|---|
| `hero` | 34 | 10 | 9,4 | ty 1,0 | 3/4 avant bas, voiture ≈ 70 % de la largeur : accroche, plans « la voiture » |
| `hero_tight` | 30 | 8 | 7,6 | ty 1,0 | même chose, plus serré |
| `front_low` | 6 | 3 | 6,2 | ty 0,9 | face, au ras du sol |
| `side` | 88 | 5 | 10,2 | ty 1,0 | profil : soufflerie, vitesse |
| `door` | 72 | 8 | 4,6 | (0,1 ; 1,05 ; 0,4) | portière droite et sa vitre |
| `rear34` | 148 | 14 | 9,6 | ty 1,0 | 3/4 arrière |
| `rear34_high` | 140 | 30 | 10,0 | ty 0,7 | 3/4 arrière plongée : habitacle en rayons X |
| `top` | 60 | 58 | 12,0 | ty 0,3 | plongée |
| `hood` | 26 | 20 | 5,2 | (1,3 ; 0,9 ; 0) | capot, moteur |
| `hood_macro` | 22 | 16 | 3,4 | (1,5 ; 0,95 ; 0), fov 50 | zoom macro sur le capot |
| `cabin` | 112 | 12 | 4,5 | (−0,2 ; 1,1 ; 0) | habitacle |
| `wall` | 96 | 8 | 12,5 | (3,0 ; 1,0 ; 0) | mur devant la voiture (choc) |

Largeur visible ≈ 0,585 × dist (fov 55) : pour une voiture à 70 % de l'image il faut dist ≈ 9-10 m en 3/4 avant.
`dist` sous 4 m = macro (vérifier qu'aucune pièce grossière n'est à l'écran : le maillage « Engine » est une boîte, ne jamais le montrer de près).

### Éléments 2D liés à la scène (dans `shots[].elements`)

| `type` | Paramètres | Usage |
|---|---|---|
| `hud` | `from`, `to`, `prefix`, `unit`, `decimals`, `label`, `at`, `hit_at`, `out`, `y` (400), `size` (230), `color` | Compteur qui file puis freine fort pour tomber sur `to` à `hit_at` (impact + pulsation), barre de progression dessous. Le caler avec un `slow` dans le plan 3D et un `impact` dans le son. |
| `callout` | `anchor`, `text`, `at`, `out`, `dx` (220), `dy` (−160), `color` | Étiquette reliée par un trait à une pièce de la voiture ; l'ancre suit la caméra. Ancres : `engine`, `window_r`, `window_l`, `seats`, `dash`, `wheels`, `hood`, `steering`, `ac`. L'étiquette reste dans l'image et au-dessus des sous-titres. |

Calque global `gauge` (ép. 7) : jauge de hauteur en N étages à gauche, `"gauge": { at, rise_at, hit_at, out, floors, x, top, bottom, width, label }` + `"gauge"` dans `overlays`. `versus` accepte `panel: true` (fond sombre). `captions` accepte `active` / `base` (couleurs du mot dit / des autres).

Les autres éléments du studio (`text`, `pop`, `counter`, `chapter`…) fonctionnent inchangés par-dessus la scène.

## Son

`sound.music` : `{ "file": "music_1_steel_and_seething", "peak_in_file": 27.0, "peak_at": { "word": "hit", "line": "suivant" } }`
cale un morceau du pack son (`/mnt/project-files/son/pack_v1/norm`, ou `SOUND_PACK=…`) pour que son pic tombe sur le mot.
Les repères (`sound.cues`) prennent un fichier du pack par type (`whoosh`, `impact`, `riser`, `hum`, `wind`, `zap`,
`glitch`, `tick`, en alternance) ou un `file` explicite ; `hiss` reste synthétisé. Avec un fond `holo3d`, un souffle est
ajouté sur chaque coupe de caméra qui n'en a pas. `sound.py` écrit `credits.txt` (crédits CC BY à coller en description).

## Rendu

```bash
bash studio/holo3d/get_models.sh                                   # une fois (modèle hors git)
node studio/build.mjs episodes/<id> build/<id>                     # projet HyperFrames
node studio/holo3d/shoot.mjs build/<id> /tmp/kf 1.0,3.1,5.5 --scale 0.5   # images clés (≈ 5-15 s/image dans le cloud)
bash studio/render.sh episodes/<id> build/<id>/muet.mp4            # vidéo muette 60 i/s : SUR LE MAC (GPU Metal)
```

Dans le cloud, Chrome rend en logiciel (SwiftShader) : ≈ 4 s par image en 1080×1920, soit deux heures pour 30 s à
60 i/s. Sur le Mac (M-series, `--use-angle=metal` automatique), compter 10-20 min par montage. Le son, le mixage et
les exports (`sound.py`, `tools/mix.py`, `tools/export.sh`) tournent ensuite dans le cloud, où est le pack son.

Le navigateur de `shoot.mjs` : Chromium de HyperFrames (`~/.cache/puppeteer`), `/opt/pw-browsers/chromium`, Google
Chrome sur Mac, ou `CHROME=/chemin`.
