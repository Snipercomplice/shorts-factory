#!/usr/bin/env python3
"""Bande-son du Reel « P avant le frein à main » (en_ep81_parkpawl, 36,8 s). Vrais enregistrements Mixkit (licence lue le
12/11, /mnt/project-files/son/*/MANIFEST.md), « Vastness » (Mixkit 292) bas et constant sous la voix, rue de jour en fond.
Trois temps nets : 0 s (le moteur de la voiture qui pousse + le levier qui cogne dans P), le CLUNK de la tige (clunk),
TORQUE LOCK (coup sourd + levier). Le reste très bas (cases cochées, envoi).
  python3 essais/park/son.py [sortie.wav]
Sources : pack_v2/src/mixkit (1566 moteur, 1535 ralenti, 369 rue, 1490 souffle, 1120 case, 2568 clic, 1107 carillon),
essence/src/2858.wav et 2857.wav (déclics métalliques), en_ep67_epbbrake/verrou_metal.wav (verrou), demarrage/src/1175.wav (vent),
essence/musique/292.mp3. Voix : voix/voix.wav à 0 s. Repères = film.html (timeline.json)."""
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
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    # ---- ambiance : rue de jour (plans de rue), presque rien dans la boîte, vent doux
    rue = bande(lire(f"{PK}/369_amb_city_light_traffic.wav"), 60, 3000); rue = boucle(rue, 3.0, 22.0, N, xf=0.8); rue /= rms(rue)
    vent = bande(lire(f"{S}/demarrage/src/1175.wav"), 80, 1500); vent = boucle(vent, 0.5, 12.5, N, xf=0.8); vent /= rms(vent)
    boite = [(e("s2"), e("s3")), (e("clunk") - 0.12, e("s5")), (e("torque") - 1.4, e("s1b"))]
    dans = np.zeros(N)
    for a, b in boite: dans = np.maximum(dans, ss(a - 0.02, a + 0.05, T) * (1 - ss(b - 0.05, b, T)))
    amb += (rue * db(VOIX_DB - 22) + vent * db(VOIX_DB - 28)) * ((1 - 0.85 * dans) * ss(0, 0.02, T))[:, None]
    # ---- net 1 (0 s) : la voiture rouge pousse en montée (moteur qui force) ; le levier cogne dans P
    mot = bande(lire(f"{PK}/1566_car_engine_start.wav"), 50, 8000); mot /= np.abs(mot).max()
    idl = bande(lire(f"{PK}/1535_car_ignition.wav"), 40, 5000); idl = boucle(idl, 5.0, 10.0, N, xf=0.4); idl /= rms(idl)
    pousse = np.zeros(N)
    for a, b in [(0.35, e("s2")), (e("s1b"), e("s6"))]: pousse = np.maximum(pousse, ss(a - 0.01, a + 0.25, T) * (1 - ss(b - 0.08, b, T)))
    fx += idl * (db(VOIX_DB - 17) * pousse)[:, None]
    poser(fx, mot, 0.45, 0.9, 3.0, -12, fi=0.15, fo=0.6)              # le moteur monte après l'éclat du levier
    poser(fx, mot, e("s1b"), 0.9, 2.0, -14, fi=0.01, fo=0.4)
    lk = lire(f"{S}/essence/src/2858.wav"); tap = lire(f"{S}/essence/src/2857.wav")
    itap = lire(f"{S}/en_ep67_epbbrake/interrupteur_tap.wav")
    poser(fx, haut(itap, 900), 0.0, 0, 0.3, 4, fi=0.0003, fo=0.06)                 # éclat net à 0 s (1-5 kHz : téléphone)
    poser(fx, haut(itap, 900), e("torque") - 0.14, 0, 0.3, 2, fi=0.0003, fo=0.06)     # éclat net de TORQUE LOCK
    for k, t0 in enumerate([0.0, 0.58, 1.12, 2.0, 2.95]):
        poser(fx, haut(tap, 700), t0, 0, 0.35, -2 - 4 * (k > 0), fi=0.0003, fo=0.05)
    # ---- coupe de la boîte : souffle d'entrée ; la tige nommée (petit déclic) ; le poids qui s'installe (grincement grave)
    poser(fx, haut(lire(f"{PK}/1490_trans_fast_whoosh.wav"), 200), e("s2") - 0.15, 0, None, -16, fi=0.01, fo=0.1)
    poser(fx, haut(tap, 900), e("steel"), 0, 0.3, -16, fi=0.0003, fo=0.05)
    poser(fx, bande(lk, None, 900), e("foot"), 0.1, 0.9, -12, fi=0.002, fo=0.3)
    # ---- le matin : le levier résiste (trois déclics), puis CLUNK (net 2)
    for k in range(3): poser(fx, haut(tap, 700), e("fights") + 0.17 + k * 0.35, 0, 0.3, -12, fi=0.0003, fo=0.05)
    vm = lire(f"{S}/en_ep67_epbbrake/verrou_metal.wav")
    m_ = np.abs(vm).max(axis=1) if vm.ndim > 1 else np.abs(vm); a_vm = int(np.argmax(m_ > 0.3 * m_.max())) / SR   # attaque réelle du verrou
    poser(fx, vm, e("clunk") - a_vm, 0, None, 2, fi=0.0003, fo=0.15)
    poser(fx, haut(lk, 900), e("clunk") - 0.229, 0.2, 0.8, -2, fi=0.0005, fo=0.15)
    # ---- un autre matin : le levier cogne, bloqué ; TORQUE LOCK (net 3 : coup sourd + éclat)
    for k in range(4): poser(fx, haut(tap, 700), e("wont") + k * 0.31, 0, 0.3, -10, fi=0.0003, fo=0.05)
    poser(fx, bande(vm, None, 1500), e("torque") - 0.14 - a_vm, 0, None, 3, fi=0.0003, fo=0.2)
    poser(fx, haut(lk, 1200), e("torque") - 0.14 - 0.229, 0.2, 0.7, -2, fi=0.0005, fo=0.15)
    # ---- carton : trois cases ; freins qui serrent ; GUIDE ; Follow ; envoi
    ck = haut(lire(f"{PK}/1120_ui_check_box.wav"), 600)
    for k in ("ck1", "ck2", "ck3"): poser(fx, ck, e(k), 0, None, -14, fi=0.0003, fo=0.05)
    poser(fx, haut(tap, 500), e("brakes"), 0, 0.35, -12, fi=0.0003, fo=0.05)
    poser(fx, haut(lire(f"{PK}/2568_ui_click_tone.wav"), 500), e("guide"), 0, None, -16, fi=0.0003, fo=0.05)
    poser(fx, haut(lire(f"{PK}/2568_ui_click_tone.wav"), 500), e("follow"), 0, None, -14, fi=0.0003, fo=0.05)
    poser(fx, haut(lire(f"{PK}/1107_ui_page_chime.wav"), 500), e("sent"), 0, None, -18, fi=0.0003, fo=0.1)
    # ---- musique : Vastness bas et constant
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 19
    env = courbe([(0, -80), (0.1, -80), (1.0, MB), (e("clunk") - 0.3, MB), (e("clunk"), MB - 6), (e("clunk") + 0.8, MB), (DUR - 0.3, MB), (DUR, -60)], T)[:, None]
    musq = m * env
    # ---- voix
    vx = lire(f"{H}/voix/voix.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("0 s levier+moteur", 0, 0.3), ("clunk", e("clunk"), e("clunk") + 0.2), ("torque lock", e("torque"), e("torque") + 0.2), ("rue S1", 0.5, 4.0)]:
        print(f"  {nom:18s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
