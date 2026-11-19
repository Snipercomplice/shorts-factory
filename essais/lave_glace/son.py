#!/usr/bin/env python3
"""Bande-son de l'échantillon pince n° 1 « lave-glace à l'eau » (29,7 s). Méthode de la pince : vrais enregistrements Mixkit,
un son net à 0,00 s, un moment sonore conçu (« ✓? »), « Vastness » (Mixkit 292) constant et bas sous la voix.
Trois temps nets : l'ouverture (jet + givre + balais + klaxon, 0-1,8 s), le klaxon de la fin du pic (15,30 s, dans le trou de voix),
le coup de balai net (26,45 s). Craquements de givre : synthèse numpy (bruit filtré, jamais enfantin).

  python3 essais/lave_glace/son.py [sortie.wav]

Sources hors dépôt (licence Mixkit lue le 12/11, /mnt/project-files/son/*/MANIFEST.md) : en_ep62_radiatorcap/gas_release.wav (le jet),
essuie_glaces/src/1009.wav (caoutchouc qui grince = balai sur la glace), en_ep65_dadsays/klaxon.wav, pare_brise/src/1324.wav (eau versée),
en_ep67_epbbrake/camion_roule.wav (roulement d'habitacle), demarrage/src/1175.wav (vent), portiere/src/1120.wav (✓), en_ep61_blowout/page_turn.wav,
essence/musique/292.mp3. Voix : voix/voix_montee.wav à 0 s. Repères = film.html.
"""
import sys, os, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
DUR = 29.7; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SS = [0, 2.32, 7.2, 15.62, 21.25, 25.98, DUR]
ROUTE = [(0, SS[1]), (SS[2], SS[3]), (SS[5], DUR)]          # plans sur la route (habitacle)
haut = lambda x, f=300: bande(x, f, None)


def st(x): return np.stack([x, x], 1)


def craquements(dur, densite, seed):                       # givre qui prend : petits craquements secs, aigus
    rng = np.random.default_rng(seed); n = int(dur * SR); x = np.zeros(n)
    for k in range(int(densite * dur)):
        i = int(rng.uniform(0, 1) ** 0.7 * (n - 2000)); L = int(SR * rng.uniform(0.004, 0.018))
        x[i:i + L] += rng.normal(0, 1, L) * np.exp(-np.arange(L) / (L / 4)) * rng.uniform(0.3, 1)
    return st(bande(x, 2500, 9000))


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    # roulement d'habitacle sur les plans de route, vent doux sur les plans du capot
    rl = bande(lire(f"{S}/en_ep67_epbbrake/camion_roule.wav"), 40, 600); rl = boucle(rl, 0.5, 9.5, N, xf=0.5); rl /= rms(rl)
    route = np.zeros(N)
    for a, b in ROUTE: route = np.maximum(route, ss(a - 0.01, a + 0.01, T) * (1 - ss(b - 0.02, b, T)))
    amb += rl * (db(VOIX_DB - 19) * route)[:, None]
    vt = bande(lire(f"{S}/demarrage/src/1175.wav"), 200, 3000); vt = boucle(vt, 0.5, len(vt) / SR - 0.5, N, xf=0.6); vt /= rms(vt)
    capot = np.zeros(N)
    for a, b in [(SS[1], SS[2]), (SS[4], SS[5])]: capot = np.maximum(capot, ss(a - 0.01, a + 0.05, T) * (1 - ss(b - 0.05, b, T)))
    amb += vt * (db(VOIX_DB - 24) * capot)[:, None]
    jet = haut(lire(f"{S}/en_ep62_radiatorcap/gas_release.wav"), 700)
    grince = haut(lire(f"{S}/essuie_glaces/src/1009.wav"), 350)
    klax = lire(f"{S}/en_ep65_dadsays/klaxon.wav")
    eau = lire(f"{S}/pare_brise/src/1324.wav")
    # ---- net 1 : l'ouverture. Le jet à 0,00 s, le givre qui craque, deux coups de balai qui grincent, le klaxon d'en face
    poser(fx, jet, 0.0, 0.18, 0.75, -4, fi=0.0005, fo=0.12)
    poser(fx, craquements(0.9, 160, 1), 0.22, 0, None, -16, fi=0.01, fo=0.2)
    poser(fx, grince, 0.85, 0.05, 0.47, -7, fi=0.004, fo=0.08)
    poser(fx, grince, 1.75, 0.45, 0.85, -9, fi=0.004, fo=0.08)
    poser(fx, klax, 1.45, 0.05, None, -10, fi=0.003, fo=0.05)
    poser(fx, klax, 1.95, 0.05, None, -9, fi=0.003, fo=0.03)
    # ---- P1 : l'eau du robinet versée dans le réservoir ; pastilles ; « ✓? »
    poser(fx, eau, 2.62, 0.55, 2.55, -10, fi=0.05, fo=0.25)
    poser(fx, haut(lire(f"{S}/portiere/src/1120.wav"), 900), 3.98, 0, None, -12, fi=0.0005, fo=0.05)
    poser(fx, haut(lire(f"{S}/portiere/src/1120.wav"), 900), 4.64, 0, None, -12, fi=0.0005, fo=0.05)
    poser(fx, lire(f"{S}/portiere/src/1120.wav"), 6.52, 0, None, -3, fi=0.0005, fo=0.05)
    # ---- P2 : le jet, le givre qui prend sous la loupe, quatre coups de balai, puis le klaxon long (net 2, trou de voix 15,32-15,72)
    poser(fx, jet, 8.78, 0.18, 0.75, -9, fi=0.002, fo=0.12)
    poser(fx, craquements(2.3, 70, 2), 9.4, 0, None, -18, fi=0.05, fo=0.3)
    for k, w in enumerate([11.95, 12.95, 13.95, 14.95]):
        a = [0.05, 0.45, 0.05, 0.45][k]; poser(fx, grince, w, a, a + 0.42, -10 - k, fi=0.004, fo=0.08)
    poser(fx, klax, 15.30, 0.05, 0.37, -3, fi=0.003, fo=0.015)                 # s'arrête net avec l'image (coupe 15,62)
    # ---- P3 : la page ; P4 : le liquide bleu versé ; P5 : le jet propre, un coup de balai net (net 3)
    poser(fx, lire(f"{S}/en_ep61_blowout/page_turn.wav"), 15.66, 0, None, -4, fi=0.002, fo=0.08)
    poser(fx, eau, 22.72, 3.0, 5.0, -10, fi=0.05, fo=0.25)
    poser(fx, jet, 26.05, 0.18, 0.6, -12, fi=0.002, fo=0.1)
    poser(fx, haut(grince, 600), 26.45, 0.05, 0.4, -14, fi=0.004, fo=0.1)
    # musique « Vastness » constante et basse, comme la pince
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -33
    musq = m * courbe([(0, -60), (0.6, MB), (DUR - 0.6, MB), (DUR, -60)], T)[:, None]
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-5)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("jet 0 s", 0, 0.4), ("balai 0,85", 0.85, 1.2), ("klaxon 1,45", 1.45, 1.8), ("eau 2,6", 2.7, 4.5), ("✓? 6,52", 6.52, 6.7),
                        ("klaxon 15,3", 15.3, 15.6), ("balai net 26,45", 26.45, 26.8), ("route 7,5-8,5", 7.5, 8.5)]:
        print(f"  {nom:16s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
