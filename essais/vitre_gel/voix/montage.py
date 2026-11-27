#!/usr/bin/env python3
"""Voix du Reel « la vitre qui redescend toute seule quand il gèle » : une prise coupée à ses silences et reposée avec des
silences voulus (le temps que l'image joue : rebond, doigts, glace qui tombe, vitre qui se ferme). Aucune accélération (R08).
Les instants des mots de la prise montée se calculent à partir de ceux de la prise brute (mots_<P>.json, faster-whisper,
faits là où le modèle se télécharge) : pas de seconde transcription, donc ce script tourne partout.
  python3 essais/vitre_gel/voix/montage.py [B|C|D]  → voix/voix_montee.wav + voix/mots.json + ../voix.js (lu par film.html)
Variables : GAPS_JSON='{"itself.": 0.7}' pour essayer d'autres silences sans toucher au fichier."""
import os, sys, subprocess, json, wave, re
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
P = sys.argv[1] if len(sys.argv) > 1 else 'B'
RACINE = os.path.join(H, '..', '..', '..')
SCRIPT = json.load(open(os.path.join(RACINE, 'episodes', 'en_ep106_windowbounce', 'script.json')))
# silence voulu APRÈS le mot (secondes) ; les autres pauses de la prise sont ramenées à 0,13 s
GAPS = {'down.': 0.30, 'itself.': 0.55, 'again.': 0.22, 'dying.': 0.45, 'fine.': 0.30, 'trapped.': 0.30, 'fingers.': 0.70,
        'glass.': 0.45, 'clear.': 0.55, 'it.': 0.85, 'anything.': 0.75, 'closed.': 0.45}
GAPS.update(json.loads(os.environ.get('GAPS_JSON', '{}')))
FIN = 1.4                      # image tenue après le dernier mot
mots = json.load(open(f'{H}/mots_{P}.json'))
# les sous-titres portent le texte du script : on recale l'orthographe quand le compte de mots est le même
texte = ' '.join(l['text'] if isinstance(l, dict) else l for l in SCRIPT['lines']).split() if 'lines' in SCRIPT else []
if len(texte) == len(mots): mots = [[m[0], m[1], t] for m, t in zip(mots, texte)]
else: print(f'ATTENTION : {len(mots)} mots entendus pour {len(texte)} écrits, orthographe de la transcription gardée', file=sys.stderr)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{H}/prise_{P}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
a = np.frombuffer(raw, np.float32)
fr = 480; n = len(a) // fr; db = 20 * np.log10(np.sqrt((a[:n * fr].reshape(n, fr) ** 2).mean(1)) + 1e-9); calme = db < -45
runs, i = [], 0
while i < n:
    if calme[i]:
        j = i
        while j < n and calme[j]: j += 1
        if j - i >= 15 and i > 0: runs.append((i / 100, j / 100))
        i = j
    else: i += 1
def cible(t):
    w = min(mots, key=lambda m: abs(m[1] - t))[2].lower()
    return GAPS[w] if w in GAPS else 0.30 if w[-1:] in '.?!' else 0.13
pos, carte = 0.10, []          # carte : (début dans la prise, fin dans la prise, début dans le montage)
out = np.zeros(int(60 * SR), np.float32)
def pose(t0, t1):
    global pos
    s = a[int(t0 * SR):int(t1 * SR)].copy(); f = int(0.010 * SR); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
    i = int(pos * SR); out[i:i + len(s)] += s; carte.append((t0, t1, pos)); pos += len(s) / SR
t = max(0, mots[0][0] - 0.05)
for r0, r1 in runs:
    if r0 + 0.04 <= t: continue
    pose(t, r0 + 0.04); pos += max(0, cible(r0) - 0.08); t = r1 - 0.04
pose(t, len(a) / SR)
fin_voix = max(i for i in range(len(out)) if abs(out[i]) > 0.003) / SR if np.abs(out).max() > 0.003 else pos
DUR = round(fin_voix + FIN, 2); out = out[:int(DUR * SR)]
w = wave.open(f'{H}/voix_montee.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def vers(tm):
    c = min(carte, key=lambda c: 0 if c[0] <= tm <= c[1] else min(abs(tm - c[0]), abs(tm - c[1])))
    return round(c[2] + min(max(tm, c[0]), c[1]) - c[0], 2)
W = [[vers(m[0]), vers(m[1]), m[2]] for m in mots]
d = {'prise': P, 'dur': DUR, 'mots': W}
json.dump(d, open(f'{H}/mots.json', 'w'), ensure_ascii=False)
open(os.path.join(H, '..', 'voix.js'), 'w').write('// écrit par voix/montage.py : ne pas modifier à la main\nconst VOIX = ' + json.dumps(d, ensure_ascii=False) + ';\n')
print(P, DUR, ' '.join(f'{x[2]}@{x[0]}' for x in W))
