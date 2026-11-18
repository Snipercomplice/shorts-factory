#!/usr/bin/env python3
"""Bande-son du Reel « le tapis d'hiver » (film.html, en_ep74_floormat). Instants = timeline.json exportée par la scène.
Règle son de h (17/11 12:16) : une AMBIANCE de fond qui sublime + des sons NETS sur 2-3 moments clés.
  - ambiance : ralenti d'un moteur à l'arrêt, de nuit (Mixkit, son/en_ep65_dadsays/moteur_hum.wav, passe-bas 400 Hz) ;
    « Vastness » (Mixkit 292) ≈ −20 dB sous la voix ; le creux (D) baisse ambiance et musique ;
  - net 1 (0,25 s) : le frein enfoncé, le caoutchouc qui frotte (son/en_ep62_radiatorcap/cloth_slide.wav) ;
  - net 2 (PIC, 17,38 s) : le moteur s'emballe (Mixkit 1561 « Cars starting », la montée de régime à 6,95-8,6 s) ;
  - net 3 (résultat, 21,45 s) : le verrou de la goupille (son/en_ep67_epbbrake/verrou_metal.wav + cran gear_lock_tap).
Licence Mixkit Sound Effects Free License, sans crédit. Usage : python3 essais/tapis/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
haut = lambda x, f=300: bande(x, f, None)
def st(x): return np.stack([x, x], 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    R0 = VOIX_DB - 21
    hum = bande(lire(f"{S}/en_ep65_dadsays/moteur_hum.wav"), 35, 400); hum = boucle(hum, 2.0, 30.0, N, xf=0.5); hum /= rms(hum)
    g_h = courbe([(0, R0), (e("C") - 0.2, R0), (e("C") + 0.3, R0 - 4), (e("D"), R0 - 4), (e("D") + 0.6, R0 - 7), (e("pic") - 0.05, R0 - 8),
                  (e("pic") + 0.1, R0 - 2), (e("E") - 0.3, R0 - 3), (e("E") + 0.3, R0 - 2), (DUR - 0.4, R0 - 4), (DUR, -60)], T)
    amb += hum * g_h[:, None] * ss(0, 0.02, T)[:, None]
    # net 1 : frein + caoutchouc qui frotte
    poser(fx, haut(lire(f"{S}/en_ep62_radiatorcap/cloth_slide.wav"), 250), e("press0"), 0.0, 0.7, -3, fi=0.003, fo=0.2)
    for k in ("p1", "p2", "p3"):   # les trois crans du creux : discrets
        poser(fx, haut(lire(f"{S}/en_ep62_radiatorcap/cloth_slide.wav"), 250), e(k), 0.0, 0.6, -13, fi=0.003, fo=0.2)
    poser(fx, bande(lire(f"{S}/en_ep62_radiatorcap/cloth_slide.wav"), 80, 2000), e("drop"), 0.0, 0.5, -11, fi=0.002, fo=0.15)   # le tapis retombe
    # net 2 : PIC, le moteur s'emballe (la montée de régime arrive sur le pic)
    rev = lire(f"{S}/descente/src/1561.wav")
    poser(fx, rev, e("pic") + 0.05, 6.95, 8.9, -4, fi=0.55, fo=0.6)   # la montée s'ouvre après « pedal »
    poser(fx, haut(lire(f"{S}/en_ep61_blowout/impact_blow.wav"), 900), e("pic") - 0.01, 0, 0.4, 6, fi=0.0003, fo=0.1)   # le rebord claque sur la pédale : éclat 1-5 kHz
    poser(fx, haut(lire(f"{S}/en_ep64_oilquiz/gear_lock_tap.wav"), 1800), e("pic") - 0.012, 0, 0.3, 4, fi=0.0003, fo=0.08)
    # net 3 : verrou de la goupille
    poser(fx, haut(lire(f"{S}/en_ep67_epbbrake/verrou_metal.wav"), 700), e("lock") - 0.01, 0, 0.35, 4, fi=0.0003, fo=0.08)
    poser(fx, haut(lire(f"{S}/en_ep64_oilquiz/gear_lock_tap.wav"), 1500), e("lock") - 0.02, 0, 0.3, 4, fi=0.0003, fo=0.08)
    poser(fx, haut(lire(f"{S}/en_ep67_epbbrake/interrupteur_tap.wav"), 1100), e("lock") - 0.002, 0, 0.3, 10, fi=0.0003, fo=0.06)
    # musique : Vastness en fond, se retire dans le creux, s'ouvre au carton
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -37
    env = courbe([(0, -80), (0.5, -80), (2.0, MB), (e("D"), MB), (e("D") + 0.8, MB - 6), (e("pic") - 0.1, MB - 8), (e("pic") + 0.2, -80), (e("E"), -80),
                  (e("E") + 0.8, MB), (e("carton") + 0.3, MB), (e("carton") + 0.9, MB + 4), (DUR - 0.5, MB + 4), (DUR, -55)], T)[:, None]
    musq = m * env
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    for nom, a0, a1 in [("frein 0 s", e("press0"), e("press0") + 0.4), ("pic", e("pic"), e("pic") + 0.6), ("verrou", e("lock"), e("lock") + 0.1), ("ambiance A", 1, 3)]:
        print(f"  {nom:12s} fx {mes(a0, a1, fx):6.1f} · amb {mes(a0, a1, amb):6.1f} · mus {mes(a0, a1, musq):6.1f} dB / voix")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
