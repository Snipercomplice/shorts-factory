#!/usr/bin/env python3
"""Bande-son du Reel « volant bloqué v2 » (film.html, en_ep78_wheellock2). Instants = timeline.json exportée par la scène
(node tools/rendu_html.mjs essais/volant_v2/film.html x.mp4 --timeline essais/volant_v2/timeline.json).
Règle son de h (17/11 12:16) et consigne du 18/11 : une AMBIANCE de nuit qui sublime + des sons NETS sur 3 moments seulement :
  - ambiance : nuit d'hiver dans l'allée, entendue de l'habitacle : vent (Mixkit 1175) et circulation lointaine (Mixkit 369),
    filtrés par la caisse ; reculent dans la coupe de la colonne ; « Vastness » (Mixkit 292) ≈ −20 dB sous la voix ;
  - net 1 (0,06 s) : le clac de la clé qui bute : éclat d'interrupteur + verrou métallique (Mixkit 2858), tintement de
    trousseau (1558) ; les deux butées suivantes à peine audibles ;
  - net 2 (`drop`) : le pêne claque dans son cran : verrou métallique (2858) + coup sourd court (2857) ;
  - net 3 (`start`) : démarreur et moteur qui prend (Mixkit 1559), puis ralenti (1535) jusqu'à la fin ; la musique se
    retire juste avant (creux) et revient au carton.
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/
pack_v2/src/mixkit/, essence/src/, essence/musique/292.mp3, demarrage/src/1175.wav, en_ep67_epbbrake/interrupteur_tap.wav.
  python3 essais/volant_v2/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; PK = f"{S}/pack_v2/src/mixkit"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
haut = lambda x, f=300: bande(x, f, None)
def st(x): return np.stack([x, x], 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    # ---- ambiance : nuit dans l'allée, à travers la caisse ; recule dans la colonne (dive → E), revient à la sortie
    vent = bande(lire(f"{S}/demarrage/src/1175.wav"), 60, 700); vent = boucle(vent, 0.5, 12.5, N, xf=0.8); vent /= rms(vent)
    rue = bande(lire(f"{PK}/369_amb_city_light_traffic.wav"), 50, 1400); rue = boucle(rue, 3.0, 22.0, N, xf=0.8); rue /= rms(rue)
    dedans = courbe([(0, 0), (e("dive"), 0), (e("dive") + 0.8, -5), (e("E"), -5), (e("key"), 0), (DUR, 0)], T)
    amb += (vent * db(VOIX_DB - 21) + rue * db(VOIX_DB - 25)) * (dedans * ss(0, 0.03, T))[:, None]
    # ---- net 1 : la clé bute (clac) à 0,06 s ; butées 2 et 3 très bas
    lk = lire(f"{S}/essence/src/2858.wav"); tap = lire(f"{S}/en_ep67_epbbrake/interrupteur_tap.wav")
    ky = bande(lire(f"{PK}/1558_car_keys.wav"), 200, 12000)
    b0 = e("bump0")
    poser(fx, haut(tap, 900), b0 - 0.001, 0, 0.3, 4, fi=0.0003, fo=0.06)              # éclat net du contact (1-5 kHz : téléphone)
    poser(fx, haut(lk, 900), b0 - 0.029, 0.2, 0.75, 0, fi=0.0005, fo=0.15)            # pic de 2858 (0,229 s) sur l'image
    poser(fx, ky, b0 + 0.02, 0.57, 1.1, -12, fi=0.01, fo=0.2)                         # le trousseau tinte après le choc
    for k in ("bump1", "bump2"):
        poser(fx, tap, e(k) - 0.001, 0, 0.2, -20, fi=0.0003, fo=0.05)
    # ---- net 2 : le pêne claque dans le cran
    poser(fx, haut(lk, 400), e("drop") - 0.029, 0.2, 0.9, 5, fi=0.0005, fo=0.2)
    poser(fx, bande(lire(f"{S}/essence/src/2857.wav"), None, 1500), e("drop") - 0.09, 0, 0.5, -7, fi=0.0005, fo=0.1)
    # ---- net 3 : démarreur et moteur (1559 : lancement 0,25-0,93 s, le moteur prend à 0,93 s), ralenti ensuite ; à l'image la
    # clé passe sur START à start + 0,12 s et les phares s'allument à start + 0,15 s : on garde la fin du lancement (0,72 s)
    stt = bande(lire(f"{PK}/1559_car_start_ignition.wav"), 150, None); stt /= np.abs(stt).max()
    t_st = e("start")
    dem = np.zeros((N, 2)); poser(dem, stt, t_st, 0.72, 3.6, -12, fi=0.004, fo=0.8)   # se range sous « Engine on » (ducking plus bas)
    idl = bande(lire(f"{PK}/1535_car_ignition.wav"), 40, 5000); idl = boucle(idl, 5.0, 10.0, N, xf=0.4); idl /= rms(idl)
    g_idl = db(VOIX_DB - 15) * ss(e("beams") + 1.2, e("beams") + 2.2, T)
    fx += idl * g_idl[:, None]
    # ---- musique : Vastness en fond, se retire avant le démarrage (creux), revient au carton
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 19
    env = courbe([(0, -80), (0.15, -80), (1.2, MB), (e("E"), MB), (e("key"), MB - 5), (e("beams"), MB - 7), (e("carton"), MB - 7),
                  (e("carton") + 0.6, MB + 1), (DUR - 0.4, MB + 1), (DUR, -60)], T)[:, None]
    musq = m * env
    # ---- voix (voix_montee.wav part déjà à 0 s, mêmes temps que le film)
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6); ducking(dem, np.zeros((N, 2)), vx, amb_db=-5, fx_db=0); fx += dem
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("clac clé", b0, b0 + 0.15), ("pêne", e("drop"), e("drop") + 0.15), ("démarreur", t_st, e("beams")),
                        ("moteur prend", e("beams"), e("beams") + 0.6), ("allée plan A", 0.5, 4.5), ("colonne", e("rewind") + 1, e("E"))]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
