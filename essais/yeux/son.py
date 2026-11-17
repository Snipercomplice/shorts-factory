#!/usr/bin/env python3
"""Bande-son de l'expérience hors niche « In a mirror, your eyes never move » (film.html). Instants = timeline.json exportée par la scène.
Le son raconte la salle de bains calme (air de la pièce, tic-tac de l'horloge plantée au mur dès 0 s), les sauts des yeux (un « tk » sourd, à peine
audible), le ralenti (souffle), la bande de film (cliquetis de projecteur qui suit la vitesse des images, coup de ciseau à chaque image floue
supprimée), le trou et l'image qui recule, puis l'horloge dont le tic suivant arrive EN RETARD (silence de 1,35 s), le téléphone et le « CAUGHT ».
Synthèse numpy : air, tic-tac, sauts, cliquetis, ciseaux (pas de « tic-tac » Mixkit téléchargeable depuis le cloud : page protégée).
Mixkit (Mixkit Sound Effects Free License, sans crédit) : pack_v2 trans_small_sweep, trans_tech_slide, trans_fast_whoosh, ui_check_box ;
musique « Vastness » (292) en nappe très basse.
  node tools/rendu_html.mjs essais/yeux/film.html x --frames 0 --out /tmp/x --timeline essais/yeux/timeline.json
  python3 essais/yeux/son.py sortie.wav"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P2 = f"{S}/pack_v2/norm"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = json.load(open(f"{H}/timeline.json"))["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.3          # film.html : VD
rng = np.random.default_rng(7)


def tic(seed=0, f=3100):
    """Tic d'horloge murale : clic de bruit très court + résonance métallique amortie."""
    n = int(0.06 * SR); u = np.arange(n) / SR; r = np.random.default_rng(seed)
    clic = bande(r.standard_normal(n), 1500, 9000) * np.exp(-u * 600)
    res = np.sin(2 * np.pi * f * u) * np.exp(-u * 160) * 0.5 + np.sin(2 * np.pi * f * 1.52 * u) * np.exp(-u * 220) * 0.25
    x = norm(clic + res); return np.stack([x, x], 1)


def tk(seed=1):
    """Saut des yeux : petit choc sourd (bruit filtré bas), jamais un bruitage de dessin animé."""
    n = int(0.05 * SR); u = np.arange(n) / SR; r = np.random.default_rng(seed)
    x = norm(bande(r.standard_normal(n), 120, 1200) * np.exp(-u * 140)); return np.stack([x, x], 1)


def cliquet(seed=2):
    """Une image qui passe dans le projecteur."""
    n = int(0.03 * SR); u = np.arange(n) / SR; r = np.random.default_rng(seed)
    x = norm(bande(r.standard_normal(n), 900, 6000) * np.exp(-u * 300)); return np.stack([x, x], 1)


