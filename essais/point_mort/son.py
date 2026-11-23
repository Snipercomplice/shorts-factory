#!/usr/bin/env python3
"""Bande-son du Reel test « En descente : N ou D ? » (22 s, sans voix). Instants lus dans timeline.json (window.timeline() de film.html).
Mixkit (licence lue le 12/11, ../jasmin/preuves/) : moteur au ralenti 1535 (boucle 6,0-9,0 s : niveau et régime constants, ~90 Hz ; 1561 montait en régime, relevé par h 23/11), clic mécanique 1131
(le levier), vent de montagne 1267 très bas, musique « Vastness » 292. Synthèse (tools/son_canvas.py) : tic d'hésitation, goutte tous les 3 mL,
pings du 0 mL, tocks du pourquoi et du verdict.
Moment conçu : côté N on ENTEND le moteur brûler (ralenti + une goutte qui tombe tous les 3 mL) ; côté D le moteur se tait, seules la route
et la musique restent ; le 0 mL sonne clair.
  node tools/rendu_html.mjs essais/point_mort/film.html essais/point_mort/muet.mp4 --timeline essais/point_mort/timeline.json
  python3 essais/point_mort/son.py essais/point_mort/mix.wav
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json")
DUR = 22.0; N = int(SR * DUR); T = np.arange(N) / SR

def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    w = lire(f"{S}/pack_v1/norm/wind_3_mountain_32s.wav"); w = bande(boucle(w, 0.5, 20, N, 0.8), 80, 4000); w /= rms(w)
    amb += w * courbe([(0, -36), (21.0, -36), (22, -60)], T)[:, None]
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    amb += m * courbe([(0, -30), (2.0, -27), (18.4, -27), (18.8, -22), (21.4, -24), (22, -60)], T)[:, None]
    # hésitation sur le levier (0-2 s) puis clic du levier au raccord
    for t in EV.get("hesite", []):
        if t < 1.7: poser(fx, tock(620, 0.08), t, 0, None, -24)
    clk = norm(lire(f"{S}/essence/src/1131.wav"))
    for t in EV["clic"]: poser(fx, clk, t - 0.10, 0.0, 0.35, -7, fi=0.001)
    # côté N : le moteur tourne au ralenti pendant toute la descente
    eng = lire(f"{S}/pack_v2/src/mixkit/1535_car_ignition.wav"); eng = bande(eng, 40, 6000)
    t0, t1 = EV["moteur_n"][0] - 0.4, EV["fin_n"][0] + 0.2
    loop = boucle(eng, 6.0, 9.0, int((t1 - t0 + 0.6) * SR), 0.4); loop /= rms(loop)
    env = courbe([(0, -60), (0.4, -21), (t1 - t0 - 0.3, -21), (t1 - t0 + 0.4, -60)], np.arange(len(loop)) / SR)
    poser(fx, loop * env[:, None], t0, 0, None, 0, fi=0.01, fo=0.2)
    # une goutte tous les 3 mL
    for i, t in enumerate(EV.get("goutte", [])): poser(fx, ping(880 + 20 * i, 0.18, 22, 0.1), t, 0, None, -21)
    # côté D : le moteur tourne aussi (entraîné par les roues, régime un peu plus haut) mais AUCUNE goutte : ce qui change, c'est l'essence
    t0d, t1d = EV["roule_d"][0] - 0.3, EV["zero"][0] + 0.3
    lpd = boucle(eng, 6.0, 9.0, int((t1d - t0d + 0.6) * SR), 0.4); lpd /= rms(lpd)
    envd = courbe([(0, -60), (0.4, -23), (t1d - t0d - 0.3, -23), (t1d - t0d + 0.4, -60)], np.arange(len(lpd)) / SR)
    poser(fx, lpd * envd[:, None], t0d, 0, None, 0, fi=0.01, fo=0.2, vitesse=1.25)
    for t in EV.get("roule_d", []): poser(fx, whoosh(4.0, 150, 1200, seed=3), t, 0, None, -27)
    # le 0 mL
    for t in EV["zero"]: poser(fx, ping(1046.5, 0.6, 7), t, 0, None, -13); poser(fx, ping(1568.0, 0.8, 6), t + 0.12, 0, None, -15)
    for t in EV.get("pourquoi", []): poser(fx, tock(480), t, 0, None, -14); poser(fx, tock(520), t + 1.0, 0, None, -14)
    for t in EV["verdict"]: poser(fx, clk, t - 0.10, 0.0, 0.35, -9, fi=0.001); poser(fx, tock(170, 0.25), t, 0, None, -8); poser(fx, ping(784, 0.9, 5), t + 0.05, 0, None, -16)
    ecrire(amb + fx, sortie)

if __name__ == "__main__":
    main()
