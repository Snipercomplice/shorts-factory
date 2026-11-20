#!/usr/bin/env python3
"""Bande-son du Reel « le flocon à 4 °C » (film.html, en_ep89_snowflake). Instants = timeline.json exportée par la scène
(node tools/rendu_html.mjs essais/flocon/film.html x.mp4 --timeline essais/flocon/timeline.json).
Même règle que la buée (h 17/11) : une AMBIANCE de nuit qui porte le film + des sons NETS sur 3 moments :
  - ambiance : roulement d'habitacle (Mixkit 1627, camion sur autoroute filtré 40-1 400 Hz), qui baisse quand on lève le pied ;
    vent d'hiver (1175) très bas, plus présent dans la coupe ; « Vastness » (292) ≈ −20 dB ;
  - net 1 (`beep`, 0,03 s, avant le premier mot) : le bip unique de l'alerte de température (bip réel, cle_relais) ;
  - net 2 (`frost0` → `frost1`) : le givre qui prend sur le tablier (crissement de neige 539, bande haute), la musique se retire ;
  - net 3 (`joint`) : les deux essieux qui passent le joint du pont (choc de bois 2182 grave + verrou 2857), sans coup de frein ;
  - à peine audibles : bip rappelé sur le plan du manuel, souffle du passage dans la coupe.
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
  python3 essais/flocon/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    # ---- ambiance : roulement dans l'habitacle (absent de la coupe, baisse quand on lève le pied), vent d'hiver
    roul = bande(lire(f"{S}/neige_toit/camion_autoroute.wav"), 40, 1400); roul = boucle(roul, 2.0, 15.0, N, xf=0.8); roul /= rms(roul)
    g_roul = courbe([(0, -17), (e("C") - 0.3, -17), (e("C") + 0.2, -40), (e("F") - 0.1, -40), (e("F") + 0.3, -20), (e("G"), -17), (e("slow0"), -17),
                     (e("slow1"), -22), (e("H") + 0.5, -23), (DUR, -26)], T)
    amb += roul * (g_roul * db(VOIX_DB))[:, None]
    vent = bande(lire(f"{S}/demarrage/src/1175.wav"), 60, 900); vent = boucle(vent, 0.5, 12.5, N, xf=0.8); vent /= rms(vent)
    g_vent = courbe([(0, -30), (e("C") - 0.2, -30), (e("C") + 0.4, -19), (e("air"), -19), (e("air") + 0.6, -15), (e("F") - 0.2, -17), (e("F") + 0.2, -30), (DUR, -30)], T)
    amb += vent * (g_vent * db(VOIX_DB))[:, None]
    # ---- net 1 : le bip de l'alerte, une seule fois (notice Mazda : « a beep sound is heard once »)
    bip = bande(lire(f"{S}/cle_relais/bip.wav"), 500, None); bl = min(0.3, len(bip) / SR)
    poser(fx, bip, max(0.0, e("beep") - 0.03), 0.1, 0.34, -6, fi=0.002, fo=0.09)
    poser(fx, bip, e("F") + 0.25, 0.1, 0.34, -17, fi=0.002, fo=0.06)
    # ---- passage dans la coupe et retour : souffle discret
    air = bande(lire(f"{S}/en_ep62_radiatorcap/air_whooshes.wav"), 200, 5000)
    poser(fx, air, e("C") - 0.4, 0.0, 0.9, -15, fi=0.05, fo=0.25)
    poser(fx, air, e("G") - 0.25, 0.0, 0.7, -22, fi=0.05, fo=0.25)
    # ---- net 2 : le givre prend sur le tablier
    crisse = bande(lire(f"{S}/neige_toit/neige_pas.wav"), 1200, 11000)
    df = e("frost1") - e("frost0")
    poser(fx, crisse, e("frost0"), 0.4, 0.4 + df + 0.25, 3, fi=0.08, fo=0.3)
    poser(fx, crisse, e("thermo") + 0.35, 2.2, 2.75, -15, fi=0.03, fo=0.2)
    # ---- net 3 : le joint du pont, essieu avant puis arrière
    grave = bande(lire(f"{S}/neige_toit/choc_bois.wav"), 30, 300); tap = bande(lire(f"{S}/en_ep62_radiatorcap/gear_lock_tap.wav"), 150, 5000)
    for k, g in ((0.0, 4), (0.16, 1)):
        poser(fx, grave, e("joint") + k, 0.05, 0.4, g, fi=0.001, fo=0.12)
        poser(fx, tap, e("joint") + k, 0.088, 0.38, g - 2, fi=0.001, fo=0.1)
    # ---- musique : Vastness en fond, se retire pendant que le givre prend (creux), revient au carton
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 19
    env = courbe([(0, -80), (0.1, -80), (1.0, MB), (e("frost0") - 0.4, MB), (e("frost0"), MB - 7), (e("frost1"), MB - 7), (e("F") + 0.6, MB),
                  (e("carton"), MB), (e("carton") + 0.5, MB + 1), (DUR - 0.4, MB + 1), (DUR, -60)], T)[:, None]
    musq = m * env
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("bip", e("beep"), e("beep") + 0.25), ("givre", e("frost0"), e("frost1")), ("joint", e("joint"), e("joint") + 0.35), ("coupe", e("C") + 1, e("D")), ("habitacle", 3.0, 7.0)]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
