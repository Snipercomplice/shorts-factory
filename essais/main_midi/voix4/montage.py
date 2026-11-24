#!/usr/bin/env python3
"""Voix du Reel v4 « main à midi » : prise A (voix4/prise_A.mp3) recoupée aux silences, avec des temps ajoutés pour le choix
du spectateur (après « Pick one. ») et pour les passages d'un volant à l'autre.
  python3 essais/main_midi/voix4/montage.py  → essais/main_midi/voix4/voix_montee.wav"""
import os, subprocess
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
# (début dans la prise, fin dans la prise, position dans le film) ; décalages : A 0, B +0,90, C +0,60, D +1,20, E +1,70, F +2,00
SEG = [(0.00, 5.60, 0.00), (5.60, 8.40, 6.50), (8.60, 17.45, 9.20), (17.45, 20.30, 18.65), (20.30, 23.35, 22.00), (23.35, 25.30, 25.35)]
DUR = 27.6
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{H}/prise_A.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
a = np.frombuffer(raw, np.float32); out = np.zeros(int(DUR * SR), np.float32)
for t0, t1, p in SEG:
    s = a[int(t0 * SR):int(t1 * SR)].copy(); n = len(s); f = int(0.012 * SR)
    s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
    i = int(p * SR); out[i:i + n] += s[:len(out) - i]
import wave
w = wave.open(f'{H}/voix_montee.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print(f'{H}/voix_montee.wav')
