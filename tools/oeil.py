#!/usr/bin/env python3
"""Ce que l'œil accepte : mesure, sur une vidéo finie, les mouvements que le regard ne peut pas suivre.

Usage : python3 tools/oeil.py film.mp4 [autre.mp4 ...]

Trois mesures (h 23/11 21:21 « que chaque mouvement soit accepté par l'œil humain ») :
- à-coups : une image qui change d'un coup alors que ses voisines bougent peu (apparition sèche, saut, coupe), par 10 s ;
- sauts de regard : le centre du mouvement se déplace de plus d'un quart d'écran en 1/15 s (l'œil doit chercher), par 10 s ;
- vitesse du regard : vitesse du centre du mouvement, en largeurs d'écran par seconde (p95).
Repères mesurés le 23/11 (recherche/reel_DeTlbu_tH5Y/analyse.md, section 9) : crayon 1,0 à-coup et 3,0 sauts / 10 s, p95 3,3 ;
exemples essais/direction/ 0 à-coup, 1-4 sauts, p95 2,1-3,1 ; rétro publié 10,0 à-coups, 15,2 sauts, p95 6,2.
Repère, pas verrou (h : « sans figer ») : viser ≤ 1 à-coup et ≤ 4 sauts par 10 s, p95 ≤ 3,5 ; chaque dépassement se justifie
(un choc voulu, une coupe qui porte le sens) dans CONTROLE.md.
"""
import subprocess, sys
import numpy as np

def mesure(p, W=90, H=160):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'fps=30,scale={W}:{H},format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(float)
    d = np.abs(np.diff(f, axis=0)); dm = d.mean(axis=(1, 2)); n = len(dm); dur = len(f) / 30
    acoups = [i / 30 for i in range(2, n - 2) if dm[i] > 1.0 and dm[i] > 4 * max(np.median(np.r_[dm[i - 2:i], dm[i + 1:i + 3]]), 0.15)]
    ys, xs = np.mgrid[0:H, 0:W]; c = []
    for k in range(0, n, 2):   # 15 i/s pour le regard
        m = d[k]; s = m.sum()
        c.append(None if m.mean() < 0.25 else ((m * xs).sum() / s / W, (m * ys).sum() / s / H * 16 / 9))
    sauts, vit = [], []
    for i in range(1, len(c)):
        if c[i - 1] and c[i]:
            dist = float(np.hypot(c[i - 1][0] - c[i][0], c[i - 1][1] - c[i][1])); vit.append(dist * 15)
            if dist > 0.25: sauts.append(round(i / 15, 1))
    return dur, acoups, sauts, (np.percentile(vit, 95) if vit else 0.0)

if __name__ == '__main__':
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    for p in sys.argv[1:]:
        dur, a, s, v = mesure(p)
        print(f"{p.split('/')[-1]} ({dur:.1f} s) : à-coups {len(a) / dur * 10:.1f}/10 s, sauts de regard {len(s) / dur * 10:.1f}/10 s, vitesse du regard p95 {v:.1f} l/s")
        if a: print('  à-coups à', [round(x, 1) for x in a[:20]])
        if s: print('  sauts à', s[:20])
