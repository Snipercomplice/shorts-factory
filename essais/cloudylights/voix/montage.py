#!/usr/bin/env python3
"""Voix du Reel « les phares ternis » (en_ep144_cloudylights) : la prise retenue, coupée dans ses silences ; chaque groupe
de mots est posé à l'heure que demande la structure de la recette (relance 1 entre 9 et 11 s, question entre 19 et 21 s,
réponse entre 20 et 26 s). Seuls les silences changent : la vitesse des mots reste celle de la prise.
  python3 essais/cloudylights/voix/montage.py [A_095]   → voix/voix_montee.wav + voix/mots.json + ../voix.js (lu par film.html)
Lit voix/prise_<P>.mp3 et voix/mots_<P>.json (mots entendus par faster-whisper small.en : [[début, fin, mot], …]).
Variable : DEBUTS_JSON='{"44": 19.2}' pour essayer une autre heure de début (clé : rang du mot dans le script, à partir de 0).
Repris de essais/pot_pelle/voix/montage.py ; neuf ici : les heures de début au lieu des durées de silence, et l'alignement
des mots entendus sur les mots écrits (whisper coupe « brand-new » en deux et écrit « AAA » pour « Triple-A »)."""
import os, sys, subprocess, json, wave, re, difflib
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
P = sys.argv[1] if len(sys.argv) > 1 else 'A_095'
RACINE = os.path.join(H, '..', '..', '..')
SCRIPT = json.load(open(os.path.join(RACINE, 'episodes', 'en_ep144_cloudylights', 'script.json')))
# rang du premier mot du groupe dans le script → (mot attendu, heure de début dans le film)
# La question ne peut pas commencer avant 19,0 s (fenêtre de la relance 2) et le film doit finir avant 30 s : avec 35 mots
# à dire depuis la question, il reste 0,6 s de pause avant la réponse, 0,45 s après, et aucune marge.
DEBUTS = {0: ('i', 0.10), 13: ('i', 5.20), 27: ('then', 10.40), 34: ('new', 13.40), 40: ('yellowed', 16.75),
          44: ('so', 19.00), 55: ('only', 21.45), 59: ('the', 22.80), 64: ('so', 24.75)}
for k, v in json.loads(os.environ.get('DEBUTS_JSON', '{}')).items(): DEBUTS[int(k)] = (DEBUTS[int(k)][0], float(v))
FIN = 0.20                     # image tenue après le dernier mot
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())

# ---- les mots écrits, et pour chacun ses heures dans la prise
ecrits = ' '.join(l['text'] if isinstance(l, dict) else l for l in SCRIPT['lines']).split()
for k, (mot, _) in DEBUTS.items(): assert norm(ecrits[k]) == mot, f'rang {k} : « {ecrits[k]} » au lieu de « {mot} » (le script a changé)'
entendus = json.load(open(f'{H}/mots_{P}.json'))
sous = [(i, s) for i, w in enumerate(ecrits) for s in filter(None, (norm(x) for x in w.split('-')))]     # « brand-new » → brand, new
A, B = [s for _, s in sous], [norm(m[2]) for m in entendus]
heures = [None] * len(sous)
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
    if tag == 'equal':
        for d in range(i2 - i1): heures[i1 + d] = (entendus[j1 + d][0], entendus[j1 + d][1])
    elif i2 > i1 and j2 > j1:                                  # mal entendu : la durée des mots entendus, partagée entre les mots écrits
        t0, t1 = entendus[j1][0], entendus[j2 - 1][1]
        for d in range(i2 - i1): heures[i1 + d] = (t0 + (t1 - t0) * d / (i2 - i1), t0 + (t1 - t0) * (d + 1) / (i2 - i1))
        print(f'ATTENTION : « {" ".join(A[i1:i2])} » écrit, « {" ".join(B[j1:j2])} » entendu ({t0:.2f} s)', file=sys.stderr)
    elif i2 > i1: sys.exit(f'mot écrit jamais entendu : « {" ".join(A[i1:i2])} » : cette prise ne se monte pas')
mots = []
for i, w in enumerate(ecrits):
    hs = [h for (k, _), h in zip(sous, heures) if k == i]
    mots.append([hs[0][0], hs[-1][1], w])

