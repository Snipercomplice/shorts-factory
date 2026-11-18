#!/usr/bin/env python3
"""Bande-son du Reel air recyclé (en_ep76_recirc) au mix EXACT du second frein (essais/frein_secours/son.py), gabarit § 5.
h 18/11 21:13Z : « le son est à l'opposé de satisfaisant » sur le mix du moteur (alarme, tic, souffle). On reprend donc les
mêmes fichiers et les mêmes niveaux que le Reel à 34 k :
  - ambiance : roulement d'habitacle (Mixkit 1621, 40-520 Hz) à −32 dB de la voix, baissé de 6 dB pendant la coupe ;
  - net 1, la menace touche le fond (pic, 18,4 s) : verrou métallique (2858) + éclat d'interrupteur (2585) + coup sourd,
    comme la pédale au plancher ; à 0,9 s (les yeux se ferment), le verrou léger de la pédale qui part (−24) ;
  - net 2, le geste (tap, 21,1 s) : clic d'interrupteur +4 et petit moteur électrique (le volet d'air), comme le bouton tiré ;
  - net 3, le résultat (28,8 s) : claquement net, puis route et musique retirées (le calme fait le résultat) ;
  - « Vastness » à −34 dB, comme le second frein : entre à 1,8 s, sort au pic, revient après le geste, sort au résultat.
Le moteur garde l'image ; seul le son est remplacé (règle du gabarit avant le verrou du moteur, coordinateur 21:13Z).
  python3 essais/recirc/moteur/son_gabarit.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P = f"{S}/en_ep67_epbbrake"; H = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(f"{H}/decoupage.json")); t = {e["name"]: e["t"] for e in D["events"]}
DUR = D["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
son = lambda n: lire(f"{P}/{n}.wav")
haut = lambda x, f=300: bande(x, f, None)
PIC, TAP, RES, COUPE, APRES = D["pic"], t["act_tap"], D["resultat"][1], t["coupe"], D["apres_pic"]


def st(x): return np.stack([x, x], 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix_gabarit.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    rl = bande(son("camion_roule"), 40, 520); rl = boucle(rl, 0.5, 9.5, N, xf=0.5); rl /= rms(rl)
    R0 = VOIX_DB - 17
    g = db(R0) * ss(0, 0.02, T) * (1 - ss(RES, RES + 0.4, T) * 0.88)
    g *= np.where((T > COUPE) & (T < APRES), db(-6), 1.0)
    amb += rl * g[:, None]
    # les yeux se ferment : le verrou léger (la pédale qui part, dans le second frein)
    poser(fx, haut(son("verrou_metal"), 250), t["act_close"] - 0.025, 0.2, 0.5, -24, fi=0.0005, fo=0.1)
    # net 1 : la voiture quitte la route
    poser(fx, haut(son("verrou_metal"), 250), PIC - 0.025 + 0.008, 0.2, 0.75, -1, fi=0.0005, fo=0.15)
    poser(fx, son("interrupteur_tap"), PIC - 0.001, 0, 0.3, -2, fi=0.0003, fo=0.06)
    poser(fx, lire(f"{S}/en_ep61_blowout/impact_blow.wav"), PIC - 0.119, 0, None, -13, fi=0.0005, fo=0.12)
    # net 2 : le bouton, puis le volet d'air électrique
    poser(fx, son("interrupteur_tap"), TAP - 0.001, 0, 0.4, 4, fi=0.0003, fo=0.08)
    poser(fx, haut(lire(f"{S}/en_ep65_dadsays/moteur_vitre.wav"), 200), TAP + 0.05, 0.17, 1.15, 6, fi=0.01, fo=0.2)
    # net 3 : le résultat
    poser(fx, bande(lire(f"{S}/en_ep61_blowout/impact_blow.wav"), None, 900), RES - 0.119, 0, None, -15, fi=0.0005, fo=0.15)
    poser(fx, haut(son("verrou_metal"), 500), RES - 0.025 + 0.008, 0.2, 0.7, 2, fi=0.0005, fo=0.15)
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -34
    env = courbe([(0, -80), (0.5, -80), (1.8, MB), (PIC - 1.0, MB), (PIC - 0.1, MB - 2), (PIC + 0.05, -60), (APRES + 0.2, -60),
                  (APRES + 0.9, MB + 2), (RES - 0.1, MB + 2), (RES + 0.05, -60), (DUR, -60)], T)[:, None]
    musq = m * env
    vx = lire(f"{H}/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("pic", PIC, PIC + 0.2), ("tap", TAP, TAP + 0.15), ("volet", TAP + 0.2, TAP + 1.0), ("résultat", RES, RES + 0.25),
                        ("route 0,5-3 s", 0.5, 3.0), ("route coupe", COUPE + 0.5, PIC - 0.5)]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
