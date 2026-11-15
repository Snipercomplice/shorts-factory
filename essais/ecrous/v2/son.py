#!/usr/bin/env python3
"""Bande-son de la V2 « commencer par la fin » (v2/film.html, 22,0 s) : nuit, feux de détresse (tic régulier), deux retours en arrière.
Reprise de la v1 : Les instants viennent de la scène (window.timeline() → timeline.json) :
chaque bruitage part d'un changement d'état dessiné. Calque de la pince : voix au premier plan, fond quasi nul, sons seulement quand ils racontent
(la roue qui tourne dans le vide, la caisse qui bouge sur le cric, l'écrou qui « craque » au sol) ; musique Mixkit « Vastness » (292) en nappe basse,
coupée avant « Flip the order » (silence avant la réponse).
Enregistrements réels Mixkit (licence lue le 12/11, son/jasmin/preuves/) : verrou métallique 2858 (essence, ici l'écrou qui cède), clic d'outil 1131
(essence, la douille qui s'emboîte), portière 1564 filtrée grave (la caisse qui retombe sur le cric), case cochée 1120 (portière). Synthèse numpy
(tools/son_canvas.py) : cliquetis du cric, frottement de la roue libre, whoosh du retour en arrière.

  node tools/rendu_html.mjs essais/ecrous/v2/film.html x --frames 0 --out /tmp/x --timeline essais/ecrous/v2/timeline.json
  python3 essais/ecrous/v2/son.py sortie.wav [--jusqua 10]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json")
DUR = 22.0; N = int(SR * DUR); T = np.arange(N) / SR
rng = np.random.default_rng(23)


def frotte(dur, seed=1, sr=SR):                 # la roue libre qui tourne : roulement grave, bourdonnement qui ralentit
    u = np.arange(int(dur * sr)) / sr; r = np.random.default_rng(seed)
    x = bande(r.standard_normal((len(u), 2)) * 0.4, 70, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * (9 - 5 * u / dur) * u))[:, None]
    env = np.minimum(1, u / 0.1) * np.minimum(1, (dur - u) / 0.4); return x * env[:, None]


def grince(f0, f1, dur, sr=SR):                 # le métal du cric qui travaille : glissando rugueux
    u = np.arange(int(dur * sr)) / sr; ph = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * u / dur) / sr
    x = (np.sin(ph) + 0.4 * np.sign(np.sin(ph * 2.01))) * np.sin(np.pi * u / dur) ** 0.8 * 0.2; return np.stack([x, x], 1)


def glisse_rew(t, sr=SR):                    # retour en arrière : glissando qui descend (bande qui rembobine)
    u = np.arange(int(0.9 * sr)) / sr; ph = 2 * np.pi * np.cumsum(900 - 700 * u / 0.9) / sr
    x = np.sin(ph) * np.sin(np.pi * u / 0.9) * 0.25; return np.stack([x, x], 1)


def cric(t0, n, pas, fx, g=-22):                 # manivelle du cric : cliquetis réguliers
    for k in range(n): poser(fx, tock(1900, 0.04), t0 + k * pas, 0, None, g); poser(fx, tock(700, 0.05), t0 + k * pas + 0.02, 0, None, g - 6)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    jusqua = float(sys.argv[sys.argv.index("--jusqua") + 1]) if "--jusqua" in sys.argv else None
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    rews = EV["rewind"]; rew = rews[1]; grip = EV["grip"][0]; crack = EV["crack"][0]
    # 1. musique « Vastness » en nappe, coupée avant « Flip the order » (retour en arrière) puis reprise sous le geste
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    pts = [(0, -60), (rews[0] - 0.3, -60), (rews[0] + 1.3, -40), (rew - 0.6, -40), (rew - 0.2, -62), (crack + 0.3, -62), (crack + 1.0, -39), (DUR - 1.2, -38), (DUR, -62)]   # ouverture sans musique (tension), nappe après le 1er retour
    amb += m * courbe(pts, T)[:, None]
    # 2. le bord de route : un souffle très bas (pas de vide numérique), pas de circulation (le son ne doit pas raconter autre chose)
    w = bande(rng.standard_normal((N, 2)) * 0.2, 80, 1400); w /= rms(w); amb += w * courbe([(0, -50), (DUR - 0.5, -50), (DUR, -70)], T)[:, None]
    clic = norm(lire(f"{S}/essence/src/1131.wav")); lock = norm(lire(f"{S}/essence/src/2858.wav"))
    thud = norm(bande(lire(f"{S}/portiere/src/1564.wav"), 35, 380)); tick = norm(bande(lire(f"{S}/portiere/src/1120.wav"), 1200, None))
    # 3. on lève d'abord : manivelle du cric (la roue décolle)
    for i, t in enumerate(EV.get("crank", [])): cric(t + 0.05, 9 if i == 0 else 5, 0.21, fx, -8 if i == 0 else -12)
    # 4. la clé sur l'écrou (clic de douille), on pousse (souffle d'effort grave), la roue tourne dans le vide
    for t in EV.get("wrench", []): poser(fx, clic, t, 0.0, 0.35, -12, fi=0.002)
    for t in EV.get("push", []): poser(fx, whoosh(0.5, 90, 500, seed=4), t - 0.1, 0, None, -22)
    for t in EV.get("spin", []): poser(fx, frotte(1.8, 2), t, 0, None, -6); poser(fx, whoosh(0.9, 200, 1400, seed=5), t, 0, None, -24)
    # 5. on force : le cric grince, la caisse bouge deux fois (choc grave + grincement)
    for t in EV.get("hard", []): poser(fx, frotte(0.9, 3), t, 0, None, -10); poser(fx, grince(180, 140, 0.7), t + 0.2, 0, None, -26)
    for t in EV.get("rock", []): poser(fx, thud, t, 0.0, 0.7, -7, fi=0.003, fo=0.25); poser(fx, grince(320, 210, 0.45), t + 0.05, 0, None, -20)
    # 6. le manuel : carton (tock), puis retour en arrière (whoosh descendant) et la roue reposée (choc sourd)
    for t in EV.get("cold", []): poser(fx, frotte(3.4, 7), t, 0, None, -14); [poser(fx, grince(200 + 30 * k, 150, 0.6), t + 0.3 + 1.1 * k, 0, None, -27) for k in range(3)]
    for t in EV.get("manual", []): poser(fx, tock(480), t, 0, None, -13)
    for t in rews: poser(fx, whoosh(1.0, 150, 1800, seed=7), t, 0, None, -15); poser(fx, glisse_rew(t), t, 0, None, -24)
    # feux de détresse : tic régulier très bas (1 battement / 1,33 s), jusqu'à la fiche
    for k in range(int(EV['fiche'][0] / 1.3333) + 1): poser(fx, tock(1150, 0.05), k * 1.3333 + 0.02, 0, None, -31); poser(fx, tock(820, 0.05), k * 1.3333 + 0.68, 0, None, -33)
    for t in EV.get("drop", []): poser(fx, thud, t, 0.0, 0.5, -12, fi=0.003, fo=0.2)
    # 7. au sol : la route tient le pneu (tock grave), l'écrou CÈDE (crac métallique net), le ½ tour (cliquetis)
    poser(fx, tock(160, 0.18), grip, 0, None, -12)
    poser(fx, lock, crack, 0.0, 0.5, -2, fi=0.002, fo=0.15); poser(fx, tock(130, 0.18), crack, 0, None, -8)
    for t in EV.get("half", []): [poser(fx, tock(2100, 0.035), t - 0.55 + k * 0.11, 0, None, -25) for k in range(5)]
    # 8. les quatre autres écrous (clic chacun), le cric lève, ✓ et la fiche
    for t in EV.get("nut", []): poser(fx, clic, t, 0.0, 0.3, -17, fi=0.002)
    for t in EV.get("ok", []): poser(fx, tick, t, 0.0, 0.45, -18, fi=0.001)
    for t in EV.get("fiche", []): poser(fx, tock(480), t, 0, None, -14)
    # 9. voix : voix_montee.wav à 0 s ; ambiance −9 dB sous la voix, bruitages −4 dB
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    sp = EV["spin"][0]; rk = EV["rock"][1]
    for nom, a0, a1 in [("caisse 0 s", 0.85, 1.4), ("roue libre", sp, sp + 1.2), ("caisse", rk, rk + 0.4), ("retour 1", rews[0], rews[0] + 0.8), ("retour 2", rew, rew + 0.8), ("crac", crack, crack + 0.3), ("fin", DUR - 2, DUR - 0.5)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:12s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    if jusqua:
        n = int(jusqua * SR); mix = mix[:n]; mix[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
