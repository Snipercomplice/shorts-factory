# Nouvel épisode hologramme en 5 étapes (procédure pour Opus 5.5, sans recherche)

> **Archivé le 29/10/2026** : remplacé par [BRIEF.md](BRIEF.md) (brief unique, arbitrages dans [BRIEF_annexe.md](BRIEF_annexe.md)). Gardé pour référence ; en cas de conflit, le brief gagne.


Objectif : partir d'un texte validé et sortir les deux montages (YouTube ≤ 30 s, TikTok 35-45 s) avec la scène
`holo3d`, en suivant [STYLE.md](STYLE.md), sans rien inventer de nouveau. Référence à copier :
`episodes/en_ep06_holo/episode.json` (+ `tiktok/episode.json`). Budget visé : ≤ 150 k tokens et ≤ 2 h d'horloge
par épisode, dont 2 × 15 min de rendu sur le Mac. Si une étape dépasse son budget, s'arrêter et le dire à h.

## 0. Ce qu'il faut avant de commencer

- `episodes/<id>/script.json` validé par h (« ok ép. N »), `words.json` + `timeline.json` **réels** (voix Kore
  générée, `tools/align_voice.py` passé sur le Mac). Avec un minutage estimé (`"estimated": true`), on ne fait
  qu'un brouillon d'images, jamais un rendu final.
- Même chose dans `episodes/<id>/tiktok/` pour la version longue.
- Le dépôt à jour (`git pull`), `cd studio && npm ci`, `bash studio/holo3d/get_models.sh` (une fois par machine).
- Lire `/mnt/project-files/lecons_actives.md` et la fin de `journal.md` (règle du projet) ; leçons holo3d : grep dans `lecons_archive.md`.

## 1. Découpage (≈ 10 min, ≈ 15 k tokens)

