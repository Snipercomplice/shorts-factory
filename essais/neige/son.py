#!/usr/bin/env python3
"""Bande-son du Reel « coincé dans la neige : l'antipatinage » (film.html, 22,0 s). Instants = timeline.json exportée par la scène.
Blueprint de h (16/11) : rugissement sourd du moteur à 0 s qui s'étouffe à 1,5 s + bip du tableau de bord ; whoosh grave au zoom ; clics ultra-rapides
du capteur ; alerte électronique ; grincement sec de l'étrier à 12,0 s ; SILENCE TOTAL 0,3 s à 13,8 s ; froissement de papier + feutre surligneur ;
CLIC franc du bouton à 17,0 s ; moteur qui reprend ses tours, pneu qui accroche, double bip vert à 20,5 s ; coupure nette à 22,0 s.
Moteur et pneu : synthèse numpy pilotée par les mêmes courbes que l'image (régime, vitesse de rotation). Enregistrements Mixkit (licence lue le 12/11,
son/jasmin/preuves/) : bip 221 (ui_positive_beep), double bip 265, whoosh 1490, clic de bouton 2573 (ui_option_select) + 1131 (clic d'outil),
étrier = verrou 2858 filtré, alerte = ui_click_tone 2568, papier/feutre = bruit filtré maison. Musique Mixkit « Vastness » (292) en nappe basse.
  node tools/rendu_html.mjs essais/neige/film.html x --frames 0 --out /tmp/x --timeline essais/neige/timeline.json
  python3 essais/neige/son.py sortie.wav"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P2 = f"{S}/pack_v2/norm"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = 22.0; N = int(SR * DUR); T = np.arange(N) / SR
rng = np.random.default_rng(16)
sm = lambda a, b, x: (lambda u: u * u * u * (u * (u * 6 - 15) + 10))(np.clip((x - a) / (b - a), 0, 1))
BOG, CAL, CUT, SIL, OUT0, BITE, ROCK1, ROCK2, FREE = e("bog"), e("caliper"), e("cut"), e("silence"), e("rev2"), e("bite"), e("rock", 0), e("rock", 1), e("free")


def rpm(t):   # même courbe que dash() dans film.html
    a = 0.25 + 0.6 * sm(0, 0.5, t) - 0.5 * sm(BOG, BOG + 1.2, t) - 0.05 * sm(CUT, CUT + 0.3, t)
    b = 0.25 + 0.45 * sm(OUT0, BITE, t) + 0.1 * np.sin((t - BITE) * 7) * sm(BITE, BITE + 0.2, t)
    return np.where(t < OUT0, a, b)


def spin(t):   # vitesse du pneu (tours/s), même courbe que spinSpeed()
    a = 1.4 + 1.6 * sm(0, 0.6, t)
    b = 3.0 - 2.5 * sm(BOG, BOG + 1.2, t)
    c = 0.5 * (1 - sm(CAL, CAL + 0.4, t))
    d = 1.2 * sm(OUT0, BITE, t) + 0.4 * np.sin((t - BITE) * 7) * sm(BITE, BITE + 0.2, t) * (1 - sm(FREE, FREE + 0.4, t)) - 0.9 * sm(FREE, FREE + 0.5, t)
    return np.where(t < BOG, a, np.where(t < CAL, b, np.where(t < OUT0, c, d)))


def moteur():   # 4 cylindres stylisé : pulsations à 2 × régime, harmoniques graves, filtre bas ; se tait quand le régime tombe au ralenti
    r = rpm(T); f = 22 + 95 * r; ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.55 * np.sin(2 * ph + 0.3) + 0.3 * np.sin(3 * ph) + 0.18 * np.sign(np.sin(4 * ph)) + 0.12 * rng.standard_normal(N)
    x *= 0.35 + 0.65 * (r - 0.25) / 0.6
    x = bande(np.stack([x, x], 1), 30, 900 + 1800 * np.clip(r.mean(), 0, 1))
    g = courbe([(0, 0), (0.08, 1), (SIL - 0.05, 1), (SIL, 0), (SIL + 0.3, 0), (SIL + 0.6, 0.35), (OUT0 - 0.2, 0.35), (OUT0, 1), (FREE + 0.3, 1), (FREE + 0.9, 0.45), (DUR - 0.05, 0.45), (DUR, 0)], T)
    return x * g[:, None]


def pneu():   # le pneu qui patine dans la neige : souffle granuleux dont la hauteur et le niveau suivent la rotation
    v = spin(T); n = rng.standard_normal((N, 2))
    x = bande(n, 180, 2600) * (np.clip(v, 0, 3) / 3)[:, None] ** 1.3
    flutter = 0.7 + 0.3 * np.sin(2 * np.pi * np.cumsum(np.abs(v) * 5) / SR)
    x *= flutter[:, None]
    x[int(SIL * SR):int((SIL + 0.3) * SR)] = 0
    return x


def papier(dur=0.5, seed=3):
    u = np.arange(int(dur * SR)) / SR; r = np.random.default_rng(seed)
    x = bande(r.standard_normal((len(u), 2)), 900, 9000) * (np.exp(-u * 6) * (1 + 0.5 * np.sin(u * 90)))[:, None]; return x


def feutre(dur=1.1, seed=4):
    u = np.arange(int(dur * SR)) / SR; r = np.random.default_rng(seed)
    x = bande(r.standard_normal((len(u), 2)), 1500, 7000) * (0.5 + 0.5 * np.abs(np.sin(u * 9))) [:, None] * np.sin(np.pi * u / dur)[:, None] ** 0.5; return x


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    # 1. musique « Vastness » en nappe, coupée au silence de 13,8 s, reprise sous le manuel
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    amb += m * courbe([(0, -46), (0.5, -38), (SIL - 0.15, -38), (SIL - 0.02, -70), (SIL + 0.3, -70), (SIL + 0.9, -40), (DUR - 0.3, -38), (DUR, -60)], T)[:, None]
    # 2. vent froid très bas (pas de vide numérique), coupé aussi au silence
    w = bande(rng.standard_normal((N, 2)) * 0.2, 60, 900); w /= rms(w); amb += w * courbe([(0, -48), (SIL - 0.02, -48), (SIL, -80), (SIL + 0.3, -80), (SIL + 0.5, -50), (DUR, -50)], T)[:, None]
    # 3. moteur et pneu (synthèse calée sur l'image)
    mo = moteur(); mo /= rms(mo[int(0.2 * SR):int(1.2 * SR)]); fx += mo * db(-21)
    pn = pneu(); pn /= rms(pn[int(0.3 * SR):int(1.3 * SR)]); fx += pn * db(-20)
    beep = norm(lire(f"{P2}/ui_positive_beep.wav")); dbl = norm(lire(f"{P2}/ui_positive_notification.wav")); wh = norm(lire(f"{P2}/trans_fast_whoosh.wav"))
    sel = norm(lire(f"{P2}/ui_option_select.wav")); clic = norm(lire(f"{S}/essence/src/1131.wav")); lock = norm(lire(f"{S}/essence/src/2858.wav")); tone = norm(lire(f"{P2}/ui_click_tone.wav"))
    thud = norm(bande(lire(f"{S}/portiere/src/1564.wav"), 35, 380))
    # 4. tableau de bord : bip du voyant à 0,7 s, puis un tic discret à chaque clignotement jusqu'à l'appui
    poser(fx, beep, e("beep"), 0, 0.3, -16)
    for k in range(int(e("beep") * 4) + 1, int(e("click") * 4)):
        if k % 2 == 0: poser(fx, tock(2400, 0.03), k / 4, 0, None, -30)
    # 5. badge bouclier, zoom (whoosh grave filtré)
    poser(fx, tock(900, 0.1), e("badge"), 0, None, -16)
    poser(fx, bande(wh, 60, 700), e("zoom") - 0.1, 0, 1.4, -10, vitesse=0.8)
    # 6. le capteur : clics ultra-rapides tant que la couronne tourne (une impulsion par dent, 36 dents/tour)
    t0, t1 = e("ring"), CAL + 0.4; t = t0; v = lambda x: float(spin(np.array([x]))[0])
    while t < t1:
        s = max(v(t), 0.12); poser(fx, tock(3200, 0.012), t, 0, None, -34 - 6 * (1 - min(s, 1))); t += 1 / (36 * s) * 3   # une dent sur trois : lisible
    poser(fx, tock(600, 0.1), e("chassis"), 0, None, -18)
    # 7. alerte électronique (bulle « spinout »), l'étrier mord (verrou métallique + grincement sec), la coupure (thud grave + souffle qui meurt)
    poser(fx, tone, e("alert"), 0, 0.5, -14)
    poser(fx, lock, CAL, 0.0, 0.5, -9, fi=0.002, fo=0.15); poser(fx, bande(whoosh(0.35, 900, 5000, seed=9), 700, 6000), CAL + 0.05, 0, None, -16)
    poser(fx, thud, CUT, 0.0, 0.6, -8, fi=0.003, fo=0.25)
    # 8. silence total 13,8-14,1 (tout est coupé ci-dessus et ci-dessous), papier + feutre, clic du bouton
    poser(fx, papier(), e("paper"), 0, None, -16); poser(fx, feutre(), e("marker"), 0, None, -22)
    poser(fx, sel, e("click"), 0.0, 0.35, -13, fi=0.002); poser(fx, clic, e("click") + 0.01, 0.0, 0.25, -10, fi=0.002)
    # 9. le moteur reprend (déjà dans la synthèse), le pneu accroche (thuds), la caisse bondit, double bip vert, carton
    for t in EV.get("rock", []): poser(fx, thud, t, 0.0, 0.5, -10, fi=0.003, fo=0.2)
    poser(fx, thud, FREE + 0.1, 0.0, 0.7, -9, fi=0.003, fo=0.3); poser(fx, whoosh(0.7, 150, 2500, seed=12), FREE, 0, None, -18)
    poser(fx, dbl, e("beep2"), 0.0, 0.6, -14); poser(fx, tock(480), e("card"), 0, None, -14)
    # 10. silence total : rien entre 13,8 et 14,1 s
    i, j = int(SIL * SR), int((SIL + 0.3) * SR); fx[i:j] = 0; amb[i:j] = 0
    # 11. voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]          # coupure nette à 22,0 s
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("moteur 0 s", 0.1, 1.3), ("étouffé", BOG + 0.8, BOG + 1.6), ("capteur", e("ring") + 0.5, e("ring") + 1.5), ("étrier", CAL, CAL + 0.3), ("silence", SIL, SIL + 0.3), ("clic", e("click"), e("click") + 0.2), ("sortie", FREE, FREE + 0.6), ("fin", DUR - 1.2, DUR - 0.2)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:12s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
