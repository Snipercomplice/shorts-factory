#!/usr/bin/env python3
"""Bande-son du Reel ceinture en mode siège enfant (en_ep80_childbelt) au mix EXACT du second frein (essais/frein_secours/son.py),
gabarit § 5, sur le modèle des roues (essais/roues/moteur/son_gabarit.py). Tous les temps viennent de decoupage.json et des
mêmes formules qu'objet.js (crans « click by click », bascule du cliquet, ciseaux, clac de la boucle) :
  - ambiance : roulement d'habitacle (Mixkit 1621, 40-520 Hz) à −32 dB de la voix, baissé de 6 dB pendant la coupe ;
  - ouverture : la sangle file hors du renvoi (cloth_slide), butée en fin de course (verrou léger), puis un cliquet
    (Mixkit 2857, clic métallique court) sur chaque cran de « click by click » ; « won't let go » : le verrou léger (−24) ;
  - croyance : « pull harder », la sangle tirée ne vient pas (frottement + cliquet sec) ;
  - coupe : la bobine se vide, le cliquet bascule (gear_lock), puis un cliquet par cran qui rentre ;
  - net 1, le pic (« it only tightens ») : verrou métallique (2858) + éclat d'interrupteur (2585) + coup sourd ;
  - geste : les ciseaux (gear_lock_tap) et la sangle qui file vers le renvoi ; net 2, le clac de la languette dans la
    boucle (verrou + interrupteur +4) ;
  - net 3, le résultat : claquement net, puis route et musique retirées ;
  - « Vastness » à −34 dB : entre à 1,8 s, sort au pic, revient après la coupe, sort au résultat.
  python3 essais/ceinture_enfant/moteur/son_gabarit.py [sortie.wav]"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P = f"{S}/en_ep67_epbbrake"; Q = f"{S}/en_ep62_radiatorcap"; H = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(f"{H}/decoupage.json")); EV = D["events"]
ev = lambda n: [e["t"] for e in EV if e["name"] == n]
t = {e["name"]: e["t"] for e in EV}
DUR = D["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
son = lambda n: lire(f"{P}/{n}.wav")
rad_ = lambda n: lire(f"{Q}/{n}.wav")
haut = lambda x, f=300: bande(x, f, None)
PIC, RES, COUPE, APRES, GESTE = D["pic"], D["resultat"][1], t["coupe"], D["apres_pic"], D["geste"][0]
PLANS = D["plans"]; COUPE_A = next(p["a"] for p in PLANS if p["type"] == "mecanisme")
# mêmes formules qu'objet.js
T_OUT = (ev("act_pull") or [0.85])[0]
T_W0 = (ev("act_wind") or [3.3])[0]
T_LOCK = t.get("appui_ouverture", 5.5)
CRANS = [T_W0 + i * (T_LOCK - 0.1 - T_W0) / 4 for i in range(5)]
T_TUG = next((x for x in ev("act_pull") if PLANS[1]["a"] - 0.1 < x < COUPE_A), PLANS[1]["a"] + 1.2)
T_UNW = next((x for x in ev("act_pull") if x >= COUPE_A - 0.1), COUPE_A + 0.2)
T_SW = (ev("act_switch") or [COUPE_A + 2])[0]
RENTRE = [T_SW + 0.8 + 0.32 * k for k in range(1, 7) if T_SW + 0.8 + 0.32 * k < PLANS[3]["a"] - 0.05]
T_CUT = (ev("act_cut") or [GESTE + 4])[0]
T_BUCK = (ev("act_buckle") or [GESTE + 5.5])[0]; T_CLAC = T_BUCK + 0.85


def st(x): return np.stack([x, x], 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix_gabarit.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    rl = bande(son("camion_roule"), 40, 520); rl = boucle(rl, 0.5, 9.5, N, xf=0.5); rl /= rms(rl)
    R0 = VOIX_DB - 17
    g = db(R0) * ss(0, 0.02, T) * (1 - ss(RES, RES + 0.4, T) * 0.88)
    g *= np.where((T > COUPE) & (T < APRES), db(-6), 1.0)
    amb += rl * g[:, None]
    clic = haut(rad_("gear_lock_tap"), 400)[:int(0.19 * SR)]          # clic métallique court, Mixkit 2857, attaque à 0,01 s
    # ouverture : la sangle file (1,5 s), butée en fin de course, puis un cliquet par cran
    poser(fx, haut(rad_("cloth_slide"), 250), T_OUT, 0.0, 1.5, -4, fi=0.03, fo=0.2)
    poser(fx, haut(son("verrou_metal"), 250), T_OUT + 1.5 - 0.025, 0.2, 0.45, -12, fi=0.0005, fo=0.1)
    for i, c in enumerate(CRANS): poser(fx, clic, c - 0.01, 0, None, -9 + i * 0.6, fi=0.0003, fo=0.03)
    poser(fx, haut(son("verrou_metal"), 250), T_LOCK - 0.025, 0.2, 0.5, -24, fi=0.0005, fo=0.1)
    # croyance : « pull harder », la sangle ne vient pas
    poser(fx, haut(rad_("cloth_slide"), 300), T_TUG - 0.05, 0.3, 0.35, -9, fi=0.01, fo=0.1)
    poser(fx, clic, T_TUG + 0.17, 0, None, -5, fi=0.0003, fo=0.03)
    # coupe : la bobine se vide, le cliquet bascule, puis il ne laisse que rentrer
    poser(fx, haut(rad_("cloth_slide"), 300), T_UNW, 0.1, 1.1, -12, fi=0.03, fo=0.25)
    poser(fx, haut(rad_("gear_lock"), 200), T_SW + 0.18, 0, 0.6, -6, fi=0.0005, fo=0.15)
    for c in RENTRE: poser(fx, clic, c - 0.01, 0, None, -11, fi=0.0003, fo=0.03)
    # net 1 : le pic
    poser(fx, haut(son("verrou_metal"), 250), PIC - 0.025 + 0.008, 0.2, 0.75, -1, fi=0.0005, fo=0.15)
    poser(fx, son("interrupteur_tap"), PIC - 0.001, 0, 0.3, -2, fi=0.0003, fo=0.06)
    poser(fx, lire(f"{S}/en_ep61_blowout/impact_blow.wav"), PIC - 0.119, 0, None, -13, fi=0.0005, fo=0.12)
    # geste : les ciseaux tranchent, la sangle file vers le renvoi
    poser(fx, haut(rad_("gear_lock_tap"), 600), T_CUT - 0.01, 0, 0.19, -3, fi=0.0003, fo=0.04)
    poser(fx, haut(rad_("cloth_slide"), 300), T_CUT + 0.02, 0.6, 0.4, -8, fi=0.005, fo=0.15)
    # net 2 : la languette entre dans la boucle, clac
    poser(fx, haut(son("verrou_metal"), 400), T_CLAC - 0.025, 0.2, 0.6, -2, fi=0.0005, fo=0.12)
    poser(fx, son("interrupteur_tap"), T_CLAC - 0.001, 0, 0.4, 4, fi=0.0003, fo=0.08)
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
    for nom, a0, a1 in [("sangle file", T_OUT, T_OUT + 1.4), ("cran 1", CRANS[0], CRANS[0] + 0.1), ("pic", PIC, PIC + 0.2), ("ciseaux", T_CUT, T_CUT + 0.15),
                        ("clac boucle", T_CLAC, T_CLAC + 0.15), ("résultat", RES, RES + 0.25), ("route 0,5-3 s", 0.5, 3.0), ("route coupe", COUPE + 0.5, PIC - 0.5)]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
