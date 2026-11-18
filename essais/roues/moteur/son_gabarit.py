#!/usr/bin/env python3
"""Bande-son du Reel roues droites (en_ep77_wheelsstraight) au mix EXACT du second frein (essais/frein_secours/son.py),
gabarit § 5, comme l'air recyclé après « le son est à l'opposé de satisfaisant » (h 18/11 21:13Z) :
  - ambiance : roulement d'habitacle (Mixkit 1621, 40-520 Hz) à −32 dB de la voix, baissé de 6 dB pendant la coupe ;
    à « Your hands are on it » (appui de l'ouverture), le verrou léger (−24) ;
  - ouverture (h 22:41Z) : sur « down », coup sourd + verrou + verre + klaxon d'en face, puis 0,35 s de noir et de silence ;
  - net 1, le choc par l'arrière qui vous pousse dans la file d'en face (pic) : verrou métallique (2858) + éclat
    d'interrupteur (2585) + coup sourd, les mêmes que la pédale au plancher ;
  - net 2, le geste : le gant qui glisse sur le volant pendant qu'il se redresse (act_keep, Mixkit cloth_slide),
    puis le clic d'interrupteur +4 quand les roues sont droites (le volant a « verrouillé » sa position) ;
  - net 3, le résultat : claquement net, puis route et musique retirées (le calme fait le résultat) ;
  - « Vastness » à −34 dB : entre à 1,8 s, sort au pic, revient après la coupe, sort au résultat.
  python3 essais/roues/moteur/son_gabarit.py [sortie.wav]"""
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
PIC, KEEP, RES, COUPE, APRES = D["pic"], t["act_keep"], D["resultat"][1], t["coupe"], D["apres_pic"]
ST = D["textes"]["sous_titres"]; stde = lambda p, d: next((x[0] for x in ST if x[2].startswith(p)), d)
CRASH = stde("down", 3.48) + 0.05; NOIR0 = stde("up depends", 4.79) + 0.1; NOIR1 = NOIR0 + 0.35   # objet.js : choc ~1,4 s, second impact, 0,35 s de noir (h 22:41Z, 23:07Z)
TAP = KEEP + 0.9                                   # fin du redressement du volant (objet.js : sm(T_KEEP − 0,05, T_KEEP + 0,9))


def st(x): return np.stack([x, x], 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix_gabarit.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    rl = bande(son("camion_roule"), 40, 520); rl = boucle(rl, 0.5, 9.5, N, xf=0.5); rl /= rms(rl)
    R0 = VOIX_DB - 17
    g = db(R0) * ss(0, 0.02, T) * (1 - ss(RES, RES + 0.4, T) * 0.88)
    g *= np.where((T > COUPE) & (T < APRES), db(-6), 1.0)
    g *= 1 - 0.95 * ss(NOIR0 - 0.05, NOIR0 + 0.03, T) * (1 - ss(NOIR1, NOIR1 + 0.4, T))   # le noir : silence de route
    amb += rl * g[:, None]
    # « Your hands are on it » : le verrou léger (la pédale qui part, dans le second frein)
    poser(fx, haut(son("verrou_metal"), 250), t["appui_ouverture"] - 0.025, 0.2, 0.5, -24, fi=0.0005, fo=0.1)
    # ouverture (h 22:41Z « un bruit d'accident ») : coup sourd + verre + klaxon de la file d'en face, coupés net au noir
    poser(fx, lire(f"{S}/en_ep61_blowout/impact_blow.wav"), CRASH - 0.119, 0, None, -2, fi=0.0005, fo=0.12)
    poser(fx, haut(son("verrou_metal"), 250), CRASH - 0.017, 0.2, 0.75, -4, fi=0.0005, fo=0.15)
    poser(fx, haut(lire(f"{S}/en_ep61_blowout/shatter_shot.wav"), 400), CRASH, 0, NOIR0 - CRASH, -9, fi=0.0005, fo=0.04)
    poser(fx, lire(f"{S}/en_ep65_dadsays/klaxon.wav"), CRASH + 0.35, 0, None, -7, fi=0.005, fo=0.05)          # klaxon d'en face, long
    poser(fx, lire(f"{S}/en_ep65_dadsays/klaxon.wav"), CRASH + 0.95, 0, NOIR0 - CRASH - 0.95 - 0.1, -5, fi=0.005, fo=0.03)
    poser(fx, lire(f"{S}/en_ep61_blowout/impact_blow.wav"), NOIR0 - 0.12 - 0.119, 0, None, -2, fi=0.0005, fo=0.1)   # second impact, puis noir
    poser(fx, haut(son("verrou_metal"), 250), NOIR0 - 0.12 - 0.017, 0.2, 0.75, -3, fi=0.0005, fo=0.1)
    # net 1 : le choc, la voiture part dans la file d'en face
    poser(fx, haut(son("verrou_metal"), 250), PIC - 0.025 + 0.008, 0.2, 0.75, -1, fi=0.0005, fo=0.15)
    poser(fx, son("interrupteur_tap"), PIC - 0.001, 0, 0.3, -2, fi=0.0003, fo=0.06)
    poser(fx, lire(f"{S}/en_ep61_blowout/impact_blow.wav"), PIC - 0.119, 0, None, -13, fi=0.0005, fo=0.12)
    # net 2 : le gant glisse pendant que le volant se redresse, puis le clic quand les roues sont droites
    poser(fx, haut(lire(f"{S}/en_ep62_radiatorcap/cloth_slide.wav"), 250), KEEP + 0.05, 0.0, 0.9, 0, fi=0.02, fo=0.25)
    poser(fx, son("interrupteur_tap"), TAP - 0.001, 0, 0.4, 4, fi=0.0003, fo=0.08)
    # net 3 : le résultat
    poser(fx, bande(lire(f"{S}/en_ep61_blowout/impact_blow.wav"), None, 900), RES - 0.119, 0, None, -15, fi=0.0005, fo=0.15)
    poser(fx, haut(son("verrou_metal"), 500), RES - 0.025 + 0.008, 0.2, 0.7, 2, fi=0.0005, fo=0.15)
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -34
    env = courbe([(0, -80), (0.5, -80), (1.8, MB), (NOIR0 - 0.05, MB), (NOIR0 + 0.03, -70), (NOIR1, -70), (NOIR1 + 0.8, MB), (PIC - 1.0, MB), (PIC - 0.1, MB - 2), (PIC + 0.05, -60), (APRES + 0.2, -60),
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
    for nom, a0, a1 in [("choc 0 s", CRASH, CRASH + 0.2), ("pic", PIC, PIC + 0.2), ("tap", TAP, TAP + 0.15), ("gant", KEEP + 0.1, KEEP + 0.8), ("résultat", RES, RES + 0.25),
                        ("route 0,5-3 s", 0.5, 3.0), ("route coupe", COUPE + 0.5, PIC - 0.5)]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