# ---- la prise, son niveau par centième de seconde, et un silence où couper avant chaque groupe
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{H}/prise_{P}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
a = np.frombuffer(raw, np.float32)
fr = 480; n = len(a) // fr; db = 20 * np.log10(np.sqrt((a[:n * fr].reshape(n, fr) ** 2).mean(1)) + 1e-9)
def creux(k):                  # le plus long passage sous −35 dBFS entre le mot k−1 et le mot k (secondes dans la prise)
    def cherche(i0, i1):
        best = None; i = i0
        while i < i1:
            if db[i] < -35:
                j = i
                while j < n and db[j] < -35: j += 1
                if best is None or j - i > best[1] - best[0]: best = (i, j)
                i = j
            else: i += 1
        return best
    i0 = max(0, int((mots[k - 1][1] - 0.10) * 100))
    best = cherche(i0, min(n, int((mots[k][0] + 0.10) * 100)))
    if not best or best[1] - best[0] < 9: best = cherche(i0, min(n, int(mots[k][1] * 100)))     # whisper range parfois le silence dans la durée du mot qui suit
    if not best or best[1] - best[0] < 9: sys.exit(f'pas de silence de 0,09 s avant « {mots[k][2]} » (rang {k}) : on ne coupe pas dans un mot')
    return best[0] / 100, best[1] / 100
rangs = sorted(DEBUTS)
coupes = {k: creux(k) for k in rangs[1:]}
sonne = np.where(np.abs(a) > 0.003)[0]
debut0, fin_prise = max(0, sonne[0] / SR - 0.03), min(len(a) / SR, sonne[-1] / SR + 0.12)
out = np.zeros(int(40 * SR), np.float32); carte = []; fin_prec = 0
for n_, k in enumerate(rangs):
    t0 = debut0 if n_ == 0 else coupes[k][1] - 0.04                                   # le morceau commence un peu avant l'attaque du mot
    t1 = coupes[rangs[n_ + 1]][0] + 0.08 if n_ + 1 < len(rangs) else fin_prise       # et garde la queue du dernier mot
    attaque = sonne[0] / SR if n_ == 0 else coupes[k][1]
    pos = DEBUTS[k][1] - (attaque - t0)
    if pos < fin_prec:
        print(f'ATTENTION : « {mots[k][2]} » (rang {k}) demandé à {DEBUTS[k][1]:.2f} s, le groupe d\'avant finit à {fin_prec:.2f} s : repoussé', file=sys.stderr); pos = fin_prec
    s = a[int(t0 * SR):int(t1 * SR)].copy(); f = int(0.010 * SR); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
    i = int(pos * SR); out[i:i + len(s)] += s; carte.append((t0, t1, pos)); fin_prec = pos + len(s) / SR
DUR = round(fin_prec - 0.12 + FIN, 2); out = out[:int(DUR * SR)]
w = wave.open(f'{H}/voix_montee.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def vers(tm, n_=None):
    c = carte[n_] if n_ is not None else min(carte, key=lambda c: 0 if c[0] <= tm <= c[1] else min(abs(tm - c[0]), abs(tm - c[1])))
    return round(c[2] + min(max(tm, c[0]), c[1]) - c[0], 2)
groupe = lambda i: max(n_ for n_, k in enumerate(rangs) if k <= i)
W = [[vers(m[0], groupe(i)), vers(m[1], groupe(i)), m[2]] for i, m in enumerate(mots)]
for n_, k in enumerate(rangs[1:], 1):                           # whisper place mal le bord des mots autour d'une pause : là où on a coupé, le bord vrai est celui du creux
    W[k - 1][1] = vers(coupes[k][0], n_ - 1); W[k][0] = vers(coupes[k][1], n_)
    W[k - 1][0] = min(W[k - 1][0], W[k - 1][1] - 0.05); W[k][1] = max(W[k][1], W[k][0] + 0.05)
W[0][0] = vers(sonne[0] / SR, 0)
silences = [[W[k - 1][1], W[k][0]] for k in rangs[1:]]
d = {'prise': P, 'dur': DUR, 'mots': W, 'groupes': [W[k][0] for k in rangs], 'silences': silences}
json.dump(d, open(f'{H}/mots.json', 'w'), ensure_ascii=False)
open(os.path.join(H, '..', 'voix.js'), 'w').write('// écrit par voix/montage.py : ne pas modifier à la main\nconst VOIX = ' + json.dumps(d, ensure_ascii=False) + ';\n')
print(P, 'durée', DUR, 's ·', len(W), 'mots ·', round(len(W) / DUR, 2), 'mots/s sur le film')
for n_, k in enumerate(rangs):
    j = rangs[n_ + 1] if n_ + 1 < len(rangs) else len(W)
    print(f'  {W[k][0]:6.2f} → {W[j - 1][1]:6.2f}  ' + ' '.join(x[2] for x in W[k:j]) + (f'   [silence {W[j][0] - W[j - 1][1]:.2f} s]' if j < len(W) else ''))