Faire un tableau, une ligne par phrase du script : **phrase → plan 3D → élément 2D → son**. Choisir dans ce menu,
sans en sortir (toutes les recettes existent dans l'épisode 6) :

| L'idée de la phrase | Plan 3D (`background.shots`) | Élément 2D | Son |
|---|---|---|---|
| Accroche, « cette voiture » | `hero` 10,2 → 8,4, `scan_at: 0`, `scan_from: "xray"`, `lights: 1` à 0,8 s, `flash_at` [0,9], `air` 0,45 | `text` 2 lignes y 300 (titre + question, mot fort en orange) | `zap` + `hum` à 0 |
| Vitre, portière | `door` 5,2 → 4,4, `window: 1` sur le mot, `swirl: 1`, `flash` 0,35 sur le mot | `callout` `window_r` | `whoosh` sur le mot |
| Air, aérodynamique, parachute | `rear34_high` → `rear34`, `look: "xray"`, `scan_from: "solid"`, `air: 1`, `swirl: 1` | `pop` du mot image | `wind` 8 s |
| Soufflerie, vitesse, autoroute | `side` 11 → 9,8, `tunnel: 1`, `grid: 1`, `air: 1`, `air_speed: 16` | `text` « WIND TUNNEL » | `wind` continue |
| Le chiffre | `rear34` 9,6 → 8,4, `slow` dès le mot d'avant (1,9 s, 0,18), `flash_at` + `shake_at` sur le chiffre | `hud` (`hit_at` sur le chiffre) | `riser` qui finit sur le mot + `impact` |
| Moteur, chaleur, carburant | `hood` 6,6 → 5,6 (pitch 16 → 14), `look: "solid"`, `heat: 1`, `key: 0.8` | `callout` `hood` « ENGINE » + `pop` | `hiss` |
| Clim, air froid, compresseur | `door` pitch 22 → 18, yaw 60 → 66, `look: "xray"`, `focus: ["dash"]`, `cold: 1`, `window: 0` ; compresseur : `hood` → `hood_macro` 4,6, `xray`, `ac: 1`, `focus: []` | `pop` cyan ; `callout` `ac` | `whoosh` + `tick` |
| Ville, en ville | `hero` 10,4 → 9,2, `city: 1`, `air` 0,35 lent | `text` « IN TOWN » | — |
| Choc, mur, crash | `wall` 13 → 11 (tx 2 → 4), `wall: 1`, `city` 0,5, `drive: 1.55` dès le mot d'avant, `flash` 0,95 + `shake` 0,08 sur « hit » | `text` NEXT + question suivante | `riser` 1,8 s + `impact` |
| Règle à retenir | `hero_tight` yaw 40 → 32 ; puis `side` yaw 96 → 88 | `text` 2 lignes « A → B » | `whoosh` |
| Jour chaud, perte, pourcentage | `hero_tight` 8,6 → 7,6, `heat: 1`, `key: 1.15`, `slow` + `flash` sur le chiffre | `hud` négatif (−25 %) | `riser` + `impact` |

Règles de rythme : un plan 3D par phrase (deux si la phrase dépasse 4 s : couper sur le mot clé), premier plan à 0,
dernier plan = la question de l'épisode suivant. Coupe toutes les 2 à 3 s.

## 2. Écrire `episode.json` (≈ 20 min, ≈ 40 k tokens)

1. Copier `episodes/en_ep06_holo/episode.json` dans `episodes/<id>/episode.json`, changer `id` et `title`.
2. Remplacer les plans 3D et 2D par ceux du tableau, avec les clés d'heure sur les mots réels du script
   (`{ "word": "twenty", "line": "soufflerie", "offset": -0.05 }`). Vérifier chaque mot dans `words.json`
   (`build.mjs` s'arrête sur un mot introuvable et le nomme).
3. Son : garder `"auto": "sobre"`, choisir la musique (YouTube : `music_1_steel_and_seething`, pic 27,0 s ;
   TikTok : `music_alt_dangerous`, pic 52,2 s ; alternatives dans `/mnt/project-files/son/pack_v1/MANIFEST.md`),
   `peak_at` = le dernier moment fort. Risers avec `offset` négatif égal à `dur` (ils finissent sur le mot).
4. Construire : `node studio/build.mjs episodes/<id> build/<id>` → doit afficher la liste des plans et aucune erreur.
5. Même chose pour `episodes/<id>/tiktok/episode.json` (id `<id>_tiktok`) : mêmes plans + ceux des phrases en plus.

Squelette minimal :

```json
{ "id": "en_epNN_sujet", "title": "Question-titre", "fps": 60,
  "theme": { "bg": "#0b111b", "bg2": "#16233a", "yellow": "#FF6B1A", "cyan": "#38d6ff" },
  "overlays": ["captions", "vignette", "grain"], "captions": { "max_width": 560, "max_chars": 14 },
  "background": { "type": "holo3d", "variant": "Torched Graphite", "bloom": 0.4, "shots": [ /* plans 3D, § 1 */ ] },
  "shots": [ /* plans 2D : { "id", "from", "elements": [...] } */ ],
  "sound": { "auto": "sobre", "music": { "file": "music_1_steel_and_seething", "peak_in_file": 27.0, "peak_at": { "word": "…", "line": "…" } }, "cues": [ /* § 1 */ ] } }
```

## 3. Images clés et contrôle (≈ 15 min, ≈ 30 k tokens, ≤ 2 tours de correction)

```bash
node studio/holo3d/shoot.mjs build/<id> /tmp/kf 1.0,3.1,<rayons X>,<hit_at du chiffre>,<pièce clé>,<fin> --scale 0.5
```

Assembler les 6 images (PIL) et passer les 8 questions de STYLE § 4. Corriger `episode.json`, reconstruire, retirer
seulement les images qui ont changé. Au deuxième tour sans succès : s'arrêter, montrer la planche à h avec la question
précise. Avec un accord de h sur la planche (« ok », « go »), passer au rendu ; **jamais de rendu complet avant**.
Envoyer la planche en pleine résolution (`--scale 1`) dans `/mnt/project-files/videos/<id>_holo/`.

## 4. Rendu (Mac) puis son et exports (cloud) (≈ 2 × 15 min Mac, ≈ 20 k tokens)

Une seule tâche lourde à la fois sur le Mac (demander au fil de production s'il tourne). Par Remote Control :

```bash
cd ~/shorts-voix-test/repo && git pull                      # dépôt du Mac
(cd studio && npm ci) && bash studio/holo3d/get_models.sh   # une fois
export INTER_DIR=$HOME/shorts-voix-test/fonts/inter
caffeinate -i bash studio/render.sh episodes/<id> build/<id>/muet.mp4            # YouTube, 60 i/s, ≈ 15 min
caffeinate -i bash studio/render.sh episodes/<id>/tiktok build/<id>_tiktok/muet.mp4
```

Contrôle sur place : `ffprobe build/<id>/muet.mp4` (durée = `timeline.total`, 1080×1920), 3 images extraites
(`ffmpeg -ss 1 -i muet.mp4 -frames:v 1 a.png`) identiques aux images clés. Rapatrier les deux `muet.mp4` dans le
cloud (outils de dossier Cowork : `device_stage_files` ; sinon branche git temporaire `tmp/muet-<id>` supprimée
après). Puis, dans le cloud, où est le pack son. Attention : `build.mjs` vide `build/<id>` → construire D'ABORD,
copier le `muet.mp4` rapatrié ENSUITE (sinon le rendu du Mac est effacé).

```bash
node studio/build.mjs episodes/<id> build/<id>
cp <muet.mp4 rapatrié> build/<id>/muet.mp4        # ou : git show origin/tmp/muet-<id>:build/<id>/muet.mp4 > build/<id>/muet.mp4
python3 studio/sound.py build/<id>/sound.json build/<id>/musique.wav build/<id>/sfx.wav   # écrit aussi credits.txt
(cd build/<id> && python3 ../../tools/mix.py ../../episodes/<id>/voix.mp3 musique.wav sfx.wav mix.wav)
bash tools/export.sh build/<id>/muet.mp4 build/<id>/mix.wav <id> exports/<id>   # YouTube 60 i/s, Instagram/Snapchat 30 i/s, TikTok ≤ 9,8 Mo (2 passes, ≈ 5 min)
```

Même chose pour `_tiktok` (voix `episodes/<id>/tiktok/voix.mp3`).

## 5. Vérification et publication (≈ 15 min, ≈ 20 k tokens)

1. Extraire 6 images de l'export final aux mêmes instants qu'à l'étape 3 et vérifier qu'elles sont identiques
   (sous-titres compris). Écouter n'est pas possible : vérifier `ffmpeg -af ebur128` (−14 LUFS ± 1) et que les
   impacts tombent sur les mots (`sound.json`).
2. Copier les exports dans `/mnt/project-files/videos/<id>_holo/` et les montrer à h. Attendre « ok vidéo ép. N ».
   **Rien n'est publié sans cet accord.**
3. `publication.json` : titre = question-titre, description avec la question oui/non, « synthétique = Oui »,
   et les crédits : contenu de `build/<id>/credits.txt` + « 3D car model: Eric Chadwick / DGG, Khronos glTF Sample
   Assets, CC-BY 4.0 ».
4. Publier avec les outils existants (`tools/youtube_uploadpost.py`, `instagram_publish.py`, `facebook_publish.py`,
   TikTok à la main), puis `statut.json`, ligne dans `CHANGELOG.md`, journal.

## Quand ça casse

| Symptôme | Cause | Remède |
|---|---|---|
| `mot introuvable « x » dans « ligne »` | le mot n'est pas dans `words.json` ou mauvaise ligne | `nth`, ou vérifier l'orthographe (ponctuation ignorée) |
| `plan X : il finit avant de commencer` | `at`/`from` au-delà de `total` ou désordonné | remettre les plans 2D dans l'ordre chronologique |
| `lancer bash studio/holo3d/get_models.sh` | modèle absent | le lancer (hors git) |
| voiture grise, image laiteuse | lumière clé trop forte, flash en espace linéaire | `key` 0,6-0,8, ne pas toucher à `post.js` |
| blob orange ou blanc | `focus` + `pulse` près de la caméra, ou coque Fresnel trop proche | `pulse: 0`, `focus: []`, reculer (`dist`) |
| étiquette hors image | ancre près du bord | `dx` opposé, `dy` plus petit |
| rendu cloud interminable | SwiftShader (4 s/image) | rendre sur le Mac ; le cloud ne sert qu'aux images clés |
| `Chrome introuvable` | pas de navigateur | `CHROME=/chemin` (Mac : Google Chrome) |
| Hugging Face / calage impossible dans le cloud | réseau du conteneur | `align_voice.py` sur le Mac |
