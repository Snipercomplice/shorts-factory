#!/usr/bin/env python3
"""Bande-son du Reel « The other lane isn't faster » (film.html). Instants et vitesses = timeline.json exportée par la scène (relevés sur sim.js).
Le son raconte la route : rumeur de circulation (Mixkit amb_city_light_traffic) sur les plans de route, ton moteur qui monte et descend avec TA vitesse
simulée (synthèse, très bas), un passage de voiture enregistré (Mixkit car_fast_drive_by) à chaque dépassement, côté droit quand c'est l'autre file qui
passe, côté gauche après ton changement de file, plus grave quand l'écart de vitesse est faible ; un « tock » à chaque voiture comptée, le clignotant
(tic-tac synthétisé), la salle de l'étude presque muette, le tampon SLOWER, le ✓ du « same number ».
Mixkit (Mixkit Sound Effects Free License, sans crédit) : pack_v2 amb_city_light_traffic, car_fast_drive_by, trans_small_sweep, trans_tech_slide,
ui_check_box ; musique « Vastness » (292) en nappe très basse.
  node tools/rendu_html.mjs essais/file/film.html x --frames 0 --out /tmp/x --timeline essais/file/timeline.json
  python3 essais/file/son.py sortie.wav"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P2 = f"{S}/pack_v2/norm"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
EVS = TL["events"]; EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
VOIX_DECALAGE = 0.3          # film.html : VD
rng = np.random.default_rng(11)


def clic_clignotant(seed=0, f=1900):
    """Relais de clignotant : clic sec + petite résonance plastique."""
    n = int(0.05 * SR); u = np.arange(n) / SR; r = np.random.default_rng(seed)
    x = norm(bande(r.standard_normal(n), 800, 7000) * np.exp(-u * 500) + 0.4 * np.sin(2 * np.pi * f * u) * np.exp(-u * 200)); return np.stack([x, x], 1)


def pan(x, droite):
    """Panoramique simple : droite ∈ [0, 1]."""
    if x.ndim == 1: x = np.stack([x, x], 1)
    return x * np.array([np.sqrt(1 - droite), np.sqrt(droite)])[None, :] * 2 ** 0.5


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    study, why, card = e("study"), e("why"), e("card")
    route = (((T < study) | ((T >= why) & (T < card))).astype(float))
    route = moyenne(route, int(0.08 * SR))
    # 1. musique très basse
    mu = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR)
    m = mu[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    amb += m * courbe([(0, -52), (1.0, -44), (card - 0.3, -44), (card + 0.3, -38), (DUR - 0.5, -38), (DUR, -60)], T)[:, None]
    # 2. rumeur de circulation sur les plans de route ; salle de l'étude : presque rien
    tr = lire(f"{P2}/amb_city_light_traffic.wav"); tr = boucle(tr, 0, len(tr) / SR, N) if len(tr) < N else tr[:N]; tr = bande(tr, 60, 6000); tr /= rms(tr)
    amb += tr * (db(-44) * route)[:, None]
    room = bande(rng.standard_normal((N, 2)), 80, 900); room /= rms(room)
    amb += room * (db(-62) * (1 - route) * (T < card))[:, None]
    # 3. ton moteur : suit TA vitesse simulée (px/s → Hz), silence hors route
    sp = np.array(TL["speed"], float); ts = np.arange(len(sp)) * 0.1
    v = np.interp(T, ts, np.where(sp < 0, 0, sp)); on = np.interp(T, ts, (sp >= 0).astype(float)); on = moyenne(on, int(0.1 * SR))
    f0 = 34 + v * 0.05; ph = 2 * np.pi * np.cumsum(f0) / SR
    eng = np.sin(ph) + 0.5 * np.sin(2 * ph + 0.3) + 0.25 * np.sin(3 * ph + 1.1) + 0.12 * bande(rng.standard_normal(N), 60, 400) / 0.1
    eng = bande(eng, 30, 500); eng /= rms(eng)
    amb += np.stack([eng, eng], 1) * (db(-46) * on * (0.6 + 0.4 * np.clip(v / 600, 0, 1)))[:, None]
    # 4. dépassements : un vrai passage de voiture par croisement, pic calé sur l'instant où les centres se croisent
    pas = lire(f"{P2}/car_fast_drive_by.wav"); PIC = 0.95; A0 = 0.3
    tw = e("tw"); ahead = e("ahead")
    for ev in EVS:
        if ev["name"] not in ("passedBy", "youPass") or not ev.get("x") or ev["x"] < 50: continue
        t, x = ev["t"], ev["x"]; vit = float(np.clip(0.78 + 0.35 * (x - 380) / 200, 0.75, 1.15))
        droite = 0.22 if t >= tw else 0.78; g = -27 if ev["name"] == "passedBy" else -30
        if ahead <= t < tw and ev["name"] == "youPass": g -= 4          # « vanish » : elles passent derrière toi
        at = t - (PIC - A0) / vit; a = A0 + max(0.0, -at) * vit
        poser(fx, pan(bande(pas, 80, 9000), droite), max(0.0, at), a, 2.2, g, fi=0.05, fo=0.4, vitesse=vit)
    # 5. compteurs, clignotant, entrée dans la file
    for k in ("count1", "count2"):
        for t in EV.get(k, []): poser(fx, tock(560 if k == "count1" else 470, 0.09), t + 0.02, 0, None, -25)
    for i, t in enumerate(EV.get("blink", [])): poser(fx, clic_clignotant(i, 1900 if i % 2 == 0 else 1500), t, 0, None, -20, fi=0.0005, fo=0.01)
    sw = norm(lire(f"{P2}/trans_small_sweep.wav"))
    poser(fx, bande(sw, 200, 3000), e("merge") - 0.05, 0, 0.6, -32, vitesse=0.8)
    # 6. l'étude : entrée, 70 % qui monte, tampon SLOWER ; « same » ✓ ; carton
    ts_ = norm(lire(f"{P2}/trans_tech_slide.wav"))
    poser(fx, bande(ts_, 200, 6000), study, 0, 0.6, -28)
    poser(fx, bande(sw, 300, 5000), e("seventy"), 0, 0.9, -32, vitesse=0.9)
    poser(fx, tock(300, 0.16), e("slower"), 0, None, -20)
    poser(fx, bande(ts_, 200, 6000), why, 0, 0.5, -30)
    poser(fx, norm(lire(f"{P2}/ui_check_box.wav")), e("same") + 0.05, 0, None, -24)
    poser(fx, tock(380, 0.12), e("more") + 0.05, 0, None, -26)
    poser(fx, tock(480), card, 0, None, -18)
    # 7. voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx, amb_db=-6, fx_db=-3)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    pb = [ev["t"] for ev in EVS if ev["name"] == "passedBy"]
    for nom, a0, a1 in [("passage 0 s", pb[0] - 0.1, pb[0] + 0.1), ("compteur", e("count1") + 0.02, e("count1") + 0.1), ("clignotant", e("blink"), e("blink") + 0.04),
                        ("rumeur", 0.0, 0.3), ("moteur étude", e("study") + 1, e("study") + 2), ("tampon", e("slower"), e("slower") + 0.15)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:13s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
