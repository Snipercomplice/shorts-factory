#!/usr/bin/env python3
"""Bande-son du Reel « le passager arrière sans ceinture » (film.html, en_ep96_backseat). Instants = timeline.json exportée
par la scène (node tools/rendu_html.mjs essais/passager_arriere/film.html x.mp4 --timeline essais/passager_arriere/timeline.json).
Règle de mix (h 17/11) : une AMBIANCE qui porte le film + des sons NETS sur 3 moments :
  - ambiance : la route de nuit dans l'habitacle (A, B) ; après le choc, presque rien ; parking : silence, puis le démarrage ;
  - net 1 (`tick` × 3, `timeup`) : les trois secondes comptées, sèches ; le compte fini ;
  - net 2 (`impact`, `hit`, `fold`) : le choc frontal (métal, verre), le coup sourd dans le dossier, le dossier qui cède ;
  - net 3 (`click`) : le clic de la ceinture, seul dans le silence du parking ; puis le moteur qui démarre (`start`) ;
  - à peine audibles : la poussée dans le rétroviseur, le klaxon d'en face avant le choc, la sangle tirée.
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
  python3 essais/passager_arriere/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15


def net(f, lo=None, hi=None, avant=0.004):
    x = lire(f); x = bande(x, lo, hi) if lo or hi else x
    m = np.abs(x).max(1) if x.ndim > 1 else np.abs(x); i = int(np.argmax(m > 0.12 * m.max())); i = max(0, i - int(avant * SR))
    x = x[i:]; return x / (np.abs(x).max() or 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    up, sw, horn, imp, hit, fold, park, pull, click, start = (e(k) for k in ("timeup", "swoosh", "horn", "impact", "hit", "fold", "park", "pull", "click", "start"))
    # ---- ambiance : la route dans l'habitacle, coupée net au choc ; le parking presque muet
    route = boucle(bande(lire(f"{S}/en_ep61_blowout/road_traffic.wav"), 45, 900), 5.0, 60.0, N, xf=1.5); route /= rms(route)
    g_route = courbe([(0, -29), (horn, -29), (imp - 0.01, -26), (imp + 0.02, -80), (DUR, -80)], T)
    amb += route * (g_route * db(VOIX_DB))[:, None]
    ville = boucle(bande(lire(f"{S}/en_ep73_skimmer/ville_nuit.wav"), 60, 3000), 1.0, 28.0, N, xf=1.0); ville /= rms(ville)
    amb += ville * (courbe([(0, -80), (park - 0.02, -80), (park + 0.3, -40), (DUR, -40)], T) * db(VOIX_DB))[:, None]
    # ---- net 1 : trois tics, le compte fini
    tic = net(f"{S}/en_ep62_radiatorcap/clock_tick.wav", 300, 9000)
    for k in EV["tick"]: poser(fx, tic, k - 0.004, 0.0, 0.2, -4, fi=0.0005, fo=0.05)
    poser(fx, net(f"{S}/pack_v2/norm/ui_click_tone.wav", 300, 6000), up - 0.004, 0.0, 0.3, -14, fi=0.001, fo=0.1, vitesse=0.8)
    # ---- la poussée dans le rétroviseur ; il lève les yeux (rien) ; le klaxon d'en face
    poser(fx, net(f"{S}/pack_v2/norm/trans_fast_whoosh.wav", 200, 6000), sw - 0.05, 0.0, 0.8, -19, fi=0.03, fo=0.3)
    poser(fx, net(f"{S}/en_ep65_dadsays/klaxon.wav", 200, 6000), horn, 0.0, 0.6, -26, fi=0.05, fo=0.2)
    # ---- net 2 : le choc frontal ; le coup sourd dans le dossier ; le dossier qui cède
    poser(fx, net(f"{S}/en_ep91_blackbox/impact_metal.wav", 60, 9000), imp - 0.004, 0.0, 0.8, -15, fi=0.001, fo=0.5)
    poser(fx, net(f"{S}/en_ep91_blackbox/choc_metal.wav", 40, 4000), imp - 0.004, 0.0, 0.6, -17, fi=0.001, fo=0.4)
    poser(fx, net(f"{S}/appui_tete/debris_verre.wav", 900, 12000), imp + 0.03, 0.0, 0.9, -20, fi=0.002, fo=0.5)
    poser(fx, net(f"{S}/en_ep61_blowout/impact_blow.wav", 40, 2500), hit - 0.004, 0.0, 0.6, -12, fi=0.001, fo=0.3)
    poser(fx, net(f"{S}/en_ep64_oilquiz/raclement_metal.wav", 80, 5000), fold - 0.004, 0.0, 0.9, -20, fi=0.01, fo=0.4, vitesse=0.7)
    # ---- le verdict : un souffle grave sous « double »
    poser(fx, net(f"{S}/pack_v2/norm/trans_small_sweep.wav"), e("num") - 0.05, 0.0, 0.5, -24, fi=0.02, fo=0.2)
    # ---- net 3 : la sangle, le clic, le démarrage
    poser(fx, net(f"{S}/pack_v2/norm/trans_tech_slide.wav", 300, 7000), pull, 0.0, 0.9, -24, fi=0.05, fo=0.3)
    poser(fx, net(f"{S}/en_ep65_dadsays/clic_metal.wav", 400, 12000), click - 0.004, 0.0, 0.3, -3, fi=0.0005, fo=0.1)
    poser(fx, net(f"{S}/pack_v2/norm/car_engine_start.wav", 40, 8000), start - 0.004, 0.0, DUR - start, -22, fi=0.005, fo=0.3)
    # ---- musique : Vastness ; tenue sous A-B, coupée au choc, revient au parking
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 24
    env = courbe([(0, -80), (0.5, -80), (1.5, MB), (imp - 0.05, MB + 1), (imp, -80), (e("num") - 0.2, -80), (e("num") + 0.4, MB), (click - 0.1, MB), (click - 0.02, -70), (click + 0.4, MB), (DUR - 0.3, MB), (DUR, -60)], T)[:, None]
    musq = m * env
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("tics", 0.05, 0.25), ("route", 6.5, 8.5), ("choc", imp, imp + 0.3), ("dossier", hit, hit + 0.3), ("parking", park + 0.5, park + 1.5), ("clic", click, click + 0.15), ("fin", DUR - 0.8, DUR - 0.1)]:
        print(f"  {nom:10s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.5:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
