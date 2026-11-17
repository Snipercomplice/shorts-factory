#!/usr/bin/env python3
"""Bande-son du Reel « quiz des voyants » (film.html). Instants = timeline.json exportée par la scène.
Uniquement des enregistrements Mixkit réels, chacun calé sur son attaque mesurée, un son par événement visible :
  - 0,0 s / 0,42 / 0,84 : bip d'alerte réel (1,3 kHz) à chaque voyant qui s'allume ; ralenti moteur en fond (habitacle) ;
  - compte à rebours : musique coupée, un tic réel par chiffre (tension), souffle à la fin du quiz ;
  - anneau, « ✓? », étiquettes et voyants qui s'éteignent : petits clics d'interrupteur ;
  - révélation : souffle + coup métallique résonant + bip, la caméra fonce sur la burette ;
  - page (feuille + feutre) ; coupe du palier : raclement métallique au contact, étincelles de soudure, crissement aigu sur
    « almost immediately » ; raton (battement de cœur) ;
  - papa : bip du voyant, relais des warnings (tic à chaque flèche), clic du bouton START/STOP, le ralenti s'arrête net ;
    la jauge glisse hors du tube (lame), clic sur « LOW ».
Enregistrements (Mixkit Sound Effects Free License, sans crédit) : /mnt/project-files/son/en_ep64_oilquiz/
(provenance : episodes/en_ep64_oilquiz/sons.json). Pas de clock_single ni cooking_bell (sans provenance écrite).
Musique : essence/musique/292.mp3 « Vastness » (Mixkit Stock Music Free License), ≈ −20 dB sous la voix.
  python3 essais/quiz_voyants/son.py sortie.wav"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P = f"{S}/en_ep64_oilquiz"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.3           # film.html : VD
VOIX_DB = -15
son = lambda n: lire(f"{P}/{n}.wav")
haut = lambda x, f=300: bande(x, f, None)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    B, red, Pg, X, R, F, G = e("B"), e("red"), e("P"), e("X"), e("R"), e("F"), e("G")
    press = e("press")
    # 1. musique : coupée pendant le quiz (tic seuls), revient sur la réponse ; se tait sur le raton
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -33
    env = courbe([(0, -80), (0.3, -80), (1.0, MB), (e("cd0") - 0.6, MB), (e("cd0") - 0.2, -80), (B - 0.05, -80), (B + 0.6, MB),
                  (red - 0.25, MB), (red - 0.1, -80), (Pg, -80), (Pg + 0.5, MB), (R - 0.1, MB), (R, -80), (F - 0.05, -80), (F + 0.5, MB),
                  (e("carton") - 0.2, MB), (e("carton") + 0.3, MB + 3), (DUR - 0.5, MB + 3), (DUR, -55)], T)[:, None]
    musq = m * env
    # 2. ralenti moteur (habitacle) sous les plans du tableau de bord ; s'arrête net au bouton
    hum = boucle(son("moteur_hum"), 8.0, 20.0, N, xf=0.4); hum /= rms(hum)
    H0 = VOIX_DB - 24
    ralenti = courbe([(0, H0), (Pg - 0.02, H0), (Pg, -90), (F - 0.02, -90), (F, H0), (press + 0.03, H0), (press + 0.25, -90), (DUR, -90)], T)
    amb += hum * ralenti[:, None]
    # 3. trois bips d'alerte réels (1,3 kHz) : un par voyant ; un sur la révélation, un sur « red light? »
    bip = son("alarme_vintage")
    for k, g_ in ((0, -9), (1, -13), (2, -13)): poser(fx, bip, e(f"pop{k}"), 0.0, 0.2, g_, fi=0.0005, fo=0.04)
    poser(fx, bip, red, 0.0, 0.3, -9, fi=0.0005, fo=0.06)
    poser(fx, bip, e("redl"), 0.0, 0.2, -16, fi=0.0005, fo=0.04)
    # 4. compte à rebours : un tic réel par chiffre (attaque à 0,1 s dans le fichier)
    tic = son("clock_tick")
    for k in range(3): poser(fx, tic, e(f"cd{k}") - 0.05, 0.05, 0.35, 9, fi=0.001, fo=0.06)
    fw = son("fast_whoosh")
    for t, g_ in ((B, -24), (e("flash3"), -26), (e("reveal"), -30), (X, -22), (F, -24), (G, -22), (e("carton"), -26)):
        poser(fx, fw, t - 0.72 + 0.05, 0.4, 1.2, g_, fi=0.02, fo=0.15)
    # 5. anneau, ✓?, étiquettes, voyants qui s'éteignent
    poser(fx, son("clic_case"), e("pick"), 0.0, 0.24, -6, fi=0.0005, fo=0.04)
    poser(fx, haut(son("gear_lock_tap"), 400), e("check") - 0.01, 0.0, 0.25, -9, fi=0.0005, fo=0.05)
    sw = son("interrupteur")
    for k, g_ in (("soon", -14), ("dim1", -12), ("tc", -14), ("dim3", -12)): poser(fx, sw, e(k), 0.0, 0.3, g_, fi=0.0003, fo=0.05)
    # 6. révélation : coup métallique résonant (pic à 0,26 s) + coup sec (attaque 0,12 s)
    poser(fx, son("frappe_metal"), red, 0.24, 1.4, -6, fi=0.004, fo=0.5)
    poser(fx, haut(son("impact_blow"), 250), red - 0.12, 0.0, None, 0, fi=0.001, fo=0.1)
    poser(fx, haut(son("gear_lock"), 400), red - 0.04, 0.0, 0.5, -2, fi=0.0005, fo=0.08)
    # 7. page, feutre
    poser(fx, son("page_turn"), Pg - 0.1, 0, None, 2, fi=0.002, fo=0.05)
    poser(fx, son("marker"), e("hl") + 0.08, 0, 1.0, -14, fi=0.003, fo=0.15)
    # 8. coupe du palier : raclement au contact, étincelles, crissement aigu
    poser(fx, son("raclement_metal"), e("dmg") - 0.01, 0.0, None, 2, fi=0.0005, fo=0.2)
    poser(fx, haut(son("gear_lock"), 400), e("dmg") - 0.04, 0.0, 0.5, 3, fi=0.0005, fo=0.08)
    sp = son("etincelles"); poser(fx, sp, e("dmg") + 0.05, 0.93, 0.93 + (R - e("dmg")), -2, fi=0.01, fo=0.12)
    poser(fx, son("raclement_lame"), e("imm") - 0.07, 0.0, None, -9, fi=0.001, fo=0.2)
    poser(fx, son("raclement_metal"), e("imm") + 0.35, 0.0, None, -6, fi=0.0005, fo=0.2)
    # 9. raton inquiet
    poser(fx, son("heartbeat"), R + 0.02, 0, 0.6, -10, fi=0.001, fo=0.06)
    # 10. papa : relais des warnings, bouton START/STOP
    for k in range(10):
        if f"hz{k}" in EV: poser(fx, tic, e(f"hz{k}") - 0.05, 0.05, 0.3, -14, fi=0.001, fo=0.05)
    poser(fx, son("clic_outil"), press - 0.1, 0.0, 0.3, -6, fi=0.0005, fo=0.05)
    poser(fx, sw, press, 0.0, 0.3, 2, fi=0.0003, fo=0.05)
    poser(fx, haut(son("gear_lock_tap"), 400), press - 0.01, 0.0, 0.25, 0, fi=0.0005, fo=0.05)
    # 11. la jauge glisse hors du tube ; « LOW »
    poser(fx, son("raclement_lame"), e("out0") - 0.07 + 0.05, 0.0, None, -10, fi=0.001, fo=0.3, vitesse=0.7)
    poser(fx, haut(son("gear_lock_tap"), 400), e("out1") - 0.01, 0.0, 0.25, -10, fi=0.0005, fo=0.05)
    poser(fx, son("clic_case"), e("low") - 0.05, 0.0, 0.24, -2, fi=0.0005, fo=0.04)
    poser(fx, haut(son("gear_lock_tap"), 400), e("low") - 0.01, 0.0, 0.25, -6, fi=0.0005, fo=0.05)
    # 12. voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-5, fx_db=-8)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ralenti · musique")
    for nom, a0, a1 in [("bip 0 s", 0, 0.2), ("tic 3", e("cd0"), e("cd0") + 0.2), ("révélation", red, red + 0.4), ("page", Pg - 0.1, Pg + 0.3),
                        ("raclement", e("dmg"), e("dmg") + 0.3), ("étincelles", e("dmg") + 0.5, R), ("cœur", R, R + 0.4), ("bouton", press, press + 0.2),
                        ("jauge", e("out0"), e("out1")), ("LOW", e("low"), e("low") + 0.2)]:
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
