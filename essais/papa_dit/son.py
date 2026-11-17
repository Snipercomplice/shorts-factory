#!/usr/bin/env python3
"""Bande-son du Reel « ce que papa dit » (film.html). Instants = timeline.json exportée par la scène.
Uniquement des enregistrements Mixkit réels, chacun calé sur son attaque mesurée (tools/banque_sons.py), un son par contact visible :
  - 0,0 s : la portière passager claque (coup sourd + clic de serrure, audible au téléphone) ; ralenti moteur en fond (habitacle) ;
  - rétro : tampon « NHTSA » (coup de bois + clic), moteur électrique pendant que la glace tourne, klaxon de la voiture cachée ;
  - neige : bourrasque brève ; volant : interrupteur quand CRUISE s'allume, claque quand papa écarte la patte ;
  - page (feuille + feutre ×2) ; compteur : une poignée de pièces à chaque tranche de 5 mph, sac de pièces au tampon ;
  - fin : trois clics de coche, petit clic métallique sur l'éclat des lunettes, souffles de coupe.
Enregistrements (Mixkit Sound Effects Free License, sans crédit) : /mnt/project-files/son/en_ep65_dadsays/
(provenance : episodes/en_ep65_dadsays/sons.json). Pas de clock_single ni cooking_bell.
Musique : essence/musique/292.mp3 « Vastness » (Mixkit Stock Music Free License), ≈ −20 dB sous la voix.
  python3 essais/papa_dit/son.py sortie.wav"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P = f"{S}/en_ep65_dadsays"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.3           # film.html : VD
VOIX_DB = -15
son = lambda n: lire(f"{P}/{n}.wav")
haut = lambda x, f=300: bande(x, f, None)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -33
    env = courbe([(0, -80), (0.4, -80), (1.2, MB), (e("K") - 0.1, MB), (e("K"), MB - 6), (e("D4"), MB),
                  (e("carton") - 0.2, MB), (e("carton") + 0.3, MB + 3), (DUR - 0.5, MB + 3), (DUR, -55)], T)[:, None]
    musq = m * env
    # 1. ralenti moteur (habitacle), discret, partout sauf sur la page du manuel
    hum = boucle(son("moteur_hum"), 8.0, 20.0, N, xf=0.4); hum /= rms(hum)
    H0 = VOIX_DB - 27
    ralenti = courbe([(0, H0), (e("P") - 0.02, H0), (e("P"), -90), (e("D3") - 0.02, -90), (e("D3"), H0), (DUR, H0)], T)
    amb += hum * ralenti[:, None]
    # 2. portière à 0,0 s : coup (attaque 0,12 s) + clic de serrure (aigus)
    poser(fx, son("portiere"), e("door"), 0.155, None, -9, fi=0.0005, fo=0.1)
    poser(fx, haut(son("clic_metal"), 600), e("door"), 0.01, 0.5, 2, fi=0.0005, fo=0.06)      # éclat aigu : le coup seul est muet au téléphone (ecoute_mix)
    poser(fx, haut(son("claque"), 900), e("door"), 0.115, 0.5, -4, fi=0.0005, fo=0.06)
    poser(fx, son("clic_case"), e("finger") - 0.1, 0.0, 0.24, -14, fi=0.0005, fo=0.04)
    fw = son("souffle_coupe")
    for k, g_ in (("M", -26), ("D2", -28), ("W", -26), ("P", -30), ("D3", -28), ("S", -24), ("K", -30), ("D4", -28), ("carton", -26)):
        poser(fx, fw, e(k) - 0.72 + 0.05, 0.4, 1.2, g_, fi=0.02, fo=0.15)
    # 3. rétro : « YOUR CAR », tampon NHTSA, moteur de la glace, klaxon, « BLIND SPOT »
    poser(fx, son("clic_case"), e("yourcar") - 0.1, 0.0, 0.24, -8, fi=0.0005, fo=0.04)
    poser(fx, son("tampon"), e("stamp1"), 0.05, None, -2, fi=0.0005, fo=0.08)
    poser(fx, haut(son("clic_metal"), 600), e("stamp1"), 0.01, 0.4, -1, fi=0.0005, fo=0.05)
    d = e("turn1") - e("turn0")
    poser(fx, son("moteur_vitre"), e("turn0"), 0.6, 0.6 + d + 0.1, -6, fi=0.03, fo=0.08)
    poser(fx, son("klaxon"), e("honk"), 0.09, None, -10, fi=0.0005, fo=0.08)
    poser(fx, son("clic_case"), e("blind") - 0.1, 0.0, 0.24, -8, fi=0.0005, fo=0.04)
    # 4. neige, volant
    poser(fx, son("vent_bref"), e("snow") - 0.1, 0.0, None, -18, fi=0.05, fo=0.3)
    poser(fx, son("interrupteur"), e("slap") - 0.35, 0.0, 0.3, -14, fi=0.0003, fo=0.05)
    poser(fx, son("claque"), e("slap"), 0.11, 0.6, -2, fi=0.0005, fo=0.08)
    poser(fx, haut(son("claque"), 900), e("slap"), 0.115, 0.5, 2, fi=0.0005, fo=0.06)
    poser(fx, haut(son("clic_metal"), 600), e("slap") + 0.005, 0.01, 0.3, -6, fi=0.0005, fo=0.05)
    # 5. page, feutre
    poser(fx, son("page"), e("P") - 0.1, 0, None, 2, fi=0.002, fo=0.05)
    poser(fx, son("feutre"), e("hl1") + 0.05, 0, 0.8, -14, fi=0.003, fo=0.15)
    poser(fx, son("feutre"), e("hl2") + 0.05, 0, 0.7, -14, fi=0.003, fo=0.15)
    # 6. compteur : pièces à chaque tranche de 5 mph ; tampon FUELECONOMY.GOV + sac de pièces
    for k in range(4): poser(fx, son("pieces" if k % 2 == 0 else "pieces_main"), e(f"coin{k}"), 0.035, None, -10 + k, fi=0.0005, fo=0.15)
    poser(fx, son("tampon"), e("stamp3"), 0.05, None, -2, fi=0.0005, fo=0.08)
    poser(fx, son("sac_pieces"), e("stamp3") + 0.02, 0.09, None, -10, fi=0.0005, fo=0.15)
    poser(fx, haut(son("clic_metal"), 600), e("stamp3"), 0.01, 0.4, -1, fi=0.0005, fo=0.05)
    poser(fx, son("clic_case"), e("rate") - 0.1, 0.0, 0.24, -10, fi=0.0005, fo=0.04)
    # 7. fin : trois coches, éclat des lunettes
    for k in range(3): poser(fx, son("clic_case"), e(f"check{k}") - 0.1, 0.0, 0.24, -6, fi=0.0005, fo=0.04)
    poser(fx, haut(son("clic_metal"), 1000), e("told") + 0.15, 0.01, 0.4, -16, fi=0.0005, fo=0.08)
    # 12. voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-5, fx_db=-8)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ralenti · musique")
    for nom, a0, a1 in [("portière", 0, 0.2), ("tampon NHTSA", e("stamp1"), e("stamp1") + 0.2), ("moteur glace", e("turn0"), e("turn1")),
                        ("klaxon", e("honk"), e("honk") + 0.3), ("claque", e("slap"), e("slap") + 0.2), ("page", e("P") - 0.1, e("P") + 0.3),
                        ("pièces", e("coin0"), e("coin0") + 0.3), ("coches", e("check0"), e("check0") + 0.15)]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    # limiteur suréchantillonné ×4 (leçon du 17/11, compteur : les transitoires brefs dépassent la crête vraie après AAC)
    import subprocess, shutil
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


def st(x): return np.stack([x, x], 1)


if __name__ == "__main__":
    main()
