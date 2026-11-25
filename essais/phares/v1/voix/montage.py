#!/usr/bin/env python3
"""Voix du Reel « tes phares » : prise B (voix/prise_B.mp3) recoupée aux silences et posée sur la partition du film
(trou de 3,1 s après « where do I stop? » pour le 3-2-1).
  python3 essais/phares/voix/montage.py  → essais/phares/voix/voix_montee.wav + voix/mots.json (mots à l'instant dit)"""
import os, subprocess, json, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
# (début dans la prise, fin dans la prise, position dans le film)
SEG = [(0.00, 8.40, 0.00), (9.36, 28.40, 11.30)]   # trou de 3,1 s après « where do I stop? » : le 3-2-1 (bips + chiffres)
DUR = 31.0
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{H}/prise_B.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
a = np.frombuffer(raw, np.float32); out = np.zeros(int(DUR * SR), np.float32)
for t0, t1, p in SEG:
    s = a[int(t0 * SR):int(t1 * SR)].copy(); n = len(s); f = int(0.012 * SR)
    s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
    i = int(p * SR); out[i:i + n] += s[:len(out) - i]
w = wave.open(f'{H}/voix_montee.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
# mots à l'instant dit (sous-titres et partition), retranscrits sur la voix montée
from faster_whisper import WhisperModel
a16 = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{H}/voix_montee.wav', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
seg, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(a16, language='en', word_timestamps=True,
         initial_prompt="Sixty, on low beams. Three hundred feet. Hit the brake. Fifty-three. Thirty-nine. Forty-eight.")
W = [[round(x.start, 2), round(x.end, 2), x.word.strip()] for s in seg for x in s.words]
json.dump(W, open(f'{H}/mots.json', 'w'), ensure_ascii=False)
print(f'{H}/voix_montee.wav', ' '.join(f'{x[2]}@{x[0]}' for x in W))
