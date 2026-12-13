#!/usr/bin/env python3
"""Ajoute à la voix montée la phrase de fin dite par la voix, sans sous-titre (h 14/12/2026 00:50 Bruxelles : « tu dois dire avec la
vois le "send this..." sans l'écrire »). À lancer après voix/montage.py (qui écrit la voix du récit, voix/mots.json et ../voix.js).
  python3 essais/roues_droites/voix/ajout_fin.py   → voix/voix_montee.wav rallongée + ../voix.js (dur, fin_recit, envoi)
Entrées : voix/prise_C.mp3 (Kore, même style : « Nobody hit me tonight. I watched the mirror anyway. Send this to someone who waits
with their wheels turned. », les deux premières phrases servent d'élan et sont coupées) et voix/mots_C.json (voix/mots.py C).
Peut être relancé : la voix du récit est relue jusqu'à 0,3 s après son dernier mot, la phrase est reposée après."""
import os, json, subprocess, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
BLANC, QUEUE = 0.85, 1.05          # silence entre « anyway. » et la phrase ; image tenue après elle
d = json.load(open(f'{H}/mots.json')); fin_mot = d['mots'][-1][1]
lire = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
recit = lire(f'{H}/voix_montee.wav')[:int((fin_mot + 0.3) * SR)].copy(); recit[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
c = lire(f'{H}/prise_C.mp3'); mc = json.load(open(f'{H}/mots_C.json'))
i = next(k for k, m in enumerate(mc) if m[2].lower().startswith('send'))
# la phrase commence au creux qui précède « Send » et finit quand le son retombe
f = SR // 100; n = len(c) // f; e = 20 * np.log10(np.sqrt((c[:n * f].reshape(n, f) ** 2).mean(1)) + 1e-9)
k0 = max(k for k in range(int(mc[i - 1][1] * 100), int((mc[i][0] + 0.4) * 100)) if e[k] < -45)
k1 = max(k for k in range(n) if e[k] > -40)
seg = c[max(0, (k0 - 3) * f):min(len(c), (k1 + 8) * f)].copy(); g = int(0.015 * SR); seg[:g] *= np.linspace(0, 1, g); seg[-g:] *= np.linspace(1, 0, g)
niv = lambda x: np.sqrt((x[np.abs(x) > 0.01] ** 2).mean()); seg *= niv(recit) / niv(seg)          # même niveau que le récit
t0 = round(fin_mot + BLANC, 2); t1 = round(t0 + len(seg) / SR, 2); DUR = round(t1 + QUEUE, 2)
out = np.zeros(int(DUR * SR), np.float32); out[:len(recit)] = recit; out[int(t0 * SR):int(t0 * SR) + len(seg)] += seg
w = wave.open(f'{H}/voix_montee.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
v = {'prise': d['prise'], 'dur': DUR, 'mots': d['mots'], 'fin_recit': d['dur'], 'envoi': [t0, t1], 'prise_envoi': 'C'}
open(os.path.join(H, '..', 'voix.js'), 'w').write('// écrit par voix/montage.py puis voix/ajout_fin.py : ne pas modifier à la main\nconst VOIX = ' + json.dumps(v, ensure_ascii=False) + ';\n')
print(f'phrase de fin {t0}-{t1} s ({len(seg) / SR:.2f} s), film {DUR} s, récit {d["dur"]} s')
