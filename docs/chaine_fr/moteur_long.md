# Moteur de la vidéo longue 16:9 (chaîne FR) : mode d'emploi

Écrit le 1/11/2026 (fil « moteur 16:9 »). Ordre des commandes pour un épisode `episodes_fr/<id>/`, du texte au kit de
mise en ligne. Chaque outil a son usage détaillé en tête de fichier ; les numéros renvoient à la carte
`docs/chaine_fr/checkpoints_qualite_2026-11-01.md`. Règle commune : 0 ALERTE avant l'étape suivante.

## 0. Ce que le moteur partage avec les Shorts (et ce qu'il ne touche pas)

- Un seul dépôt. Le code commun s'étend par options : `format: "16x9"` dans episode.json (build.mjs, core.js,
  flat2d.js, overlays.js, carton `chapter_card`), `--long` / `--16x9` / `--video` sur les outils existants, qui
  basculent tôt vers des fichiers à part (`check_long.py`, `voix_long.py`, `qa_voice_long.py`, `mix_long.py`,
  `qa_video_long.py`, `lint_long.py`). Sans l'option, l'ancien code tourne tel quel.
- Garde-fou : `python3 tools/test_long.py --rendu` reconstruit 3 Shorts (ép. 10, 17, 23) et compare episode.json,
  index.html, sound.json (empreinte exacte) et 5 images de chacun (empreinte par blocs, tolérance 2 niveaux) à
  `tools/test_long_golden.json`. À lancer avant toute PR qui touche `studio/`.
- Dossiers FR : `episodes_fr/` (épisodes, `prononciation_commune.json`, `seuils.json`, `_gabarit/`),
  `docs/chaine_fr/`, `sujets/longues_fr.md`. Les identifiants qui commencent par `_` sont des bancs d'essai
  (`_demo_moteur`) : leurs sorties vont dans `build/`, jamais dans `/mnt/project-files/`.

## 1. Texte et sources (avant la voix)

```bash
cp -r episodes_fr/_gabarit episodes_fr/<id>              # script.json, sources.md, publication.json, prononciation.json, decoupage/c1.json
python3 tools/texte_long.py episodes_fr/<id>              # texte.txt (une phrase par ligne, « :: » images) → script.json
python3 tools/check_script.py --long episodes_fr/<id>    # 2.1-2.10, 2.13, 2.14 (persona interdite, conseil attribué)
python3 tools/lint_sources.py episodes_fr/<id>           # 1.2, 1.3, 5.6 : chaque nombre dit est sourcé, exact = 2 sites
python3 tools/juge_texte_long.py episodes_fr/<id>        # 2.11 : clarté par chapitre + contradicteur, 2 tours (signaux répétés)
python3 tools/long_lib.py episodes_fr/<id>               # aperçu : mots et durée estimée par chapitre
```

Format du texte : `chapitres → paragraphes → phrases {key, text, images[]}` (détail en tête de `tools/long_lib.py`).
Le `|` dans une phrase marque une coupe d'image (2.13). Nombres en lettres dans le texte dit ; `tools/nombres_fr.py`
les relit en chiffres pour les contrôles.

## 2. Voix (payant : jamais relancé pour rien)

Dans le cloud (environnement « Chaîne FR » : clé Gemini injectée, openaipublic joignable), installer d'abord, ~10 min :
`pip install soundfile pyloudnorm torch openai-whisper` (depuis PyPI : download.pytorch.org est bloqué). Le modèle
Whisper `small` (461 Mo) se télécharge au 1er contrôle.

```bash
python3 tools/voix_gemini.py --long episodes_fr/<id> --sec       # gratuit : montre ce qui serait envoyé
python3 tools/voix_gemini.py --long episodes_fr/<id>             # Algieba, un appel par paragraphe, cache par empreinte
python3 tools/qa_voice.py --long episodes_fr/<id>                # Whisper : mots, nombres, sigles, coutures, silences
python3 tools/qa_voice.py --mots-a-risque episodes_fr/<id>       # mots_a_risque.mp3 : 30 s d'écoute pour h (3.5)
python3 tools/voix_gemini.py --long episodes_fr/<id> --refaire c3p2   # un paragraphe seul, si l'écoute le demande
```

Durée : Algieba lit à ~2,8 mots/s, plus vite que l'estimation à 2,6. L'assemblage ralentit le corps à 2,7 mots/s au
plus et accélère le 1er chapitre jusqu'à 3,0 (h, 2/11 : intonation aimée, « juste le début trop lent »). Pour 14-16 min,
viser ~2 250 mots de texte (ép. 1 : 2 065 mots → 12:59 sans ralenti).

