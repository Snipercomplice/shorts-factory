#!/usr/bin/env python3
"""Bande-son du Reel « le compteur qui ment » (film.html, en_ep92_odometer). Instants = timeline.json exportée par la scène
(node tools/rendu_html.mjs essais/compteur_ment/film.html x.mp4 --timeline essais/compteur_ment/timeline.json).
Règle de mix (h 17/11) : une AMBIANCE qui porte le film + des sons NETS sur 3 moments :
  - ambiance : le parc la nuit (ville, Mixkit, banque en_ep73), bourdon électrique très bas dans l'habitacle ; « Vastness » ≈ −19 dB ;
  - net 1 (`press`, 0,10 s) : le doigt sur la tige du combiné (clic) et le bip de l'afficheur ;
  - net 2 (`B`, « It can. ») : coup sourd + grésillement, puis le rembobinage pendant que les chiffres redescendent, verrou à l'arrivée ;
  - net 3 (`hot`, « one forty-eight ») : verrou + coup sourd sur le kilométrage souligné ;
  - à peine audibles : deux coups d'ongle sur la vitre, la pluie de tics du mur d'afficheurs, la lisse de la barrière, les clics
    des voitures qui s'allument, le loquet de la portière, la page du carnet, les tics de la fin.
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
  python3 essais/compteur_ment/son.py sortie.wav"""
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
    B, C, U, D, E, F, G = e("B"), e("C"), e("U"), e("D"), e("E"), e("F"), e("G")
    # ---- ambiance : le parc la nuit ; elle se retire dans les gros plans (afficheur, mur, rouleaux, preuve)
    ville = boucle(bande(lire(f"{S}/en_ep73_skimmer/ville_nuit.wav"), 60, 5000), 1.0, 28.0, N, xf=1.0); ville /= rms(ville)
    g_v = courbe([(0, -30), (e("wide"), -30), (e("wide") + 0.5, -25), (e("push"), -25), (e("push") + 0.6, -32), (B, -36), (C, -44), (U - 0.15, -44), (U + 0.2, -23),
                  (D - 0.1, -23), (D + 0.2, -44), (E - 0.05, -44), (E + 0.4, -27), (F - 0.1, -27), (F + 0.2, -40), (G, -40), (G + 0.4, -28), (DUR, -28)], T)
    amb += ville * (g_v * db(VOIX_DB))[:, None]
    bourdon = boucle(bande(lire(f"{S}/en_ep73_skimmer/bourdon_electrique.wav"), 80, 2500), 1.0, 15.0, N, xf=0.8); bourdon /= rms(bourdon)
    g_b = courbe([(0, -40), (B, -38), (C, -33), (U - 0.15, -33), (U + 0.2, -70), (D - 0.1, -70), (D + 0.2, -36), (E - 0.1, -36), (E + 0.2, -70), (F - 0.1, -70), (F + 0.2, -38), (DUR, -38)], T)
    amb += bourdon * (g_b * db(VOIX_DB))[:, None]
    clic = lire(f"{S}/en_ep61_blowout/click_check.wav"); case = lire(f"{S}/en_ep64_oilquiz/clic_case.wav")
    tic = lire(f"{S}/en_ep61_blowout/perc_tick.wav")[int(0.74 * SR):int(0.95 * SR)]
    bip = lire(f"{S}/en_ep73_skimmer/bip_interface.wav")
    grave = bande(lire(f"{S}/en_ep61_blowout/door_slam.wav"), 35, 420)
    verrou = lire(f"{S}/en_ep62_radiatorcap/gear_lock.wav"); tap = lire(f"{S}/en_ep62_radiatorcap/gear_lock_tap.wav")
    air = bande(lire(f"{S}/en_ep62_radiatorcap/air_whooshes.wav"), 200, 5000)
    wh = bande(lire(f"{S}/en_ep73_skimmer/whoosh_rapide.wav"), 300, 6000)
    # ---- net 1 : la tige du combiné, le bip de l'afficheur
    poser(fx, clic, e("press") - 0.005, 0.095, 0.25, -6, fi=0.001, fo=0.06)
    poser(fx, tap, e("press") - 0.005, 0.088, 0.3, -10, fi=0.001, fo=0.1)
    poser(fx, bip, e("press") + 0.06, 0.0, 0.5, -13, fi=0.002, fo=0.2)
    # ---- deux coups d'ongle sur la vitre ; le très gros plan
    verre = lire(f"{S}/en_ep72_sinking/verre_metal.wav")
    for i in range(2): poser(fx, verre, e(f"tap{i}") - 0.01, 0.035, 0.3, -17 - i, fi=0.001, fo=0.12, vitesse=1.25)
    poser(fx, air, e("zoom") - 0.1, 0.0, 0.8, -21, fi=0.08, fo=0.3)
    # ---- net 2 : « It can. » : coup sourd, grésillement ; le rembobinage ; le verrou à l'arrivée
    poser(fx, grave, B - 0.01, 0.125, 0.7, -5, fi=0.001, fo=0.35)
    poser(fx, bande(lire(f"{S}/en_ep73_skimmer/glitch_electrique.wav"), 300, 9000), B, 0.0, 0.6, -13, fi=0.001, fo=0.25)
    r0, r1 = e("roll0"), e("roll1"); up1 = e("up1")
    for j in range(9): u = j / 8; poser(fx, tic, B + 0.03 + (up1 - B - 0.03) * u ** 0.7, 0.0, 0.2, -18 + 3 * u, fi=0.001, fo=0.05, vitesse=0.9 + 0.6 * u)   # les chiffres montent
    poser(fx, tap, up1 - 0.005, 0.088, 0.3, -9, fi=0.001, fo=0.1); poser(fx, bip, up1 + 0.02, 0.0, 0.5, -15, fi=0.002, fo=0.2, vitesse=0.8)
    poser(fx, bande(lire(f"{S}/en_ep73_skimmer/rembobinage.wav"), 250, 8000), r0 - 0.05, 1.0, 1.0 + (r1 - r0) + 0.1, -12, fi=0.04, fo=0.08)
    n = 14
    for j in range(n): u = j / (n - 1); poser(fx, tic, r0 + (r1 - r0) * (1 - (1 - u) ** 1.6), 0.0, 0.2, -20 + 3 * u, fi=0.001, fo=0.06, vitesse=1.3 - 0.4 * u)
    poser(fx, verrou, r1 - 0.005, 0.215, 0.8, -7, fi=0.001, fo=0.3)
    # ---- le mur d'afficheurs : la caméra recule, une pluie de tics
    poser(fx, wh, C - 0.25, 0.55, 1.3, -16, fi=0.05, fo=0.25)
    rng = np.random.default_rng(7)
    for j in range(46): poser(fx, tic, C + 0.45 + 2.5 * (j / 46) ** 0.85 + 0.03 * rng.random(), 0.0, 0.2, -24 - 2 * rng.random(), fi=0.001, fo=0.07, vitesse=0.9 + 0.5 * rng.random())
    # ---- le parc : la lisse de la barrière se baisse ; trois voitures, puis deux
    poser(fx, air, U - 0.2, 0.0, 0.9, -17, fi=0.05, fo=0.3)
    poser(fx, lire(f"{S}/en_ep73_skimmer/plastique_coup.wav"), e("boom") - 0.02, 0.12, 0.6, -14, fi=0.001, fo=0.2); poser(fx, grave, e("boom") - 0.02, 0.125, 0.5, -14, fi=0.001, fo=0.25)
    for j in range(3): poser(fx, clic, e("f30") + 0.09 * j, 0.095, 0.2, -13, fi=0.001, fo=0.05, vitesse=1.0 + 0.07 * j)
    for j in range(2): poser(fx, clic, e("f50") + 0.1 * j, 0.095, 0.2, -14, fi=0.001, fo=0.05, vitesse=1.25 + 0.07 * j)
    # ---- rouleaux contre afficheur : les rouleaux tremblent, l'afficheur ne bouge pas (silence)
    poser(fx, case, D + 0.02, 0.0, 0.23, -15, fi=0.001, fo=0.05)
    for j in range(5): poser(fx, tap, e("noth") + 0.1 + 0.07 * j, 0.088, 0.25, -17 - j, fi=0.001, fo=0.07, vitesse=0.85 + 0.05 * j)
    # ---- le geste : le loquet de la portière ; la lampe ; la page du carnet ; la pédale
    poser(fx, bande(lire(f"{S}/portiere/src/1539.wav"), None, 6000), E - 0.05, 0.35, 1.5, 0, fi=0.01, fo=0.3)
    poser(fx, case, e("s1") - 0.2, 0.0, 0.23, -14, fi=0.001, fo=0.05)
    poser(fx, lire(f"{S}/en_ep62_radiatorcap/page_turn.wav"), e("s2") - 0.08, 0.13, 0.55, -13, fi=0.002, fo=0.1)
    poser(fx, grave, e("s3") - 0.02, 0.125, 0.45, -12, fi=0.001, fo=0.2); poser(fx, lire(f"{S}/en_ep73_skimmer/plastique_claque.wav"), e("s3") - 0.02, 0.355, 0.6, -18, fi=0.001, fo=0.15)
    # ---- net 3 : la preuve
    poser(fx, clic, F - 0.01, 0.095, 0.2, -13, fi=0.001, fo=0.05)
    poser(fx, case, e("f2") - 0.02, 0.0, 0.23, -13, fi=0.001, fo=0.05)
    poser(fx, verrou, e("hot") - 0.005, 0.215, 0.9, -4, fi=0.001, fo=0.3); poser(fx, grave, e("hot"), 0.125, 0.6, -7, fi=0.001, fo=0.3)
    # ---- fin : retour à l'afficheur, trois tics
    poser(fx, air, G - 0.2, 0.0, 0.9, -19, fi=0.05, fo=0.3)
    for j in range(3): poser(fx, tic, e("q") + 0.02 + 0.2 * j, 0.0, 0.2, -17 + j, fi=0.001, fo=0.08)
    # ---- musique : Vastness en fond ; elle se retire avant « It can. », revient ; se retire sous « Nothing moves »
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 19
    env = courbe([(0, -80), (0.35, -80), (1.4, MB), (e("zoom"), MB), (B - 0.25, MB - 9), (e("roll0") - 0.1, MB - 9), (e("roll1"), MB + 1), (e("noth") - 0.1, MB + 1), (e("noth") + 0.25, MB - 8),
                  (E - 0.1, MB - 8), (E + 0.3, MB), (F, MB), (e("hot") + 0.4, MB + 1), (DUR - 0.3, MB + 1), (DUR, -60)], T)[:, None]
    musq = m * env
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("tige", e("press"), e("press") + 0.25), ("parc", e("wide") + 0.5, e("push")), ("It can", B, B + 0.3), ("rembobinage", r0, r1), ("mur", C + 0.5, U - 0.3),
                        ("barrière", e("boom"), e("boom") + 0.3), ("rouleaux", e("noth"), e("noth") + 0.5), ("portière", E, E + 0.6), ("preuve", e("hot"), e("hot") + 0.3), ("fin", G + 0.3, DUR - 0.1)]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
