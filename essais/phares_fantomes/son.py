#!/usr/bin/env python3
"""Bande-son du Reel « phares fantômes » (film.html, 33,1 s). Les instants viennent de la scène (window.timeline() → timeline.json) :
chaque bruitage part d'un changement d'état dessiné, aucun temps posé à la main ici.
Enregistrements réels Mixkit (licence lue le 12/11, son/jasmin/preuves/) : roulement 1621 filtré grave (nous roulons derrière la berline ; monte quand on fonce),
voiture qui passe 1538 (la ruée vers l'arrière noir), vent 1175 très bas, clic d'interrupteur 2585 (la molette sur AUTO), clic mécanique 1131 (crans de la molette),
case cochée 1120 (✓ et repères), « Vastness » 292 en ambiance constante (h 14/11). Synthèse numpy (tools/son_canvas.py) : whooshs des entrées/sorties
par la lunette, ping des compteurs, bonk des ✗, descente/remontée des compteurs (THEN / NOW), accord des feux arrière qui s'allument.
Moment conçu : « Not one red light » → deux bonks sourds ; la ruée → roulement qui enfle puis passage ; « AUTO » → trois crans et un clic net ;
les feux rouges → accord doux + tock grave.

  node tools/rendu_html.mjs essais/phares_fantomes/film.html x --frames 0 --out /tmp/x --timeline essais/phares_fantomes/timeline.json
  python3 essais/phares_fantomes/son.py sortie.wav [--jusqua 10.6]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json")
DUR = 33.1; N = int(SR * DUR); T = np.arange(N) / SR


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    jusqua = float(sys.argv[sys.argv.index("--jusqua") + 1]) if "--jusqua" in sys.argv else None
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    rush0, rush1 = EV["rush"][0], EV["pass"][0] + 0.35
    # 1. roulement de notre voiture (1621, grave), qui enfle pendant la ruée ; vent très bas ; musique Vastness constante
    r = lire(f"{S}/pneus/src/1621.wav"); r = bande(boucle(r, 1.0, 9.0, N, 0.8), 40, 900); r /= rms(r)
    amb += r * courbe([(0, -34), (rush0, -34), (rush1 - 0.3, -22), (rush1 + 0.6, -32), (32.5, -32), (33.1, -60)], T)[:, None]
    w = lire(f"{S}/demarrage/src/1175.wav"); w = bande(boucle(w, 0.5, 12.5, N, 0.8), 80, 5000); w /= rms(w)
    amb += w * courbe([(0, -40), (32.5, -40), (33.1, -60)], T)[:, None]
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    amb += m * courbe([(0, -40), (0.5, -31), (32.3, -31), (33.1, -60)], T)[:, None]
    # 2. la ruée : une voiture passe (1538) quand on rattrape l'arrière noir ; coup de frein = tock grave
    drive = norm(lire(f"{S}/pneus/src/1538.wav"))
    for t in EV.get("pass", []): poser(fx, drive, t - 0.6, 0.0, 2.2, -9, fi=0.3, fo=0.6)
    for t in EV.get("settle", []): poser(fx, tock(150, 0.3), t, 0, None, -8)
    for t in EV.get("far", []): poser(fx, whoosh(1.4, 150, 1500, seed=11), t, 0, None, -22)
    # 3. entrées et sorties par la lunette : whooshs ; glissement vers la molette
    for t in EV.get("push", []): poser(fx, whoosh(1.1, 400, 4000, seed=3), t, 0, None, -19)
    for t in EV.get("pull", []): poser(fx, whoosh(0.9, 200, 2500, seed=4), t, 0, None, -18)
    for t in EV.get("pan", []): poser(fx, whoosh(0.7, 300, 3500, seed=9), t, 0, None, -20)
    # 4. pastilles et repères : case cochée (✓), bonk grave (✗), tock (cartons), ping des compteurs, descente / remontée (THEN / NOW)
    tick = norm(bande(lire(f"{S}/portiere/src/1120.wav"), 1200, None))
    for t in EV.get("tick_ok", []): poser(fx, tick, t, 0.0, 0.5, -12, fi=0.001)
    for t in EV.get("cross", []): poser(fx, tock(170, 0.25), t, 0, None, -6)
    for t in EV.get("card", []) + EV.get("fiche", []): poser(fx, tock(480), t, 0, None, -10)
    for t in EV.get("pulse", []): poser(fx, ping(659.3, 0.5, 9), t, 0, None, -15)
    for t in EV.get("beam", []): poser(fx, whoosh(0.8, 1500, 7000, seed=7), t, 0, None, -24)
    for t in EV.get("ring", []): poser(fx, ping(392, 0.6, 7), t, 0, None, -17)
    for t in EV.get("dim", []):
        u = np.arange(int(0.7 * SR)) / SR; sw = np.sin(2 * np.pi * (520 - 260 * u / 0.7) * u) * np.exp(-u * 4) * 0.3; poser(fx, np.stack([sw, sw], 1), t, 0, None, -18)
    for t in EV.get("relight", []): poser(fx, ping(784.0, 0.5, 8), t, 0, None, -15); poser(fx, ping(1046.5, 0.6, 7), t + 0.09, 0, None, -16)
    # 5. la molette : trois crans (1131) pendant la rotation, clic net d'interrupteur (2585) sur AUTO
    clk = norm(lire(f"{S}/portiere/src/1131.wav")); sw = norm(lire(f"{S}/retro/src/2585.wav"))
    for t in EV.get("turn", []):
        for k in range(3): poser(fx, clk, t + 0.12 + k * 0.2, 0.0, 0.12, -18, fi=0.001, fo=0.04, vitesse=1.3)
    for t in EV.get("click", []): poser(fx, sw, t, 0.0, 0.35, -8, fi=0.001)
    # 6. les feux arrière s'allument : accord doux (do-mi-sol) + tock grave, le moment
    for t in EV.get("tail", []):
        poser(fx, tock(110, 0.35), t, 0, None, -9)
        for k, f in enumerate([523.3, 659.3, 784.0]): poser(fx, ping(f, 0.9, 5, 0.2), t + 0.05 + k * 0.07, 0, None, -16)
    # 7. voix : voix_montee.wav à 0 s ; ambiance −9 dB sous la voix, bruitages −4 dB
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("0 s", 0.0, 0.5), ("push 2,5", 2.4, 3.2), ("✗ 8,9", 8.8, 9.4), ("ruée 13,5", 13.3, 14.3), ("clic 28,8", 28.7, 29.1), ("feux 31,0", 30.9, 31.5)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:12s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    if jusqua:
        n = int(jusqua * SR); mix = mix[:n]; mix[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
