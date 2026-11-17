#!/usr/bin/env python3
"""Bande-son du Reel « le couinement des freins » (film.html). Instants = timeline.json exportée par la scène.
Uniquement des enregistrements Mixkit réels, chacun calé sur son attaque mesurée, un son par contact visible :
  - le COUINEMENT : freins d'un train qui arrive (Mixkit 1629, 9,3-11,9 s), passe-bande 1,3-7 kHz pour ne garder que le
    sifflement métallique (≈ 2,0-2,3 kHz, 25-60 % de l'énergie dans une raie) ; il démarre à 0,0 s avec un raclement de métal
    (Mixkit 809) pour l'attaque ; il revient sous la radio, au contact de la languette, sur le raton, le lundi du calendrier ;
  - la radio : la musique (« Vastness ») monte quand la patte tourne le bouton, clics du bouton ;
  - le GRINCEMENT : meuleuse sur métal (Mixkit 823) de « METAL ON METAL » jusqu'à la coupe finale, coupé net sur la roue
    (soulagement) ; une poignée de pièces à chaque cran de 50 $ (Mixkit 1993/1939), sac de pièces sur « $500 » ;
  - page, feutre, tampon « $150 » (coup + clic métallique), clics des étiquettes, souffles de coupe.
Enregistrements (Mixkit Sound Effects Free License, sans crédit) : /mnt/project-files/son/en_ep66_brakesqueal/ et, déjà
documentés, en_ep65_dadsays/ (provenance : episodes/en_ep66_brakesqueal/sons.json). Pas de clock_single ni cooking_bell.
Musique : essence/musique/292.mp3 « Vastness » (Mixkit Stock Music Free License), ≈ −20 dB sous la voix.
  python3 essais/plaquettes/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P = f"{S}/en_ep66_brakesqueal"; P65 = f"{S}/en_ep65_dadsays"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.3           # film.html : VD
VOIX_DB = -15
son = lambda n: lire(f"{P}/{n}.wav")
s65 = lambda n: lire(f"{P65}/{n}.wav")
haut = lambda x, f=300: bande(x, f, None)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2)); lon = np.zeros((N, 2))   # lon = sons tenus (couinement, grincement), baissés sous la voix
    # le couinement : sifflement des freins du train, isolé
    sq = bande(son("train_arrivee")[int(9.3 * SR):int(11.9 * SR)], 1300, 7000); sq /= rms(sq)
    SQ = VOIX_DB - 4
    sq_long = boucle(sq, 0.0, 2.6, int(4.6 * SR), xf=0.3)
    poser(lon, sq_long, 0.0, 0, 4.55, SQ, fi=0.004, fo=0.35)                                   # A : 0,0 → 4,5 s (le frein)
    poser(fx, son("metal_scrape"), 0.0, 0.01, 0.6, -10, fi=0.0005, fo=0.2)                       # attaque à 0,0 s
    poser(lon, boucle(sq, 0.0, 2.6, int(4.0 * SR), xf=0.3), e("B"), 0, e("C") - e("B"), SQ - 9, fi=0.05, fo=0.2)   # B : sous la radio
    poser(lon, sq, e("touch"), 0.2, 1.1, SQ + 1, fi=0.004, fo=0.25)                               # C : la languette touche
    poser(fx, haut(son("metal_scrape"), 600), e("touch"), 0.01, 0.5, -5, fi=0.0005, fo=0.15)
    poser(lon, boucle(sq, 0.0, 2.6, int(2.0 * SR), xf=0.3), e("worry") - 0.1, 0, e("E1") - e("worry") + 0.05, SQ - 2, fi=0.02, fo=0.12)   # D2
    poser(lon, sq, e("mon"), 0.4, 1.0, SQ - 6, fi=0.004, fo=0.15)                                  # E1 : lundi
    poser(lon, sq, e("E2"), 0.0, e("gone") - e("E2") + 0.05, SQ - 2, fi=0.02, fo=0.05)             # E2 : encore la languette
    # grincement : métal sur métal, crescendo, coupé net à la coupe finale
    gr = haut(son("meuleuse_forte"), 350); dg = e("F") - e("gone")
    env_gr = courbe([(0, -6), (0.4, -2), (dg, 2)], np.arange(int(dg * SR) + 1) / SR)[:, None]
    seg = gr[int(0.1 * SR):int(0.1 * SR) + len(env_gr)]; seg = seg * env_gr[:len(seg)]
    poser(lon, seg, e("gone"), 0, None, -13, fi=0.0005, fo=0.01)
    poser(fx, haut(s65("clic_metal"), 600), e("gone"), 0.01, 0.4, -2, fi=0.0005, fo=0.05)
    poser(fx, haut(son("metal_scrape"), 400), e("gone"), 0.01, 0.8, -4, fi=0.0005, fo=0.2)
    # pièces : un cran de 50 $ = une poignée ; sac sur « $500 »
    crans = sorted(k for k in EV if k.startswith("cran"))
    for i, k in enumerate(crans): poser(fx, son("pieces_tintent" if i % 2 == 0 else "pieces_main"), e(k) + 0.03, 0.04, None, -13 + 0.6 * i, fi=0.0005, fo=0.15)
    poser(fx, son("sac_pieces"), e("p500"), 0.1, None, -8, fi=0.0005, fo=0.15)
    poser(fx, son("pieces_tintent"), e("p500"), 0.04, None, -3, fi=0.0005, fo=0.15)
    poser(fx, haut(s65("clic_metal"), 600), e("p500"), 0.01, 0.4, -4, fi=0.0005, fo=0.05)
    # radio : clic du bouton, crans pendant qu'il tourne
    poser(fx, s65("clic_case"), e("grab") - 0.1, 0.0, 0.24, -10, fi=0.0005, fo=0.04)
    for k in range(6): poser(fx, s65("clic_case"), e("turn0") + k * (e("turn1") - e("turn0")) / 6 - 0.1, 0.0, 0.2, -22, fi=0.0005, fo=0.04)
    for k in ("wait", "right", "padlab", "tab"): poser(fx, s65("clic_case"), e(k) - 0.1, 0.0, 0.24, -10, fi=0.0005, fo=0.04)
    # page, feutre, tampon
    poser(fx, s65("page"), e("D1") - 0.1, 0, None, 0, fi=0.002, fo=0.05)
    poser(fx, s65("feutre"), e("hl1") + 0.05, 0, 0.7, -14, fi=0.003, fo=0.15)
    poser(fx, s65("feutre"), e("hl2") + 0.05, 0, 0.8, -14, fi=0.003, fo=0.15)
    poser(fx, s65("feutre"), e("write0"), 0, 0.75, -11, fi=0.003, fo=0.12)
    poser(fx, s65("tampon"), e("stamp"), 0.05, None, -2, fi=0.0005, fo=0.08)
    poser(fx, haut(s65("clic_metal"), 600), e("stamp"), 0.01, 0.4, -1, fi=0.0005, fo=0.05)
    poser(fx, s65("clic_case"), e("check") - 0.1, 0.0, 0.24, -6, fi=0.0005, fo=0.04)
    fw = s65("souffle_coupe")
    for k, g_ in (("B", -26), ("C", -24), ("D1", -28), ("D2", -30), ("E1", -26), ("E2", -24)):
        poser(fx, fw, e(k) - 0.72 + 0.05, 0.4, 1.2, g_, fi=0.02, fo=0.15)
    # habitacle : ralenti moteur sous la radio et sur le raton
    hum = boucle(s65("moteur_hum"), 8.0, 20.0, N, xf=0.4); hum /= rms(hum); H0 = VOIX_DB - 27
    amb += hum * courbe([(0, -90), (e("B") - 0.02, -90), (e("B"), H0), (e("C") - 0.02, H0), (e("C"), -90), (e("D2") - 0.02, -90), (e("D2"), H0), (e("E1") - 0.02, H0), (e("E1"), -90), (DUR, -90)], T)[:, None]
    # musique : la radio monte avec le bouton, retombe à la coupe ; baissée sous le grincement ; remonte au carton
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -33
    env = courbe([(0, -80), (0.6, -80), (1.6, MB), (e("turn0"), MB), (e("turn1"), MB + 9), (e("C") - 0.05, MB + 9), (e("C") + 0.1, MB),
                  (e("gone") - 0.1, MB), (e("gone") + 0.2, MB - 8), (e("F") - 0.02, MB - 8), (e("F"), -80), (e("F") + 0.25, -80), (e("F") + 0.7, MB),
                  (e("carton") + 0.3, MB + 3), (DUR - 0.5, MB + 3), (DUR, -55)], T)[:, None]
    musq = m * env
    # voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-5, fx_db=-8)
    ducking(lon, np.zeros((N, 2)), vx, amb_db=-14)
    fx += lon
    fx *= courbe([(0, 0), (e("F") - 0.02, 0), (e("F"), -80), (e("F") + 0.18, -80), (e("F") + 0.19, 0), (DUR, 0)], T)[:, None]   # coupe nette : silence après le grincement
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · habitacle · musique")
    for nom, a0, a1 in [("couinement A", 0, 4.3), ("couinement B", e("B"), e("C")), ("languette", e("touch"), e("touch") + 0.6),
                        ("raton", e("worry"), e("E1")), ("tampon", e("stamp"), e("stamp") + 0.2), ("grincement", e("gone"), e("F")),
                        ("pièces", e("cran200"), e("cran200") + 0.3), ("radio montée", e("turn1"), e("C"))]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    # limiteur suréchantillonné ×4 (leçon du 17/11 : les transitoires brefs dépassent la crête vraie après AAC)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


def st(x): return np.stack([x, x], 1)


if __name__ == "__main__":
    main()
