#!/usr/bin/env python3
"""Voix du Reel « la canette oubliée qui gèle » (en_ep118_frozensoda) : une prise Kore coupée à ses silences et reposée avec des
silences voulus (le voyant, le geste à la pompe, la vapeur qui file, le voyant qui reste). Aucune accélération. Méthode et code repris de
essais/cables_minutes/voix/montage.py.
  python3 essais/phares_neige/voix/montage.py [B|C]  → voix/voix_montee.wav + voix/mots.json + ../voix.js (lu par film.html)
Variables : GAPS_JSON='{"bumper.": 1.2}' pour essayer d'autres silences."""
import os, sys, subprocess, json, wave, re
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
P = sys.argv[1] if len(sys.argv) > 1 else 'A'
RACINE = os.path.join(H, '..', '..', '..')
SCRIPT = json.load(open(os.path.join(RACINE, 'episodes', 'en_ep118_frozensoda', 'script.json')))
# silence voulu APRÈS le mot (secondes) ; les autres pauses de la prise sont ramenées à 0,13 s
GAPS = {'car.': 0.3, 'tonight.': 0.3, 'morning?': 0.45, 'freeze.': 0.15, 'water.': 0.35, 'pop!': 0.6, 'ceiling.': 0.4}
GAPS_IDX = {}            # silence voulu après le mot n° i (rempli plus bas : les deux « swells. »)
COUPE_FORCEE = ['pop!']  # couper juste avant ce mot même sans silence dans la prise (suspense avant l'explosion)
GAPS.update(json.loads(os.environ.get('GAPS_JSON', '{}')))
FIN = 1.5                      # image tenue après le dernier mot
mots = json.load(open(f'{H}/mots_{P}.json'))
# les sous-titres portent le texte du script : on recale l'orthographe quand le compte de mots est le même
texte = ' '.join(l['text'] if isinstance(l, dict) else l for l in SCRIPT['lines']).split() if 'lines' in SCRIPT else []
if len(texte) == len(mots): mots = [[m[0], m[1], t] for m, t in zip(mots, texte)]
else: print(f'ATTENTION : {len(mots)} mots entendus pour {len(texte)} écrits, orthographe de la transcription gardée', file=sys.stderr)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{H}/prise_{P}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
a = np.frombuffer(raw, np.float32)
fr = 480; n = len(a) // fr; db = 20 * np.log10(np.sqrt((a[:n * fr].reshape(n, fr) ** 2).mean(1)) + 1e-9)
# une coupe par écart entre deux mots (≥ 0,18 s) : le plus long creux (< -35 dBFS, souffles compris) trouvé dans l'écart
runs = []
for k, (m0, m1) in enumerate(zip(mots, mots[1:])):
    if m1[0] - m0[1] < 0.18: continue
    i0, i1 = max(0, int((m0[1] - 0.08) * 100)), min(n, int((m1[0] + 0.08) * 100)); best = None; i = i0
    while i < i1:
        if db[i] < -35:
            j = i
            while j < i1 and db[j] < -35: j += 1
            if best is None or j - i > best[1] - best[0]: best = (i, j)
            i = j
        else: i += 1
    if best and best[1] - best[0] >= 9: runs.append((best[0] / 100, best[1] / 100, k))
# seconde passe : un vrai silence (< -45 dBFS, ≥ 0,30 s) que whisper a rangé dans la durée d'un mot (« Closed. » long de 1,2 s)
i = int(mots[0][0] * 100)
while i < int(mots[-1][0] * 100):
    if db[i] < -45:
        j = i
        while j < n and db[j] < -45: j += 1
        if j - i >= 30 and not any(r0 < j / 100 and i / 100 < r1 for r0, r1, _ in runs):
            k = max(k for k, m in enumerate(mots) if m[0] <= i / 100)
            while any(r[2] == k and r[0] < i / 100 for r in runs): k += 1      # ce mot a déjà son silence avant celui-ci : c'est donc le suivant
            runs.append((i / 100, j / 100, k))
        i = j
    else: i += 1
# coupes forcées : avant un mot donné, même quand la prise enchaîne sans silence
for i, m in enumerate(mots):
    if m[2].lower() in COUPE_FORCEE and i > 0 and not any(r[2] == i - 1 for r in runs):
        b = (mots[i - 1][1] + m[0]) / 2; runs.append((b - 0.04, b + 0.04, i - 1))
sw = [i for i, m in enumerate(mots) if m[2].lower().startswith('swells')]
if len(sw) == 2: GAPS_IDX[sw[0]] = 0.12; GAPS_IDX[sw[1]] = 0.65
runs.sort()
def cible(w): return GAPS[w] if w in GAPS else 0.30 if w[-1:] in '.?!' else 0.13
pos, carte = 0.10, []          # carte : (début dans la prise, fin dans la prise, début dans le montage)
out = np.zeros(int(60 * SR), np.float32)
def pose(t0, t1):
    global pos
    s = a[int(t0 * SR):int(t1 * SR)].copy(); f = int(0.010 * SR); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
    i = int(pos * SR); out[i:i + len(s)] += s; carte.append((t0, t1, pos)); pos += len(s) / SR
t = max(0, mots[0][0] - 0.05)
for r0, r1, k in runs:
    if r0 + 0.04 <= t: continue
    pose(t, r0 + 0.04); pos += max(0, (GAPS_IDX[k] if k in GAPS_IDX else cible(mots[k][2].lower())) - 0.08); t = r1 - 0.04
pose(t, len(a) / SR)
fin_voix = max(i for i in range(len(out)) if abs(out[i]) > 0.003) / SR if np.abs(out).max() > 0.003 else pos
DUR = round(fin_voix + FIN, 2); out = out[:int(DUR * SR)]
w = wave.open(f'{H}/voix_montee.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def vers(tm):
    c = min(carte, key=lambda c: 0 if c[0] <= tm <= c[1] else min(abs(tm - c[0]), abs(tm - c[1])))
    return round(c[2] + min(max(tm, c[0]), c[1]) - c[0], 2)
W = [[vers(m[0]), vers(m[1]), m[2]] for m in mots]
# whisper place mal le bord des mots autour d'une pause (jusqu'à 0,3 s) : là où on a coupé, le bord vrai est celui du creux
for r0, r1, i in runs:
    W[i][1] = vers(r0); W[i + 1][0] = vers(r1)
    W[i][0] = min(W[i][0], W[i][1] - 0.05); W[i + 1][1] = max(W[i + 1][1], W[i + 1][0] + 0.05)
d = {'prise': P, 'dur': DUR, 'mots': W}
json.dump(d, open(f'{H}/mots.json', 'w'), ensure_ascii=False)
open(os.path.join(H, '..', 'voix.js'), 'w').write('// écrit par voix/montage.py : ne pas modifier à la main\nconst VOIX = ' + json.dumps(d, ensure_ascii=False) + ';\n')
print(P, DUR, ' '.join(f'{x[2]}@{x[0]}' for x in W))
