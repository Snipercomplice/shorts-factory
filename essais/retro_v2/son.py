#!/usr/bin/env python3
"""Bande-son du Reel « rétroviseur jour/nuit v2 » (film.html, en_ep81_mirrortab2). Instants = timeline.json exportée par la scène.
Règle son de h (17/11) : une AMBIANCE de nuit qui sublime + des sons NETS sur 3 moments seulement :
  - ambiance : roulement de nuit entendu de l'habitacle (Mixkit 1621, pneus) + circulation lointaine (369), filtrés par la caisse ;
    reculent dans la coupe ; « Vastness » (Mixkit 292) ≈ −20 dB sous la voix ;
  - net 1 (`on`, 0,06 s) : les phares de derrière frappent le rétro : éclat d'interrupteur (feux de route) + souffle d'une voiture
    qui arrive (1490, 1538) ;
  - net 2 (`shove`) : la main pousse le boîtier : coup plastique court (interrupteur grave + 2857) ;
  - net 3 (`flip`) : le clic de la languette (Mixkit 2585, « light switch tap ») ; au pic (`pic`) la musique revient, sans 4e son net.
Enregistrements (Mixkit Sound Effects Free License, sans crédit, lue le 12/11) : /mnt/project-files/son/ pack_v2/src/mixkit/,
retro/src/2585.wav, pneus/src/1621.wav, essence/src/2857.wav, essence/musique/292.mp3, en_ep67_epbbrake/interrupteur_tap.wav.
  python3 essais/retro_v2/son.py sortie.wav"""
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
    # ---- ambiance : on roule de nuit ; recule dans la coupe (dive → E), revient à la sortie
    roul = bande(lire(f"{S}/pneus/src/1621.wav"), 50, 900); roul = boucle(roul, 0.5, 8.0, N, xf=0.8); roul /= rms(roul)
    rue = bande(lire(f"{PK}/369_amb_city_light_traffic.wav"), 50, 1400); rue = boucle(rue, 3.0, 22.0, N, xf=0.8); rue /= rms(rue)
    dedans = courbe([(0, 0), (e("dive"), 0), (e("dive") + 0.8, -6), (e("E"), -6), (e("pic"), 0), (DUR, 0)], T)
    amb += (roul * db(VOIX_DB - 19) + rue * db(VOIX_DB - 27)) * (dedans * ss(0, 0.03, T))[:, None]
    # ---- net 1 : les phares frappent le rétro (0,06 s)
    tap = lire(f"{S}/en_ep67_epbbrake/interrupteur_tap.wav")
    t0 = e("on")
    poser(fx, haut(tap, 1200), t0 - 0.001, 0, 0.25, 4, fi=0.0003, fo=0.05)
    wh = bande(lire(f"{PK}/1490_trans_fast_whoosh.wav"), 400, 9000); poser(fx, wh, t0 + 0.05, 0, 1.2, -11, fi=0.06, fo=0.4)
    dby = bande(lire(f"{PK}/1538_car_fast_drive_by.wav"), 80, 6000); poser(fx, dby, t0 + 0.15, 0.0, 2.6, -14, fi=0.3, fo=1.2)
    # ---- net 2 : la main pousse le boîtier (coup plastique)
    poser(fx, haut(tap, 900), e("shove") + 0.12, 0, 0.25, 3, fi=0.0003, fo=0.06)
    poser(fx, bande(lire(f"{S}/essence/src/2857.wav"), None, 1500), e("shove") + 0.11, 0, 0.3, -16, fi=0.0005, fo=0.1)
    # le rétro revient (doux)
    poser(fx, bande(tap, 300, 4000), e("back") + 0.2, 0, 0.2, -14, fi=0.0003, fo=0.05)
    # ---- net 3 : clic de la languette
    clic = lire(f"{S}/retro/src/2585.wav")
    poser(fx, haut(clic, 700), e("flip") - 0.002, 0, 0.5, 4, fi=0.0003, fo=0.1)
    # ---- musique : Vastness en fond, creux avant le pic, revient au pic
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 19
    env = courbe([(0, -80), (0.15, -80), (1.2, MB), (e("flip"), MB), (e("pic") - 0.6, MB - 6), (e("pic"), MB - 6),
                  (e("pic") + 0.5, MB + 1), (DUR - 0.4, MB + 1), (DUR, -60)], T)[:, None]
    musq = m * env
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("phares", t0, t0 + 0.2), ("poussé", e("shove") + 0.08, e("shove") + 0.3), ("languette", e("flip"), e("flip") + 0.15),
                        ("route plan A", 0.5, 3.9), ("coupe", e("dive") + 1, e("E"))]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
