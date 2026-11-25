#!/usr/bin/env python3
"""Bande-son du Reel « ta clé ferme toutes les vitres » (film.html, en_ep106_keywindows). Instants = timeline.json exportée par
la scène (node tools/rendu_html.mjs essais/cle_vitres/film.html x.mp4 --timeline essais/cle_vitres/timeline.json).
Règle de mix (h 17/11) : une AMBIANCE qui porte le film + des sons NETS sur 3 moments ; R26 (h 25/11) : jamais plus de 1,2 s
sans voix ni son net.
  - ambiance : la pluie, forte dehors (crépitement sur la carrosserie + averse), qui s'étouffe un peu quand les vitres sont fermées ;
  - net 1 (`tick` × 3, `timeup`) : le compte de la recherche ;
  - net 2 (`tap`, `chirp`) : le clic du bouton, le bip de verrouillage de la voiture (la croyance : c'est tout) ;
  - net 3 (`press`, `ringfull`, `motor`, `thunk`) : le clic maintenu, la montée de l'anneau, le moteur de vitre, le joint qui se ferme ;
  - humour (`pressU`, `fall`, `press2`, `motor2`) : les vitres redescendent sous la pluie (l'averse revient), puis remontent.
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit) : /mnt/project-files/son/ (en_ep72_sinking :
pluie_vitre, vitre_electrique = Mixkit 1563 ; en_ep61_blowout : driving_rain ; cle_relais : bip ; en_ep62_radiatorcap : clock_tick ;
pack_v2 : clics d'interface). Musique « Vastness » (Mixkit 292, Stock Music Free License) ≈ −22 dB sous la voix.
  python3 essais/cle_vitres/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15


def net(x, lo=None, hi=None, avant=0.004):
    x = bande(x, lo, hi) if lo or hi else x
    m = np.abs(x).max(1) if x.ndim > 1 else np.abs(x); i = int(np.argmax(m > 0.12 * m.max())); i = max(0, i - int(avant * SR))
    x = x[i:]; return x / (np.abs(x).max() or 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2)); mot = np.zeros((N, 2))   # mot : le moteur de vitre, piste à part, baissée sous la voix
    cnt, up = e("tick"), e("timeup")
    tap, chirp, press, ringfull, motor, thunk, release = (e(k) for k in ("tap", "chirp", "press", "ringfull", "motor", "thunk", "release"))
    pressU, ringU, fall, fallstop, press2, ring2, motor2 = (e(k) for k in ("pressU", "ringU", "fall", "fallstop", "press2", "ring2", "motor2"))
    # ---- ambiance : averse (large) + crépitement sur la tôle et le verre (net, aigu, audible au téléphone)
    averse = boucle(bande(lire(f"{S}/en_ep61_blowout/driving_rain.wav"), 150, 9000), 5.0, 60.0, N + int(1.5 * SR), xf=1.5)[int(1.5 * SR):]   # sans le fondu d'entrée de la boucle : la pluie est là dès 0 s (relecture 26/11); averse /= rms(averse)
    crepit = boucle(bande(lire(f"{S}/en_ep72_sinking/pluie_vitre.wav"), 900, 11000), 2.0, 36.0, N + int(1.2 * SR), xf=1.2)[int(1.2 * SR):]; crepit /= rms(crepit)
    # les vitres fermées étouffent un peu l'averse vue de près ; elle revient quand elles redescendent
    g_av = courbe([(0, -24), (motor, -24), (thunk, -28), (fall, -28), (fallstop, -23), (motor2, -23), (DUR, -26)], T)
    amb += averse * (g_av * db(VOIX_DB))[:, None]
    amb += crepit * (courbe([(0, -27), (DUR, -27)], T) * db(VOIX_DB))[:, None]
    amb *= db(3)   # la boucle prise sans fondu sonne 3-5 dB plus bas : on rend à la pluie son niveau du mix relu
    # ---- net 1 : trois tics, le compte fini
    tic = net(lire(f"{S}/en_ep62_radiatorcap/clock_tick.wav"), 300, 9000)
    for k in EV["tick"]: poser(fx, tic, k - 0.004, 0.0, 0.2, -5, fi=0.0005, fo=0.05)
    poser(fx, net(lire(f"{S}/pack_v2/norm/ui_click_tone.wav"), 300, 6000), up - 0.004, 0.0, 0.3, -15, fi=0.001, fo=0.1, vitesse=0.8)
    # le pouce qui se pose sur le cadenas
    doux = net(lire(f"{S}/pack_v2/norm/ui_type_soft_click.wav"), 1500, 9000)
    poser(fx, doux, e("thumb") - 0.004, 0.0, 0.1, -14, fi=0.0003, fo=0.03)
    # ---- net 2 : clic bref, bip de verrouillage
    clic = net(lire(f"{S}/en_ep61_blowout/click_check.wav"), 900, 12000)
    poser(fx, clic, tap - 0.004, 0.0, 0.2, -4, fi=0.0003, fo=0.04)
    bip = net(lire(f"{S}/cle_relais/bip.wav"), 500, 9000)
    poser(fx, bip, chirp - 0.004, 0.0, 0.5, -13, fi=0.001, fo=0.12)
    # ---- net 3 : clic maintenu, l'anneau qui monte (glissé discret), le moteur de vitre, le joint qui se ferme
    poser(fx, clic, press - 0.004, 0.0, 0.2, -3, fi=0.0003, fo=0.04)
    poser(fx, net(lire(f"{S}/pack_v2/norm/trans_tech_slide.wav"), 400, 8000), press + 0.05, 0.0, ringfull - press, -20, fi=0.05, fo=0.15)
    poser(fx, net(lire(f"{S}/pack_v2/norm/ui_click_tone.wav"), 500, 7000), ringfull - 0.004, 0.0, 0.3, -12, fi=0.001, fo=0.1)
    moteur = bande(lire(f"{S}/en_ep72_sinking/vitre_electrique.wav"), 300, 6000); moteur /= (np.abs(moteur).max() or 1); moteur = np.tanh(4 * moteur) / np.tanh(4)   # compressé : le gémissement du moteur doit s'entendre sous la voix au téléphone
    dm = thunk - motor
    poser(mot, moteur, motor, 0.1, 0.1 + dm, -4, fi=0.06, fo=0.08)
    poser(mot, moteur, motor + 0.03, 0.4, 0.4 + dm - 0.03, -11, fi=0.06, fo=0.08)   # la seconde portière, un peu derrière
    ferme = net(lire(f"{S}/en_ep61_blowout/door_slam.wav"), 600, 9000)
    poser(fx, ferme, thunk - 0.004, 0.0, 0.35, -20, fi=0.001, fo=0.12)
    poser(fx, doux, release - 0.004, 0.0, 0.1, -16, fi=0.0003, fo=0.03)
    # ---- humour : déverrouiller maintenu, les vitres descendent, « Not tonight » : elles remontent
    poser(fx, clic, pressU - 0.004, 0.0, 0.2, -4, fi=0.0003, fo=0.04)
    poser(fx, net(lire(f"{S}/pack_v2/norm/ui_click_tone.wav"), 500, 7000), ringU - 0.004, 0.0, 0.3, -12, fi=0.001, fo=0.1)
    poser(mot, moteur, fall, 1.0, 1.0 + (fallstop - fall), -4, fi=0.04, fo=0.08, vitesse=1.15)
    poser(fx, clic, press2 - 0.004, 0.0, 0.2, -4, fi=0.0003, fo=0.04)
    poser(mot, moteur, motor2, 0.1, 0.1 + (DUR - motor2), -5, fi=0.06, fo=0.05)
    # ---- musique : Vastness, tenue, retirée pendant le compte, revient au maintien
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 22
    env = courbe([(0, -80), (0.3, -80), (1.4, MB), (cnt - 0.1, MB), (cnt + 0.1, -70), (up + 0.2, -70), (up + 1.2, MB), (press, MB), (ringfull, MB + 2), (thunk + 0.5, MB + 3), (DUR - 0.4, MB + 2), (DUR, -60)], T)[:, None]
    musq = m * env
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-8); ducking(mot, np.zeros_like(mot), vx, amb_db=-9)   # le moteur remonte dans les blancs (19,9 s, 24,9 s)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    fx += mot; mix = musq + amb + fx + voixm
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("pluie", 0.3, 2.5), ("tics", cnt, cnt + 0.2), ("bip", chirp, chirp + 0.3), ("moteur", motor + 0.5, thunk - 0.5), ("chute", fall, fallstop), ("fin", DUR - 0.8, DUR - 0.1)]:
        print(f"  {nom:10s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.5:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
