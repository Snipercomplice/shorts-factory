#!/usr/bin/env python3
"""Bande-son du Reel « la pédale de frein dure » (film.html, 30,9 s depuis la v2). Instants = timeline.json exportée par la scène.
Consignes de h (16/11) : « pshh » pneumatique satisfaisant au premier appui (0 s) ; sur « turns to stone », le dernier appui fait une butée
sourde, métallique et lourde (« thud ») : on doit entendre que la pédale est devenue du béton. Sons réels texturés, rien d'enfantin.
Souffles pneumatiques : synthèse numpy (bruit filtré, attaque 4 ms, filtre qui se referme : l'air qui passe la valve), puisque Mixkit
refusait les recherches ce soir (429) ; thud = enregistrement Mixkit 1564 (portière, licence lue le 12/11) filtré grave + résonance
métallique inharmonique maison. Démarrage moteur Mixkit (pack_v2 car_engine_start), ralenti en synthèse calé sur l'état moteur de l'image.
Musique Mixkit « Vastness » (292) en nappe très basse. Clic du bouton ui_option_select ; rembobinage = whoosh 1490 inversé.
  node tools/rendu_html.mjs essais/pedale_dure/film.html x --frames 0 --out /tmp/x --timeline essais/pedale_dure/timeline.json
  python3 essais/pedale_dure/son.py sortie.wav"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P2 = f"{S}/pack_v2/norm"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
import json as _j; DUR = _j.load(open(f"{H}/timeline.json"))["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.45 * 1.253 / 1.12   # v2 : voix ×1,12, film ralenti du même rapport (film.html, KT)
rng = np.random.default_rng(17)


def pshh(dur=0.55, force=1.0, seed=1, aigu=1.0):
    """Souffle pneumatique : bruit large qui se referme (9 kHz → 1,5 kHz), attaque 4 ms, décroissance ; + petit « tok » grave de la valve."""
    n = int(dur * SR); u = np.arange(n) / SR; r = np.random.default_rng(seed)
    x = np.zeros((n, 2)); w = r.standard_normal((n, 2))
    for k, (lo, hi) in enumerate([(2500, 9000), (1500, 5000), (700, 2500)]):    # trois bandes qui s'éteignent l'une après l'autre
        env = np.exp(-u * (14 - 4 * k) / force) * np.clip(u / 0.004, 0, 1)
        x += bande(w, lo * aigu, hi * aigu) * env[:, None] * (0.9 - 0.25 * k)
    tok = np.sin(2 * np.pi * 140 * u) * np.exp(-u * 40) * 0.6
    return norm(x + tok[:, None])


def butee():
    """« Thud » lourd et sourd : enregistrement grave + corps métallique inharmonique (fonte, acier) qui s'éteint vite."""
    n = int(0.9 * SR); u = np.arange(n) / SR
    rec = bande(lire(f"{S}/portiere/src/1564.wav"), 35, 420)[:n]; rec = np.pad(rec, ((0, n - len(rec)), (0, 0)))
    met = sum(a * np.sin(2 * np.pi * f * u + p) * np.exp(-u * d) for f, a, d, p in [(92, 1.0, 9, 0), (151, 0.6, 12, 1), (233, 0.45, 15, 2), (377, 0.3, 22, 0.5), (611, 0.15, 30, 1.3)])
    clic = bande(np.random.default_rng(5).standard_normal((n, 2)), 300, 2500) * np.exp(-u * 160)[:, None] * 0.5
    return norm(norm(rec) * 1.0 + met[:, None] * 0.8 + clic)


