#!/usr/bin/env python3
"""Bande-son du Reel « essuie-glaces collés par le givre » (film.html). Instants = timeline.json exportée par la scène.
Le son raconte le matin (démarrage, phares) puis l'effort : un petit moteur électrique bloqué qui bourdonne et force (synthèse numpy : bourdon grave + sifflement du
réducteur, rugueux), le caoutchouc qui grince puis se déchire, le moteur qui repart à vide et racle, puis le calme : clic OFF, moteur qui
s'éteint, souffle du dégivrage, craquements de la glace qui lâche, un seul coup d'essuie-glace propre.
Enregistrements Mixkit (licence lue le 12/11, sans crédit) : clic de commande retro/src/2585 ; grincement de caoutchouc
essuie_glaces/src/1009 « Rubber squeaking » ; étirement essuie_glaces/src/3097 « Cassette tape stretch » ; souffle clim/src/1833 ;
balayages et whoosh pack_v2 ; musique « Vastness » (292) en nappe très basse.
  node tools/rendu_html.mjs essais/essuie_glaces/film.html x --frames 0 --out /tmp/x --timeline essais/essuie_glaces/timeline.json
  python3 essais/essuie_glaces/son.py sortie.wav"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P2 = f"{S}/pack_v2/norm"; E = f"{S}/essuie_glaces/src"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = json.load(open(f"{H}/timeline.json"))["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.4          # film.html : VD
PER = 1.9                    # film.html : une course aller-retour après la déchirure
rng = np.random.default_rng(23)


def moteur(f0, charge):
    """Petit moteur à courant continu + réducteur : bourdon (f0 et harmoniques), sifflement du réducteur (×7), grain irrégulier.
    f0 et charge sont des courbes (len N). Charge élevée = plus grave, plus rugueux, plus de grain."""
    ph = 2 * np.pi * np.cumsum(f0) / SR
    rough = 1 + 0.35 * charge * np.sin(2 * np.pi * np.cumsum(9 + 6 * charge) / SR) + 0.15 * charge * rng.standard_normal(N)
    hum = (np.sin(ph) + 0.6 * np.sin(2 * ph + 0.4) + 0.35 * np.sin(3 * ph + 1) + 0.2 * np.sin(5 * ph)) * rough
    whine = np.sin(7 * ph + 0.3 * np.sin(ph)) * (0.25 + 0.2 * charge)
    grain = bande(rng.standard_normal((N, 2)), 900, 3500)[:, 0] * (0.1 + 0.35 * charge)
    x = hum * 0.6 + whine + grain
    return bande(np.stack([x, x * 0.97], 1), 60, 6000)


def dechirure():
    """Caoutchouc qui se déchire : craquement de bruit filtré en rafales serrées (0,3 s) + coup sourd au lâcher."""
    n = int(0.45 * SR); u = np.arange(n) / SR; r = np.random.default_rng(4)
    burst = np.clip(np.sin(2 * np.pi * (35 + 60 * u) * u * 6), 0, 1) ** 3
    x = bande(r.standard_normal((n, 2)), 700, 5000) * (burst * np.exp(-u * 6))[:, None] * (u < 0.32)[:, None]
    thud = np.sin(2 * np.pi * 85 * u) * np.exp(-u * 22) * np.clip((u - 0.3) / 0.005, 0, 1)
    return norm(x + thud[:, None] * 0.9)


def craquements(dur=1.5, dens=18, seed=7):
    """Glace qui lâche : petits clics aigus épars, doux."""
    n = int(dur * SR); x = np.zeros((n, 2)); r = np.random.default_rng(seed)
    for _ in range(int(dens * dur)):
        i = r.integers(0, n - 2000); k = int(0.004 * SR); u = np.arange(k) / SR
        c = bande(r.standard_normal((k, 2)), 2500, 9000) * np.exp(-u * 900)[:, None] * r.uniform(0.3, 1)
        x[i:i + k] += c
    return norm(x)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    rip, rew0, rew1, offT, sw0 = e("rip"), e("rew"), e("restuck"), e("click_off"), e("sweep")
    # 1. musique « Vastness », très basse ; elle se retire sous la déchirure
    mu = lire(f"{S}/essence/musique/292.mp3"); o = int(20.0 * SR)
    m = mu[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    amb += m * courbe([(0, -50), (0.8, -40), (rip - 0.3, -40), (rip, -62), (rip + 0.8, -62), (rip + 1.6, -41), (DUR - 0.4, -39), (DUR, -60)], T)[:, None]
    # 2. le moteur : bloqué (grave, rugueux) jusqu'à la déchirure ; à vide ensuite ; bloqué de nouveau après ◀◀ ; coupé sur OFF ; un coup final
    s0 = e("strain")
    f0 = np.interp(T, [0, s0, s0 + 0.25, rip - 0.01, rip + 0.15, rew0, rew1, offT, offT + 0.5, sw0, sw0 + 0.2, sw0 + 1.1, sw0 + 1.4],
                   [70, 70, 64, 52, 96, 96, 62, 60, 25, 90, 96, 96, 60])
    charge = np.interp(T, [0, s0 + 0.25, e("out"), rip - 0.02, rip + 0.02, rew1 - 0.01, rew1 + 0.05, offT, sw0], [0.6, 0.6, 0.6, 1.0, 0.15, 0.15, 0.7, 0.7, 0.1])
    vol = courbe([(0, -70), (s0 - 0.03, -70), (s0 + 0.15, -27), (e("dive") + 0.2, -27), (e("dive") + 0.5, -36), (e("out"), -36), (e("out") + 0.4, -26), (rip - 0.05, -22),
                  (rip + 0.2, -28), (rew0 - 0.1, -30), (rew0 + 0.1, -60), (rew1, -60), (rew1 + 0.1, -27), (offT, -27), (offT + 0.45, -70), (sw0 - 0.15, -70),
                  (sw0, -24), (sw0 + 1.1, -24), (sw0 + 1.35, -70), (DUR, -70)], T)
    mo = moteur(f0, charge); mo /= rms(mo[int((s0 + 0.2) * SR):int((s0 + 0.6) * SR)]); fx += mo * vol[:, None]
    # 2 bis. le matin : on démarre la voiture (phares à l'image)
    poser(fx, norm(lire(f"{P2}/car_engine_start.wav")), e("start"), 0.0, 1.6, -18, fi=0.003, fo=0.5)
    # 3. clics de la commande (ON à 0 s, OFF, ON pour le coup final)
    clic = norm(lire(f"{S}/retro/src/2585.wav"))
    for k, g_ in (("click", -8), ("click_off", -8), ("click_on", -10)): poser(fx, clic, e(k), 0, 0.3, g_, fi=0.001)
    # 4. le caoutchouc grince sous l'effort, s'étire, puis se déchire
    sq = norm(lire(f"{E}/1009.wav"))
    poser(fx, bande(sq, 400, 6000), s0 + 0.2, 0.3, 1.0, -26, fi=0.05, fo=0.3)
    poser(fx, bande(sq, 400, 6000), e("tension") - 0.4, 1.6, 3.2, -20, fi=0.1, fo=0.2)
    st = norm(lire(f"{E}/3097.wav")); poser(fx, bande(st, 150, 5000), rip - 1.0, 0.0, 1.0, -18, fi=0.2, fo=0.05)
    poser(fx, dechirure(), rip, 0, None, -2, fi=0.001, fo=0.1)
    # 5. la lame déchirée balaie : raclement pendant le mouvement, butée sourde à chaque inversion
    u = T - rip; mv = np.where((u > 0) & (T < rew0), np.abs(np.sin(2 * np.pi * u / PER)), 0)
    scr = bande(rng.standard_normal((N, 2)), 1200, 5000) * (mv * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * T) ** 2))[:, None]
    fx += scr / rms(scr[int((rip + 0.3) * SR):int((rip + 1.5) * SR)]) * db(-34)
    for t0 in EV.get("thunk", []):
        if t0 < rew0: poser(fx, tock(150, 0.16), t0, 0, None, -16)
    # 6. pastilles et manuel, retour arrière
    wh = norm(lire(f"{P2}/trans_fast_whoosh.wav"))
    poser(fx, bande(wh, 80, 2500), e("dive"), 0, 1.2, -17, vitesse=0.85); poser(fx, bande(wh, 80, 2500), e("out"), 0, 1.0, -19, vitesse=0.9)
    poser(fx, norm(lire(f"{P2}/list_pops_whoosh_light_pop.wav")), e("manual"), 0, 0.6, -20)
    for k in ("rubber", "motor"): poser(fx, tock(380, 0.1), e(k), 0, None, -18)
    poser(fx, norm(bande(wh[::-1].copy(), 200, 5000)), rew0, 0, 0.6, -15)
    # 7. la nuit dans la coupe : la glace prend (craquements fins)
    poser(fx, craquements(1.8, 10, 3), e("freeze"), 0, None, -30, fi=0.2, fo=0.3)
    # 8. dégivrage : souffle de ventilation, puis la glace lâche autour des lames
    fan = lire(f"{S}/clim/src/1833.wav"); fan = fan / rms(fan)
    a, b = e("fan"), sw0 + 0.2; n = int((b - a) * SR); fl = np.resize(fan, (n, 2))
    env = np.clip(np.arange(n) / (0.5 * SR), 0, 1) * np.clip((n - np.arange(n)) / (0.6 * SR), 0, 1)
    fx[int(a * SR):int(a * SR) + n] += fl * env[:, None] * db(-30)
    poser(fx, craquements(1.5, 22), e("free"), 0, None, -24, fi=0.1, fo=0.2)
    # 9. le coup d'essuie-glace propre (aller, retour) et le carton
    sweep = norm(lire(f"{P2}/trans_small_sweep.wav"))
    poser(fx, bande(sweep, 300, 7000), sw0 + 0.05, 0, 0.6, -14); poser(fx, bande(sweep, 300, 7000), sw0 + 0.6, 0, 0.6, -16, vitesse=0.92)
    poser(fx, tock(480), e("card"), 0, None, -14)
    # 10. voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("démarrage", 0.1, 1.0), ("moteur force", s0 + 0.2, s0 + 0.6), ("moteur tire", rip - 1.0, rip - 0.1), ("déchirure", rip, rip + 0.35), ("raclement", rip + 0.5, rip + 1.5),
                        ("clic OFF", offT, offT + 0.1), ("souffle", e("fan") + 1, e("fan") + 3), ("coup final", sw0, sw0 + 1.1)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:12s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
