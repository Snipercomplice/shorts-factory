#!/usr/bin/env python3
"""Voix du Reel « le manteau dans le siège auto » (ép. 153), repris du film 7 (ép. 152) : une prise Kore coupée à ses silences et reposée avec des silences voulus
(le blanc après « the dashboard. », le temps de lire le message, et avant la phrase de fin). Même code que essais/tirette/voix/montage.py,
sauf la fin : la phrase d'envoi (« Send this to… », script.json → envoi) est dite dans la même prise, posée après le récit et laissée
sans sous-titre (h 14/12/2026 00:50 : « tu dois dire avec la vois le "send this..." sans l'écrire »).
  python3 essais/manteau/voix/montage.py [A]  → voix/voix_montee.wav + voix/mots.json + ../voix.js (lu par le film)
Entrées : voix/prise_<B>.mp3 et voix/mots_<B>.json (mots horodatés : voix/mots.py).
Variables : GAPS_JSON='{"what?": 1.0}' pour essayer d'autres silences."""
import os, sys, subprocess, json, wave, re
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
P = sys.argv[1] if len(sys.argv) > 1 else 'A'
RACINE = os.path.join(H, '..', '..', '..')
SCRIPT = json.load(open(os.path.join(RACINE, 'episodes', 'en_ep153_puffycoat', 'script.json')))
# silence voulu APRÈS le mot (secondes) ; les autres pauses de la prise sont ramenées à 0,13 s
GAPS = {'sweater.': 0.45, 'something.': 0.40, 'straps.': 0.50, 'tight.': 0.55, 'air.': 0.22, 'loose.': 0.65, 'off.': 0.35, 'gap.': 0.85, 'me.': 0.6}
GAPS.update(json.loads(os.environ.get('GAPS_JSON', '{}')))
FIN = 1.1                      # image tenue après le dernier mot
mots = json.load(open(f'{H}/mots_{P}.json'))
# v4 (17/12, h 15:30 « la manière de l'expliquer ») : une phrase dite dans la prise et retirée du film ; la source reste écrite à l'écran
COUPE = os.environ.get('COUPE', '')
mots_w = [list(m) for m in mots]
_nz = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
_cw = [_nz(w) for w in COUPE.split()] if COUPE else []
I_COUPE = next((i for i in range(1, len(mots) - len(_cw)) if [_nz(m[2]) for m in mots[i:i + len(_cw)]] == _cw), None) if _cw else None
if I_COUPE is not None: mots = mots[:I_COUPE] + mots[I_COUPE + len(_cw):]      # retirée avant le recalage sur le script
elif COUPE: print('ATTENTION : phrase à couper introuvable :', COUPE, file=sys.stderr)
# les sous-titres portent le texte du script : on recale l'orthographe quand le compte de mots est le même
texte = (' '.join(l['text'] for l in SCRIPT['lines']) + ' ' + SCRIPT['envoi']).split()
if len(texte) == len(mots): mots = [[m[0], m[1], t] for m, t in zip(mots, texte)]
elif texte:                   # whisper écrit « backseat », « fruit cake », « 30 -mile » : on recale sur les mots du script, bloc par bloc
    import difflib
    nz = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
    sm = difflib.SequenceMatcher(None, [nz(m[2]) for m in mots], [nz(w) for w in texte], autojunk=False); neufs = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': neufs += [[mots[i][0], mots[i][1], texte[j]] for i, j in zip(range(i1, i2), range(j1, j2))]
        elif j2 > j1 and i2 > i1:      # un bloc entendu autrement : son temps est partagé entre les mots écrits, au prorata des lettres
            t0, t1 = mots[i1][0], mots[i2 - 1][1]; L = [max(1, len(nz(w))) for w in texte[j1:j2]]; c = 0
            for w, l in zip(texte[j1:j2], L): neufs.append([round(t0 + (t1 - t0) * c / sum(L), 2), round(t0 + (t1 - t0) * (c + l) / sum(L), 2), w]); c += l
        elif j2 > j1: print('ATTENTION : mots écrits sans son :', texte[j1:j2], file=sys.stderr)
    print(f'{len(mots)} mots entendus recalés sur {len(neufs)} mots écrits (script : {len(texte)})', file=sys.stderr); mots = neufs
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{H}/prise_{P}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
a = np.frombuffer(raw, np.float32)
fr = 480; n = len(a) // fr; db = 20 * np.log10(np.sqrt((a[:n * fr].reshape(n, fr) ** 2).mean(1)) + 1e-9)
# une coupe par écart entre deux mots (≥ 0,18 s) : le plus long creux (< -35 dBFS, souffles compris) trouvé dans l'écart
def creux(t0, t1):
    i0, i1 = max(0, int(t0 * 100)), min(n, int(t1 * 100)); best = None; i = i0
    while i < i1:
        if db[i] < -35:
            j = i
            while j < i1 and db[j] < -35: j += 1
            if best is None or j - i > best[1] - best[0]: best = (i, j)
            i = j
        else: i += 1
    return (best[0] / 100, best[1] / 100) if best else (t0, t1)
COUPE_T = None
if I_COUPE is not None:
    i = I_COUPE
    if i is not None:      # whisper place mal ces bords (0,4 s) : on cherche le creux sur toute la durée des deux mots qui l'entourent
        j = i + len(_cw); c0 = creux(mots_w[i - 1][0], mots_w[i][1]); c1 = creux(mots_w[j - 1][0], mots_w[j][1])
        COUPE_T = (c0[0], c1[1]); print(f'coupé dans la prise : {COUPE_T[0]:.2f}-{COUPE_T[1]:.2f} s « {COUPE} »', file=sys.stderr)
runs = []
for k, (m0, m1) in enumerate(zip(mots, mots[1:])):
    if COUPE_T and m0[1] <= COUPE_T[0] + 0.3 and m1[0] >= COUPE_T[1] - 0.3: runs.append((COUPE_T[0], COUPE_T[1], k)); continue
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
w = wave.open(f'{H}/voix_montee.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
ie = next((i for i, m in enumerate(W) if m[2] == 'Send' and i > len(W) - 12), None)      # la phrase d'envoi : dite, jamais écrite
if ie is None:      # prise sans l'envoi (17/12 : Gemini en 503) : place réservée, 1,4 s, à remplacer par une prise qui le dit
    ie = len(W); DUR = round(DUR + 1.9, 2); print('ATTENTION : prise sans envoi, place réservée', file=sys.stderr)
    d = {'prise': P, 'dur': DUR, 'mots': W, 'fin_recit': round(W[-1][1] + 0.45, 2), 'envoi': [round(W[-1][1] + 0.9, 2), round(W[-1][1] + 2.3, 2)], 'envoi_manquant': True}
else: d = {'prise': P, 'dur': DUR, 'mots': W[:ie], 'fin_recit': round(W[ie - 1][1] + 0.45, 2), 'envoi': [W[ie][0], W[-1][1]]}
json.dump(d, open(f'{H}/mots.json', 'w'), ensure_ascii=False)
open(os.path.join(H, '..', 'voix.js'), 'w').write('// écrit par voix/montage.py : ne pas modifier à la main\nconst VOIX = ' + json.dumps(d, ensure_ascii=False) + ';\n')
print(P, DUR, 'fin du récit', d['fin_recit'], 'envoi', d['envoi'], ' '.join(f'{x[2]}@{x[0]}' for x in W))
