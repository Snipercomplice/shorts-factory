#!/usr/bin/env python3
"""Voix du Reel « 20 ou 30 » : prise B (voix/prise_B.mp3) recoupée aux silences et posée sur la partition du film
(pari tenu ~1,6 s après « still going? », « twenty-seven » sur l'instant où ma voiture passe la ligne).
  python3 essais/vitesse/voix/montage.py  → essais/vitesse/voix/voix_montee.wav + voix/mots.json (mots à l'instant dit)"""
import os, subprocess, json, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
# (début dans la prise, fin dans la prise, position dans le film)
SEG = [(0.00, 2.20, 0.00), (2.30, 4.75, 2.15), (4.85, 8.30, 4.30), (8.45, 10.85, 9.65), (10.85, 12.80, 11.90),
       (12.95, 14.10, 14.10), (14.15, 16.05, 15.20), (16.10, 18.30, 16.65), (18.35, 24.00, 18.75), (24.05, 26.70, 24.65)]
DUR = 27.75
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
         initial_prompt="Same street. Same kid. She drives twenty. I drive thirty. Twenty-seven. We brake.")
W = [[round(x.start, 2), round(x.end, 2), x.word.strip()] for s in seg for x in s.words]
json.dump(W, open(f'{H}/mots.json', 'w'), ensure_ascii=False)
print(f'{H}/voix_montee.wav', ' '.join(f'{x[2]}@{x[0]}' for x in W))
