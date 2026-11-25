#!/usr/bin/env python3
"""Bande-son du Reel « le mode caché des essuie-glaces » (film.html, en_ep107_wipermode). Instants = timeline.json
exportée par la scène (node tools/rendu_html.mjs essais/essuie_mode/film.html x.mp4 --timeline essais/essuie_mode/timeline.json).
Règle de mix (h 17/11) : une AMBIANCE qui porte le film + des sons NETS sur 3 moments :
  - ambiance : vent d'hiver dehors (plans A et C) ; habitacle feutré (plan B), le vent étouffé derrière le verre ;
  - net 1 (`pull`, `pull2`, `hit`) : le caoutchouc qui grince quand elle tire, puis l'éclat : claquement sec + écailles ;
    le bras qui retombe sur le verre (`drop`) ;
  - net 2 (`press`, `off`, `push`) : le clic du bouton START, le combiné qui s'éteint, le cran du levier ; pendant le
    maintien, un tic par demi-seconde (le repère qui avance s'entend) ;
  - net 3 (`wipe`) : le moteur d'essuie-glace qui monte les balais (synthèse : bourdonnement 110 Hz + harmoniques,
    filtré pour le téléphone) et la neige poussée ; puis le soulèvement libre (`lift`), sans choc ;
  - à peine audibles : petit tic pour chaque éclat cerclé (`ring`).
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
Musique : « Vastness » (Mixkit Stock Music Free License), ≈ 22 dB sous la voix.
  python3 essais/essuie_mode/son.py sortie.wav"""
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


def moteur(dur, sr=SR):
    t = np.arange(int(dur * sr)) / sr
    f = 110 + 6 * np.sin(2 * np.pi * 3.1 * t)
    ph = 2 * np.pi * np.cumsum(f) / sr
    x = sum((0.8 / k) * np.sin(k * ph) for k in range(1, 14))
    x += 0.15 * np.random.default_rng(3).standard_normal(len(t))
    x = bande(np.stack([x, x], 1), 250, 4000)
    env = np.minimum(1, t / 0.08) * np.minimum(1, (dur - t) / 0.12)
    return x * env[:, None] / (np.abs(x).max() or 1)


