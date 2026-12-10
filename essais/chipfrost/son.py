#!/usr/bin/env python3
"""Bande-son du Reel « l'éclat au premier gel » v3 (ép. 145, 30,4 s, plan de reprise de Muse, issue 698). Instants lus dans
timeline.json (window.timeline() de film.html). Enregistrements Mixkit seulement (h 3/12), provenance dans
episodes/en_ep145_chipfrost/sons.json : vent d'hiver 1175 (nuit), oiseaux du matin 2472 (matin, été de la résine), verre 759
(attaque seule, filtrée : les fissures), glaçons 2834 (la glace qui se forme), whoosh 1490 (le pari, la plongée dans le verre),
souffle 1461 (les fausses pistes qui tombent), pop 2364 (caillou, raclette, « 60 % » qui entrent), goutte 1879 (l'eau qui
entre, la résine). Musique : Mixkit 168 « Staring at the Night Sky », de 0 s au fondu du hook seulement (R12), grave coupé.
Pendant les deux silences (pari, avant la résine), l'ambiance baisse de 16 dB pour que le silence s'entende.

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
EV = evenements(os.environ.get("TIMELINE", f"{H}/timeline.json"))   # TIMELINE=… : autre voix (VOIX=charon)
DUR = EV["duree"][0] if "duree" in EV else 30.4; N = int(SR * DUR); T = np.arange(N) / SR
e = lambda k: EV[k][0]


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    voix = sys.argv[2] if len(sys.argv) > 2 else os.path.join(H, "..", "..", "episodes", "en_ep145_chipfrost", "voix.mp3")
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    m, p, q, nu, pl, si, fi = e("matin"), e("whoosh"), e("pause_pari"), e("nuit"), e("plongee"), e("silence"), e("fin")
    re = e("goutte") - 1.2                                    # début du plan de la résine
    # 1. ambiances : vent la nuit (début, indice), oiseaux le matin ; le verre en coupe n'a que le vent, bas
    w = lire(f"{S}/vent_hiver.wav"); w = bande(boucle(w, 0.5, 12.5, N, 0.8), 80, 6000); w /= rms(w)
    amb += w * courbe([(0, -30), (m - 0.2, -30), (m + 0.4, -75), (nu + 0.15, -75), (nu + 0.5, -32), (pl, -32), (pl + 0.6, -44),
                       (si, -44), (si + 0.4, -80), (DUR, -80)], T)[:, None]
    b = lire(f"{S}/oiseaux_matin.wav", ss=17); b = b[:N]; b = np.pad(b, ((0, N - len(b)), (0, 0))); b /= rms(b)
    amb += b * courbe([(0, -80), (m, -80), (m + 0.6, -30), (q - 0.1, -30), (q + 0.15, -64), (nu, -64), (nu + 0.2, -80),
                       (si, -80), (si + 0.5, -48), (re, -48), (re + 0.3, -34), (fi, -34), (fi + 0.4, -80), (DUR, -80)], T)[:, None]
    # oiseaux de la fin : un passage dense de l'enregistrement (45,5 s), pour que la dernière seconde ne soit jamais muette
    b2 = lire(f"{S}/oiseaux_matin.wav", ss=45.5); b2 = b2[:N]; b2 = np.pad(b2, ((0, N - len(b2)), (0, 0))); b2 = np.roll(b2, int(fi * SR), 0); b2 /= rms(b2)
    amb += b2 * courbe([(0, -90), (fi, -90), (fi + 0.4, -32), (DUR - 0.3, -32), (DUR, -55)], T)[:, None]
    # 2. musique du hook, de 0 s au fondu (R12), sans grave pour ne pas boucher la fissure
    mus = musique_hook(lire(f"{S}/musique_nuit.mp3"), N, gain_db=-24, a=7.0, lo=140)
    ecrire_musique(mus, H); amb += mus
    # 3. les fissures : attaque du verre 759 (0,35 s), filtrée vers l'aigu
    v = norm(bande(lire(f"{S}/verre.wav"), 1800, None))
    poser(fx, v, e("fissure"), 0.0, 0.35, -8, fi=0.001, fo=0.15, vitesse=1.3)
    poser(fx, v, e("fissure2"), 0.0, 0.35, -6, fi=0.001, fo=0.15, vitesse=1.1)
    # 4. fausses pistes : pop à l'entrée, souffle quand elles tombent ; « 60 % » entre sur un pop
    po = norm(lire(f"{S}/pop.wav")); sf = norm(lire(f"{S}/souffle.wav"))
    for k in ("caillou", "raclette", "soixante"): poser(fx, po, e(k), 0.0, None, -14)
    for k in ("caillou_tombe", "raclette_tombe"): poser(fx, sf, e(k) - 0.1, 0.0, None, -20)
    # 5. whoosh au pari et à la plongée dans le verre
    wh = norm(lire(f"{S}/whoosh.wav"))
    poser(fx, wh, p - 0.35, 0.0, None, -18); poser(fx, wh, pl - 0.45, 0.0, None, -16)
    # 6. l'eau entre (une goutte, basse), la glace se forme (glaçons filtrés, ralentis), la résine tombe (la même goutte, nette)
    go = norm(lire(f"{S}/goutte.wav"))
    poser(fx, go, e("eau") - 0.02, 0.97, 1.12, -18, fi=0.002, fo=0.05, vitesse=0.85)
    gl = norm(bande(lire(f"{S}/glacons.wav"), 900, 9000))
    poser(fx, gl, e("gel") - 0.3, 0.0, 1.6, -16, fi=0.05, fo=0.4, vitesse=0.8)
    poser(fx, go, e("goutte") - 0.02, 0.97, 1.12, -9, fi=0.002, fo=0.05)
    # 7. voix à 0 s, ambiance et bruitages baissés sous elle
    vx = lire(voix, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    ecrire(amb + fx + voixm, sortie); print(sortie)


if __name__ == "__main__":
    main()
