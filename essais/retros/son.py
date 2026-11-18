#!/usr/bin/env python3
"""Bande-son du Reel « le rétroviseur qui montre sa propre voiture » (film.html, en_ep75_mirrorout). Instants = timeline.json.
Règle son de h (17/11 12:16) : une AMBIANCE de fond qui sublime + des sons NETS sur 2-3 moments clés.
  - ambiance : roulement d'autoroute de nuit (son/en_ep61_blowout/road_traffic.wav, passe-bas) + « Vastness » (Mixkit 292)
    ≈ −20 dB sous la voix ; le creux (clignotant) baisse ambiance et musique ;
  - net 1 (1,22 s, idée de h) : klaxon (son/en_ep65_dadsays/klaxon.wav) quand la voiture surgit à côté du miroir, sur un
    roulement discret dès 0 s (son/en_ep61_blowout/engine_slow_whoosh.wav) ;
  - net 2 (PIC, 13,95 s) : le klaxon de la voiture cachée (son/neige_toit/klaxon_double.wav) + souffle d'impact ;
  - net 3 (résultat) : elle passe, nette, dans le miroir (son/en_ep61_blowout/fast_whoosh.wav) ;
  - clignotant du creux : son/en_ep62_radiatorcap/clock_tick.wav, discret.
Licence Mixkit Sound Effects Free License, sans crédit. Usage : python3 essais/retros/son.py sortie.wav"""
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


def klaxon_tenu(duree, a=0.16, L=0.10121, xf=0.012):
    """Klaxon tenu (h 18/11 18:27 « juste un klaxon prolongé ») : le corps stable de klaxon.wav (0,66 s) bouclé sur une période
    mesurée (L = 0,1012 s, corrélation 0,997 entre a et a+L), fondus linéaires courts : pas de battement ni de clic."""
    x = lire(f"{S}/en_ep65_dadsays/klaxon.wav"); ia, il, f = int(a * SR), int(L * SR), int(xf * SR)
    corps = x[ia:ia + il]; tete, queue = x[:ia + il], x[ia + il:]
    n_tours = max(0, int(np.ceil((duree - len(tete) / SR - len(queue) / SR) / L)))
    out = tete.copy(); r = np.linspace(0, 1, f)[:, None]
    for _ in range(n_tours):                              # la fin de out vaut x[ia+il-f:ia+il] ; on la fond vers x[ia-f:ia], qui précède le corps
        out[-f:] = out[-f:] * (1 - r) + x[ia - f:ia] * r; out = np.concatenate([out, corps])
    return np.concatenate([out, queue])


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    R0 = VOIX_DB - 19
    road = bande(lire(f"{S}/en_ep61_blowout/road_traffic.wav"), 40, 1800); road = boucle(road, 3.0, 60.0, N, xf=0.5); road /= rms(road)
    g_r = courbe([(0, R0), (e("b1") - 0.6, R0), (e("b1"), R0 - 7), (e("pic") - 0.05, R0 - 8), (e("pic") + 0.1, R0), (e("D") + 0.4, R0 - 1),
                  (e("E"), R0 - 2), (DUR - 0.4, R0 - 4), (DUR, -60)], T)
    amb += road * g_r[:, None] * ss(0, 0.02, T)[:, None]
    # net 1 : la voiture d'à côté, dès 0 s
    poser(fx, bande(lire(f"{S}/en_ep61_blowout/engine_slow_whoosh.wav"), 60, 6000), 0.0, 0.6, 4.8, -16, fi=0.004, fo=1.4)   # le roulement de la voisine, discret avant la surprise
    # surprise (idée de h 18/11 17:03) : klaxon quand elle dit « but a car », la voiture surgit à côté du miroir
    k_t0 = e("reveal") - 0.075; k_fin = 3.80                                                            # tenu jusqu'à « beside you. »
    kl = klaxon_tenu(k_fin - k_t0); u = np.arange(len(kl)) / SR
    kl *= courbe([(0, 0), (0.4, 0), (0.7, -5), (len(kl) / SR, -5)], u)[:, None]                           # attaque pleine puis tenu un cran sous la voix
    poser(fx, kl, k_t0, 0, None, -3, fi=0.002, fo=0.15)
    poser(fx, haut(lire(f"{S}/en_ep61_blowout/impact_blow.wav"), 900), e("reveal") - 0.07, 0, 0.4, -2, fi=0.0003, fo=0.1)
    poser(fx, bande(lire(f"{S}/en_ep61_blowout/fast_whoosh.wav"), 70, 9000), e("reveal") - 0.12, 0, 1.0, -14, fi=0.01, fo=0.3)
    # clignotant (creux)
    tick = haut(lire(f"{S}/en_ep62_radiatorcap/clock_tick.wav"), 900)
    for k in ("b1", "b2", "b3"): poser(fx, tick, e(k), 0.0, 0.12, -10, fi=0.0005, fo=0.05)
    # net 2 : PIC, klaxon + souffle
    poser(fx, lire(f"{S}/neige_toit/klaxon_double.wav"), e("pic") - 0.10, 0, 0.92, 2, fi=0.002, fo=0.15)
    poser(fx, bande(lire(f"{S}/en_ep61_blowout/whoosh_impact.wav"), 80, 8000), e("pic") + 0.09, 0, 1.2, -6, fi=0.001, fo=0.4)
    poser(fx, haut(lire(f"{S}/en_ep61_blowout/impact_blow.wav"), 900), e("pic") - 0.095, 0, 0.4, 4, fi=0.0003, fo=0.1)   # éclat net à l'image
    # geste : la glace qui pivote, clic discret
    poser(fx, haut(lire(f"{S}/en_ep67_epbbrake/interrupteur_tap.wav"), 1100), e("adjOut") + 0.05, 0, 0.3, -6, fi=0.0003, fo=0.06)
    poser(fx, haut(lire(f"{S}/en_ep67_epbbrake/interrupteur_tap.wav"), 1100), e("adjIn"), 0, 0.3, -12, fi=0.0003, fo=0.06)
    # net 3 : elle passe dans le miroir
    poser(fx, bande(lire(f"{S}/en_ep61_blowout/fast_whoosh.wav"), 70, 9000), e("enter") - 0.17, 0, 1.75, -3, fi=0.01, fo=0.4)
    # musique
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -37
    env = courbe([(0, -80), (0.5, -80), (2.0, MB), (e("b1") - 0.6, MB), (e("b1"), MB - 8), (e("pic") - 0.05, MB - 9), (e("pic") + 0.2, -80), (e("D") + 0.3, -80),
                  (e("D") + 1.2, MB), (e("carton") + 0.2, MB), (e("carton") + 0.8, MB + 4), (DUR - 0.5, MB + 4), (DUR, -55)], T)[:, None]
    musq = m * env
    if not os.path.exists(f"{H}/voix/voix_montee.wav"):   # la prise montée est versionnée en mp3 (voix/voix.mp3)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{H}/voix/voix.mp3", "-ac", "1", "-ar", "24000", f"{H}/voix/voix_montee.wav"], check=True)
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    for nom, a0, a1 in [("surprise", e("reveal"), e("reveal") + 0.5), ("pic", e("pic"), e("pic") + 0.6), ("passage", e("enter"), e("enter") + 0.6), ("ambiance A", 1, 3)]:
        print(f"  {nom:12s} fx {mes(a0, a1, fx):6.1f} · amb {mes(a0, a1, amb):6.1f} · mus {mes(a0, a1, musq):6.1f} dB / voix")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
