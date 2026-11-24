#!/usr/bin/env python3
"""Bande-son du Reel « la main à midi » (film.html, en_ep102_handontop). Son en quatre temps (recette, règle 8c) :
  1. montée : la musique est là dès 0 s (« Kodama Night Town », Mixkit, prise après son entrée de rythme), route de nuit ;
  2. quasi-silence pendant toute l'attente (la couture s'allume) : la musique se retire, la route tombe, un grésillement fin
     suit la couture ; plus rien les 0,4 s avant le coup ;
  3. coup brillant à la réponse : l'airbag (claquement sec + sub + souffle) ; au gel, un sifflement tenu (le temps suspendu) ;
  4. clics calés sur les gestes : rembobinage, les deux mains qui prennent la jante, la musique revient avec « 9 & 3 »,
     le second airbag plus sourd, arrêt net avec la coupe.
Enregistrements : /mnt/project-files/son/ (pack_v2 = Mixkit SFX Free, MANIFEST ; pack_v1 maison_* = synthèse maison) ;
musique : Mixkit Stock Music Free License (preuve jasmin/preuves/mixkit_stock_music_free_license_2026-11-12.txt).
  python3 essais/main_midi/voix/montage.py && python3 essais/main_midi/son.py essais/main_midi/mix.wav"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("cut"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    seam, bang, frz, rew, gl, gr, end, rep, defl, hit = e("seam"), e("bang"), e("freeze"), e("rew"), e("grip_l"), e("grip_r"), e("end"), e("rep"), e("defl"), e("hit")
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    # ---- route de nuit dans l'habitacle : grondement grave, s'efface pendant l'attente, s'arrête au gel
    rng = np.random.default_rng(7); br = np.cumsum(rng.standard_normal((N, 2)), 0); br -= moyenne(br[:, 0], int(0.5 * SR))[:, None]
    br = bande(br, 30, 260); br /= rms(br)
    traf = boucle(bande(lire(f"{S}/pack_v2/norm/amb_city_light_traffic.wav"), 60, 3000), 1.0, 12.0, N, 1.0); traf /= rms(traf)
    route = br * 0.7 + traf * 0.3
    amb += route * courbe([(0, -30), (seam - 0.3, -30), (seam + 1.2, -46), (bang - 0.8, -54), (bang - 0.55, -80), (bang - 0.05, -80), (bang + 0.05, -40), (frz - 0.05, -40),
                           (frz + 0.05, -80), (rew - 0.05, -80), (rew + 0.6, -40), (end, -32), (DUR - 0.05, -32), (DUR, -90)], T)[:, None]
    # ---- musique : entrée de rythme à 9,0 s de la piste ; retirée pendant l'attente ; revient avec « 9 & 3 » ; coupe nette
    mu = lire(f"{S}/fr_long_01_monoxyde/music_mk114_kodama_night_town.mp3"); o = int(9.0 * SR); m = mu[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 13
    musq = m * courbe([(0, MB + 2), (3.0, MB), (seam - 0.6, MB), (seam + 0.9, -80), (end + 0.12, -80), (end + 0.5, MB + 1), (rep - 0.45, MB + 1), (rep - 0.05, MB - 8), (rep + 0.5, MB + 1), (DUR - 0.06, MB + 1), (DUR, -90)], T)[:, None]
    # musique de la reprise : la phrase reprend où elle se serait trouvée (pas de redémarrage en tête)
    # ---- la couture qui s'allume : grésillement fin, de gauche à droite (panoramique)
    rngz = np.random.default_rng(3); n_z = int((bang - 0.65 - seam) * SR); uz = np.arange(n_z) / SR
    z = bande(rngz.standard_normal(n_z) * (rngz.random(n_z) > 0.985), 2500, 11000) * (0.3 + 0.7 * np.clip(uz / (uz[-1] + 1e-9), 0, 1))
    pan = np.clip(uz / (uz[-1] + 1e-9), 0, 1); zst = np.stack([z * np.cos(pan * np.pi / 2), z * np.sin(pan * np.pi / 2)], 1); zst /= rms(zst)
    poser(fx, zst, seam, 0, None, -44, fi=0.4, fo=0.25)
    # ---- le coup : claquement sec + sub + souffle qui file vers l'objectif
    pop = norm(lire(f"{S}/pack_v2/norm/list_hard_pop_click.wav")); sub = norm(lire(f"{S}/pack_v1/norm/impact_2_movie_sub.wav"))
    wsh = norm(lire(f"{S}/pack_v1/norm/whoosh_2.wav"))
    poser(fx, pop, bang - 0.004, 0, 0.4, -3, fi=0.0005, fo=0.15)
    poser(fx, ping(2300, 0.5, 9, 0.4), bang, 0, None, -12)          # l'éclat brillant de la réponse
    poser(fx, sub, bang, 0, 0.8, -6, fi=0.002, fo=0.45)
    poser(fx, wsh, bang + 0.02, 0, 0.7, -15, fi=0.01, fo=0.25, vitesse=0.8)
    # ---- le gel : sifflement tenu, très doux (le temps s'arrête), relâché au rembobinage
    u = np.arange(int((hit - frz) * SR)) / SR
    ring = (np.sin(2 * np.pi * 2960 * u) + 0.3 * np.sin(2 * np.pi * 4440 * u)) * (1 - np.exp(-u * 30)) * 0.4
    poser(fx, np.stack([ring, ring], 1), frz, 0, None, -40, fi=0.02, fo=0.03)
    # la main atteint l'objectif : choc sourd et mat (on ne montre pas, on entend), puis le silence jusqu'au rembobinage
    poser(fx, sub, hit, 0, 0.6, -13, fi=0.002, fo=0.3); poser(fx, tock(150, 0.18), hit, 0, None, -15)
    # le trajet orange qui se trace : petit glissé
    poser(fx, norm(lire(f"{S}/pack_v2/norm/trans_tech_slide.wav")), e("trace"), 0, 1.0, -30, fi=0.05, fo=0.3)
    # ---- rembobinage, puis les deux mains qui prennent la jante
    poser(fx, norm(lire(f"{S}/pack_v1/norm/maison_rewind.wav")), rew, 0, None, -22, fi=0.02, fo=0.2)
    grip = norm(bande(lire(f"{S}/pack_v2/norm/ui_type_soft_click.wav"), 200, 5000))
    for t, pn in ((gl, -0.35), (gr, 0.35)):
        g0 = grip.copy(); g0[:, 0] *= 1 - max(pn, 0); g0[:, 1] *= 1 + min(pn, 0)
        poser(fx, g0, t - 0.004, 0, 0.3, -14, fi=0.0005, fo=0.1); pass
        poser(fx, bande(pop, 1200, 7000), t - 0.004, 0, 0.12, -20, fi=0.0005, fo=0.05)
    # ---- second airbag : même coup, plus sourd (il s'ouvre entre les bras), puis le sac qui se vide
    poser(fx, bande(pop, 100, 5000), rep - 0.004, 0, 0.4, -5, fi=0.0005, fo=0.15); poser(fx, ping(1760, 0.4, 10, 0.3), rep, 0, None, -16)
    poser(fx, sub, rep, 0, 1.0, -12, fi=0.002, fo=0.4)
    poser(fx, whoosh(1.3, 200, 1800, seed=5), defl, 0, None, -30)
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-5, fx_db=-5)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    ecrire(mix, sortie)
    # crête vraie sous −1 dBTP même après encodage AAC (limiteur suréchantillonné, comme le rétro)
    import subprocess, shutil
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.5:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
