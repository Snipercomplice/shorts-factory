#!/usr/bin/env python3
"""Horodate les mots d'une prise de voix (faster_whisper, modèle small) pour le montage.
  python3 essais/cle_sans_serrure/voix/mots.py [A]   → voix/mots_<A>.json = [[début, fin, mot], ...]
Le son est décodé par ffmpeg puis donné en tableau à whisper (lui donner le chemin du fichier échoue dans le cloud)."""
import os, sys, json, subprocess
import numpy as np
from faster_whisper import WhisperModel
H = os.path.dirname(os.path.abspath(__file__)); P = sys.argv[1] if len(sys.argv) > 1 else 'A'
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{H}/prise_{P}.mp3', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
a = np.frombuffer(raw, np.float32)
seg, _ = WhisperModel(os.environ.get('WHISPER_MODEL', 'small'), device='cpu', compute_type='int8').transcribe(a, language='en', word_timestamps=True)
mots = [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in seg for w in s.words]
json.dump(mots, open(f'{H}/mots_{P}.json', 'w'), ensure_ascii=False)
print(len(mots), 'mots,', round(len(a) / 16000, 1), 's :', ' '.join(m[2] for m in mots))