Accueil et outro (h, 2/11) : `{accueil}` = « Bonjour à tous… » juste après la promesse (l'accroche reste en premier) ;
`{outro}` = l'appel à s'abonner après la ligne clé, sur l'écran de fin. Rappel « abonne-toi » en bas de l'écran toutes
les 5 min au rendu (à faire avec les images).

Prononciation : `episodes_fr/prononciation_commune.json` (CO, CO2, ADEME, kWh…) puis `episodes_fr/<id>/prononciation.json`.
Chaque faute entendue par h = une entrée dans le fichier commun, le jour même.

## 3. Calage, découpage, planche

```bash
python3 tools/long_lib.py episodes_fr/<id> --plat build/<id>_long/script_plat.json
WHISPER_MODEL=small python3 tools/align_voice.py build/<id>_long/script_plat.json episodes_fr/<id>/voix.mp3 episodes_fr/<id>
#   (avant la voix : python3 tools/chapitres_long.py episodes_fr/<id> estimer, minutage à 2,6 mots/s,
#    ou au `debit_cible` du script.json s'il existe : ép. 2 = 3,0, référence « Cheat codes » du 15/11)
#   l'IA écrit episodes_fr/<id>/decoupage/c1.json … c7.json (scènes de studio/flat2d/SCENES.md, heures relatives au chapitre)
python3 tools/chapitres_long.py episodes_fr/<id> preparer   # un projet flat2d 16:9 par chapitre, chapitres.json/.txt
python3 tools/lint_episode.py --long episodes_fr/<id>       # 5.2, 5.3, 5.5, score « risque diaporama » (B2)
bash tools/planche.sh --video episodes_fr/<id> --pas 5      # planche de toute la vidéo (après le rendu, 7.2)
```

## 4. Rendu, son, contrôle complet

```bash
python3 tools/chapitres_long.py episodes_fr/<id> rendre     # EN TÂCHE DE FOND : ~2,6 s de calcul par seconde (15 min ≈ 40 min)
python3 tools/chapitres_long.py episodes_fr/<id> assembler  # concaténation sans réencodage, durées à ±1,5 image
python3 tools/mix.py --long episodes_fr/<id>                # musique par chapitre −32 dB, montées aux blancs, −14 LUFS
python3 tools/chapitres_long.py episodes_fr/<id> exporter build/<id>_long/mix.wav   # exports/<id>/<id>_16x9.mp4
# qualité (4/11) : RESOLUTION=4k devant `rendre` (≈ 2 images/s sur 4 cœurs, ≈ 3 h 30 pour 14 min) ; `exporter` ramène en
# 1440p lanczos à 16 Mb/s. Son : tools/piste_sons.py (ambiances/bruitages) puis mix.py --long … --bruits build/<id>_long/bruits.wav
python3 tools/srt_long.py episodes_fr/<id>                  # sous_titres.srt (≤ 40 car., 2 lignes, ≤ 17 car./s)
python3 tools/qa_video.py --16x9 episodes_fr/<id>           # encodage YouTube, son, noirs, figés, zone sûre, SRT, chapitres
```

Un chapitre dont le projet n'a pas changé n'est pas re-rendu (empreinte) : corriger un plan du chapitre 4 ne coûte
que le chapitre 4.

## 5. Kit de mise en ligne (h envoie lui-même)

Avant le kit : miniatures et titres selon [miniatures.md](miniatures.md) (`tools/miniature_fil.py` à 0 ALERTE, fil simulé regardé).

```bash
python3 tools/kit_publication.py episodes_fr/<id>           # 8.1, 8.4, 6.4, 9.1 → /mnt/project-files/videos/<id>/kit/
```

Claude ne crée aucun compte et ne publie rien : le kit dit à h quoi faire dans YouTube Studio.

## 6. Tests

```bash
python3 tools/test_long.py           # contrôles texte, sources, nombres, SRT, voix (sans appel), qa voix, mix
python3 tools/test_long.py --rendu   # + les 3 Shorts doivent sortir identiques (≈ 10 min)
```

Banc d'essai bout à bout : `episodes_fr/_demo_moteur` (3 chapitres, 42 s) ; `python3 tools/voix_factice.py episodes_fr/_demo_moteur`
pose une voix de remplacement gratuite (non versionnée), puis les commandes des §3-4 dans l'ordre.

## 7. Ce qui manque encore (1/11)

- Vraie voix essayée le 2/11 sur la démo (38 s, 0 alerte après correctif) : gemini-3.8-flash-tts renvoie un WAV
  avec un bloc C2PA (certificat d'origine IA), à ne pas lire comme du PCM (`audio_lib.pcm_gemini`, contrôle
  `audio_lib.bruits`). La démo ne contient ni nombre ni sigle : `--mots-a-risque` n'y a rien à extraire ; à refaire
  sur le 1er vrai texte.
- `miniature.py` (8.2), `sujets.py --long` (1.1), charte 16:9 (5.9), `retention_long.py` (10.1).
- Seuil du score B2 : fixé sur la 1re vidéo validée par h (`episodes_fr/seuils.json`).
- Identité visuelle FR : le raton laveur « UH » est la mascotte de la chaîne anglaise ; le banc d'essai l'utilise
  faute de mieux, la chaîne FR doit avoir la sienne avant la 1re vidéo.
