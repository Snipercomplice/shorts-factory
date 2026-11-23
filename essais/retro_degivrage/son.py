#!/usr/bin/env python3
"""Bande-son du Reel « le bouton qui dégivre aussi tes rétroviseurs » (film.html, en_ep101_mirrordefrost). Instants =
timeline.json exportée par la scène (node tools/rendu_html.mjs essais/retro_degivrage/film.html x.mp4 --timeline essais/retro_degivrage/timeline.json).
Règle de mix (h 17/11) : une AMBIANCE qui porte le film + des sons NETS sur 3 moments :
  - ambiance : vent d'hiver dehors (plans du rétro), presque rien dans l'habitacle (tableau de bord, lunette) ;
  - net 1 (`scrape`) : la carte qui racle le givre, coups secs, puis plus rien quand elle s'arrête ;
  - net 2 (`tick` × 3, `timeup`, `press`) : le compte, puis le clic du bouton ; le même clic à l'insert (`press2`) ;
  - net 3 (`melt`) : le givre qui lâche, un ruissellement fin, et le silence de la fin ;
  - à peine audibles : le souffle chaud quand les fils s'allument (`rear`), le courant qui court (`wire`).
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
  python3 essais/retro_degivrage/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15


def net(x, lo=None, hi=None, avant=0.004):
    x = bande(x, lo, hi) if lo or hi else x
    m = np.abs(x).max(1) if x.ndim > 1 else np.abs(x); i = int(np.argmax(m > 0.12 * m.max())); i = max(0, i - int(avant * SR))
    x = x[i:]; return x / (np.abs(x).max() or 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    cnt, up, press, rear, back, wire, press2, melt, clear = (e(k) for k in ("tick", "timeup", "press", "rear", "back", "wire", "press2", "melt", "clear"))
    # ---- ambiance : le vent d'hiver dehors ; coupé dans l'habitacle (tableau de bord, lunette), revient au rétro
    vent = boucle(bande(lire(f"{S}/neige_toit/vent_hiver.wav"), 80, 5000), 0.5, 12.5, N, xf=1.5); vent /= rms(vent)
    g_vent = courbe([(0, -30), (cnt - 0.2, -30), (cnt, -44), (back - 0.05, -44), (back + 0.1, -31), (press2 - 0.1, -31), (press2, -44), (melt - 0.6, -44), (melt - 0.4, -32), (DUR, -33)], T)
    amb += vent * (g_vent * db(VOIX_DB))[:, None]
    souffle = boucle(bande(lire(f"{S}/clim/src/1833.wav"), 60, 2500), 2.0, 18.0, N, xf=1.0); souffle /= rms(souffle)
    amb += souffle * (courbe([(0, -80), (rear - 0.05, -80), (rear + 0.6, -40), (back - 0.1, -40), (back, -80), (DUR, -80)], T) * db(VOIX_DB))[:, None]
    # ---- net 1 : la carte qui racle (crissement de neige, filtré aigu, accéléré), un coup par aller ou retour
    pas = lire(f"{S}/neige_toit/neige_pas.wav")
    for i, k in enumerate(EV["scrape"]):
        o = int((0.4 + (i * 1.37) % 9.0) * SR); bout = net(pas[o:o + int(0.6 * SR)], 1400, 10000)
        poser(fx, bout, k - 0.01, 0.0, 0.3, -11 + 2 * np.sin(i * 1.9), fi=0.004, fo=0.08, vitesse=1.5)
    # ---- net 2 : trois tics, le compte fini, le clic du bouton
    tic = net(lire(f"{S}/en_ep62_radiatorcap/clock_tick.wav"), 300, 9000)
    for k in EV["tick"]: poser(fx, tic, k - 0.004, 0.0, 0.2, -5, fi=0.0005, fo=0.05)
    poser(fx, net(lire(f"{S}/pack_v2/norm/ui_click_tone.wav"), 300, 6000), up - 0.004, 0.0, 0.3, -15, fi=0.001, fo=0.1, vitesse=0.8)
    clic = net(lire(f"{S}/retro/src/2585.wav"), 700, 12000)   # le grave du doigt retiré : au téléphone, seul le claquement compte
    dur = net(lire(f"{S}/pack_v2/norm/ui_type_soft_click.wav"), 1500, 9000)
    poser(fx, dur, press - 0.004, 0.0, 0.12, -1, fi=0.0003, fo=0.04); poser(fx, dur, press2 - 0.004, 0.0, 0.12, -3, fi=0.0003, fo=0.04)
    poser(fx, clic, press - 0.004, 0.0, 0.4, -2, fi=0.0005, fo=0.1)
    poser(fx, clic, press2 - 0.004, 0.0, 0.4, -3, fi=0.0005, fo=0.1)
    poser(fx, net(lire(f"{S}/pack_v2/norm/trans_small_sweep.wav")), rear - 0.05, 0.0, 0.6, -24, fi=0.02, fo=0.2)
    poser(fx, net(lire(f"{S}/pack_v2/norm/trans_tech_slide.wav"), 300, 7000), wire, 0.0, 1.2, -25, fi=0.05, fo=0.3)
    # ---- net 3 : le givre lâche (un crissement doux, ralenti), puis l'eau qui ruisselle et s'éteint
    poser(fx, net(pas[int(3.1 * SR):int(3.9 * SR)], 900, 8000), melt + 0.1, 0.0, 0.8, -15, fi=0.05, fo=0.4, vitesse=0.6)
    eau = bande(lire(f"{S}/pare_brise/src/1819.wav"), 500, 9000); eau = eau[int(1.0 * SR):]
    poser(fx, eau / (np.abs(eau).max() or 1), melt + 0.2, 0.0, DUR - melt - 0.2, -21, fi=0.6, fo=1.2)
    # ---- musique : Vastness, tenue sous le rétro, retirée pendant le compte, revient à la fonte
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 22
    env = courbe([(0, -80), (0.4, -80), (1.6, MB), (cnt - 0.1, MB), (cnt + 0.1, -70), (up + 0.2, -70), (up + 1.2, MB), (melt - 0.3, MB), (melt + 0.5, MB + 3), (DUR - 0.4, MB + 2), (DUR, -60)], T)[:, None]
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
    for nom, a0, a1 in [("grattage", 0.3, 2.5), ("tics", cnt, cnt + 0.2), ("clic", press, press + 0.15), ("lunette", rear + 0.6, back - 0.2), ("fonte", melt + 0.5, clear), ("fin", DUR - 0.8, DUR - 0.1)]:
        print(f"  {nom:10s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.5:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
