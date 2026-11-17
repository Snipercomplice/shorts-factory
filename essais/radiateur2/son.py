#!/usr/bin/env python3
"""Bande-son du Reel « le second radiateur » (film.html, en_ep71_heater). Instants = timeline.json exportée par la scène.
Règle son de h (17/11 12:16) : une AMBIANCE de fond qui sublime + des sons NETS sur 2-3 moments clés, jamais un bruitage par geste.
  - ambiance : roulement d'habitacle d'autoroute de nuit (Mixkit 1621 « camion_roule », passe-bas 520 Hz) ; « Vastness » ≈ −20 dB
    sous la voix ; le souffle de la clim (Mixkit 1833, très bas, passe-bas) de l'appui sur A/C au geste ;
  - net 1 (0,03 s, avant la voix) : carillon d'alerte (Mixkit 1006 « Sound alert in hall », 1er coup seul, 565 Hz) ;
  - net 2 (la révélation, « It's your heater ») : la route se retire, un souffle inversé (Mixkit 1490 retourné) monte jusqu'à « It's », la musique s'ouvre ;
  - net 3 (le résultat) : clic du bouton en butée sur le rouge, puis la ventilation part au maximum (souffle Mixkit 1833 + attaque
    Mixkit 1490 « fast whoosh ») ; la route revient, plus calme quand l'aiguille est sortie du rouge.
Enregistrements (Mixkit Sound Effects Free License, sans crédit) : /mnt/project-files/son/en_ep71_heater/ (1006),
son/clim/src/1833.wav, son/en_ep67_epbbrake/ (1621, 2585), son/en_ep61_blowout/fast_whoosh (1490), essence/musique/292.mp3.
  python3 essais/radiateur2/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.0
VOIX_DB = -15
P67, P61, P71 = f"{S}/en_ep67_epbbrake", f"{S}/en_ep61_blowout", f"{S}/en_ep71_heater"
haut = lambda x, f=300: bande(x, f, None)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    # ambiance : la route de nuit, constante ; un peu plus basse dans la coupe moteur, plus calme à la fin
    rl = bande(lire(f"{P67}/camion_roule.wav"), 40, 520); rl = boucle(rl, 0.5, 9.5, N, xf=0.5); rl /= rms(rl)
    R0 = VOIX_DB - 20
    g_rl = courbe([(0, R0), (e("C") - 0.2, R0), (e("C") + 0.3, R0 - 5), (e("E") - 0.2, R0 - 5), (e("E") + 0.3, R0), (e("exit"), R0), (e("settle") + 0.5, R0 - 4), (DUR, R0 - 4)], T)
    amb += rl * g_rl[:, None] * ss(0, 0.02, T)[:, None]
    # souffle de la clim : bas, sourd (passe-bas), de l'appui sur A/C jusqu'au geste
    fan = lire(f"{S}/clim/src/1833.wav"); fan_st = boucle(fan, 4.0, 18.0, N, xf=0.6); fan_st /= rms(fan_st)
    g_cold = courbe([(0, -80), (e("ac"), -80), (e("ac") + 0.6, R0 - 6), (e("C") - 0.1, R0 - 6), (e("C") + 0.3, -80), (e("E") - 0.1, -80), (e("E") + 0.2, R0 - 8), (e("hotTurn") + 0.5, R0 - 10), (e("fan"), -80), (DUR, -80)], T)
    amb += bande(fan_st, 60, 1800) * g_cold[:, None]
    # net 1 : le carillon d'alerte (premier coup seul, 0,62 s)
    poser(fx, lire(f"{P71}/1006.wav"), e("ding"), 0.0, 0.40, -4, fi=0.002, fo=0.10)   # coupé avant « Your engine's » (0,38 s)
    # net 3 : clic du bouton en butée, puis la ventilation au maximum (attaque + souffle soutenu)
    clic_t = e("hotTurn") + 1.23   # butée du bouton sur le rouge (film : T.hotTurn[1] = 22,18), dans le trou de voix après « up, »
    poser(fx, haut(lire(f"{P67}/interrupteur_tap.wav"), 900), clic_t - 0.002, 0, 0.3, 12, fi=0.0003, fo=0.06)
    poser(fx, haut(lire(f"{S}/en_ep64_oilquiz/gear_lock_tap.wav"), 1500), clic_t - 0.022, 0, 0.35, 2, fi=0.0003, fo=0.08)   # cran métallique (Mixkit 2857), l'éclat 1-5 kHz
    for k, tc in enumerate((e("fan") + 0.17, e("fanMax"))):   # deux crans du bouton de ventilation
        poser(fx, haut(lire(f"{P67}/interrupteur_tap.wav"), 1100), tc - 0.002, 0, 0.3, 2 + 3 * k, fi=0.0003, fo=0.06)
    poser(fx, haut(lire(f"{P61}/fast_whoosh.wav"), 500), e("fanMax") - 0.08, 0, None, -3, fi=0.002, fo=0.3)
    g_hot = courbe([(0, -80), (e("fan") + 0.1, -80), (e("fanMax") + 0.05, R0 + 11), (23.35, R0 - 2), (24.1, R0 - 3), (e("carton") + 0.4, R0 + 5), (DUR - 0.4, R0 + 3), (DUR, -60)], T)
    fx += bande(fan_st, 150, 6000) * g_hot[:, None]
    # pic (« It's your heater », 19,56 s) : la route se retire dans le trou de voix 18,98-19,53, un souffle inversé monte et se
    # termine sur « It's » ; la musique s'ouvre juste après (h 17/11 20:11 : le pic doit donner envie de partager)
    wh = haut(lire(f"{P61}/fast_whoosh.wav"), 300)[::-1].copy(); fin = e("heater") - 0.06
    poser(fx, wh, fin - len(wh) / SR, 0, None, -9, fi=0.05, fo=0.01)
    amb *= db(courbe([(0, 0), (18.85, 0), (19.35, -7), (e("heater") + 0.15, -7), (e("heater") + 0.9, 0), (DUR, 0)], T))[:, None]
    # musique : Vastness en fond ; s'ouvre à la révélation et au carton
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -37
    env = courbe([(0, -80), (0.7, -80), (2.2, MB), (e("C"), MB), (e("D"), MB - 1), (e("heater") - 0.3, MB - 1), (e("heater") + 0.4, MB + 4), (e("E"), MB),
                  (e("carton") - 0.2, MB), (e("carton") + 0.6, MB + 3), (DUR - 0.5, MB + 3), (DUR, -55)], T)[:, None]
    musq = m * env
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB / voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("carillon", e("ding"), e("ding") + 0.4), ("clic butée", clic_t, clic_t + 0.1), ("ventilation", e("fan"), e("fan") + 0.6),
                        ("route plan A", 1.0, 4.0), ("coupe moteur", e("C"), e("E"))]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


def st(x): return np.stack([x, x], 1)


if __name__ == "__main__":
    main()
