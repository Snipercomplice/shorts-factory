#!/usr/bin/env python3
"""Bande-son du Reel « le bouton du frein à main » (film.html, en_ep94_handbrake). Instants = timeline.json exportée par la scène
(node tools/rendu_html.mjs essais/frein_bouton/film.html x.mp4 --timeline essais/frein_bouton/timeline.json).
Règle de mix (h 17/11) : une AMBIANCE (habitacle à l'arrêt, la nuit dehors) + des sons NETS :
  - net 1 (`click`) : le clic du cliquet, à chaque dent, un rien plus aigu à chaque cran : c'est le son du film ;
  - net 2 (`drop`) : le levier qui retombe d'un cran, coup sourd et claquement ;
  - net 3 (`last`) : le dernier clic, plus fort, puis coupe ;
  - à peine audibles : le bouton sous le pouce, la montée muette du levier, les passages (coupe, côte, manuel).
  Musique « Vastness » ≈ −19 dB sous la voix.
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
  python3 essais/frein_bouton/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15


def net(f, lo=None, hi=None, avant=0.004):
    """Le son coupé juste avant son attaque (premier échantillon au-dessus de 12 % de la crête), normalisé à la crête."""
    x = lire(f); x = bande(x, lo, hi) if lo or hi else x
    m = np.abs(x).max(1) if x.ndim > 1 else np.abs(x); i = int(np.argmax(m > 0.12 * m.max())); i = max(0, i - int(avant * SR))
    x = x[i:]; return x / (np.abs(x).max() or 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    X, D, E_, drop, last = (e(k) for k in ("X", "D", "E", "drop", "last"))
    # ---- ambiance : la nuit dehors, plus présente dans la côte
    ville = boucle(bande(lire(f"{S}/en_ep73_skimmer/ville_nuit.wav"), 60, 5000), 1.0, 28.0, N, xf=1.0); ville /= rms(ville)
    amb += ville * (courbe([(0, -24), (X, -24), (X + 0.3, -30), (D - 0.1, -30), (D + 0.2, -18), (E_ - 0.1, -18), (E_ + 0.2, -28), (DUR, -28)], T) * db(VOIX_DB))[:, None]
    # ---- le bouton sous le pouce, la montée muette
    tap = net(f"{S}/en_ep67_epbbrake/interrupteur_tap.wav")
    for k in EV["thumb"]: poser(fx, tap, k - 0.004, 0.0, 0.2, -16, fi=0.001, fo=0.08)
    poser(fx, net(f"{S}/pack_v2/norm/trans_small_sweep.wav"), e("pullA"), 0.0, 0.7, -24, fi=0.05, fo=0.3)
    poser(fx, net(f"{S}/pack_v2/norm/trans_small_sweep.wav"), e("pullC"), 0.0, 0.7, -24, fi=0.05, fo=0.3)
    poser(fx, tap, e("thumbOff") - 0.004, 0.0, 0.2, -14, fi=0.001, fo=0.08)
    # ---- passages
    poser(fx, net(f"{S}/pack_v2/norm/trans_tech_slide.wav"), X - 0.05, 0.0, 0.6, -19, fi=0.02, fo=0.2)
    poser(fx, net(f"{S}/pack_v2/norm/trans_short_sweep.wav"), e("reset"), 0.0, 0.5, -22, fi=0.02, fo=0.2)
    poser(fx, net(f"{S}/pack_v2/norm/trans_fast_whoosh.wav", 200, 6000), D - 0.08, 0.0, 0.8, -20, fi=0.03, fo=0.3)
    poser(fx, net(f"{S}/en_ep65_dadsays/page.wav", 400, 9000), E_ - 0.02, 0.0, 0.5, -15, fi=0.005, fo=0.2)
    # ---- net 1 : le cliquet, une dent après l'autre
    clic = net(f"{S}/en_ep65_dadsays/clic_metal.wav", 500, 10000); verrou = net(f"{S}/en_ep61_blowout/gear_lock_tap.wav", 700, 9000)
    serie = 0; prec = -9
    for k in EV["click"]:
        serie = serie + 1 if k - prec < 2.5 else 0; prec = k
        poser(fx, clic, k - 0.004, 0.0, 0.14, -8, fi=0.0005, fo=0.05, vitesse=1.0 + 0.035 * serie)
        poser(fx, verrou, k - 0.004, 0.0, 0.12, -13, fi=0.0005, fo=0.05, vitesse=1.0 + 0.035 * serie)
    # ---- net 2 : le levier retombe d'un cran
    grave = net(f"{S}/en_ep61_blowout/door_slam.wav", 40, 320); claque = net(f"{S}/en_ep73_skimmer/plastique_claque.wav", 900, 9000)
    poser(fx, grave, drop - 0.004, 0.0, 0.45, -11, fi=0.001, fo=0.25); poser(fx, claque, drop - 0.004, 0.0, 0.3, -5, fi=0.001, fo=0.15)
    poser(fx, verrou, drop - 0.004, 0.0, 0.2, -6, fi=0.001, fo=0.08, vitesse=0.8)
    # ---- net 3 : le dernier clic
    poser(fx, clic, last - 0.004, 0.0, 0.2, -4, fi=0.0005, fo=0.08, vitesse=1.25); poser(fx, verrou, last - 0.004, 0.0, 0.2, -6, fi=0.0005, fo=0.08, vitesse=1.25)
    # ---- musique : Vastness
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 19
    musq = m * courbe([(0, -80), (0.3, -80), (1.5, MB), (drop - 0.5, MB), (drop - 0.1, MB - 14), (drop + 0.6, MB - 14), (D, MB + 2), (DUR - 0.3, MB + 2), (DUR, -60)], T)[:, None]
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.5:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
