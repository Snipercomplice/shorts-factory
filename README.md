# shorts-factory : état au 19/10/2026

Voici le code qui a produit les 16 vidéos du 19 octobre : 2 épisodes, en FR et en EN, pour 4 plateformes.
Les épisodes 1 et 2 ont chacun leur propre `engine.py` (pycairo), retouché à la main.

À partir de l'épisode 3, un épisode se décrit dans un seul fichier, `episode.json`, rendu par la bibliothèque de scènes `studio/` (HyperFrames). Il n'y a plus de code par épisode. Voir [studio/README.md](studio/README.md).

```
bash studio/produce.sh episodes/fr_ep03_vitesse     # → exports/fr_ep03_vitesse/
```

## Ce qu'il y a dedans

```
episodes/<épisode>/
  engine.py        rendu image par image (pycairo), 1080x1920, 60 i/s, envoyé à ffmpeg/libx264
  align_voice.py   horodatage mot à mot de la voix (faster-whisper "small") calé sur le texte du script → words.json, timeline.json
  sound_v3.py      musique et bruitages synthétisés en numpy, calés sur les mots-clés
  mix_v3.py        voix + musique baissée sous la voix + bruitages
  voix.mp3         voix finale (ElevenLabs, eleven_multilingual_v2)
  timeline.json / words.json   minutage produit par align_voice.py
  render.log       journal du rendu
tools/
  export.sh        loudnorm -14 LUFS, encodage H.264/AAC, versions 60 i/s (YouTube) et 30 i/s (TikTok, Instagram, Snapchat)
  qa_voice.py      contrôle d'une prise : pauses et micro-coupures de 10 à 60 ms
  shorten_pauses.py  raccourcit les silences de plus de 0,32 s, sans toucher la parole
  patch_*.py, en_translate.py  modifications appliquées aux moteurs (diesel, lumières, version anglaise)
```

## Refaire un épisode de bout en bout

Il faut Python 3.11 ou plus, ffmpeg, la police Inter Display, et les paquets
`pip install pycairo numpy soundfile pyloudnorm faster-whisper pillow`.

```
cd episodes/fr_ep02_diesel
ffmpeg -i voix.mp3 -ar 44100 -ac 1 voix.wav
python3 align_voice.py voix.wav                      # → words.json, timeline.json
python3 sound_v3.py timeline.json musique.wav sfx.wav
python3 mix_v3.py voix.wav musique.wav sfx.wav mix.wav
python3 engine.py timeline.json words.json muet.mp4  # environ 15 min sur 2 cœurs
bash ../../tools/export.sh muet.mp4 mix.wav Ep02_diesel ../../exports/ep02
```

Pour contrôler quelques images sans tout rendre :
`python3 engine.py timeline.json words.json ctl/f --frames 1.0,15.6,17.6`

## Limites connues

- Il y a un moteur par épisode, encore modifié à la main. C'est le chantier n°1.
- Les voix ElevenLabs viennent du compte gratuit. Ce compte est bloqué en partie et ne donne pas le droit à un usage commercial.
- Il n'y a pas encore de publication automatique.
