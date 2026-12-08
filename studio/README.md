# studio : la bibliothèque de scènes

> **État au 8/12/2026 : chaîne en réserve.** Le chemin nominal de la V2 est le film Canvas (`essais/<nom>/film.html`, skill `film-canvas`, recette `editorial/recette.md`) ; cette bibliothèque sert le pilote ép. 143 et la chaîne FR longue (h 8/12 23:17, `docs/refonte_2026-12-08.md`).

**Chaîne fixe (depuis le 30/10)** : pour un épisode flat2d, on n'écrit plus `episode.json` à la main mais `decoupage.json` (format et scènes : [flat2d/SCENES.md](flat2d/SCENES.md)), que `tools/make_episode.py` traduit ; contrôles `tools/lint_episode.py` avant rendu, `tools/qa_video.py` après. Le reste de ce fichier décrit le format de `episode.json` que ces outils produisent.

Un épisode se décrit dans un seul fichier, `episodes/<id>/episode.json`. Pas de code par épisode : on ne touche ni à `studio/` ni aux outils pour produire un nouvel épisode.
Le rendu passe par [HyperFrames](https://github.com/heygen-com/hyperframes) (Apache 2.0) : chaque image est une page HTML capturée par Chromium, puis encodée par ffmpeg.

## Produire un épisode

Il faut Node 22+, Python 3.11+, ffmpeg et la police Inter Display (`/usr/share/fonts/opentype/inter`, ou un autre dossier via `INTER_DIR`). Il faut aussi `pip install numpy soundfile pyloudnorm faster-whisper`.

```
cd episodes/fr_ep03_vitesse
python3 ../../tools/estimate_words.py script.json      # minutage provisoire, sans voix
#   ou, une fois la voix générée et contrôlée (qa_voice.py) :
python3 ../../tools/align_voice.py script.json voix.mp3
cd ../..
bash studio/produce.sh episodes/fr_ep03_vitesse          # → exports/fr_ep03_vitesse/ (4 fichiers)
```

`produce.sh` enchaîne quatre étapes :
1. `build.mjs` crée le projet HyperFrames dans `build/<id>/` ;
2. `render.sh` produit la vidéo muette en 60 i/s ;
3. `sound.py` synthétise la musique et les bruitages ;
4. `tools/mix.py` (avec la voix) puis `tools/export.sh` (loudnorm −14 LUFS, versions 60 et 30 i/s).

Sans `voix.mp3`, le son ne contient que la musique et les bruitages : la vidéo sert d'aperçu pour valider l'image avant de payer la voix.

Pour contrôler l'image plus vite, faire un rendu brouillon : `bash studio/render.sh episodes/<id> apercu.mp4 --fps 10 --quality draft` (environ 1 min pour 40 s de vidéo).

Pour vérifier la **zone sûre**, ajouter `SAFE_ZONE=1` devant la commande de rendu brouillon. Les bandes rouges sont couvertes par l'interface d'au moins une plateforme (gabarit le plus strict : 230 px en haut, tout sous y=1440, et 230 px à droite entre y=900 et y=1440). Un cadre jaune entoure tout texte visible qui y déborde. Ne jamais utiliser `SAFE_ZONE` pour un rendu final.

Avant la voix, `python3 tools/check_script.py episodes/<id>` contrôle l'accroche, le rythme et l'image (voir `.claude/skills/script-short`).

## Fichiers d'un épisode

| Fichier | Rôle |
|---|---|
| `script.json` | Les phrases (`key`, `text`), la voix utilisée et les faits vérifiés avec leurs sources. |
| `words.json`, `timeline.json` | Le minutage mot à mot, produit par `align_voice.py` (réel) ou `estimate_words.py` (estimé, marqué `"estimated": true`). |
| `episode.json` | Les plans et ce qu'ils montrent. |
| `voix.mp3` | La voix finale. À garder dans git : la régénérer coûte des crédits. |

## Format de `episode.json`

```json
{
  "id": "fr_ep03_vitesse",
  "shots": [
    { "id": "accroche", "elements": [ ... ] },
    { "id": "air", "from": { "line": "air" }, "transition": { "shader": "whip-pan", "duration": 0.6 }, "elements": [ ... ] }
  ],
  "sound": { "cues": [{ "sfx": "wind", "at": { "line": "air" }, "dur": 5, "gain": 0.5 }] }
}
```

**Plans.** Un plan commence à `from` et dure jusqu'au plan suivant ; le premier commence à 0. Sans `transition`, deux plans s'enchaînent en fondu de 0,35 s. Les transitions par shader disponibles sont :
- `whip-pan`, `cinematic-zoom`, `domain-warp`, `light-leak`, `sdf-iris`, `cross-warp-morph` ;
- `flash-through-white`, `chromatic-split`, `glitch`, `ripple-waves`, `swirl-vortex` ;
- `gravitational-lens`, `thermal-distortion`, `ridged-burn`.

**Heures.** Toute clé `at`, `out` ou `*_at` accepte trois formes :
- `2.5` : 2,5 s après le début du plan ;
- `{ "line": "carre" }` : le début de la phrase (`"end": true` pour sa fin) ;
- `{ "word": "quarante", "line": "carre", "nth": 0, "offset": -0.1 }` : le début du n-ième mot de la phrase qui commence par ces lettres. La comparaison ignore la casse et la ponctuation : « l'air » s'écrit `lair`.

Si un mot est introuvable, `build.mjs` s'arrête et dit lequel.

**Couleurs.** Les couleurs du thème sont `bg`, `cyan`, `blue`, `hot`, `fire`, `yellow`, `red`, `white`, `text2` et `smoke`. On peut aussi mettre un code `#rrggbb`.

## Éléments

| `type` | Paramètres | Usage |
|---|---|---|
| `chapter` | `num`, `title`, `color`, `progress: [i, n]` | Titre de chapitre en haut (y 330-438) et barre de progression en n segments. |
| `pop` | `text`, `color`, `y`, `size`, `out` | Mot qui surgit avec lueur (« +40 % », « BOUM ! »), vers y=560. |
| `text` | `lines: [{ text, size, color, weight, at }]`, `y`, `stagger` | Phrases courtes ; `**mot**` passe en jaune. |
| `bars` | `title`, `y`, `vmax`, `rows: [{ label, value, text, color, at }]` | Barres comparées. |
| `counter` | `from`, `to`, `decimals`, `unit`, `label`, `size`, `duration`, `steps: [{ to, at }]`, `gauge: { max, ticks }` | Nombre qui défile ; avec `gauge`, un compteur à aiguille. |
| `curve` | `expr` (en x), `x: [min, max]`, `yrange`, `y`, `height`, `x_label`, `y_label`, `markers: [{ x, label, color, at }]` | Courbe qui se trace, avec des repères. |
| `car` | `x`, `y`, `scale`, `speed`, `air`, `changes: [{ at, speed, air, duration }]` | Voiture de profil sur l'autoroute, flux d'air sur le toit et pression à l'avant. |
| `holo` | `y`, `scale`, `cam: { yaw, pitch, dist }`, `spin`, `wheels`, `air`, `swirl`, `cold`, `changes: [{ at, yaw, pitch, dist, air, swirl, cold, duration }]`, `highlight: [{ part, at, out, label, lx, ly }]`, `fade` | Voiture « hologramme » filaire en 3D (sans bibliothèque), aux couleurs de la marque. `part` : `body`, `windows`, `wheels`, `engine`, `ac`. Une pièce allumée efface les autres ; `label` la nomme avec un trait. `air` : air sur la caisse, `swirl` : remous par les vitres, `cold` : souffle de la clim. Règle : un objet par plan, une pièce allumée, un fait. |
| `endcard` | `button`, `next`, `color` | Annonce de la suite (`next`, y=1110). **Ne plus passer `button`** : le bouton « ABONNE-TOI » (y=1000) est un appel générique, interdit par R07 depuis le 17/11 et par la V2 (h 8/12/2026) ; la fin d'un Reel est une promesse de série, une boucle de phrase ou une question (`editorial/recette.md`). |
| `hud` | `from`, `to`, `prefix`, `unit`, `label`, `at`, `hit_at`, `out`, `y`, `size` | Compteur qui file puis freine pour tomber sur `to` exactement à `hit_at` (impact, pulsation, barre). Pensé pour la scène 3D. |
| `callout` | `anchor`, `text`, `at`, `out`, `dx`, `dy`, `color` | Étiquette reliée par un trait à une pièce de la voiture 3D (`engine`, `hood`, `window_r`, `dash`, `seats`, `ac`…), qui suit la caméra. |

**Fond 3D (`background`).** `"background": { "type": "holo3d", "shots": [...] }` pose une scène three.js (vraie voiture
glTF, sol miroir, rayons X, air, décor) sous tous les plans 2D, découpée en plans 3D indépendants. C'est la direction
visuelle de la série depuis l'épisode 6 : format, cadrages, règles de style et procédure dans
[holo3d/README.md](holo3d/README.md), [holo3d/STYLE.md](holo3d/STYLE.md), [holo3d/PROCEDURE.md](holo3d/PROCEDURE.md).
Le rendu complet se fait sur le Mac (GPU) ; le cloud sert aux images clés (`holo3d/shoot.mjs`).

Sous-titres, grille, poussières, vignette et grain sont des calques communs, posés au-dessus de tous les plans. Les transitions ne les déforment donc pas. Les sous-titres reprennent le style des épisodes 1 et 2 : mot prononcé en jaune, taille 62, y=1270.

**Bruitages.** Ils sont placés automatiquement : un souffle à chaque changement de plan, un tic à chaque chapitre, un impact à chaque `pop` et une montée avant le carton de fin. `sound.cues` en ajoute d'autres. Les sons disponibles sont `whoosh`, `impact`, `tick`, `riser`, `hiss`, `hum` et `wind`, chacun réglable avec `at`, `gain` et `dur`. `"auto": false` coupe les repères automatiques. `"auto": "sobre"` ne garde que l'impact des `pop` et le souffle des transitions par shader : ni tic de chapitre, ni montée avant la fin, ni souffle sur les simples fondus (leçon de Melvynx/video-agent-skills : un son à chaque entrée lasse, 2 à 4 sons par short suffisent).

**Pack son.** Avec le pack de fichiers libres (`/mnt/project-files/son/pack_v1/norm`, ou `SOUND_PACK=…`),
`sound.music` prend un morceau calé sur un mot : `{ "file": "music_1_steel_and_seething", "peak_in_file": 27.0, "peak_at": { "word": "hit", "line": "suivant" } }` ;
chaque repère prend un fichier du pack par type (`whoosh`, `impact`, `riser`, `hum`, `wind`, `zap`, `glitch`, `tick`, en
alternance) ou un `file` explicite ; `sound.py` écrit `build/<id>/credits.txt` (crédits CC BY pour la description).
Sans pack, tout est synthétisé comme avant.

**Musique synthétisée.** `sound.music` change la nappe : `progression` (0 : ré m–si♭–fa–do, celle des épisodes 1 à 3 ; 1 : la m–fa–do–sol ; 2 : mi m–do–sol–ré ; 3 : ré m–la m–si♭–do), `transpose` (en demi-tons), `bpm` (76 par défaut) et `seed`. Sans `music`, rien ne change. À 10 shorts par jour, ne jamais reprendre les réglages du short précédent.

## Ajouter un élément

Créer `runtime/elements/<nom>.js`, qui définit `HF.el.<nom> = { mount(section, params, ctx) { ...; return (tl) => { ...tweens GSAP... } } }`, en suivant ces règles :
- `mount` construit le DOM ;
- la fonction renvoyée ajoute les animations à la timeline, aux heures déjà résolues (`params.at`…) ;
- ce qui dépend du temps image par image passe par `HF.onTick(t => …)`, et chaque image doit se calculer à partir de `t` seul ;
- pas de `var()` CSS ni de `transparent` dans les dégradés, parce que les transitions par shader capturent les plans avec html2canvas.

`build.mjs` charge automatiquement tous les fichiers du dossier.
