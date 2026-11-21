#!/usr/bin/env python3
"""Bande-son du Reel « la sortie cachée » (film.html, en_ep95_doorrelease). Instants = timeline.json exportée par la scène
(node tools/rendu_html.mjs essais/porte_secours/film.html x.mp4 --timeline essais/porte_secours/timeline.json).
Règle de mix (h 17/11) : une AMBIANCE (habitacle à l'arrêt, la nuit dehors) + des sons NETS :
  - net 1 (`press`) : le bouton enfoncé pour rien, sec et creux, trois fois ;
  - net 2 (`pull`, `tug`, `lex`) : la commande mécanique, métal ;
  - net 3 (`open`) : la serrure lâche, la porte s'entrouvre (verrou + souffle) ;
  - à peine audibles : le plafonnier qui meurt, les passages d'un plan à l'autre.
  Musique « Vastness » ≈ −19 dB sous la voix.
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
  python3 essais/porte_secours/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15


def net(f, lo=None, hi=None, avant=0.004):
    """Le son coupé juste avant son attaque (premier échantillon au-dessus de 12 % de la crête), normalisé à la crête."""
    x = lire(f); x = bande(x, lo, hi) if lo or hi else x
    m = np.abs(x).max(1) if x.ndim > 1 else np.abs(x); i = int(np.argmax(m > 0.12 * m.max())); i = max(0, i - int(avant * SR))
    x = x[i:]; return x / (np.abs(x).max() or 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    X, Hh, F, B, L, G = (e(k) for k in ("X", "H", "F", "B", "L", "G"))
    # ---- ambiance : la nuit dehors, étouffée par la porte fermée
    ville = boucle(bande(lire(f"{S}/en_ep73_skimmer/ville_nuit.wav"), 60, 3500), 1.0, 28.0, N, xf=1.0); ville /= rms(ville)
    amb += ville * (courbe([(0, -22), (X, -22), (X + 0.3, -30), (Hh, -30), (Hh + 0.3, -24), (DUR, -24)], T) * db(VOIX_DB))[:, None]
    # ---- le plafonnier meurt
    poser(fx, net(f"{S}/pack_v2/norm/trans_short_sweep.wav", None, 2500), e("dead") - 0.1, 0.0, 0.6, -18, fi=0.02, fo=0.3, vitesse=0.7)
    # ---- net 1 : le bouton, pour rien
    tap = net(f"{S}/en_ep67_epbbrake/interrupteur_tap.wav"); creux = net(f"{S}/en_ep73_skimmer/plastique_claque.wav", 300, 5000)
    for i, k in enumerate(EV["press"]):
        poser(fx, tap, k - 0.004, 0.0, 0.2, -9 + i, fi=0.001, fo=0.08); poser(fx, creux, k - 0.004, 0.0, 0.15, -16 + i, fi=0.001, fo=0.07)
    poser(fx, tap, e("pressX") - 0.004, 0.0, 0.2, -12, fi=0.001, fo=0.08)
    # ---- passages
    poser(fx, net(f"{S}/pack_v2/norm/trans_tech_slide.wav"), X - 0.05, 0.0, 0.6, -19, fi=0.02, fo=0.2)
    poser(fx, net(f"{S}/pack_v2/norm/trans_short_sweep.wav"), Hh, 0.0, 0.5, -22, fi=0.02, fo=0.2)
    poser(fx, net(f"{S}/pack_v2/norm/ui_click_tone.wav"), e("glow") - 0.004, 0.0, 0.5, -15, fi=0.002, fo=0.3)
    for k in (F, B, L, G): poser(fx, net(f"{S}/pack_v2/norm/trans_fast_whoosh.wav", 200, 6000), k - 0.08, 0.0, 0.7, -21, fi=0.03, fo=0.3)
    # ---- net 2 : la commande mécanique
    clic = net(f"{S}/en_ep65_dadsays/clic_metal.wav", 500, 10000); verrou = net(f"{S}/en_ep61_blowout/gear_lock_tap.wav", 700, 9000)
    poser(fx, clic, e("pull") - 0.004, 0.0, 0.2, -6, fi=0.0005, fo=0.08); poser(fx, verrou, e("pull") - 0.004, 0.0, 0.2, -9, fi=0.0005, fo=0.08)
    poser(fx, creux, e("cover") - 0.004, 0.0, 0.25, -10, fi=0.001, fo=0.12)
    poser(fx, clic, e("tug") - 0.004, 0.0, 0.2, -6, fi=0.0005, fo=0.08, vitesse=0.9); poser(fx, verrou, e("tug") - 0.004, 0.0, 0.2, -9, fi=0.0005, fo=0.08, vitesse=0.9)
    for i, k in enumerate(EV["lex"]): poser(fx, clic, k - 0.004, 0.0, 0.16, -7, fi=0.0005, fo=0.06, vitesse=1.0 + 0.12 * i)
    # ---- net 3 : la serrure lâche, la porte s'entrouvre
    lache = net(f"{S}/en_ep67_epbbrake/verrou_metal.wav", 200, 8000); grave = net(f"{S}/en_ep61_blowout/door_slam.wav", 40, 320)
    for k in EV["open"]:
        poser(fx, lache, k - 0.004, 0.0, 0.45, -5, fi=0.001, fo=0.2); poser(fx, grave, k - 0.004, 0.0, 0.4, -12, fi=0.001, fo=0.25)
    # ---- musique : Vastness
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 19
    musq = m * courbe([(0, -80), (0.4, -80), (1.6, MB), (Hh - 0.3, MB), (Hh + 0.1, MB - 12), (e("glow"), MB - 12), (F, MB + 2), (DUR - 0.3, MB + 2), (DUR, -60)], T)[:, None]
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.5:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
