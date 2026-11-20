#!/usr/bin/env python3
"""Bande-son du Reel « la pédale de frein qui grogne (ABS) » (film.html, en_ep90_abspedal). Instants = timeline.json exportée
par la scène (node tools/rendu_html.mjs essais/abs/film.html x.mp4 --timeline essais/abs/timeline.json).
Même règle que la buée (h 17/11) : une AMBIANCE de nuit qui porte le film + des sons NETS sur 3 moments :
  - ambiance : roulement d'habitacle (Mixkit 1627, camion sur autoroute filtré 40-1 400 Hz) qui tombe avec la vitesse, absent
    de la vue de dessus ; vent d'hiver (1175) très bas ; « Vastness » (292) ≈ −20 dB ;
  - net 1 (`brake` → `let`) : le grognement de l'ABS. AUCUN enregistrement d'ABS dans la banque : il est reconstruit à partir
    de vrais enregistrements, un choc de bois grave (2182) et un verrou (2857) répétés 14 fois par seconde sur un fond de
    roulement grave (1621). Il s'arrête net quand le pied lâche : le silence est la relance 1. À l'oreille de h de dire s'il
    sonne comme un ABS ;
  - net 2 (`lock` → `roll`) : les roues bloquées glissent (crissement de neige 539, bande haute), la musique se retire ;
  - net 3 (`hold`) : le pied écrase et tient, le grognement revient et dure jusqu'à l'arrêt ;
  - à peine audibles : deux petits coups de pédale (« don't pump »), souffle des passages vers la vue de dessus.
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
  python3 essais/abs/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
HZ_ABS = 14.0


def grognement(grave, tap, fond):
    """Train de vrais chocs à 14 Hz + fond grave haché au même rythme, sur toute la durée ; niveau réglé ensuite par une courbe."""
    out = np.zeros((N, 2)); rng = np.random.default_rng(7)
    g0 = grave[int(0.05 * SR):int(0.13 * SR)].copy(); t0 = tap[int(0.088 * SR):int(0.14 * SR)].copy()
    g0 *= np.linspace(1, 0, len(g0))[:, None] ** 1.5; t0 *= np.linspace(1, 0, len(t0))[:, None] ** 2
    k = 0
    while k / HZ_ABS < DUR - 0.2:
        i = int((k / HZ_ABS + rng.uniform(-0.002, 0.002)) * SR); i = max(0, i); a = db(rng.uniform(-1.5, 1.5))
        out[i:i + len(g0)] += g0[:max(0, N - i)] * a * db(-5); out[i:i + len(t0)] += t0[:max(0, N - i)] * a
        k += 1
    hache = np.clip(np.sin(2 * np.pi * HZ_ABS * T) * 2.5, 0, 1)
    out /= rms(out); f = fond / rms(fond)
    return out + f * (hache * db(-5))[:, None]


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    # ---- ambiance : roulement dans l'habitacle (absent de la vue de dessus, tombe avec la vitesse), vent d'hiver
    roul = bande(lire(f"{S}/neige_toit/camion_autoroute.wav"), 40, 1400); roul = boucle(roul, 2.0, 15.0, N, xf=0.8); roul /= rms(roul)
    g_roul = courbe([(0, -17), (e("let"), -18), (e("C") - 0.3, -17), (e("C") + 0.2, -40), (e("F") - 0.1, -40), (e("F") + 0.3, -19), (e("G"), -20),
                     (e("steer1"), -27), (e("stop"), -45), (DUR, -50)], T)
    amb += roul * (g_roul * db(VOIX_DB))[:, None]
    vent = bande(lire(f"{S}/demarrage/src/1175.wav"), 60, 900); vent = boucle(vent, 0.5, 12.5, N, xf=0.8); vent /= rms(vent)
    g_vent = courbe([(0, -30), (e("C") - 0.2, -30), (e("C") + 0.4, -20), (e("F") - 0.2, -20), (e("F") + 0.2, -30), (e("stop"), -30), (e("stop") + 0.8, -25), (DUR, -25)], T)
    amb += vent * (g_vent * db(VOIX_DB))[:, None]
    # ---- net 1 et 3 : le grognement de l'ABS (chocs réels à 14 Hz), fort dans les respirations, bas sous les mots
    grave = bande(lire(f"{S}/neige_toit/choc_bois.wav"), 30, 320); tap = bande(lire(f"{S}/en_ep62_radiatorcap/gear_lock_tap.wav"), 150, 5000)
    fond = boucle(bande(lire(f"{S}/pneus/src/1621.wav"), 80, 900), 0.5, 9.0, N, xf=0.5)
    gr = grognement(grave, tap, fond)
    V = json.load(open(f"{H}/voix/reperes.json")); mots = V["mots"]
    fin = lambda w, apres=0.0: next(m["f"] for m in mots if m["w"].strip(".,?!").lower() == w and m["t"] >= apres)
    deb = lambda w, apres=0.0: next(m["t"] for m in mots if m["w"].strip(".,?!").lower() == w and m["t"] >= apres)
    b, l, h = e("brake"), e("let"), e("hold")
    C, P, L, R, F = e("C"), e("pulse"), e("lock"), e("roll"), e("F")
    g_gr = courbe([(0, -80), (b + 0.07, -80), (b + 0.12, -12), (b + 0.35, -17), (fin("ice") - 0.02, -17), (fin("ice") + 0.05, -6), (deb("pedal") - 0.04, -6), (deb("pedal") + 0.05, -16),
                   (fin("broke") - 0.02, -15), (fin("broke") + 0.05, -3), (deb("so") - 0.03, -3), (deb("so") + 0.04, -12), (l + 0.04, -12), (l + 0.09, -80),
                   (C + 0.25, -80), (C + 0.5, -19), (P, -18), (P + 0.3, -17), (L - 0.06, -18), (L, -80), (R + 0.02, -80), (R + 0.15, -19), (F - 0.3, -19), (F - 0.1, -80),
                   (h + 0.06, -80), (h + 0.12, -12), (fin("down", h) - 0.02, -16), (fin("down", h) + 0.05, -5), (deb("press") - 0.04, -5), (deb("press") + 0.05, -17),
                   (e("steer0"), -17), (e("stop") - 0.3, -19), (e("stop"), -80), (DUR, -80)], T)
    fx += gr * (g_gr * db(VOIX_DB - 3))[:, None]
    # ---- le pied : il écrase la pédale (0,05 s), il lâche, deux petits coups, il écrase et tient
    poser(fx, grave, b - 0.005, 0.05, 0.4, -1, fi=0.001, fo=0.14); poser(fx, tap, b - 0.005, 0.088, 0.38, 1, fi=0.001, fo=0.1)
    poser(fx, tap, l, 0.088, 0.3, -9, fi=0.001, fo=0.1)
    for k in ("jab0", "jab1"): poser(fx, grave, e(k) - 0.02, 0.05, 0.3, -7, fi=0.001, fo=0.1); poser(fx, tap, e(k) - 0.02, 0.088, 0.3, -11, fi=0.001, fo=0.08)
    poser(fx, grave, h - 0.005, 0.05, 0.4, -2, fi=0.001, fo=0.14); poser(fx, tap, h - 0.005, 0.088, 0.38, 0, fi=0.001, fo=0.1)
    poser(fx, grave, e("stop") - 0.02, 0.05, 0.4, -7, fi=0.001, fo=0.18)
    # ---- passages vers la vue de dessus et retour : souffle discret
    air = bande(lire(f"{S}/en_ep62_radiatorcap/air_whooshes.wav"), 200, 5000)
    poser(fx, air, e("C") - 0.4, 0.0, 0.9, -15, fi=0.05, fo=0.25)
    poser(fx, air, e("F") - 0.25, 0.0, 0.7, -22, fi=0.05, fo=0.25)
    # ---- net 2 : roues bloquées, la voiture glisse sur la glace
    crisse = bande(lire(f"{S}/neige_toit/neige_pas.wav"), 1200, 11000)
    dl = e("roll") - e("lock")
    poser(fx, crisse, e("lock"), 0.4, 0.4 + dl + 0.1, -10, fi=0.06, fo=0.2)
    # ---- musique : Vastness en fond, se retire pendant la glissade, revient au carton
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 19
    env = courbe([(0, -80), (0.1, -80), (1.0, MB), (e("lock") - 0.4, MB), (e("lock"), MB - 7), (e("roll"), MB - 7), (e("roll") + 0.6, MB),
                  (e("carton"), MB), (e("carton") + 0.5, MB + 1), (DUR - 0.4, MB + 1), (DUR, -60)], T)[:, None]
    musq = m * env
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("coup de frein", b, b + 0.3), ("grognement seul", fin("broke") + 0.06, deb("so") - 0.03), ("pied levé", l + 0.2, e("up") + 0.6), ("vue de dessus", e("pulse"), e("D")),
                        ("glissade", e("lock"), e("roll")), ("pied tenu", fin("down", h) + 0.06, deb("press") - 0.04), ("arrêt", e("stop") + 0.4, DUR - 0.5)]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