def ralenti():
    """Ralenti du moteur (synthèse) : présent quand le moteur tourne à l'image (0-11,82 s ; 16,98-17,95 s)."""
    f = 26 + 3 * np.sin(T * 1.3); ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.5 * np.sin(2 * ph + 0.3) + 0.25 * np.sin(3 * ph) + 0.12 * rng.standard_normal(N)
    x = bande(np.stack([x, x], 1), 30, 700)
    on = courbe([(0, 0), (0.35, 0), (0.9, 1), (e("off") - 0.02, 1), (e("off") + 0.5, 0), (e("on2") + 0.2, 0), (e("on2") + 0.6, 1), (e("dies") - 0.02, 1), (e("dies") + 0.45, 0), (DUR, 0)], T)
    return x * on[:, None]


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    # 1. musique « Vastness » en nappe très basse, coupée net sous la butée, reprise ensuite
    st = e("stone")
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    amb += m * courbe([(0, -48), (0.6, -39), (st - 0.25, -39), (st - 0.05, -70), (st + 0.7, -70), (st + 1.4, -40), (DUR - 0.4, -39), (DUR, -60)], T)[:, None]
    # 2. moteur : démarrage enregistré à 0 s, ralenti en synthèse
    dem = norm(lire(f"{P2}/car_engine_start.wav")); poser(fx, dem, 0.0, 0.0, 1.4, -19, fi=0.003, fo=0.4)
    rl = ralenti(); rl /= rms(rl[int(1 * SR):int(5 * SR)]); fx += rl * db(-34)
    poser(fx, norm(lire(f"{P2}/ui_option_select.wav")), 0.0, 0.0, 0.3, -12, fi=0.001)                      # clic du bouton START
    # 3. le premier appui : « pshh » satisfaisant pendant que la pédale s'enfonce
    poser(fx, pshh(0.7, 1.2, seed=1), e("pshh0"), 0, None, -7, fi=0.002, fo=0.1)
    # 4. voyage le long de la tige, plongée dans le boîtier, l'air aspiré
    wh = norm(lire(f"{P2}/trans_fast_whoosh.wav"))
    poser(fx, bande(wh, 80, 2500), e("whoosh"), 0, 1.2, -16, vitesse=0.85); poser(fx, bande(wh, 60, 900), e("dive"), 0, 1.4, -12, vitesse=0.7)
    u = np.arange(int(1.6 * SR)) / SR; su = bande(rng.standard_normal((len(u), 2)), 400, 2200) * (np.sin(np.pi * u / 1.6) ** 1.5)[:, None]
    poser(fx, norm(su), e("suck"), 0, None, -24, fi=0.05, fo=0.2)
    # 5. appui : l'air entre (souffle qui monte) et la membrane claque (coup sec grave)
    poser(fx, pshh(0.25, 0.4, seed=2, aigu=0.8), e("press"), 0, None, -24)
    poser(fx, pshh(0.6, 0.9, seed=3), e("air"), 0, None, -9, fi=0.002)
    bt = butee(); clac = norm(bande(bt, 50, 900))
    poser(fx, clac, e("hit"), 0, 0.4, -10, fi=0.002, fo=0.15)
    poser(fx, pshh(0.4, 0.6, seed=4, aigu=0.6), e("release"), 0, None, -22)                                  # relâché : l'air repart
    # 6. moteur coupé : un « tok » ; chaque appui souffle moins fort
    poser(fx, tock(220, 0.15), e("off"), 0, None, -14)
    for k, g_ in zip(range(3), (-11, -15, -21)): poser(fx, pshh(0.5, 0.8 - 0.15 * k, seed=10 + k), e(f"p{k + 1}") + 0.08, 0, None, g_, fi=0.002)
    # 7. la butée : rien ne souffle, un choc lourd, sourd, métallique
    poser(fx, bt, st, 0, None, -4, fi=0.001, fo=0.3)
    # 8. on roule, le moteur repart puis meurt ; deux coups de pompe, ✕, pompe fantôme, la dernière réserve
    poser(fx, dem, e("on2") - 0.05, 0.5, 1.4, -22, fi=0.01, fo=0.3)
    poser(fx, tock(200, 0.18), e("dies"), 0, None, -12)
    for t0, g_ in zip(EV["pump"], (-12, -16)): poser(fx, pshh(0.35, 0.5, seed=int(t0 * 10)), t0, 0, None, g_, fi=0.002)
    poser(fx, clac, e("dont"), 0, 0.35, -10, fi=0.002, fo=0.12)
    poser(fx, bande(pshh(0.35, 0.5, seed=31), 500, 4000), e("ghost"), 0, None, -24)
    poser(fx, tock(320, 0.1), e("burn"), 0, None, -20)
    # 9. retour arrière, appui fort et tenu (souffle long), carton
    poser(fx, norm(bande(wh[::-1].copy(), 200, 5000)), e("rew"), 0, 0.6, -15)
    poser(fx, pshh(1.1, 1.8, seed=41), e("hard"), 0, None, -9, fi=0.002, fo=0.3); poser(fx, clac, e("hard") + 0.3, 0, 0.4, -14, fi=0.002)
    poser(fx, tock(480), e("card"), 0, None, -14)
    # 10. voix (décalée de 0,45 s)
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("pshh 0 s", 0.12, 0.6), ("air", e("air"), e("air") + 0.4), ("clac", e("hit"), e("hit") + 0.25), ("appui 3", e("p3"), e("p3") + 0.5), ("butée", st, st + 0.35), ("ralenti", 4, 6), ("pompe", EV["pump"][0], EV["pump"][0] + 0.3), ("tenu", e("hard"), e("hard") + 0.8)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:10s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
