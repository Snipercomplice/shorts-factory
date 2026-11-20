#!/usr/bin/env python3
"""Bande-son du Reel « ce que la caméra de recul ne voit pas » (film.html, en_ep88_backupcam). Instants = timeline.json
(node tools/rendu_html.mjs essais/recul/film.html x.mp4 --timeline essais/recul/timeline.json).
Même règle que la jauge (h 17/11) : une AMBIANCE de nuit + des sons NETS sur 3 moments :
  - ambiance : parking la nuit, circulation lointaine (road_traffic) très bas, moteur au ralenti (1553) très bas ; Vastness ≈ −20 dB ;
  - net 1 (`flash`, 0,35 s) : klaxon (en_ep65 klaxon) + passage de voiture (car_drive_by) ;
  - net 2 (`D`) : le capteur parle sur des bips de radar de recul (bip) qui s'arrêtent net : il ne voit rien ;
  - net 3 (`pass4`) : à la sortie nez en avant, la voiture orange passe devant (car_drive_by), la musique se retire ;
  - à peine audibles : bips de recul pendant l'aveu, passages dans la coupe, tic par passage du test AAA.
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
  python3 essais/recul/son.py sortie.wav"""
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
    # ---- ambiance
    traf = bande(lire(f"{S}/en_ep61_blowout/road_traffic.wav"), 80, 3000); traf = boucle(traf, 1.0, 9.0, N, xf=0.8); traf /= rms(traf)
    amb += traf * db(VOIX_DB - 27)
    hum = bande(lire(f"{S}/en_ep64_oilquiz/moteur_hum.wav"), 40, 2000); hum /= rms(hum)
    amb += boucle(hum, 6.0, 12.0, N, xf=0.3) * (courbe([(0, -30), (e("C"), -30), (e("C") + 0.3, -40), (e("H"), -40), (e("H") + 0.3, -30), (DUR, -32)], T) * db(VOIX_DB))[:, None]
    # ---- net 1 : klaxon + passage
    kl = lire(f"{S}/en_ep65_dadsays/klaxon.wav"); drive = lire(f"{S}/en_ep61_blowout/car_drive_by.wav")
    poser(fx, kl, e("flash") - 0.02, 0.0, 0.7, -4, fi=0.003, fo=0.15)
    pk = int(np.argmax(np.abs(drive).sum(1))) / SR
    poser(fx, drive, e("flash") + 0.25 - min(pk, 1.2), max(0, pk - 1.2), pk + 1.0, -9, fi=0.2, fo=0.4)
    poser(fx, drive, e("pass2") + 0.4 - min(pk, 1.0), max(0, pk - 1.0), pk + 0.8, -16, fi=0.2, fo=0.4)
    # ---- l'aveu : bips de recul lents
    bip = bande(lire(f"{S}/cle_relais/bip.wav"), 600, None); bl = min(0.18, len(bip) / SR)
    k = 0
    while e("rev") + k * 0.55 < e("C") - 0.2:
        poser(fx, bip, e("rev") + k * 0.55, 0.0, bl, -20, fi=0.002, fo=0.04); k += 1
    # ---- coupe : passage de la voiture orange
    poser(fx, drive, e("pass3") - min(pk, 1.0), max(0, pk - 1.0), pk + 0.8, -15, fi=0.2, fo=0.4)
    # ---- net 2 : le capteur, bips rapides qui s'arrêtent net quand il parle
    for i in range(6):
        poser(fx, bip, e("D") - 0.6 + i * 0.12, 0.0, bl, -12, fi=0.002, fo=0.03)
    # ---- test AAA : un tic par passage
    tic = bande(lire(f"{S}/en_ep62_radiatorcap/clock_tick.wav"), 800, None)
    for i in range(10):
        poser(fx, tic, e("runs0") + i * (e("runs1") - e("runs0") - 0.3) / 10, 0.08, 0.2, -16, fi=0.001, fo=0.04)
    # ---- net 3 : la voiture orange passe devant le capot
    poser(fx, drive, e("pass4") - min(pk, 1.0), max(0, pk - 1.0), pk + 1.0, -6, fi=0.2, fo=0.4)
    # ---- musique
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 19
    env = courbe([(0, -80), (0.1, -80), (1.0, MB), (e("pass4") - 0.8, MB), (e("pass4") - 0.4, MB - 7), (e("pass4") + 0.6, MB - 7), (e("carton"), MB),
                  (e("carton") + 0.5, MB + 1), (DUR - 0.4, MB + 1), (DUR, -60)], T)[:, None]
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
    for nom, a0, a1 in [("klaxon", e("flash"), e("flash") + 0.4), ("capteur", e("D") - 0.6, e("D")), ("passage final", e("pass4") - 0.3, e("pass4") + 0.3), ("coupe", e("C") + 1, e("D"))]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