def eclat(dur=0.12, sr=SR, seed=7):
    """Éclat de peinture : rafale de bruit 1,5-6 kHz, attaque 1 ms, décroissance rapide, trois micro-claquements
    (la peinture qui part en écailles). Dense, pour que le choc existe au téléphone malgré le limiteur."""
    r = np.random.default_rng(seed); n = int(dur * sr); t = np.arange(n) / sr
    x = r.standard_normal(n) * np.exp(-t / 0.05) * np.minimum(1, t / 0.001)
    for k, a in ((0.0, 1.0), (0.018, 0.7), (0.041, 0.5)):
        i = int(k * sr); x[i:i + 40] += a * 1.5 * r.choice([-1, 1]) * np.exp(-np.arange(min(40, n - i)) / 8)
    x = bande(np.stack([x, x], 1), 1500, 6000)
    return x / (np.abs(x).max() or 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    pull, pull2, hit, drop, cut1, press, off, push, hold, holdEnd, wipe, wipeEnd, cut2, lift = (e(k) for k in
        ("pull", "pull2", "hit", "drop", "cut1", "press", "off", "push", "hold", "holdEnd", "wipe", "wipeEnd", "cut2", "lift"))
    # ---- ambiance : vent dehors ; étouffé dans l'habitacle
    vent = boucle(bande(lire(f"{S}/neige_toit/vent_hiver.wav"), 80, 5000), 0.5, 12.5, N, xf=1.5); vent /= rms(vent)
    amb += vent * (courbe([(0, -29), (cut1 - 0.03, -29), (cut1, -42), (cut2 - 0.03, -42), (cut2, -30), (DUR, -31)], T) * db(VOIX_DB))[:, None]
    creux = courbe([(0, 0), (hit - 0.4, 0), (hit - 0.3, -18), (hit + 0.01, -18), (hit + 0.4, 0), (drop - 0.25, 0), (drop - 0.15, -12), (drop + 0.01, -12), (drop + 0.3, 0), (DUR, 0)], T)
    amb *= creux[:, None]
    # ---- net 1 : caoutchouc qui grince en tirant ; éclat ; retombée
    squeak = net(lire(f"{S}/essuie_glaces/src/1009.wav"), 600, 9000)
    poser(fx, squeak, pull + 0.05, 0.0, 0.7, -16, fi=0.02, fo=0.2)
    poser(fx, squeak, pull2 + 0.05, 0.2, 1.4, -12, fi=0.02, fo=0.1, vitesse=0.85)
    crack = net(lire(f"{S}/pack_v2/norm/list_hard_pop_click.wav"), 1200, 12000)
    bois = net(lire(f"{S}/neige_toit/choc_bois.wav"), 1800, 9000)
    poser(fx, crack, hit - 0.004, 0.0, 0.25, -2, fi=0.0003, fo=0.05)
    poser(fx, crack, hit + 0.028, 0.0, 0.2, -4, fi=0.0003, fo=0.05, vitesse=1.2)
    poser(fx, eclat(), hit - 0.002, 0.0, None, 0, fi=0.0002, fo=0.03)
    poser(fx, net(crack, 1500, 5000), hit - 0.002, 0.0, 0.08, -4, fi=0.0002, fo=0.03)
    poser(fx, bois, hit - 0.004, 0.0, 0.35, -1, fi=0.0003, fo=0.1, vitesse=1.6)
    poser(fx, net(lire(f"{S}/pack_v2/norm/list_dry_pop.wav"), 1500, 12000), hit + 0.06, 0.0, 0.2, -4, fi=0.0005, fo=0.05, vitesse=1.3)
    poser(fx, bois, drop - 0.004, 0.0, 0.3, -3, fi=0.0005, fo=0.08, vitesse=1.3)
    poser(fx, net(crack, 1500, 6000), drop - 0.003, 0.0, 0.06, 0, fi=0.0002, fo=0.03)
    poser(fx, eclat(0.08, seed=11), drop - 0.002, 0.0, None, -4, fi=0.0002, fo=0.03)
    # ---- net 2 : bouton START, extinction, cran du levier, tics du maintien
    clic = net(lire(f"{S}/retro/src/2585.wav"), 700, 12000)
    dur_c = net(lire(f"{S}/pack_v2/norm/ui_type_soft_click.wav"), 1500, 9000)
    poser(fx, clic, press - 0.004, 0.0, 0.4, -3, fi=0.0005, fo=0.1); poser(fx, dur_c, press - 0.004, 0.0, 0.12, -3, fi=0.0003, fo=0.04)
    poser(fx, net(lire(f"{S}/pack_v2/norm/trans_short_sweep.wav"), 300, 6000), off, 0.0, 0.6, -20, fi=0.01, fo=0.2, vitesse=0.7)
    poser(fx, net(lire(f"{S}/pack_v2/norm/ui_check_box.wav"), 800, 10000), push - 0.034, 0.0, 0.3, -4, fi=0.0005, fo=0.06)
    tic = net(lire(f"{S}/en_ep62_radiatorcap/clock_tick.wav"), 300, 9000)
    k = hold + 0.5
    while k < holdEnd - 0.05: poser(fx, tic, k - 0.004, 0.0, 0.2, -10, fi=0.0005, fo=0.05); k += 0.5
    # ---- net 3 : le moteur qui monte les balais, la neige poussée ; le soulèvement libre
    m = moteur(wipeEnd - wipe + 0.15); poser(fx, m, wipe, 0.0, len(m) / SR, -19, fi=0.04, fo=0.1)
    poser(fx, squeak, wipe + 0.3, 0.0, 1.2, -24, fi=0.05, fo=0.3, vitesse=0.7)
    neige = net(lire(f"{S}/neige_toit/brosse_sable.wav"), 900, 9000)
    poser(fx, neige, wipe + 0.2, 0.0, wipeEnd - wipe, -23, fi=0.2, fo=0.4)
    poser(fx, squeak, lift + 0.1, 0.0, 0.6, -20, fi=0.05, fo=0.2, vitesse=1.2)
    pop = net(lire(f"{S}/pack_v2/norm/list_pops_whoosh_light_pop.wav"), 400, 9000)
    for k in EV["ring"]: poser(fx, pop, k, 0.0, 0.3, -24, fi=0.001, fo=0.08)
    # ---- musique
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); mu = nappe[o:o + N].copy(); mu = np.pad(mu, ((0, N - len(mu)), (0, 0))); mu /= rms(mu)
    MB = VOIX_DB - 22
    env = courbe([(0, -80), (0.3, -80), (1.4, MB), (hit - 0.4, MB), (hit - 0.3, -80), (hit + 0.02, -80), (hit + 0.5, MB - 6), (drop - 0.25, MB - 6), (drop - 0.15, -70), (drop + 0.3, MB - 6), (cut1, MB), (wipe, MB + 1), (DUR - 0.5, MB + 2), (DUR, -60)], T)[:, None]
    musq = mu * env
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
