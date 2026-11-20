#!/usr/bin/env python3
"""Bande-son du Reel « ta voiture a une boîte noire » (film.html, en_ep91_blackbox). Instants = timeline.json exportée par la scène
(node tools/rendu_html.mjs essais/boite_noire/film.html x.mp4 --timeline essais/boite_noire/timeline.json).
Règle de mix (h 17/11) : une AMBIANCE qui porte le film + des sons NETS sur 3 moments :
  - ambiance : ville la nuit (Mixkit, banque en_ep73), sifflement de vapeur du radiateur (bouilloire, bande haute), relais des feux
    de détresse (clic à chaque battement) ; dans la boîte : la ville se retire, bourdon électrique très bas ; « Vastness » ≈ −19 dB ;
  - net 1 (`hit`, 0,10 s) : le choc. Deux chocs de métal (1687, 2980), du verre (éclat), le coup sec du sac gonflable ;
  - net 2 (`C`) : la plongée dans la boîte (souffle), puis les onze mesures qui s'écrivent (tics) ;
  - net 3 (`on`) : le frein passe à ON à −0,5 s (verrou + coup sourd) après neuf tics « OFF » ;
  - à peine audibles : un coup de sirène quand la police arrive, deux coups de lampe sur la vitre, la main qui couvre la prise,
    le retournement de l'enregistrement, les tics du curseur à la fin (le dernier tombe sur la coupe : le film boucle sur le choc).
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
  python3 essais/boite_noire/son.py sortie.wav"""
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
    hit, C, F, G, Z = e("hit"), e("C"), e("F"), e("G"), e("Z")
    # ---- ambiance : la ville la nuit, la vapeur, le relais des feux de détresse ; rien de tout cela dans la boîte
    ville = boucle(bande(lire(f"{S}/en_ep73_skimmer/ville_nuit.wav"), 60, 5000), 1.0, 28.0, N, xf=1.0); ville /= rms(ville)
    dedans = lambda bas, haut: [(0, bas), (C - 0.3, bas), (C + 0.2, haut), (F - 0.15, haut), (F + 0.2, bas), (G - 0.1, bas), (G + 0.2, haut), (DUR, haut)]
    amb += ville * (courbe(dedans(-26, -44), T) * db(VOIX_DB))[:, None]
    vap = boucle(bande(lire(f"{S}/en_ep62_radiatorcap/kettle_boiling.wav"), 1500, 9000), 8.0, 26.0, N, xf=1.0); vap /= rms(vap)
    g_vap = courbe([(0, -80), (hit, -80), (hit + 0.5, -20), (2.5, -24), (C - 0.3, -26), (C + 0.2, -60), (F - 0.15, -60), (F + 0.2, -27), (G - 0.1, -27), (G + 0.2, -60), (DUR, -60)], T)
    amb += vap * (g_vap * db(VOIX_DB))[:, None]
    bourdon = boucle(bande(lire(f"{S}/en_ep73_skimmer/bourdon_electrique.wav"), 80, 2500), 1.0, 15.0, N, xf=0.8); bourdon /= rms(bourdon)
    amb += bourdon * (courbe(dedans(-70, -34), T) * db(VOIX_DB))[:, None]
    clic = lire(f"{S}/en_ep61_blowout/click_check.wav")
    k = 0
    while True:
        t = hit + 0.55 + k / 3.0
        if t > G - 0.2: break
        if not (C - 0.2 < t < F): poser(fx, clic, t - 0.005, 0.095, 0.2, -24 if k % 2 else -21, fi=0.001, fo=0.04, vitesse=0.85 if k % 2 else 1.0)
        k += 1
    # ---- net 1 : le choc (métal, verre, sac gonflable)
    choc = np.zeros((N, 2))
    poser(choc, bande(lire(f"{S}/en_ep91_blackbox/impact_metal.wav"), 140, 9000), hit - 0.005, 0.0, 2.6, -6, fi=0.001, fo=1.2)
    poser(choc, bande(lire(f"{S}/en_ep91_blackbox/choc_metal.wav"), 200, 9000), hit - 0.005, 0.225, 1.6, -3, fi=0.001, fo=0.7)
    poser(choc, bande(lire(f"{S}/en_ep61_blowout/shatter_shot.wav"), 800, 12000), hit, 0.0, 2.2, -3, fi=0.001, fo=1.2)
    poser(choc, bande(lire(f"{S}/en_ep72_sinking/verre_marteau.wav"), 500, 9000), hit - 0.01, 0.0, 1.2, -5, fi=0.001, fo=0.6)
    poser(choc, lire(f"{S}/en_ep61_blowout/hard_pop.wav"), hit + 0.025, 0.0, 0.9, -2, fi=0.001, fo=0.4)
    fx += choc * courbe([(0, 0), (hit + 0.2, 0), (hit + 0.42, -14), (hit + 1.2, -30), (DUR, -30)], T)[:, None]   # le choc s'efface sous la première phrase (0,38 s)
    # ---- la police arrive : un coup de sirène, bas ; deux coups de lampe sur la vitre
    sir = bande(lire(f"{S}/en_ep91_blackbox/sirene_police_us.wav"), 300, 4500)
    poser(fx, sir, e("lights") - 0.1, 0.08, 1.4, -20, fi=0.05, fo=0.6)
    verre = lire(f"{S}/en_ep72_sinking/verre_metal.wav")
    for i, d in enumerate((0.30, 0.48)): poser(fx, verre, e("cop") + d, 0.035, 0.4, -15 - 2 * i, fi=0.001, fo=0.15)
    # ---- net 2 : la plongée dans la boîte, l'enregistrement monte, les onze mesures s'écrivent, les quatre données
    air = bande(lire(f"{S}/en_ep62_radiatorcap/air_whooshes.wav"), 200, 5000)
    poser(fx, air, C - 0.3, 0.0, 1.0, -14, fi=0.05, fo=0.3)
    grave = bande(lire(f"{S}/en_ep61_blowout/door_slam.wav"), 35, 420)
    poser(fx, grave, C - 0.01, 0.125, 0.6, -6, fi=0.001, fo=0.3); poser(fx, lire(f"{S}/en_ep62_radiatorcap/gear_lock_tap.wav"), C - 0.005, 0.088, 0.38, -7, fi=0.001, fo=0.1)
    poser(fx, bande(lire(f"{S}/en_ep73_skimmer/whoosh_rapide.wav"), 300, 6000), e("panel") - 0.45, 0.55, 1.25, -17, fi=0.05, fo=0.2)
    claque = lire(f"{S}/en_ep73_skimmer/plastique_claque.wav")
    poser(fx, claque, e("panel") + 0.5, 0.355, 0.7, -15, fi=0.001, fo=0.15)
    tic = lire(f"{S}/en_ep61_blowout/perc_tick.wav")[int(0.74 * SR):int(0.95 * SR)]
    p0, p1 = e("play0"), e("play1")
    for j in range(11): poser(fx, tic, p0 + (j + 0.5) / 11 * (p1 - p0), 0.0, 0.2, -19 + 0.3 * j, fi=0.001, fo=0.08, vitesse=1.0 + 0.012 * j)
    for i in range(4): poser(fx, clic, e(f"row{i}") - 0.03, 0.095, 0.2, -15, fi=0.001, fo=0.05, vitesse=1.0 + 0.06 * i)
    # ---- « Forty-seven » : un coup sourd ; puis neuf tics « OFF » et le verrou du « ON » (net 3)
    verrou = lire(f"{S}/en_ep62_radiatorcap/gear_lock.wav"); tap = lire(f"{S}/en_ep62_radiatorcap/gear_lock_tap.wav")
    poser(fx, grave, e("D") - 0.02, 0.125, 0.5, -9, fi=0.001, fo=0.25); poser(fx, tap, e("D") - 0.02, 0.088, 0.3, -14, fi=0.001, fo=0.1)
    a0, a1 = e("E") + 0.2, e("on") - 0.1
    for j in range(9): poser(fx, tic, a0 + j / 8 * (a1 - a0), 0.0, 0.2, -19, fi=0.001, fo=0.08, vitesse=0.9)
    poser(fx, verrou, e("on") - 0.005, 0.215, 0.9, -4, fi=0.001, fo=0.3); poser(fx, grave, e("on"), 0.125, 0.6, -8, fi=0.001, fo=0.3)
    # ---- retour à l'habitacle : l'étiquette, la main couvre la prise
    poser(fx, lire(f"{S}/en_ep62_radiatorcap/page_turn.wav"), e("law") + 0.1, 0.13, 0.5, -19, fi=0.002, fo=0.1)
    poser(fx, bande(lire(f"{S}/en_ep62_radiatorcap/cloth_slide.wav"), 400, 9000), e("cover") - 0.1, 0.55, 1.2, -19, fi=0.05, fo=0.15)
    poser(fx, lire(f"{S}/en_ep73_skimmer/plastique_coup.wav"), e("cover") + 0.42, 0.12, 0.6, -15, fi=0.001, fo=0.15)
    # ---- l'autre sens : l'enregistrement se retourne, six cases « ON » se remplissent ; puis il se vide et le curseur repart
    poser(fx, air, e("flip") - 0.15, 0.0, 0.9, -14, fi=0.04, fo=0.25)
    poser(fx, claque, e("flip") + 0.3, 0.355, 0.7, -15, fi=0.001, fo=0.15)
    for j in range(6): poser(fx, tap, e("fill") + (j + 0.5) / 7 * 0.55, 0.088, 0.3, -17, fi=0.001, fo=0.08, vitesse=1.0 + 0.05 * j)
    z0, z1 = Z + 0.25, DUR - 0.05
    for j in range(11): poser(fx, tic, z0 + j / 10 * (z1 - z0) - 0.01, 0.0, 0.2, -18 + 0.5 * j, fi=0.001, fo=0.08)
    # ---- musique : Vastness en fond ; elle entre après le choc, se retire pendant les tics du frein, revient
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 19
    env = courbe([(0, -80), (0.5, -80), (1.6, MB), (e("E") - 0.2, MB), (e("E") + 0.2, MB - 7), (e("on"), MB - 7), (e("on") + 0.6, MB), (Z, MB), (Z + 0.5, MB + 1), (DUR - 0.3, MB + 1), (DUR, -60)], T)[:, None]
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
    for nom, a0, a1 in [("choc", hit, hit + 0.3), ("après le choc", 0.5, 1.2), ("lampe", e("cop") + 0.25, e("cop") + 0.7), ("creux", e("calm"), C - 0.5), ("plongée", C - 0.1, C + 0.4),
                        ("mesures", p0, p1), ("frein ON", e("on"), e("on") + 0.3), ("habitacle", e("law"), e("cover")), ("fin", Z + 0.3, DUR - 0.1)]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
