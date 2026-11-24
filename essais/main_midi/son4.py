#!/usr/bin/env python3
"""Bande-son du Reel v4 « la main à midi » (film.html v4, en_ep102_handontop) : trois volants, le pari, trois airbags.
  1. le choix : musique dès 0 s (« Kodama Night Town », Mixkit), route de nuit, un clic doux quand chaque vignette s'allume ;
  2. scène 1 (une main en haut) : la musique se retire, la couture grésille, silence 0,4 s, coup brillant ; ralenti tenu
     (sifflement), choc mat quand la main arrive à l'objectif ; souffle sur chaque zoom ;
  3. scène 2 (10-2) : même coup, plus court ; choc à l'objectif ;
  4. scène 3 (9-3) : coup plus sourd (il s'ouvre entre les bras), pas de choc ; la musique revient avec « 9 & 3 », carillon, coupe nette.
Enregistrements : /mnt/project-files/son/ (pack_v2 = Mixkit SFX Free, MANIFEST ; pack_v1 = synthèse maison) ;
musique : Mixkit Stock Music Free License (preuve jasmin/preuves/mixkit_stock_music_free_license_2026-11-12.txt).
  python3 essais/main_midi/voix4/montage.py && python3 essais/main_midi/son4.py essais/main_midi/mix4.wav"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline4.json"); e = lambda k, i=0: EV[k][i]
DUR = e("cut"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15


def gresille(fx, t0, t1, niveau, seed):
    rngz = np.random.default_rng(seed); n_z = int((t1 - t0) * SR); uz = np.arange(n_z) / SR
    z = bande(rngz.standard_normal(n_z) * (rngz.random(n_z) > 0.985), 2500, 11000) * (0.3 + 0.7 * np.clip(uz / (uz[-1] + 1e-9), 0, 1))
    pan = np.clip(uz / (uz[-1] + 1e-9), 0, 1); zst = np.stack([z * np.cos(pan * np.pi / 2), z * np.sin(pan * np.pi / 2)], 1); zst /= rms(zst)
    poser(fx, zst, t0, 0, None, niveau, fi=0.15, fo=0.12)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix4.wav"
    b1, b2, b3 = e("bang1"), e("bang2"), e("bang3")
    s1, s2, s3 = e("seam1"), e("seam2"), e("seam3")
    f1, f2 = e("face1"), e("face2")
    o1, o2, o3 = e("out1"), e("out2"), e("out3")
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    # ---- route de nuit : grondement grave + trafic léger ; tombe avant chaque coup, s'arrête pendant le ralenti 1
    rng = np.random.default_rng(7); br = np.cumsum(rng.standard_normal((N, 2)), 0); br -= moyenne(br[:, 0], int(0.5 * SR))[:, None]
    br = bande(br, 30, 260); br /= rms(br)
    traf = boucle(bande(lire(f"{S}/pack_v2/norm/amb_city_light_traffic.wav"), 60, 3000), 1.0, 12.0, N, 1.0); traf /= rms(traf)
    route = br * 0.7 + traf * 0.3
    amb += route * courbe([(0, -34), (s1 - 0.3, -34), (b1 - 0.5, -52), (b1 - 0.4, -80), (b1 + 0.05, -42), (b1 + 0.5, -80), (f1 + 0.1, -80), (o1 + 0.3, -40),
                           (b2 - 0.45, -50), (b2 - 0.35, -80), (b2 + 0.05, -42), (b2 + 0.6, -60), (o2 + 0.3, -38),
                           (b3 - 0.45, -50), (b3 - 0.35, -80), (b3 + 0.05, -44), (o3, -40), (DUR - 0.05, -40), (DUR, -90)], T)[:, None]
    # ---- musique : entrée de rythme à 9,0 s de la piste ; retirée pendant chaque attente ; revient avec « 9 & 3 » ; coupe nette
    mu = lire(f"{S}/fr_long_01_monoxyde/music_mk114_kodama_night_town.mp3"); o = int(9.0 * SR); m = mu[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 17   # ecoute_mix 24/11 : à −13 le fond n'était qu'à −11 dB sous la voix (cible ≈ −20)
    musq = m * courbe([(0, MB + 2), (3.0, MB), (s1 - 0.6, MB), (s1 + 0.8, -80), (f1 + 0.1, -80), (o1 + 0.2, MB - 2), (b2 - 0.6, MB - 2), (b2 - 0.3, -80),
                       (f2 + 0.1, -80), (o2 + 0.2, MB - 3), (b3 - 0.6, MB - 3), (b3 - 0.3, -80), (o3 - 0.2, -80), (o3 + 0.4, MB + 2), (DUR - 0.06, MB + 2), (DUR, -90)], T)[:, None]
    # ---- le choix : un clic doux à chaque vignette nommée, un tic quand la narratrice avoue la sienne
    clic = norm(bande(lire(f"{S}/pack_v2/norm/ui_type_soft_click.wav"), 300, 6000))
    for k, pn in (("lit1", -0.4), ("lit2", 0.0), ("lit3", 0.4)):
        c0 = clic.copy(); c0[:, 0] *= 1 - max(pn, 0); c0[:, 1] *= 1 + min(pn, 0); poser(fx, c0, e(k) - 0.004, 0, 0.3, -20, fi=0.0005, fo=0.1)
    poser(fx, ping(1480, 0.35, 12, 0.3), e("mine"), 0, None, -26)
    # ---- souffle sur chaque zoom (entrée : montée, sortie : descente)
    for k, sd in (("in1", 1), ("out1", 2), ("in2", 3), ("out2", 4), ("in3", 5), ("out3", 6)):
        poser(fx, whoosh(0.55, 300, 2400, seed=sd), e(k) - 0.05, 0, None, -30)
    # ---- coutures qui s'allument
    gresille(fx, s1, b1 - 0.4, -44, 3); gresille(fx, s2, b2 - 0.35, -46, 4); gresille(fx, s3, b3 - 0.35, -46, 5)
    # ---- les coups : claquement sec + éclat + sub + souffle ; le troisième plus sourd
    pop = norm(lire(f"{S}/pack_v2/norm/list_hard_pop_click.wav")); sub = norm(lire(f"{S}/pack_v1/norm/impact_2_movie_sub.wav"))
    wsh = norm(lire(f"{S}/pack_v1/norm/whoosh_2.wav"))
    for b, lv in ((b1, 2), (b2, -1)):   # coup 1 : +2 dB (relecture : il ne dépassait la voix que de 1,2 dB)
        poser(fx, pop, b - 0.004, 0, 0.4, -1 + lv, fi=0.0005, fo=0.15)
        poser(fx, ping(2300, 0.5, 9, 0.4), b, 0, None, -12 + lv)
        poser(fx, sub, b, 0, 0.8, -6 + lv, fi=0.002, fo=0.45)
        poser(fx, wsh, b + 0.02, 0, 0.7, -15 + lv, fi=0.01, fo=0.25, vitesse=0.8)
    poser(fx, bande(pop, 100, 7000), b3 - 0.004, 0, 0.4, -2, fi=0.0005, fo=0.15); poser(fx, ping(1760, 0.4, 10, 0.3), b3, 0, None, -16)
    poser(fx, sub, b3, 0, 1.0, -11, fi=0.002, fo=0.4); poser(fx, whoosh(1.3, 200, 1800, seed=9), b3 + 0.9, 0, None, -32)
    # ---- ralenti 1 : sifflement tenu (le temps suspendu), puis la main arrive : choc mat
    u = np.arange(int((f1 - b1 - 0.35) * SR)) / SR
    ring = (np.sin(2 * np.pi * 2960 * u) + 0.3 * np.sin(2 * np.pi * 4440 * u)) * (1 - np.exp(-u * 30)) * 0.4
    poser(fx, np.stack([ring, ring], 1), b1 + 0.35, 0, None, -42, fi=0.3, fo=0.03)
    for f, lv in ((f1, 0), (f2, -3)):
        poser(fx, sub, f, 0, 0.6, -12 + lv, fi=0.002, fo=0.3); poser(fx, tock(150, 0.18), f, 0, None, -14 + lv)
    # ---- verdict : carillon montant sur « 9 & 3 »
    poser(fx, ping(1320, 0.8, 5, 0.5), o3 + 0.3, 0, None, -22); poser(fx, ping(1760, 0.9, 5, 0.5), o3 + 0.42, 0, None, -24)
    # ---- voix
    vx = lire(f"{H}/voix4/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-5, fx_db=-5)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    ecrire(mix, sortie)
    # crête vraie sous −1 dBTP même après encodage AAC (limiteur suréchantillonné)
    import subprocess, shutil
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.5:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
