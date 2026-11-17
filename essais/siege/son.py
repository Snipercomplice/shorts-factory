#!/usr/bin/env python3
"""Bande-son du Reel « le siège couché » (film.html, en_ep69_reclined). Instants = timeline.json exportée par la scène.
Règle son de h (17/11 12:16) : une AMBIANCE de fond qui sublime + des sons NETS sur 3 moments clés, jamais un bruitage par geste.
  - ambiance : roulement d'habitacle de nuit (Mixkit 1621 « camion_roule », passe-bas 520 Hz) ; « Vastness » ≈ −20 dB sous la voix ;
  - net 1 (0,10 → 0,40 s, avant la voix) : le dossier lâche (clic du mécanisme) puis bute (verrou métallique + coup sourd) ;
  - net 2 (le choc, dans le trou de voix après « But in a crash, ») : coup sourd + verre ; le roulement et la musique se coupent,
    presque le silence pendant la radio ;
  - net 3 (le dossier remonte) : clic du levier, verrou en butée ; la sangle se pose (coup mat) ; puis la route revient, calme.
Enregistrements (Mixkit Sound Effects Free License, sans crédit) : /mnt/project-files/son/en_ep67_epbbrake/, en_ep61_blowout/,
essence/musique/ (déjà documentés dans episodes/<id>/sons.json de ces épisodes).
  python3 essais/siege/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.78          # film.html : VD
VOIX_DB = -15
P67, P61 = f"{S}/en_ep67_epbbrake", f"{S}/en_ep61_blowout"
haut = lambda x, f=300: bande(x, f, None)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    # ambiance : la route, coupée au choc, très basse pendant la radio et le manuel, revient pour la fin
    rl = bande(lire(f"{P67}/camion_roule.wav"), 40, 520); rl = boucle(rl, 0.5, 9.5, N, xf=0.5); rl /= rms(rl)
    R0 = VOIX_DB - 20
    g_rl = courbe([(0, R0), (e("impact") - 0.02, R0), (e("impact") + 0.05, -80), (e("D") - 0.3, -80), (e("D") + 0.4, R0 - 9),
                   (e("E") - 0.1, R0 - 9), (e("E") + 0.5, R0 - 1), (DUR, R0 - 1)], T)
    amb += rl * g_rl[:, None] * ss(0, 0.02, T)[:, None]
    # net 1 : le dossier lâche puis bute
    poser(fx, lire(f"{P67}/interrupteur_tap.wav"), e("drop") - 0.002, 0, 0.3, -6, fi=0.0003, fo=0.06)
    poser(fx, haut(lire(f"{P67}/verrou_metal.wav"), 700), e("stop") - 0.225, 0.0, 0.8, 3, fi=0.0005, fo=0.2)
    poser(fx, bande(lire(f"{P61}/door_slam.wav"), None, 1400), e("stop") - 0.156, 0, None, -27, fi=0.0005, fo=0.15)
    poser(fx, haut(lire(f"{P67}/interrupteur_tap.wav"), 1200), e("stop") - 0.002, 0, 0.25, 4, fi=0.0003, fo=0.05)   # éclat net de la butée (téléphone)
    # net 2 : le choc
    poser(fx, lire(f"{P61}/impact_blow.wav"), e("impact") - 0.184, 0, None, -4, fi=0.0005, fo=0.12)
    poser(fx, haut(lire(f"{P61}/shatter_shot.wav"), 900), e("impact") - 0.007, 0, 1.6, -1, fi=0.0003, fo=0.6)
    poser(fx, haut(lire(f"{P67}/verrou_metal.wav"), 900), e("impact") - 0.225, 0, 0.7, 0, fi=0.0005, fo=0.2)
    poser(fx, bande(lire(f"{P61}/door_slam.wav"), None, 900), e("impact") - 0.156, 0, None, -4, fi=0.0005, fo=0.15)
    # net 3 : le dossier remonte et verrouille ; la sangle se pose
    poser(fx, haut(lire(f"{P67}/interrupteur_tap.wav"), 900), e("pull") - 0.002, 0, 0.3, 0, fi=0.0003, fo=0.06)
    poser(fx, haut(lire(f"{P67}/verrou_metal.wav"), 600), e("up") - 0.225, 0.0, 0.8, 4, fi=0.0005, fo=0.2)
    poser(fx, haut(lire(f"{P67}/interrupteur_tap.wav"), 1000), e("up") - 0.002, 0, 0.25, 0, fi=0.0003, fo=0.05)
    poser(fx, bande(lire(f"{P61}/wood_hit.wav"), None, 2500), e("land") - 0.057, 0, None, -12, fi=0.0005, fo=0.1)
    # musique : Vastness en fond ; coupée au choc, revient au manuel, plus présente au carton
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -37
    env = courbe([(0, -80), (0.6, -80), (2.0, MB), (e("flare"), MB), (e("impact") - 0.02, MB + 1), (e("impact") + 0.04, -70), (e("D") - 0.2, -70),
                  (e("D") + 1.0, MB - 1), (e("carton") - 0.2, MB), (e("carton") + 0.6, MB + 3), (DUR - 0.5, MB + 3), (DUR, -55)], T)[:, None]
    musq = m * env
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB / voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("dossier butée", e("stop"), e("stop") + 0.2), ("choc", e("impact"), e("impact") + 0.2), ("verrou relevé", e("up"), e("up") + 0.15),
                        ("route plan A", 1.0, 4.0), ("radio", e("X"), e("D"))]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


def st(x): return np.stack([x, x], 1)


if __name__ == "__main__":
    main()