def ciseau(seed=3):
    """Image floue supprimée : coupe sèche, aiguë et brève."""
    n = int(0.09 * SR); u = np.arange(n) / SR; r = np.random.default_rng(seed)
    x = norm(bande(r.standard_normal(n), 2500, 11000) * (np.exp(-u * 90) + 0.6 * np.exp(-np.abs(u - 0.03) * 400))); return np.stack([x, x], 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    split, strip, ccut, pcut, card = e("split"), e("strip"), e("clockCut"), e("phone"), e("card")
    mirror = (((T < split) | ((T >= ccut) & (T < pcut))).astype(float))
    # 1. musique très basse
    mu = lire(f"{S}/essence/musique/292.mp3"); o = int(10 * SR)
    m = mu[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    g0 = e("glance")
    amb += m * courbe([(0, -50), (1.0, -42), (g0 - 0.2, -42), (g0 + 0.1, -56), (g0 + 1.35, -56), (g0 + 1.6, -42), (DUR - 0.5, -38), (DUR, -60)], T)[:, None]
    # 2. air de la salle de bains (miroir), plus sec et plus sombre dans la bande de film
    air = bande(rng.standard_normal((N, 2)), 100, 1800); air /= rms(air)
    amb += air * (db(-54) * mirror + db(-60) * (1 - mirror))[:, None]
    # 3. tic-tac de l'horloge (plantée dès 0 s) ; le tic d'après le coup d'œil arrive en retard (silence voulu)
    for i, t in enumerate(EV["tick"]):
        poser(fx, tic(i, 3100 if i % 2 else 2700), t, 0, None, -26 if t < split else -22, fi=0.0005, fo=0.02)
    # 4. sauts des yeux (miroir et bandeau « YOU SEE ») ; ralenti = souffle
    for k in ("snapL", "snapR", "snapB"):
        for i, t in enumerate(EV.get(k, [])): poser(fx, tk(i), t, 0, None, -30, fi=0.0005, fo=0.02)
    sw = norm(lire(f"{P2}/trans_small_sweep.wav"))
    for t in EV["slow"]: poser(fx, bande(sw, 200, 4000), t - 0.05, 0, 0.6, -30, vitesse=0.8)
    poser(fx, norm(lire(f"{P2}/trans_fast_whoosh.wav")), split - 0.05, 0, 0.5, -28)
    # 5. bande de film : cliquetis à chaque image, ciseaux sur les images floues, arrêt, image qui recule et s'étire
    for i, t in enumerate(EV.get("pass", [])): poser(fx, cliquet(i % 5), t, 0, None, -31, fi=0.0005, fo=0.01)
    whir = bande(rng.standard_normal((N, 2)), 400, 3000); whir /= rms(whir)
    instrip = ((T >= strip) & (T < e("stop"))).astype(float) * (0.5 + 0.5 * ((T >= e("cnt0")) & (T < e("cnt1") + 0.3)))
    instrip = moyenne(instrip, int(0.2 * SR))
    fx += whir * (db(-50) * instrip)[:, None]
    for i, t in enumerate(EV.get("del", [])): poser(fx, ciseau(i), t, 0, None, -27, fi=0.0005, fo=0.02)
    if "delAll" in EV: poser(fx, ciseau(9), e("delAll"), 0, None, -24, fi=0.0005, fo=0.02)
    poser(fx, tock(260, 0.16), e("stop"), 0, None, -20)
    poser(fx, tock(620, 0.1), e("next"), 0, None, -26)
    ts = norm(lire(f"{P2}/trans_tech_slide.wav"))
    poser(fx, bande(ts, 200, 6000), e("fill"), 0, 0.7, -26)
    poser(fx, whoosh(0.7, 300, 2500, seed=4), e("stretch"), 0, None, -24)
    # 6. horloge : coup d'œil
    poser(fx, bande(sw, 300, 5000), g0 - 0.03, 0, 0.35, -30, vitesse=1.3)
    # 7. téléphone : il monte, « PAST » (rembobinage), glissements des yeux, CAUGHT, carton
    poser(fx, bande(ts, 150, 5000), pcut, 0, 0.6, -24)
    wh = norm(lire(f"{P2}/trans_fast_whoosh.wav"))
    poser(fx, norm(bande(wh[::-1].copy(), 300, 4000)), e("past") - 0.25, 0, 0.45, -28)
    for t in EV["sweep"]: poser(fx, bande(sw, 300, 5000), t - 0.02, 0, 0.4, -30, vitesse=1.15)
    poser(fx, norm(lire(f"{P2}/ui_check_box.wav")), e("caught"), 0, None, -20)
    poser(fx, tock(480), card, 0, None, -16)
    # 8. voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx, amb_db=-6, fx_db=-3)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("tic miroir", EV["tick"][0], EV["tick"][0] + 0.05), ("saut yeux", EV["snapL"][0], EV["snapL"][0] + 0.04), ("projecteur", strip + 0.5, strip + 1.5),
                        ("ciseaux", EV["del"][0] if EV.get("del") else strip, (EV["del"][0] if EV.get("del") else strip) + 0.06), ("tic horloge", ccut + 0.3, ccut + 0.35),
                        ("CAUGHT", e("caught"), e("caught") + 0.2)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:12s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
