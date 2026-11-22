#!/usr/bin/env python3
"""Bande-son du Reel « le siège qui décide de l'airbag » (film.html, en_ep98_airbagseat). Instants = timeline.json exportée
par la scène (node tools/rendu_html.mjs essais/airbag_passager/film.html x.mp4 --timeline essais/airbag_passager/timeline.json).
Règle de mix (h 17/11) : une AMBIANCE qui porte le film + des sons NETS sur 3 moments :
  - ambiance : la pluie sur la voiture garée, la ville la nuit ; plus présente quand la portière est ouverte (vue de côté) ;
  - net 1 (`click`, `lamp`) : le clic de la ceinture, puis le petit « tink » du voyant qui s'allume ;
  - net 2 (`drop`, `verdict`, `ghost`, `fall`) : le siège bébé posé, le verdict ; le fantôme de l'airbag (souffle + choc sourd) ;
    le curseur qui tombe dans OFF pour elle ;
  - net 3 (`press`, `start`, `off`, `on`) : le bouton START, le moteur, le voyant qui s'éteint, un temps, ON (carillon doux).
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
  python3 essais/airbag_passager/son.py sortie.wav"""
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
    click, lamp, opn, xray, drop, verdict, ghost, cut, orange, fall, pull, press, start, off, on = (e(k) for k in
        ("click", "lamp", "open", "xray", "drop", "verdict", "ghost", "cut", "orange", "fall", "pull", "press", "start", "off", "on"))
    # ---- ambiance : pluie sur la carrosserie (habitacle), ville ; portière ouverte = plus de ville et de pluie
    pluie = boucle(bande(lire(f"{S}/en_ep72_sinking/pluie_vitre.wav"), 150, 9000), 1.0, 40.0, N, xf=1.5); pluie /= rms(pluie)
    amb += pluie * (courbe([(0, -27), (opn - 0.05, -27), (opn + 0.1, -24), (pull - 0.3, -24), (pull - 0.1, -27), (off - 0.05, -27), (off + 0.1, -42), (on - 0.05, -42), (on + 0.4, -29), (DUR, -29)], T) * db(VOIX_DB))[:, None]
    ville = boucle(bande(lire(f"{S}/en_ep73_skimmer/ville_nuit.wav"), 60, 3000), 1.0, 28.0, N, xf=1.0); ville /= rms(ville)
    amb += ville * (courbe([(0, -36), (opn - 0.05, -36), (opn + 0.1, -30), (pull - 0.3, -30), (pull - 0.1, -36), (off - 0.05, -36), (off + 0.1, -60), (on - 0.05, -60), (on + 0.4, -38), (DUR, -38)], T) * db(VOIX_DB))[:, None]
    # ---- net 1 : la ceinture, le voyant
    poser(fx, net(f"{S}/en_ep65_dadsays/clic_metal.wav", 400, 12000), click - 0.004, 0.0, 0.3, -6, fi=0.0005, fo=0.1)
    poser(fx, net(f"{S}/pack_v2/norm/ui_click_tone.wav", 500, 8000), lamp - 0.004, 0.0, 0.4, -6, fi=0.001, fo=0.15)
    # ---- passage dans la vue de côté : la portière qui s'ouvre, la housse qui s'efface
    poser(fx, net(f"{S}/en_ep65_dadsays/portiere.wav", 100, 8000), opn - 0.02, 0.0, 0.9, -22, fi=0.01, fo=0.3)
    poser(fx, net(f"{S}/pack_v2/norm/trans_tech_slide.wav", 300, 7000), xray, 0.0, 0.8, -22, fi=0.03, fo=0.3)
    # ---- net 2 : le siège bébé posé, le verdict, le fantôme de l'airbag, sa chute dans OFF
    poser(fx, net(f"{S}/en_ep61_blowout/impact_blow.wav", 60, 3000), drop - 0.004, 0.0, 0.4, -20, fi=0.001, fo=0.2)
    poser(fx, net(f"{S}/pack_v2/norm/ui_click_tone.wav", 300, 6000), verdict + 0.06, 0.0, 0.4, -15, fi=0.001, fo=0.15, vitesse=0.8)
    poser(fx, net(f"{S}/en_ep61_blowout/whoosh_impact.wav", 80, 9000), ghost - 0.1, 0.0, 1.0, -17, fi=0.005, fo=0.4)
    poser(fx, net(f"{S}/en_ep91_blackbox/choc_metal.wav", 1000, 9000), ghost + 0.15, 0.0, 0.3, -14, fi=0.0005, fo=0.15)
    poser(fx, net(f"{S}/pack_v2/norm/trans_small_sweep.wav"), orange - 0.05, 0.0, 0.6, -22, fi=0.02, fo=0.2)
    poser(fx, net(f"{S}/pack_v2/norm/ui_click_tone.wav", 300, 6000), fall + 0.08, 0.0, 0.4, -13, fi=0.001, fo=0.15, vitesse=0.7)
    # ---- net 3 : le coussin tiré, START, le moteur, OFF s'éteint, ON
    poser(fx, net(f"{S}/pack_v2/norm/trans_fast_whoosh.wav", 300, 7000), pull - 0.05, 0.0, 0.8, -20, fi=0.02, fo=0.3)
    poser(fx, net(f"{S}/en_ep65_dadsays/clic_metal.wav", 300, 9000), press - 0.004, 0.0, 0.3, -9, fi=0.0005, fo=0.1, vitesse=0.85)
    poser(fx, net(f"{S}/pack_v2/norm/ui_click_tone.wav", 1500, 9000), press - 0.004, 0.0, 0.2, -12, fi=0.0005, fo=0.08)
    poser(fx, net(f"{S}/pack_v2/norm/car_engine_start.wav", 40, 8000), start - 0.004, 0.0, off - start, -24, fi=0.005, fo=0.5)
    poser(fx, net(f"{S}/pack_v2/norm/ui_click_tone.wav", 500, 8000), off + 0.1, 0.0, 0.3, -18, fi=0.001, fo=0.1, vitesse=0.9)
    poser(fx, net(f"{S}/pack_v2/norm/ui_page_chime.wav", 300, 12000), on + 0.15, 0.0, 1.2, -15, fi=0.001, fo=0.4)
    poser(fx, net(f"{S}/pack_v2/norm/ui_click_tone.wav", 1000, 9000), on - 0.004, 0.0, 0.3, -8, fi=0.0005, fo=0.1)
    # ---- musique : Vastness, très bas ; un creux avant le pic (du coussin tiré jusqu'à ON), puis elle revient
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 24
    env = courbe([(0, -80), (0.6, -80), (1.8, MB), (pull - 0.3, MB), (pull, -70), (on - 0.05, -70), (on + 0.6, MB - 2), (DUR - 0.3, MB), (DUR, -60)], T)[:, None]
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
    for nom, a0, a1 in [("clic", click, click + 0.15), ("voyant", lamp, lamp + 0.2), ("pluie", 6.0, 8.0), ("fantôme", ghost, ghost + 0.4), ("OFF", fall, fall + 0.2), ("START", press, press + 0.2), ("ON", on, on + 0.3), ("fin", DUR - 0.8, DUR - 0.1)]:
        print(f"  {nom:10s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.5:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
