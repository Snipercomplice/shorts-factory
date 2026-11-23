#!/usr/bin/env python3
"""Bande-son du Reel « le levier bloqué sur P » (film.html, en_ep99_shiftlock). Instants = timeline.json exportée par la scène.
Règle de mix (h 17/11) : une AMBIANCE qui porte le film + des sons NETS sur 3 moments :
  - ambiance : parking souterrain (souffle de tunnel, ronron de la dépanneuse au ralenti) ; un peu plus près dans les gros plans ;
  - net 1 (`pull`, `yank`) : le levier qui cogne contre son verrou, de plus en plus fort ;
  - net 2 (`ratchet`, `pop`, `keyin`) : le cliquet du frein à main, le volet qui saute, la clé qui s'enfonce ;
  - net 3 (`clunk`) : le levier qui tombe en N, seul, la musique s'efface juste avant ;
  - à peine audibles : le gant qui entre, la main qui prend le pommeau, la voiture qui roule.
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11 ; maison_* = sons faits maison) : /mnt/project-files/son/.
  python3 essais/levier_bloque/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15


def net(f, lo=None, hi=None, avant=0.004):
    x = lire(f); x = bande(x, lo, hi) if lo or hi else x
    m = np.abs(x).max(1) if x.ndim > 1 else np.abs(x); i = int(np.argmax(m > 0.12 * m.max())); i = max(0, i - int(avant * SR))
    x = x[i:]; return x / (np.abs(x).max() or 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    cuts = EV["cut"]; B, C, F, G = cuts
    # ---- ambiance : tunnel + dépanneuse au ralenti ; un peu plus fort en plan large
    vent = boucle(bande(lire(f"{S}/pack_v1/norm/wind_1_tunnel_30s.wav"), 50, 1200), 2.0, 28.0, N, xf=1.5); vent /= rms(vent)
    amb += vent * (courbe([(0, -30), (C, -30), (C + 0.05, -34), (F, -34), (F + 0.05, -30), (G, -30), (G + 0.05, -34), (DUR, -36)], T) * db(VOIX_DB))[:, None]
    camion = boucle(bande(lire(f"{S}/en_ep64_oilquiz/moteur_hum.wav"), 35, 500), 0.5, 6.0, N, xf=0.8); camion /= rms(camion)
    amb += camion * (courbe([(0, -27), (C, -27), (C + 0.05, -33), (F, -33), (F + 0.05, -26), (G, -27), (G + 0.05, -34), (DUR, -38)], T) * db(VOIX_DB))[:, None]
    # ---- net 1 : le levier cogne contre son verrou
    tap, lock = net(f"{S}/en_ep61_blowout/gear_lock_tap.wav", 150, 9000), net(f"{S}/en_ep61_blowout/gear_lock.wav", 80, 9000)
    for i, t0 in enumerate(EV["pull"]):
        for k in range(3): poser(fx, tap, t0 + 0.06 + k * 0.14, 0.0, 0.25, -17 - 2 * k + 2 * i, fi=0.001, fo=0.08, vitesse=0.9 + 0.05 * k)
    poser(fx, lock, e("yank") - 0.004, 0.0, 0.5, -9, fi=0.001, fo=0.2, vitesse=0.85)
    poser(fx, net(f"{S}/en_ep64_oilquiz/frappe_metal.wav", 60, 5000), e("yank"), 0.0, 0.5, -16, fi=0.001, fo=0.3)
    # ---- le gant entre (souffle léger)
    poser(fx, net(f"{S}/pack_v2/norm/trans_small_sweep.wav", 200, 6000), e("glove") - 0.25, 0.0, 0.5, -28, fi=0.03, fo=0.2)
    # ---- net 2 : cliquet du frein à main, volet qui saute, clé qui s'enfonce
    poser(fx, net(f"{S}/pack_v1/norm/maison_ratchet.wav", 200, 9000), e("ratchet"), 0.0, 0.6, -15, fi=0.002, fo=0.15)
    poser(fx, net(f"{S}/en_ep61_blowout/dry_pop.wav", 400, 10000), e("pop") + 0.066, 0.0, 0.25, -12, fi=0.0005, fo=0.08)
    poser(fx, net(f"{S}/en_ep65_dadsays/clic_metal.wav", 400, 12000), e("keyin") - 0.004, 0.0, 0.25, -16, fi=0.0005, fo=0.08, vitesse=0.85)
    # ---- la goupille recule sous la clé (vue en coupe) : petit déclic sec
    poser(fx, net(f"{S}/en_ep65_dadsays/clic_metal.wav", 1500, 12000), e("pinout"), 0.0, 0.2, -21, fi=0.0005, fo=0.06, vitesse=1.25)
    # ---- main sur le pommeau, glissement, puis net 3 : le levier tombe en N
    poser(fx, net(f"{S}/en_ep65_dadsays/feutre.wav", 300, 6000), e("grab"), 0.0, 0.3, -28, fi=0.01, fo=0.1)
    poser(fx, net(f"{S}/en_ep64_oilquiz/raclement_metal.wav", 200, 5000), e("slide"), 0.0, 0.5, -30, fi=0.02, fo=0.25, vitesse=1.2)
    poser(fx, lock, e("clunk") - 0.004, 0.0, 0.5, -8, fi=0.0005, fo=0.25, vitesse=0.75)
    poser(fx, net(f"{S}/pack_v1/norm/maison_clunk.wav", 150, 6000), e("clunk") - 0.004, 0.0, 0.4, -13, fi=0.0005, fo=0.2)
    # l'éclat 1-5 kHz qui fait entendre le clac au téléphone (écoute_mix 22/11 : 74 % sous 300 Hz, attaque 80 ms)
    poser(fx, net(f"{S}/en_ep61_blowout/gear_lock.wav", 900, 9000), e("clunk") - 0.002, 0.0, 0.3, -8, fi=0.0003, fo=0.12, vitesse=1.1)
    poser(fx, net(f"{S}/en_ep65_dadsays/clic_metal.wav", 1000, 12000), e("clunk") - 0.002, 0.0, 0.2, -11, fi=0.0003, fo=0.08, vitesse=0.8)
    # ---- la voiture roule vers la dépanneuse (gravier sourd, très bas)
    poser(fx, net(f"{S}/en_ep67_epbbrake/camion_roule.wav", 40, 1500), e("roll"), 0.0, G - e("roll"), -30, fi=0.4, fo=0.6)
    # ---- musique : Vastness, basse ; s'efface juste avant le clac, revient sur la fin
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 24; ck = e("clunk")
    musq = m * courbe([(0, -80), (0.4, -80), (1.6, MB), (ck - 0.5, MB + 1), (ck - 0.05, -70), (ck + 0.6, -70), (ck + 1.4, MB), (DUR - 0.4, MB + 1), (DUR, -60)], T)[:, None]
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in (("A", 0, B), ("B", B, C), ("C-E", C, F), ("F", F, G), ("G", G, DUR)):
        print(f"  {nom:10s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.5:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
