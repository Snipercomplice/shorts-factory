#!/usr/bin/env python3
"""Voix du Reel « le sapin et le coffre ouvert », script v3 (film2.html) : une prise Kore coupée à ses silences et reposée avec
des silences voulus (le temps après « You know the one. », le blanc avant « Turns out », après « don't. »). Même code que montage.py.
  python3 essais/sapin_coffre/voix/montage2.py [A]  → voix/voix2_montee.wav + voix/mots2.json + ../voix2.js (lu par film2.html)
Entrées : voix/prise2_<A>.mp3 et voix/mots2_<A>.json (mots horodatés, tools/align_voice.py).
Variables : GAPS_JSON='{"quiet.": 1.0}' pour essayer d'autres silences."""
import os, sys, subprocess, json, wave, re
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
P = sys.argv[1] if len(sys.argv) > 1 else 'A'
RACINE = os.path.join(H, '..', '..', '..')
SCRIPT = json.load(open(os.path.join(RACINE, 'episodes', 'en_ep146_treetrunk', 'script.json')))
# silence voulu APRÈS le mot (secondes) ; les autres pauses de la prise sont ramenées à 0,13 s
GAPS = {'open.': 0.35, 'pounding.': 0.30, 'song.': 0.20, 'one.': 0.55, 'quiet,': 0.15, 'quiet.': 0.80, 'trunk.': 0.45, 'monoxide.': 0.55, 'out:': 0.35, "don't.": 0.60, 'over,': 0.15, 'up.': 0.55, 'year,': 0.12, 'roof.': 0.45}
GAPS.update(json.loads(os.environ.get('GAPS_JSON', '{}')))
FIN = 1.1                      # image tenue après le dernier mot
mots = json.load(open(f'{H}/mots2_{P}.json'))
# les sous-titres portent le texte du script : on recale l'orthographe quand le compte de mots est le même
texte = ' '.join(l['text'] if isinstance(l, dict) else l for l in SCRIPT['lines']).split() if 'lines' in SCRIPT else []
if len(texte) == len(mots): mots = [[m[0], m[1], t] for m, t in zip(mots, texte)]
else: print(f'ATTENTION : {len(mots)} mots entendus pour {len(texte)} écrits, orthographe de la transcription gardée', file=sys.stderr)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{H}/prise2_{P}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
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
    pose(t, r0 + 0.04); pos += max(0, cible(mots[k][2].lower()) - 0.08); t = r1 - 0.04
pose(t, len(a) / SR)
fin_voix = max(i for i in range(len(out)) if abs(out[i]) > 0.003) / SR if np.abs(out).max() > 0.003 else pos
DUR = round(fin_voix + FIN, 2); out = out[:int(DUR * SR)]
def vers(tm):
    c = min(carte, key=lambda c: 0 if c[0] <= tm <= c[1] else min(abs(tm - c[0]), abs(tm - c[1])))
    return round(c[2] + min(max(tm, c[0]), c[1]) - c[0], 2)
W = [[vers(m[0]), vers(m[1]), m[2]] for m in mots]
# whisper place mal le bord des mots autour d'une pause (jusqu'à 0,3 s) : là où on a coupé, le bord vrai est celui du creux
for r0, r1, i in runs:
    W[i][1] = vers(r0); W[i + 1][0] = vers(r1)
    W[i][0] = min(W[i][0], W[i][1] - 0.05); W[i + 1][1] = max(W[i + 1][1], W[i + 1][0] + 0.05)
# ---- recalage sur le son monté : whisper range mal les mots autour des silences (« I pulled » posé sur la fin de « don't. »)
def silences(x, seuil=-42, mini=0.2):
    f = SR // 50; n = len(x) // f; e = 20 * np.log10(np.sqrt((x[:n * f].reshape(n, f) ** 2).mean(1)) + 1e-9); S = []; i = 0
    while i < n:
        if e[i] < seuil:
            j = i
            while j < n and e[j] < seuil: j += 1
            if (j - i) / 50 >= mini: S.append([i / 50, j / 50])
            i = j
        else: i += 1
    return S
def fusion(S, blip=0.08):                      # deux silences séparés par un souffle très court n'en font qu'un
    M = []
    for s in S:
        if M and s[0] - M[-1][1] < blip: M[-1][1] = s[1]
        else: M.append(list(s))
    return M
def recale():
    """Les bords des mots suivent les silences réels du montage ; un mot sans ponctuation resté seul avant un vrai silence
    (≥ 0,3 s) appartient au groupe qui suit (« I » de « I pulled over »)."""
    S = fusion(silences(out))
    for m in W:
        for s0, s1 in S:
            if s0 <= m[0] < s1: m[0] = round(s1, 2)
            elif m[0] < s0 and m[1] > s1:
                if s0 - m[0] < m[1] - s1: m[0] = round(s1, 2)
                else: m[1] = round(s0, 2)
            elif s0 < m[1] <= s1 and m[0] < s0: m[1] = round(s0, 2)
        m[1] = max(m[1], round(m[0] + 0.05, 2))
    for i in range(len(W) - 2, -1, -1):
        if W[i][2][-1:] not in '.,:;?!' and any(s1 - s0 >= 0.3 and W[i][1] <= s0 + 0.05 and s1 <= W[i + 1][0] + 0.02 for s0, s1 in S):
            d0 = min(0.12, (W[i + 1][1] - W[i + 1][0]) / 2); W[i][0] = W[i + 1][0]; W[i][1] = round(W[i][0] + d0, 2); W[i + 1][0] = W[i][1]
    for i in range(1, len(W)): W[i][0] = max(W[i][0], round(W[i - 1][0] + 0.04, 2)); W[i][1] = max(W[i][1], round(W[i][0] + 0.04, 2))
recale()
# un silence trop long (deux coupes posées au même endroit) est ramené à sa cible + 0,1 s
for s0, s1 in reversed(fusion(silences(out))):
    if s1 >= fin_voix: continue
    avant = max((m for m in W if m[0] <= s0), key=lambda m: m[0], default=None)
    if not avant: continue
    c = cible(avant[2].lower()) + 0.1
    if s1 - s0 > c + 0.3:
        a0, a1 = int((s0 + c / 2) * SR), int((s1 - c / 2) * SR); retire = (a1 - a0) / SR
        out = np.concatenate([out[:a0], out[a1:]]); DUR = round(DUR - retire, 2)
        for m in W:
            if m[0] > s0: m[0] = round(m[0] - retire, 2); m[1] = round(m[1] - retire, 2)
        print(f'silence après « {avant[2]} » ramené de {s1 - s0:.2f} à {c:.2f} s', file=sys.stderr)
recale()
out = out[:int(DUR * SR)]
w = wave.open(f'{H}/voix2_montee.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
d = {'prise': P, 'dur': DUR, 'mots': W}
json.dump(d, open(f'{H}/mots2.json', 'w'), ensure_ascii=False)
open(os.path.join(H, '..', 'voix2.js'), 'w').write('// écrit par voix/montage2.py : ne pas modifier à la main\nconst VOIX2 = ' + json.dumps(d, ensure_ascii=False) + ';\n')
print(P, DUR, ' '.join(f'{x[2]}@{x[0]}' for x in W))
