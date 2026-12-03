#!/usr/bin/env python3
"""Voix du Reel « dix secondes de démarreur » (en_ep112_crankten), reprise de essais/cables_minutes/voix/montage.py.
Ancien en-tête : Voix du Reel « les câbles, quelques minutes trop tôt » : une prise coupée à ses silences et reposée avec des silences
voulus (le temps que l'image joue : la lumière qui s'affaisse au clic, la jauge qui retombe, la jauge qui se remplit pendant
l'attente, le moteur qui part). Aucune accélération (R08). Même méthode que essais/vitre_gel/voix/montage.py : les instants
des mots de la prise montée se calculent à partir de ceux de la prise brute (mots_<P>.json), donc ce script tourne partout.
  python3 essais/cables_minutes/voix/montage.py [B|C|D]  → voix/voix_montee.wav + voix/mots.json + ../voix.js (lu par film.html)
Variables : GAPS_JSON='{"waited.": 2.6}' pour essayer d'autres silences sans toucher au fichier."""
import os, sys, subprocess, json, wave, re
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
P = sys.argv[1] if len(sys.argv) > 1 else 'A'
RACINE = os.path.join(H, '..', '..', '..')
SCRIPT = json.load(open(os.path.join(RACINE, 'episodes', 'en_ep112_crankten', 'script.json')))
# silence voulu APRÈS le mot (secondes) ; les autres pauses de la prise sont ramenées à 0,13 s
GAPS = {'morning.': 0.25, 'cranks.': 0.40, 'key.': 0.30, 'seconds.': 0.25, 'twenty.': 0.55, 'die.': 0.45, 'weakened.': 0.30,
        'click.': 0.80, 'nothing.': 0.95, 'max.': 0.30, 'off.': 0.25, 'thirty.': 1.30, 'again.': 0.70, 'tries,': 0.25}
GAPS.update(json.loads(os.environ.get('GAPS_JSON', '{}')))
FIN = 1.4                      # image tenue après le dernier mot
mots = json.load(open(f'{H}/mots_{P}.json'))
if mots and mots[0][2] == "It's": mots = mots[1:]   # whisper entend « It's » dans le souffle d'attaque : la prise dit « Freezing »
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
# mots collés dans la prise (aucun creux trouvé, ex. « again. Short ») : on insère le silence voulu au point le plus bas entre les deux
def _vers_tmp(tm):
    c = min(carte, key=lambda c: 0 if c[0] <= tm <= c[1] else min(abs(tm - c[0]), abs(tm - c[1])))
    return c[2] + min(max(tm, c[0]), c[1]) - c[0]
_Wt = [[_vers_tmp(m[0]), _vers_tmp(m[1]), m[2]] for m in mots]; INSERTS = []
for k in range(len(_Wt) - 1):
    w = _Wt[k][2].lower(); manque = GAPS.get(w, 0) - (_Wt[k + 1][0] - _Wt[k][1])
    if w in GAPS and manque > 0.15:
        i0, i1 = int((_Wt[k][1] - 0.12) * SR), int((_Wt[k + 1][0] + 0.12) * SR); fr2 = int(0.01 * SR)
        en = [np.abs(out[j:j + fr2]).mean() for j in range(i0, i1 - fr2, fr2)]; at = (i0 + int(np.argmin(en)) * fr2) / SR
        INSERTS.append((at, manque, k))
for at, d_, _k in sorted(INSERTS, reverse=True):
    i = int(at * SR); out = np.concatenate([out[:i], np.zeros(int(d_ * SR), np.float32), out[i:]])
_dec = sum(x[1] for x in INSERTS)
if INSERTS: DUR = round(DUR + _dec, 2); out = out[:int(DUR * SR)]; print('silences insérés :', [(round(x[0], 2), round(x[1], 2)) for x in INSERTS])
w = wave.open(f'{H}/voix_montee.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def vers(tm):
    c = min(carte, key=lambda c: 0 if c[0] <= tm <= c[1] else min(abs(tm - c[0]), abs(tm - c[1])))
    v = c[2] + min(max(tm, c[0]), c[1]) - c[0]
    return round(v, 2)
W = [[vers(m[0]), vers(m[1]), m[2]] for m in mots]
# whisper place mal le bord des mots autour d'une pause (jusqu'à 0,3 s) : là où on a coupé, le bord vrai est celui du creux
for r0, r1, i in runs:
    W[i][1] = vers(r0); W[i + 1][0] = vers(r1)
    W[i][0] = min(W[i][0], W[i][1] - 0.05); W[i + 1][1] = max(W[i + 1][1], W[i + 1][0] + 0.05)
for at, d_, _k in INSERTS:          # les mots après le silence inséré glissent d'autant
    for i in range(_k + 1, len(W)): W[i] = [round(W[i][0] + d_, 2), round(W[i][1] + d_, 2), W[i][2]]
d = {'prise': P, 'dur': DUR, 'mots': W}
json.dump(d, open(f'{H}/mots.json', 'w'), ensure_ascii=False)
open(os.path.join(H, '..', 'voix.js'), 'w').write('// écrit par voix/montage.py : ne pas modifier à la main\nconst VOIX = ' + json.dumps(d, ensure_ascii=False) + ';\n')
print(P, DUR, ' '.join(f'{x[2]}@{x[0]}' for x in W))
