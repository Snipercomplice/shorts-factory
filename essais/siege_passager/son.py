#!/usr/bin/env python3
"""Bande-son du Reel « le siège passager qui décide de l'airbag » (film.html, en_ep97_airbagoff). Instants tirés de reperes.js
(mots de la voix, voix brute posée à 0 s). Règle de mix (h 17/11) : une AMBIANCE + 2-3 sons NETS :
  - ambiance : pluie sur le pare-brise et la ville de nuit, depuis l'habitacle ; plus feutrée dans l'assise (C, D) ;
  - net 1 : le voyant qui s'allume (tonalité courte et douce, comme un vrai témoin) à 0,25 s, rejoué sur « Same light » ;
  - net 2 : la nappe qui lit la personne (balayage électronique fin) et le coup sec du verdict ;
  - net 3 : le coussin tiré (glissement), puis le changement OFF → ON ;
  - musique « Vastness » ≈ −20 dB sous la voix.
Enregistrements Mixkit (Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
  python3 essais/siege_passager/son.py mix.wav"""
import sys, os, json, re, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
V = json.loads(re.search(r"window\.VOIX=(\{.*?\});", open(f"{H}/reperes.js").read()).group(1))
DUR = V["fin"] + 1.55; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
TC, TD, TD2, TD3, TE = 15.55, 27.6, V["same"] - 0.15, V["she"] - 0.2, V["so"] - 0.3


def net(f, lo=None, hi=None, avant=0.004):
    x = lire(f); x = bande(x, lo, hi) if lo or hi else x
    m = np.abs(x).max(1) if x.ndim > 1 else np.abs(x); i = int(np.argmax(m > 0.12 * m.max())); i = max(0, i - int(avant * SR))
    x = x[i:]; return x / (np.abs(x).max() or 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    pluie = boucle(bande(lire(f"{S}/en_ep61_blowout/driving_rain.wav"), 60, 9000), 1.0, 30.0, N, xf=1.5); pluie /= rms(pluie)
    amb += pluie * (courbe([(0, -30), (TC - 0.05, -30), (TC, -36), (TD3, -36), (TE, -30), (DUR, -30)], T) * db(VOIX_DB))[:, None]
    ville = boucle(bande(lire(f"{S}/en_ep73_skimmer/ville_nuit.wav"), 60, 3000), 1.0, 28.0, N, xf=1.0); ville /= rms(ville)
    amb += ville * (courbe([(0, -38), (DUR, -38)], T) * db(VOIX_DB))[:, None]
    temoin = net(f"{S}/pack_v2/norm/ui_click_tone.wav", 300, 7000)
    poser(fx, temoin, 0.25, 0.0, 0.4, -12, fi=0.001, fo=0.12, vitesse=0.85)          # le voyant s'allume
    poser(fx, net(f"{S}/en_ep61_blowout/gear_lock_tap.wav", 400, 9000), V["thought"] + 0.05, 0.0, 0.25, -18, fi=0.001, fo=0.08)   # elle tapote
    poser(fx, net(f"{S}/pack_v2/norm/trans_small_sweep.wav", 300, 9000), V["verdict"] + 0.1, 0.0, 0.6, -22, fi=0.02, fo=0.2)
    poser(fx, net(f"{S}/en_ep61_blowout/whoosh_impact.wav", 150, 8000), TC - 0.25, 0.0, 0.6, -22, fi=0.01, fo=0.2)   # on entre dans l'assise
    poser(fx, net(f"{S}/pack_v2/norm/trans_tech_slide.wav", 300, 7000), V["sits"] - 0.2, 0.0, 0.7, -24, fi=0.03, fo=0.3)   # l'enfant s'assoit
    poser(fx, net(f"{S}/en_ep73_skimmer/bip_appareil.wav", 500, 9000), V["decides"], 0.0, 0.9, -20, fi=0.01, fo=0.3)   # la nappe lit
    poser(fx, net(f"{S}/en_ep61_blowout/click_check.wav", 400, 10000), V["child"] + 0.5, 0.0, 0.3, -6, fi=0.0005, fo=0.1)  # verdict : airbag coupé
    poser(fx, net(f"{S}/pack_v2/norm/trans_tech_slide.wav", 300, 7000), V["mom2"] - 0.2, 0.0, 0.8, -22, fi=0.03, fo=0.3)   # la mère s'assoit
    poser(fx, net(f"{S}/en_ep73_skimmer/glitch_electrique.wav", 400, 9000), V["grown"] + 0.2, 0.0, 0.7, -24, fi=0.01, fo=0.3)   # lecture brouillée
    poser(fx, temoin, TD2 + 0.12, 0.0, 0.4, -10, fi=0.001, fo=0.12, vitesse=0.85)     # « Same light »
    poser(fx, net(f"{S}/en_ep73_skimmer/bourdon_electrique.wav", 80, 4000), V["heated"], 0.0, 2.0, -28, fi=0.2, fo=0.6)   # les fils chauds
    poser(fx, net(f"{S}/pack_v2/norm/trans_tech_slide.wav", 300, 7000), V["move"] - 0.05, 0.0, 0.7, -14, fi=0.01, fo=0.2, vitesse=1.2)   # coussin tiré
    poser(fx, net(f"{S}/pack_v2/norm/ui_positive_beep.wav", 300, 8000), V["move"] + 0.5, 0.0, 0.5, -7, fi=0.001, fo=0.15)   # OFF → ON
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, max(0, N - len(m))), (0, 0)))[:N]; m /= rms(m)
    MB = VOIX_DB - 20
    musq = m * courbe([(0, -80), (0.4, -80), (1.6, MB), (TD2 - 0.1, MB), (TD2, -70), (TD3, -70), (TD3 + 0.8, MB), (DUR - 0.4, MB), (DUR, -60)], T)[:, None]
    vx = lire(f"{H}/voix/narr/voix.mp3", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.5:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie, round(DUR, 2))


if __name__ == "__main__":
    main()
