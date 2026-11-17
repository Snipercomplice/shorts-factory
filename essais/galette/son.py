#!/usr/bin/env python3
"""Bande-son du Reel « la galette a une limite » (film.html, en_ep70_spare). Instants = timeline.json exportée par la scène.
Règle son de h (17/11 12:16) : une AMBIANCE de fond qui sublime + des sons NETS sur 3 moments clés, jamais un bruitage par geste.
  - ambiance : roulement de pneu sur autoroute, de dehors (Mixkit « camion_roule » ouvert jusqu'à 2,5 kHz + « road_traffic »
    très bas) ; étouffé dans l'habitacle (plan du compteur), presque rien dans l'atelier et sur la page du manuel ;
    le grondement monte avec la vibration (plan D2) puis retombe quand l'aiguille passe sous 50 ; « Vastness » ≈ −20 dB sous la voix ;
  - net 1 (0,25 s, avant la voix) : le joint de dilatation sous la galette (coup sourd + claquement métallique) ;
  - net 2 (« fail ») : coup dur dans la roue (bois + verrou métallique), au sommet de la vibration ;
  - net 3 (la vraie roue reprend sa place) : verrou métallique + clic, puis la route redevient lisse.
Enregistrements (Mixkit Sound Effects Free License, sans crédit) : /mnt/project-files/son/en_ep67_epbbrake/, en_ep61_blowout/, essence/musique/.
  python3 essais/galette/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.6           # film.html : VD
VOIX_DB = -15
P67, P61 = f"{S}/en_ep67_epbbrake", f"{S}/en_ep61_blowout"
haut = lambda x, f=300: bande(x, f, None)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    brut = lire(f"{P67}/camion_roule.wav")
    dehors = bande(brut, 50, 2500); dehors = boucle(dehors, 0.5, 9.5, N, xf=0.5); dehors /= rms(dehors)
    dedans = bande(brut, 40, 520); dedans = boucle(dedans, 0.5, 9.5, N, xf=0.5); dedans /= rms(dedans)
    trafic = bande(lire(f"{P61}/road_traffic.wav"), 80, 4000); trafic = boucle(trafic, 2, 40, N, xf=1.0); trafic /= rms(trafic)
    R0 = VOIX_DB - 20
    g_out = courbe([(0, -80), (e("go"), -80), (e("go") + 1.6, R0 + 1), (e("B") - 0.02, R0 + 1), (e("B") + 0.02, -80), (e("D2") - 0.02, -80), (e("D2") + 0.05, R0), (e("fail"), R0 + 5),
                    (e("E"), R0 + 3), (e("under1"), R0 - 2), (DUR, R0 - 2)], T)
    g_in = courbe([(0, -80), (e("B") - 0.02, -80), (e("B") + 0.02, R0 + 1), (e("C") - 0.02, R0 + 1), (e("C") + 0.05, -80), (DUR, -80)], T)
    g_tr = courbe([(0, R0 - 3), (e("go"), R0 - 3), (e("go") + 1.5, R0 - 10), (e("B") - 0.02, R0 - 10), (e("B") + 0.02, -80), (e("D2") - 0.02, -80), (e("D2") + 0.05, R0 - 10), (DUR, R0 - 12)], T)
    amb += dehors * g_out[:, None] + dedans * g_in[:, None] + trafic * g_tr[:, None]
    # net 1 : les feux de détresse (relais) dès 0,08 s, voiture arrêtée ; ils se taisent au départ
    k = 0; tk = e("haz")
    while tk < e("go") + 0.3:
        poser(fx, haut(lire(f"{P61}/click_check.wav"), 700), tk - 0.072, 0.03, None, -1 if k == 0 else -9, fi=0.0003, fo=0.04)
        if tk + 0.38 < e("go") + 0.3: poser(fx, haut(lire(f"{P61}/click_check.wav"), 400), tk + 0.38 - 0.102, 0, None, -15, fi=0.0003, fo=0.04)
        tk += 0.75; k += 1
    # le joint de dilatation, une fois lancé (discret)
    poser(fx, haut(lire(f"{P67}/interrupteur_tap.wav"), 1200), e("joint") - 0.002, 0, 0.25, -10, fi=0.0003, fo=0.05)
    poser(fx, lire(f"{P61}/impact_blow.wav"), e("joint") - 0.034, 0.15, None, -16, fi=0.0005, fo=0.12)
    poser(fx, haut(lire(f"{P67}/verrou_metal.wav"), 900), e("joint") - 0.025, 0.2, 0.6, -10, fi=0.0005, fo=0.15)
    poser(fx, haut(lire(f"{P67}/verrou_metal.wav"), 900), e("joint") + 0.11 - 0.025, 0.2, 0.6, -16, fi=0.0005, fo=0.15)   # la roue arrière du joint
    # net 2 : le pneu lâche (éclatement + jante sur le bitume)
    poser(fx, haut(lire(f"{P61}/hard_pop.wav"), 300), e("fail") - 0.006, 0, 0.8, 1, fi=0.0003, fo=0.3)
    poser(fx, bande(lire(f"{P61}/explosion_hit.wav"), None, 1500), e("fail") - 0.412, 0.3, 1.6, -10, fi=0.002, fo=0.6)
    poser(fx, haut(lire(f"{P61}/shatter_shot.wav"), 2500), e("fail") + 0.02, 0, 0.9, -12, fi=0.002, fo=0.5)   # crissement métallique des étincelles
    poser(fx, haut(lire(f"{P67}/interrupteur_tap.wav"), 1200), e("fail") - 0.002, 0, 0.25, 2, fi=0.0003, fo=0.05)
    poser(fx, haut(lire(f"{P61}/wood_hit.wav"), 500), e("fail") - 0.017, 0.04, None, 0, fi=0.0005, fo=0.1)
    poser(fx, haut(lire(f"{P67}/verrou_metal.wav"), 700), e("fail") - 0.025, 0.2, 0.7, -1, fi=0.0005, fo=0.2)
    poser(fx, lire(f"{P61}/impact_blow.wav"), e("fail") - 0.034, 0.15, None, -8, fi=0.0005, fo=0.12)
    # net 3 : la vraie roue en place
    poser(fx, haut(lire(f"{P67}/verrou_metal.wav"), 500), e("swap") + 0.25 - 0.025, 0.2, 0.8, 2, fi=0.0005, fo=0.2)
    poser(fx, haut(lire(f"{P67}/interrupteur_tap.wav"), 1000), e("swap") + 0.25 - 0.002, 0, 0.25, -2, fi=0.0003, fo=0.05)
    # musique
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -37
    env = courbe([(0, -80), (0.6, -80), (2.0, MB), (e("D2") - 0.1, MB), (e("fail") - 0.1, MB - 4), (e("fail") + 0.1, -60), (e("under0"), -60),
                  (e("under1"), MB), (e("carton") - 0.2, MB), (e("carton") + 0.6, MB + 3), (DUR - 0.5, MB + 3), (DUR, -55)], T)[:, None]
    musq = m * env
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB / voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("joint", e("joint"), e("joint") + 0.2), ("fail", e("fail"), e("fail") + 0.2), ("swap", e("swap") + 0.25, e("swap") + 0.4),
                        ("route plan A", 1.0, 4.0), ("habitacle", e("B"), e("C"))]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


def st(x): return np.stack([x, x], 1)


if __name__ == "__main__":
    main()
