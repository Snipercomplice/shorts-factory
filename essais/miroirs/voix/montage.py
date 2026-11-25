#!/usr/bin/env python3
"""Voix du Reel « un seul rétro le dit » : une prise (défaut C) coupée aux fins de phrase et reposée avec des silences voulus
(v2 : 3,0 s après « Which one is closer? » pour le 3-2-1 ; un temps après « Small looks far » pour le coup d'œil au rétro).
  python3 essais/miroirs/voix/montage.py [B|C|D]  → voix/voix_montee.wav + voix/mots.json (mots à l'instant dit)"""
import os, sys, subprocess, json, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
P = sys.argv[1] if len(sys.argv) > 1 else 'B'
TEMPO = float(os.environ.get('TEMPO', '1.0'))   # R08 : pas d'accélération TTS (1.0) ; seuls les silences sont resserrés
mots = [[w[0] / TEMPO, w[1] / TEMPO, w[2]] for w in json.load(open(f'{H}/mots_{P}.json'))]
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{H}/prise_{P}.mp3', '-af', f'atempo={TEMPO}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
a = np.frombuffer(raw, np.float32)
# silences de la prise (< -45 dBFS pendant 0,15 s ou plus), chacun ramené à une durée voulue selon le mot qui le précède
fr = 480; n = len(a) // fr; db = 20 * np.log10(np.sqrt((a[:n * fr].reshape(n, fr) ** 2).mean(1)) + 1e-9); calme = db < -45
runs, i = [], 0
while i < n:
    if calme[i]:
        j = i
        while j < n and calme[j]: j += 1
        if j - i >= 15 and i > 0: runs.append((i / 100, j / 100))
        i = j
    else: i += 1
GAPS = [('times', 0.30), ('it.', 0.40), ('me', 0.22), ('closer?', 3.0), ('distance', 0.22), ('feet.', 0.45), ('flat', 0.22),
        ('half.', 0.50), ('far', 0.35), ('head.', 0.60), ('line', 0.30)]
def cible(t):
    w = min(mots, key=lambda m: abs(m[1] - t))[2].lower().strip(',')
    for g, v in GAPS:
        if w.rstrip('.?').startswith(g.rstrip('.?')) and (g[-1] not in '.?' or w.endswith(g[-1])): return v
    return 0.13   # pause dans la phrase (virgule) : resserrée
parts, t, pos, carte = [], 0.0, 0.10, []
out = np.zeros(int(40 * SR), np.float32)
def pose(t0, t1):
    global pos
    s = a[int(t0 * SR):int(t1 * SR)].copy(); f = int(0.010 * SR); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
    i = int(pos * SR); out[i:i + len(s)] += s; pos += len(s) / SR
t = max(0, mots[0][0] - 0.05)
for r0, r1 in runs:
    pose(t, r0 + 0.04); g = cible(r0); pos += max(0, g - 0.08); t = r1 - 0.04
pose(t, len(a) / SR); pos -= 0
DUR = round(pos + 1.4, 2)   # dernière phrase + 3 s de fin (la phrase finale tient dans la fenêtre exemptée par R26)
out = out[:int(DUR * SR)]
w = wave.open(f'{H}/voix_montee.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
from faster_whisper import WhisperModel
a16 = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{H}/voix_montee.wav', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
seg, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(a16, language='en', word_timestamps=True,
         initial_prompt="Everyone's read this a thousand times. Two cars behind me. Same distance. Thirty feet. Twenty years reading that line.")
W = [[round(x.start, 2), round(x.end, 2), x.word.strip()] for s in seg for x in s.words]
for w in W: w[2] = {'30': 'Thirty', '30.': 'Thirty.', '20': 'Twenty', 'thirty': 'Thirty'}.get(w[2], w[2])   # sous-titres = le texte du script
json.dump({'prise': P, 'dur': DUR, 'mots': W}, open(f'{H}/mots.json', 'w'), ensure_ascii=False)
print(P, DUR, ' '.join(f'{x[2]}@{x[0]}' for x in W))
