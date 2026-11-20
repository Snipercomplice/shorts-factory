#!/usr/bin/env python3
"""Bande-son du Reel « jauge d'huile lue trop tôt » (film.html, en_ep86_dipstick). Instants = timeline.json exportée par la
scène (node tools/rendu_html.mjs essais/jauge/film.html x.mp4 --timeline essais/jauge/timeline.json).
Règle son de h (17/11) : une AMBIANCE de nuit qui porte le film + des sons NETS sur 3 moments seulement :
  - ambiance : garage la nuit, vent lointain (Mixkit 1175) très bas ; « Vastness » (Mixkit 292) ≈ −20 dB sous la voix ;
  - net 1 (`drop0`, 0,44 s) : la goutte d'huile qui tombe de la jauge : attaque d'une éclaboussure (Mixkit 1311), coupée court,
    filtrée au-dessus de 700 Hz (une goutte, pas une vague) ;
  - net 2 (`pour` → `lift`) : le quart versé : glouglou (Mixkit 1321) + filet (Mixkit 1323) ;
  - net 3 (`G` → `off`) : le moteur tourne puis se coupe (Mixkit 1553), la musique se retire juste avant (creux) ;
  - à peine audibles : tic du chrono pendant les 5 min (Mixkit 1059), chiffon (Mixkit 1898), clic de la jauge replongée (2857).
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
  python3 essais/jauge/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
def st(x): return np.stack([x, x], 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    # ---- ambiance
    vent = bande(lire(f"{S}/demarrage/src/1175.wav"), 60, 600); vent = boucle(vent, 0.5, 12.5, N, xf=0.8); vent /= rms(vent)
    amb += vent * db(VOIX_DB - 26) * ss(0, 0.05, T)[:, None]
    # ---- net 1 : la goutte (attaque de 1311 à 0,33 s)
    spl = bande(lire(f"{S}/en_ep62_radiatorcap/water_splash.wav"), 700, 9000)
    poser(fx, spl, e("drop0") - 0.006, 0.372, 0.62, -3, fi=0.0004, fo=0.12)   # pic de 1311 à 0,378 s sur l'image
    # même goutte, plus bas, au raccord A→B (goutte qui tombe du bec)
    poser(fx, spl, e("B") + 0.25, 0.30, 0.55, -10, fi=0.001, fo=0.1)
    # ---- net 2 : le quart versé
    glou = bande(lire(f"{S}/en_ep62_radiatorcap/deep_bubbles.wav"), 120, 6000)
    poser(fx, glou, e("pour") + 0.1, 0.0, min(1.5, e("lift") - e("pour") + 0.1), -9, fi=0.02, fo=0.3)
    filet = bande(lire(f"{S}/en_ep72_sinking/eau_qui_coule.wav"), 300, 8000)
    poser(fx, filet, e("pour") - 0.1, 0.6, 0.6 + (e("lift") - e("pour") + 0.1), -12, fi=0.08, fo=0.25)
    # ---- dans le moteur : l'huile qui redescend (filet très bas)
    poser(amb, filet, e("flow") - 0.3, 3.0, 3.0 + 3.0, -26, fi=0.4, fo=0.8)
    # ---- net 3 : le moteur tourne puis se coupe
    hum = bande(lire(f"{S}/en_ep64_oilquiz/moteur_hum.wav"), 40, 6000); hum /= rms(hum)
    g_hum = db(VOIX_DB - 13) * ss(e("G") - 0.05, e("G") + 0.1, T) * (1 - ss(e("off"), e("off") + 0.7, T))
    fx += boucle(hum, 6.0, 12.0, N, xf=0.3) * g_hum[:, None]
    # ---- presque inaudibles : chrono, chiffon, clic de la jauge
    tic = bande(lire(f"{S}/en_ep62_radiatorcap/clock_tick.wav"), 800, None)
    for k in range(4):
        poser(fx, tic, e("wait0") + 0.04 + k * 0.25, 0.08, 0.2, -16, fi=0.001, fo=0.04)
    poser(fx, lire(f"{S}/en_ep62_radiatorcap/cloth_slide.wav"), e("wipe") - 0.35, 0.9, 1.7, -14, fi=0.05, fo=0.1)
    poser(fx, bande(lire(f"{S}/essence/src/2857.wav"), 400, None), e("dip") + 0.15, 0.0, 0.3, -14, fi=0.001, fo=0.05)
    # ---- musique : Vastness en fond, se retire pendant le moteur (creux), revient au carton
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 19
    env = courbe([(0, -80), (0.1, -80), (1.0, MB), (e("G") - 0.3, MB), (e("G"), MB - 7), (e("off") + 0.6, MB - 7), (e("wait0"), MB),
                  (e("carton"), MB), (e("carton") + 0.5, MB + 1), (DUR - 0.4, MB + 1), (DUR, -60)], T)[:, None]
    musq = m * env
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("goutte", e("drop0"), e("drop0") + 0.15), ("versé", e("pour"), e("lift")), ("moteur", e("G"), e("off")), ("coupe", e("C") + 1, e("F"))]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
