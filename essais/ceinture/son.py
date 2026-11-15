#!/usr/bin/env python3
"""Bande-son du Reel « la ceinture qui se bloque » (film.html, 53,4 s). Les instants viennent de la scène (window.timeline() → timeline.json) :
chaque bruitage part d'un changement d'état dessiné. Recette « first click » : voix seule au premier plan, le vrai son du signal (le CLAC du blocage)
bien audible à 2,45 s, presque rien entre les phrases ; musique Mixkit « Vastness » (292) en nappe basse, coupée avant les deux réponses (C3).
Enregistrements réels Mixkit (licence lue le 12/11, son/jasmin/preuves/) : verrou métallique 2858 (essence), clic d'outil 1131 (essence), portière
1564 filtrée grave (choc de freinage), case cochée 1120. Synthèse numpy (tools/son_canvas.py) : sangle qui file (bruit filtré modulé), cliquetis
de la roue (tocks), bille qui roule (bruit grave glissant), whoosh de la plongée.

  node tools/rendu_html.mjs essais/ceinture/film.html x --frames 0 --out /tmp/x --timeline essais/ceinture/timeline.json
  python3 essais/ceinture/son.py sortie.wav [--jusqua 10]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json")
DUR = 53.4; N = int(SR * DUR); T = np.arange(N) / SR
rng = np.random.default_rng(11)


def sangle(dur, vitesse=1.0, seed=1, sr=SR):   # la sangle qui file sur la boucle de renvoi : bruit 700-6000 Hz, modulé par le tissage
    u = np.arange(int(dur * sr)) / sr; r = np.random.default_rng(seed)
    x = bande(r.standard_normal((len(u), 2)) * 0.3, 700, 6000) * (0.55 + 0.45 * np.sin(2 * np.pi * 26 * vitesse * u))[:, None]
    env = np.minimum(1, u / 0.08) * np.minimum(1, (dur - u) / 0.12); return x * env[:, None]


def glisse(f0, f1, dur, sr=SR):              # glissando sinus (le retard qui s'installe, la sangle qui rentre)
    u = np.arange(int(dur * sr)) / sr; ph = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * u / dur) / sr
    x = np.sin(ph) * np.sin(np.pi * u / dur) ** 0.7 * 0.3; return np.stack([x, x], 1)


def roule(dur=0.9, sr=SR):                      # la bille d'acier qui roule dans sa coupelle : grave, glisse vers le haut
    u = np.arange(int(dur * sr)) / sr; r = np.random.default_rng(5)
    x = bande(r.standard_normal((len(u), 2)) * 0.4, 90, 700) * (0.5 + 0.5 * np.sin(2 * np.pi * (14 + 10 * u / dur) * u))[:, None]
    return x * (np.sin(np.pi * np.clip(u / dur, 0, 1)) ** 0.6)[:, None]


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    jusqua = float(sys.argv[sys.argv.index("--jusqua") + 1]) if "--jusqua" in sys.argv else None
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    locks = EV["lock"]; l1, l2 = locks[0], locks[1]; inch = EV["inch"][0]; w1 = EV["w1"][0]
    # 1. musique « Vastness » en nappe constante, coupée 0,45 s avant chaque verrou (silence avant la réponse) et avant « No sensor »
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(12.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    pts = [(0, -44), (0.6, -37), (l1 - 0.9, -37), (l1 - 0.45, -60), (l1 + 0.3, -60), (l1 + 0.9, -38), (w1 - 0.5, -38), (w1 - 0.1, -52), (w1 + 2.0, -52), (w1 + 3.0, -37),
           (l2 - 0.8, -37), (l2 - 0.35, -60), (l2 + 0.3, -60), (l2 + 0.9, -37), (inch - 0.4, -37), (inch - 0.1, -56), (inch + 0.3, -56), (inch + 0.9, -37), (DUR - 1.0, -37), (DUR, -60)]
    amb += m * courbe(pts, T)[:, None]
    # 2. l'habitacle : rien (voix seule) ; un souffle très bas pour ne pas avoir de vide numérique
    w = bande(rng.standard_normal((N, 2)) * 0.2, 60, 900); w /= rms(w); amb += w * courbe([(0, -52), (DUR - 0.5, -52), (DUR, -70)], T)[:, None]
    # 3. le geste : la sangle file (0 → 2,45 s), le CLAC du verrou (2858 + thud), la sangle relâchée rentre un peu
    lock = norm(lire(f"{S}/essence/src/2858.wav")); clic = norm(lire(f"{S}/essence/src/1131.wav")); tick = norm(bande(lire(f"{S}/portiere/src/1120.wav"), 1200, None))
    thud = norm(bande(lire(f"{S}/portiere/src/1564.wav"), 35, 380))
    for t in EV.get("pull", []): poser(fx, sangle(2.4, 1.0, 1), t + 0.05, 0, None, -16)
    for t in EV.get("stop", []): poser(fx, lock, t, 0.0, 0.5, -2, fi=0.002, fo=0.15); poser(fx, tock(140, 0.16), t, 0, None, -6)
    for t in EV.get("release", []): poser(fx, sangle(0.5, 0.6, 2), t, 0, None, -24)
    # 4. plongée dans le montant ; apparition des pièces (pings sobres)
    for t in EV.get("dive", []): poser(fx, whoosh(1.4, 120, 1800, seed=3), t, 0, None, -18)
    for t in EV.get("spool", []): poser(fx, ping(620, 0.5, 10), t, 0, None, -19)
    for t in EV.get("weight", []): poser(fx, ping(520, 0.5, 10), t, 0, None, -19)
    # 5. tirage lent : cliquetis espacés ; tirage vif : cliquetis serrés + sangle ; le retard (glissando descendant) ; le linguet (clic d'outil) ; la couronne (ping) ; le VERROU
    s0 = EV["slow"][0]; y0 = EV["yank"][0]
    for k in range(9): poser(fx, tock(1500, 0.05), s0 + 0.1 + k * 0.26, 0, None, -26)
    poser(fx, sangle(2.3, 0.6, 3), s0 + 0.1, 0, None, -27)
    poser(fx, sangle(1.6, 2.2, 4), y0, 0, None, -17)
    for k in range(40): poser(fx, tock(1700, 0.04), y0 + 0.05 + k * 0.075 * (1 + k * 0.03), 0, None, -24 - k * 0.15)
    for t in EV.get("ghost", []): poser(fx, glisse(420, 260, 0.9), t, 0, None, -22)
    for t in EV.get("pawl", []): poser(fx, clic, t, 0.0, 0.35, -13, fi=0.002)
    for t in EV.get("ring", []): poser(fx, ping(1480, 0.5, 9), t, 0, None, -20)
    poser(fx, lock, l1, 0.0, 0.5, -1, fi=0.002, fo=0.15); poser(fx, tock(120, 0.2), l1, 0, None, -5)
    # 6. l'émerveillement : trois pastilles (tick) ; « So » : sangle vive puis déverrouillage (sangle qui rentre)
    for n in ("w1", "w2", "w3"):
        for t in EV.get(n, []): poser(fx, tick, t, 0.0, 0.45, -20, fi=0.001)
    for t in EV.get("so", []): poser(fx, sangle(1.2, 2.2, 6), t, 0, None, -22)
    for t in EV.get("unlock", []): poser(fx, clic, t, 0.0, 0.3, -20, fi=0.002); poser(fx, sangle(0.5, 0.5, 7), t + 0.1, 0, None, -26)
    # 7. la bille : coupelle (ping), bille (tock métallique) ; FREINAGE : choc de caisse grave + whoosh ; la bille roule ; le levier (clic) ; le VERROU
    for t in EV.get("cup", []): poser(fx, ping(560, 0.5, 10), t, 0, None, -20)
    for t in EV.get("ball", []): poser(fx, tock(2600, 0.05), t, 0, None, -14); poser(fx, tock(2900, 0.04), t + 0.09, 0, None, -20)
    for t in EV.get("brake", []): poser(fx, thud, t, 0.0, 0.8, -7, fi=0.003, fo=0.3); poser(fx, whoosh(0.7, 80, 900, seed=8), t - 0.1, 0, None, -16)
    for t in EV.get("roll", []): poser(fx, roule(0.95), t, 0, None, -15)
    for t in EV.get("lever", []): poser(fx, clic, t, 0.0, 0.35, -13, fi=0.002)
    poser(fx, lock, l2, 0.0, 0.5, -1, fi=0.002, fo=0.15); poser(fx, tock(120, 0.2), l2, 0, None, -5)
    # 8. la norme : carton (tock), un pouce de sangle qui sort (cliquetis lents + sangle), le CLAC net ; « holds you » : sangle tendue (glissando grave court)
    for t in EV.get("rule", []): poser(fx, tock(480), t, 0, None, -12)
    for t in EV.get("replay", []): poser(fx, sangle(0.95, 0.5, 9), t, 0, None, -22); [poser(fx, tock(1500, 0.05), t + 0.1 + k * 0.3, 0, None, -26) for k in range(3)]
    poser(fx, lock, inch, 0.0, 0.5, -3, fi=0.002, fo=0.15); poser(fx, tock(130, 0.18), inch, 0, None, -8)
    for t in EV.get("hold", []): poser(fx, glisse(150, 110, 0.7), t, 0, None, -24)
    # 9. remontée, la sangle rentre (« let it slide back »), tirage lent (sangle douce), la patte s'en va
    for t in EV.get("tug", []): poser(fx, lock, t, 0.0, 0.35, -12, fi=0.002, fo=0.1); poser(fx, sangle(0.25, 1.0, 21), t - 0.1, 0, None, -24)
    for t in EV.get("rise", []): poser(fx, whoosh(1.5, 150, 2200, seed=12), t, 0, None, -19)
    for t in EV.get("back", []): poser(fx, sangle(1.0, 0.7, 13), t, 0, None, -21); poser(fx, glisse(900, 500, 0.8), t, 0, None, -30)
    for t in EV.get("slowpull", []): poser(fx, sangle(2.6, 0.5, 14), t, 0, None, -23)
    for t in EV.get("done", []): poser(fx, tick, t, 0.0, 0.45, -18, fi=0.001)
    # 10. voix : voix_montee.wav à 0 s ; ambiance −9 dB sous la voix, bruitages −4 dB
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("sangle 0 s", 0.1, 1.5), ("clac 1", EV["stop"][0], EV["stop"][0] + 0.3), ("lent", s0 + 0.3, s0 + 1.5), ("vif", y0 + 0.1, y0 + 1.0), ("verrou 1", l1, l1 + 0.3), ("freinage", EV["brake"][0], EV["brake"][0] + 0.5), ("verrou 2", l2, l2 + 0.3), ("pouce", inch, inch + 0.3), ("fin", DUR - 3, DUR - 1)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:12s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    if jusqua:
        n = int(jusqua * SR); mix = mix[:n]; mix[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
