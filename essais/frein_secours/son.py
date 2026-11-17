#!/usr/bin/env python3
"""Bande-son du Reel « le second frein » (film.html, en_ep67_epbbrake). Instants = timeline.json exportée par la scène.
Règle son de h (17/11 12:16) : une AMBIANCE de fond qui sublime + des sons NETS sur 3 moments clés seulement, jamais un
bruitage par geste.
  - ambiance : roulement d'habitacle de nuit (camion qui roule régulier, Mixkit 1621, passe-bas 520 Hz = la caisse qui
    filtre la route), son niveau suit la vitesse affichée ; « Vastness » ≈ −20 dB sous la voix ;
  - net 1 (0,42 s) : la pédale touche le tapis : verrou métallique (Mixkit 2858) + coup sourd (impact_blow) ;
  - net 2 (le bouton tiré) : clic d'interrupteur (Mixkit 2585) + moteur électrique du frein (moteur de vitre, déjà au dépôt) ;
  - net 3 (l'arrêt) : le roulement s'éteint, coup sourd bas de la caisse qui se pose, puis presque le silence.
Enregistrements (Mixkit Sound Effects Free License, sans crédit) : /mnt/project-files/son/en_ep67_epbbrake/ (provenance :
episodes/en_ep67_epbbrake/sons.json) et en_ep65_dadsays/, en_ep61_blowout/ (déjà documentés).
  python3 essais/frein_secours/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P = f"{S}/en_ep67_epbbrake"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.85          # film.html : VD
VOIX_DB = -15
son = lambda n: lire(f"{P}/{n}.wav")
haut = lambda x, f=300: bande(x, f, None)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    # ambiance : roulement d'habitacle, niveau qui suit la vitesse (50 mph → 0 entre slow0 et stop)
    rl = bande(son("camion_roule"), 40, 520); rl = boucle(rl, 0.5, 9.5, N, xf=0.5); rl /= rms(rl)
    v = np.where(T < e("slow0"), 1.0, np.clip(1 - ss(e("slow0"), e("stop"), T), 0, 1) ** 1.15)
    R0 = VOIX_DB - 17
    g_rl = db(R0) * (0.12 + 0.88 * v) * (1 - ss(e("stop"), e("stop") + 0.6, T)) * ss(0, 0.02, T)
    g_rl *= np.where((T > e("D")) & (T < e("E")), db(-6), 1.0)        # page du manuel : la route recule un peu
    amb += rl * g_rl[:, None]
    # net 1 : la pédale au plancher
    poser(fx, haut(son("verrou_metal"), 250), e("floor") - 0.025 + 0.008, 0.2, 0.75, -1, fi=0.0005, fo=0.15)   # calé sur le pic (0,225 s), pas sur le début
    poser(fx, son("interrupteur_tap"), e("floor") - 0.001, 0, 0.3, -2, fi=0.0003, fo=0.06)                     # éclat net du contact
    poser(fx, lire(f"{S}/en_ep61_blowout/impact_blow.wav"), e("floor") - 0.119, 0, None, -13, fi=0.0005, fo=0.12)
    poser(fx, haut(son("verrou_metal"), 250), e("press") - 0.025, 0.2, 0.5, -24, fi=0.0005, fo=0.1)   # la pédale part (léger)
    # net 2 : le bouton tiré, puis le moteur du frein
    poser(fx, son("interrupteur_tap"), e("pull") - 0.001, 0, 0.4, 4, fi=0.0003, fo=0.08)
    poser(fx, haut(lire(f"{S}/en_ep65_dadsays/moteur_vitre.wav"), 200), e("pull") + 0.05, 0.17, 1.15, 6, fi=0.01, fo=0.2)
    # net 3 : la voiture s'arrête, la caisse se pose
    poser(fx, bande(lire(f"{S}/en_ep61_blowout/impact_blow.wav"), None, 900), e("stop") - 0.119, 0, None, -15, fi=0.0005, fo=0.15)
    poser(fx, haut(son("verrou_metal"), 500), e("stop") - 0.025 + 0.008, 0.2, 0.7, 2, fi=0.0005, fo=0.15)      # la caisse se pose : claquement net
    # musique : Vastness en fond, se retire à l'arrêt (le silence fait l'arrêt), revient au carton
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -34
    env = courbe([(0, -80), (0.5, -80), (1.8, MB), (e("pull"), MB), (e("stop") - 0.1, MB - 2), (e("stop") + 0.05, -60), (e("carton") + 0.1, -60),
                  (e("carton") + 0.7, MB + 2), (DUR - 0.5, MB + 2), (DUR, -55)], T)[:, None]
    musq = m * env
    # voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("pédale", e("floor"), e("floor") + 0.2), ("bouton", e("pull"), e("pull") + 0.15), ("moteur EPB", e("pull") + 0.2, e("pull") + 1.0),
                        ("arrêt", e("stop"), e("stop") + 0.25), ("route plan A", 0.5, 3.0), ("route plan C", e("C"), e("D"))]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


def st(x): return np.stack([x, x], 1)


if __name__ == "__main__":
    main()
