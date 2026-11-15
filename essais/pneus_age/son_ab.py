#!/usr/bin/env python3
"""Bande-son du Reel « l'âge des pneus », version défi A/B (film_ab.html, 29,6 s ; même principe que son.py). Les instants viennent de la scène (film.html → window.timeline(), fichier timeline_ab.json) :
chaque bruitage part d'un changement d'état dessiné, aucun temps posé à la main ici.
Enregistrements réels Mixkit (licence lue le 12/11, son/jasmin/preuves/) : clic mécanique 1131 (la lampe du téléphone), case cochée 1120 (✓, ✓?, repères,
fiches), brindille 2945 filtrée (la gomme qui se craquelle, trois fois, de plus en plus franc), vent d'hiver 1175 très bas (brise du soir), « Vastness » 292
en ambiance constante (h 14/11). Synthèse numpy (tools/son_canvas.py) : pings des quatre chiffres qui s'allument (montée do-ré-mi-sol, doux), tock des
fiches, whoosh de la rotation du pneu, du zoom, de la sortie et de l'iris, montée de la frise avec un tic par année.
Moment conçu : « Four digits » → quatre pings qui montent, « 24… 19 » → deux battements ; « Over seven years old » → la frise monte et la gomme craque.

  node tools/rendu_html.mjs essais/pneus_age/film_ab.html x --frames 0 --out /tmp/x --timeline essais/pneus_age/timeline_ab.json
  python3 essais/pneus_age/son_ab.py sortie.wav [--jusqua 10.6]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline_ab.json")
DUR = 29.6; N = int(SR * DUR); T = np.arange(N) / SR


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    jusqua = float(sys.argv[sys.argv.index("--jusqua") + 1]) if "--jusqua" in sys.argv else None
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    # 1. brise du soir, très bas, constante ; musique Vastness constante
    w = lire(f"{S}/demarrage/src/1175.wav"); w = bande(boucle(w, 0.5, 12.5, N, 0.8), 80, 5000); w /= rms(w)
    amb += w * courbe([(0, -36), (28.6, -36), (29.6, -60)], T)[:, None]
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    amb += m * courbe([(0, -40), (0.5, -31), (28.8, -31), (29.6, -60)], T)[:, None]
    # 2. la lampe du téléphone : clic (1131)
    clk = norm(lire(f"{S}/portiere/src/1131.wav")); tick = norm(bande(lire(f"{S}/portiere/src/1120.wav"), 1200, None))
    for t in EV["torch"]: poser(fx, clk, t, 0.0, 0.25, -10, fi=0.001)
    # 3. pastilles et fiches : case cochée (✓, ✓?, spare), tock (fiches, repères), bonk grave (✗)
    for t in EV.get("tick_ok", []) + EV.get("tick_q", []): poser(fx, tick, t, 0.0, 0.5, -12, fi=0.001)
    for t in EV.get("quest", []): poser(fx, ping(392, 0.4, 10), t, 0, None, -16); poser(fx, ping(330, 0.5, 9), t + 0.16, 0, None, -17)
    for t in EV.get("card", []) + EV.get("marker", []) + EV.get("fiche", []): poser(fx, tock(480), t, 0, None, -10)
    for t in EV.get("cross", []): poser(fx, tock(170, 0.25), t, 0, None, -6)
    # 4. mouvements de caméra et d'objet : whooshs discrets (rotation du pneu, zoom, sortie, iris, montée des chiffres)
    for t in EV.get("pop", []): poser(fx, tock(520), t, 0, None, -9)
    for t in EV.get("pick", []): poser(fx, ping(659.3, 0.4, 10), t, 0, None, -14)
    for t in EV.get("pick2", []): poser(fx, ping(784.0, 0.4, 10), t, 0, None, -14)
    for t in EV.get("shine", []): poser(fx, whoosh(0.9, 2500, 9000, seed=8), t, 0, None, -24)
    for t in EV.get("ring", []): poser(fx, ping(880, 0.6, 7), t, 0, None, -16)
    for t in EV.get("pan", []): poser(fx, whoosh(0.7, 300, 3500, seed=9), t, 0, None, -17)
    for t in EV.get("new", []): poser(fx, ping(1046.5, 0.5, 8), t, 0, None, -14); poser(fx, ping(1568.0, 0.6, 7), t + 0.09, 0, None, -15)
    for t in EV.get("gap", []): poser(fx, tock(300, 0.2), t, 0, None, -9)
    for t in EV.get("zoom", []): poser(fx, whoosh(1.6, 400, 4000, seed=3), t, 0, None, -20)
    for t in EV.get("out", []): poser(fx, whoosh(1.3, 200, 2500, seed=4), t, 0, None, -18)
    for t in EV.get("iris", []): poser(fx, whoosh(0.9, 600, 5000, seed=5), t, 0, None, -17)
    for t in EV.get("lift", []): poser(fx, whoosh(0.6, 800, 6000, seed=6), t, 0, None, -19)
    for t in EV.get("beam", []) + EV.get("sweep", []): poser(fx, whoosh(0.8, 1500, 7000, seed=7), t, 0, None, -24)
    # 5. le moment : les quatre chiffres s'allument (pings qui montent), 24 puis 19 battent
    for t, f in zip(EV["digit"], [1046.5, 1174.7, 1318.5, 1568.0, 1318.5, 1318.5, 1568.0, 1568.0]): poser(fx, ping(f, 0.5, 9), t, 0, None, -13)
    for t, f in zip(EV["pulse"], [1046.5, 1568.0]): poser(fx, ping(f, 0.7, 6, 0.15), t, 0, None, -15)
    # 6. la frise se remplit : montée douce + un tic par année ; la gomme se craquelle (2945 filtrée, trois fois)
    for t in EV.get("bar", []):
        u = np.arange(int(1.8 * SR)) / SR; sw = np.sin(2 * np.pi * (220 + 110 * u / 1.8) * u) * np.sin(np.pi * u / 1.8) ** 0.7 * 0.3
        poser(fx, np.stack([sw, sw], 1), t, 0, None, -22)
    for t in EV.get("year", []): poser(fx, tick, t, 0.0, 0.08, -18, fi=0.001, fo=0.03)
    twig = norm(bande(lire(f"{S}/portiere/src/2945.wav"), 500, 9000))
    for t, gdb in zip(EV.get("crack", []), [-20, -16, -12]): poser(fx, twig, t, 0.0, 0.45, gdb, fi=0.001, fo=0.2, vitesse=1.15)
    # 7. voix : voix_montee.wav à 0 s ; ambiance −9 dB sous la voix, bruitages −4 dB
    vx = lire(f"{H}/voix_ab/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("A/B 0,2", 0.2, 0.8), ("? 3,1", 3.1, 3.6), ("✓ 4,3", 4.3, 5.2), ("A or B 6,1", 6.1, 7.0), ("chiffres 10,1", 10.1, 11.1), ("2626 16,7", 16.7, 17.5), ("craque 19,5", 19.5, 20.0), ("fiche 24,6", 24.6, 25.0)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:16s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    if jusqua:
        n = int(jusqua * SR); mix = mix[:n]; mix[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
