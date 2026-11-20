#!/usr/bin/env python3
"""Bande-son du Reel « buée malgré le chauffage » (film.html, en_ep87_defog). Instants = timeline.json exportée par la scène
(node tools/rendu_html.mjs essais/defog/film.html x.mp4 --timeline essais/defog/timeline.json).
Même règle que la jauge (h 17/11) : une AMBIANCE de nuit qui porte le film + des sons NETS sur 3 moments :
  - ambiance : souffle du chauffage à fond (Mixkit 1833, fan) + vent lointain (1175) très bas ; « Vastness » (292) ≈ −20 dB ;
  - net 1 (`drip`, 0,55 s) : la goutte de buée qui coule (attaque de 1311, filtrée au-dessus de 1 kHz, très courte) ;
  - net 2 (`acBtn`) : le clic du bouton A/C (2585) + l'embrayage du compresseur (gear_lock_tap, grave) ;
  - net 3 (`clear0` → `clear1`) : le souffle monte pendant que la buée recule, la musique se retire (creux) ;
  - à peine audibles : clic du cadran forcé, manche sur la vitre (cloth_slide + caoutchouc 1009), gouttes du drain, clics des boutons.
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
  python3 essais/defog/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    # ---- ambiance : souffle du chauffage (plus fort en plan large, plus bas dans les coupes), vent lointain
    fan = bande(lire(f"{S}/clim/src/1833.wav"), 90, 7000); fan = boucle(fan, 1.0, 8.0, N, xf=0.6); fan /= rms(fan)
    g_fan = courbe([(0, -21), (e("C"), -21), (e("C") + 0.3, -32), (e("G2") - 0.2, -32), (e("clear0"), -14), (e("clear1"), -12), (e("H") + 0.5, -21), (DUR, -24)], T)
    amb += fan * (g_fan * db(VOIX_DB))[:, None]
    vent = bande(lire(f"{S}/demarrage/src/1175.wav"), 60, 600); vent = boucle(vent, 0.5, 12.5, N, xf=0.8); vent /= rms(vent)
    amb += vent * db(VOIX_DB - 30)
    # ---- net 1 : la goutte qui coule sur la buée
    spl = bande(lire(f"{S}/en_ep62_radiatorcap/water_splash.wav"), 1000, 9000)
    poser(fx, spl, e("drip") - 0.206, 0.372, 0.56, -6, fi=0.0004, fo=0.1)
    # ---- l'aveu : le cadran forcé, la manche sur la vitre
    clic = bande(lire(f"{S}/retro/src/2585.wav"), 300, None)
    poser(fx, clic, e("crank"), 0.0, 0.25, -12, fi=0.001, fo=0.04)
    poser(fx, lire(f"{S}/en_ep62_radiatorcap/cloth_slide.wav"), e("wipe") - 0.1, 0.9, 1.8, -13, fi=0.05, fo=0.15)
    poser(fx, bande(lire(f"{S}/essuie_glaces/src/1009.wav"), 600, 6000), e("wipe") + 0.1, 0.2, 0.7, -24, fi=0.05, fo=0.15)
    # ---- passage dans la vitre : souffle discret
    poser(fx, bande(lire(f"{S}/en_ep62_radiatorcap/air_whooshes.wav"), 200, 5000), e("C") - 0.3, 0.0, 0.8, -20, fi=0.05, fo=0.2)
    # ---- net 2 : bouton A/C + compresseur qui s'embraye
    poser(fx, clic, e("acBtn") - 0.01, 0.0, 0.25, 2, fi=0.001, fo=0.04)
    poser(fx, bande(lire(f"{S}/en_ep62_radiatorcap/gear_lock_tap.wav"), 60, 900), e("acBtn") + 0.18, 0.0, 0.4, -5, fi=0.002, fo=0.1)
    # ---- gouttes du drain
    for k in range(3):
        poser(fx, spl, e("drain") + 0.1 + k * 0.62, 0.36, 0.5, -17 - 2 * k, fi=0.0004, fo=0.08)
    # ---- le geste : clics des boutons
    for b in ("btn0", "btn1", "btn2"):
        poser(fx, clic, e(b) - 0.01, 0.0, 0.25, -9, fi=0.001, fo=0.04)
    # ---- musique : Vastness en fond, se retire pendant que la buée recule (creux), revient au carton
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 19
    env = courbe([(0, -80), (0.1, -80), (1.0, MB), (e("clear0") - 0.4, MB), (e("clear0"), MB - 7), (e("clear1"), MB - 7), (e("H") + 0.4, MB),
                  (e("carton"), MB), (e("carton") + 0.5, MB + 1), (DUR - 0.4, MB + 1), (DUR, -60)], T)[:, None]
    musq = m * env
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("goutte", e("drip") - 0.2, e("drip") - 0.05), ("bouton A/C", e("acBtn"), e("acBtn") + 0.3), ("buée recule", e("clear0"), e("clear1")), ("coupe", e("C") + 1, e("D"))]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
