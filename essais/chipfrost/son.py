#!/usr/bin/env python3
"""Bande-son du Reel « l'éclat au premier gel » (ép. 145, 30,6 s). Instants lus dans timeline.json (window.timeline() de film.html).
Enregistrements Mixkit seulement (h 3/12) : vent d'hiver 1175 (nuit), oiseaux du matin 2472 (fin), verre 759 (attaque seule,
filtrée : la fissure), glaçons 2834 (la glace qui se forme), whoosh 1490 (plongée dans le verre), souffle 1461 (le gravillon
qui disparaît, la raclette). Provenance : episodes/en_ep145_chipfrost/sons.json. Pas de musique.

  node tools/rendu_html.mjs essais/chipfrost/film.html x --frames 0 --out /tmp/x --timeline essais/chipfrost/timeline.json
  python3 essais/chipfrost/son.py sortie.wav [voix.mp3]
  Mixage final (crête vraie sous -1 dBTP, juge film du 10/12) :
  ffmpeg -i muet.mp4 -i sortie.wav -c:v copy -af "volume=-1.5dB,alimiter=limit=0.85:level=false" -c:a aac -b:a 192k -shortest film.mp4
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son/en_ep145_chipfrost"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json")
DUR = 30.6; N = int(SR * DUR); T = np.arange(N) / SR


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    voix = sys.argv[2] if len(sys.argv) > 2 else os.path.join(H, "..", "..", "episodes", "en_ep145_chipfrost", "voix.mp3")
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    m = EV["matin"][0]
    # 1. nuit : vent d'hiver bas jusqu'au matin ; matin : oiseaux, doux
    w = lire(f"{S}/vent_hiver.wav"); w = bande(boucle(w, 0.5, 12.5, N, 0.8), 80, 6000); w /= rms(w)
    amb += w * courbe([(0, -30), (m - 0.3, -30), (m + 0.6, -70), (DUR, -70)], T)[:, None]
    b = lire(f"{S}/oiseaux_matin.wav", ss=20); b = b[:N]; b = np.pad(b, ((0, N - len(b)), (0, 0))); b = np.roll(b, int(m * SR), 0); b /= rms(b)
    amb += b * courbe([(0, -80), (m, -80), (m + 0.8, -30), (DUR - 0.5, -30), (DUR, -60)], T)[:, None]
    # 2. la fissure : l'attaque du verre 759, sans le fracas (0,3 s), filtrée vers l'aigu ; deux fois
    v = norm(bande(lire(f"{S}/verre.wav"), 1800, None))
    for t in EV["fissure"]: poser(fx, v, t, 0.0, 0.35, -8, fi=0.001, fo=0.15, vitesse=1.3)
    for t in EV["fissure2"]: poser(fx, v, t, 0.0, 0.35, -6, fi=0.001, fo=0.15, vitesse=1.1)
    # 3. fausses pistes : souffle court quand le gravillon disparaît et quand la raclette entre
    sf = norm(lire(f"{S}/souffle.wav"))
    for t in EV["gravillon"] + EV["raclette"]: poser(fx, sf, t - 0.2, 0.0, None, -18)
    # 4. plongée dans le verre : whoosh
    wh = norm(lire(f"{S}/whoosh.wav"))
    for t in EV["plongee"]: poser(fx, wh, t - 0.5, 0.0, None, -16)
    # 5. la glace se forme : cliquetis de glaçons filtrés, ralentis
    gl = norm(bande(lire(f"{S}/glacons.wav"), 900, 9000))
    for t in EV["gel"]: poser(fx, gl, t - 0.3, 0.0, 1.6, -16, fi=0.05, fo=0.4, vitesse=0.8)
    # 6. voix à 0 s, ambiance et bruitages baissés sous elle
    vx = lire(voix, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    ecrire(amb + fx + voixm, sortie); print(sortie)


if __name__ == "__main__":
    main()
