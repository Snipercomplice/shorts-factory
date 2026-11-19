#!/usr/bin/env python3
"""Voix du Reel P (en_ep81_parkpawl) : resserre les blancs de la prise Gemini (h : voix sans blancs, >= 3,5 mots/s).
Usage : python3 essais/park/voix/montage.py essais/park/voix/prise2_brute.mp3 essais/park/voix/voix.wav
Chaque silence (RMS < -38 dBFS sur 20 ms) plus long que GARDE est ramené à GARDE, sauf le temps avant « That's the
push » (BEAT). Fondus de 8 ms à chaque coupe."""
import sys, subprocess, numpy as np, wave
SR = 24000; GARDE = 0.16; BEAT = 0.38; SEUIL = 10 ** (-38 / 20)
src, out = sys.argv[1], sys.argv[2]
x = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-i', src, '-ac', '1', '-ar', str(SR),
                                  '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
h = int(0.02 * SR); n = len(x) // h
rms = np.sqrt(np.mean(x[:n * h].reshape(n, h) ** 2, axis=1))
sil = rms < SEUIL
zones = []; i = 0
while i < n:
    if sil[i]:
        j = i
        while j < n and sil[j]: j += 1
        zones.append((i * h, j * h)); i = j
    else: i += 1
beat_t = float(sys.argv[3]) if len(sys.argv) > 3 else 24.7   # fin de « torque lock. », juste avant « That's the push »
keep = []; pos = 0; f = int(0.008 * SR)
for a, b in zones:
    if a == 0: pos = max(0, b - int(0.03 * SR)); continue          # silence de tête : 30 ms
    d = (b - a) / SR; g = BEAT if abs(a / SR - beat_t) < 0.4 else GARDE
    if d > g:
        m = a + int(g / 2 * SR); m2 = b - int(g / 2 * SR)
        keep.append(x[pos:m].copy()); pos = m2
keep.append(x[pos:])
y = keep[0]
for k in keep[1:]:
    r = np.linspace(0, 1, f)
    y = np.concatenate([y[:-f], y[-f:] * (1 - r) + k[:f] * r, k[f:]])
# fin : 0,25 s après le dernier mot
e = np.where(np.abs(y) > SEUIL)[0][-1]; y = y[:e + int(0.25 * SR)]
w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
print(out, round(len(y) / SR, 2), 's')
