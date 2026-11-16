#!/usr/bin/env python3
"""Bande-son du Reel « Should you wash your car in winter? » (film.html). Instants = timeline.json exportée par la scène.
Consigne de h (16/11 17:22) : « les musiques et sons d'ambiance satisfaisants doivent être là aussi, c'est important, sans saturer ».
Donc, contrairement aux Reels précédents (musique à −34 dB sous la voix, presque inaudible) : la musique « Vastness » est AUDIBLE
(≈ −20 dB sous la voix pendant qu'elle parle, ≈ −12 dB dans les respirations et sur le carton), et chaque geste a un son
satisfaisant : gerbe de neige, coup d'éponge, cristaux qui tintent, goutte qui gèle et craque, thermomètre qui égrène, gouttes sous
la voiture, jet du nettoyeur, salière. Niveaux mesurés et imprimés (dB par rapport à la voix) ; crête vraie ≤ −1 dB après AAC à l'export.
Enregistrements Mixkit (Mixkit Sound Effects Free License, sans crédit ; MANIFEST : /mnt/project-files/son/lavage/MANIFEST.md) :
lavage/src/1311 « Water splash », 1264 « Rain splashing », 1870 « Shower water », 1879 « Bathroom sink water drip », 1317 « Water bubble »,
1242 « Driving in the rain » ; réutilisés : pack_v2 (whoosh, clic) ; musique essence/musique/292.mp3 « Vastness » (Mixkit Stock Music Free License).
Craquement de glace, tintements de cristaux, salière : synthèse numpy.
  node tools/rendu_html.mjs essais/lavage/film.html x --frames 0 --out /tmp/x --timeline essais/lavage/timeline.json
  python3 essais/lavage/son.py sortie.wav"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P2 = f"{S}/pack_v2/norm"; Q = f"{S}/lavage/src"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = json.load(open(f"{H}/timeline.json"))["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.4          # film.html : VD
VOIX_DB = -15
lerp = lambda a, b, u: a + (b - a) * u
rng = np.random.default_rng(57)


def craque(dur=0.5, seed=3):
    """Goutte qui gèle : salve de petits craquements (bruit très court, aigu) + un tintement de glace."""
    n = int(dur * SR); x = np.zeros((n, 2)); r = np.random.default_rng(seed)
    for k in range(22):
        i = int(r.uniform(0, 0.75) ** 1.6 * n); m = int(0.004 * SR)
        if i + m < n: x[i:i + m] += bande(r.standard_normal((m, 2)), 2500, 11000) * np.exp(-np.arange(m) / (0.0012 * SR))[:, None] * r.uniform(0.3, 1)
    x = norm(x); x[:int(0.4 * SR)] += ping(2600, 0.4, 9, 0.4)[:min(n, int(0.4 * SR))] * 0.5
    return norm(x)


def tintement(seed=1):
    """Cristal de sel qui accroche la lumière : deux sinus aigus amortis, légèrement désaccordés."""
    r = np.random.default_rng(seed); f = r.uniform(3200, 5200)
    a = ping(f, 0.5, 11, 0.5); b = ping(f * 1.5, 0.35, 16, 0.2); a[:len(b)] += b * 0.4
    return norm(a)


def salière(dur, f_sec=12.0, seed=9):
    """Salière secouée : grains contre le verre au rythme de la secousse."""
    n = int(dur * SR); u = np.arange(n) / SR; r = np.random.default_rng(seed)
    x = bande(r.standard_normal((n, 2)), 3000, 12000)
    env = np.abs(np.sin(np.pi * f_sec * u)) ** 6 * np.clip(u / 0.05, 0, 1) * np.clip((dur - u) / 0.1, 0, 1)
    return norm(x * env[:, None])


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    B, C, D, F, F2, G, Hh = e("B"), e("C"), e("D"), e("F"), e("F2"), e("G"), e("H")
    dehors = ((T < C) | ((T >= F) & (T < F2)) | ((T >= G) & (T < Hh))).astype(float)
    dessous = (((T >= D) & (T < F)) | ((T >= F2) & (T < G))).astype(float)
    # 1. musique AUDIBLE (h 16/11) : base −29 dBFS (la voix est à −15), le ducking la baisse de 9 dB sous la voix ; montée sur le carton
    mu = lire(f"{S}/essence/musique/292.mp3"); o = int(6 * SR)
    m = mu[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    amb += m * courbe([(0, -32), (1.2, -29), (Hh - 0.3, -29), (Hh + 0.4, -25), (DUR - 0.5, -25), (DUR, -45)], T)[:, None]
    # 2. ambiances : route d'hiver mouillée dehors ; dessous de caisse : roulement étouffé
    rd = lire(f"{Q}/1242.wav"); rd = rd[int(20 * SR):int(20 * SR) + N]; rd = np.pad(rd, ((0, max(0, N - len(rd))), (0, 0)))[:N]; rd /= rms(rd)
    amb += bande(rd, 150, 3500) * (db(-40) * dehors)[:, None] + bande(rd, 40, 300) * (db(-40) * dessous)[:, None]
    # 3. A : la gerbe de neige à 0 s, le coup d'éponge, la nouvelle gerbe
    spl = norm(lire(f"{Q}/1311.wav")); rain = norm(lire(f"{Q}/1264.wav"))
    poser(fx, bande(spl, 80, 9000), e("splash0"), 0, None, -5, fi=0.002, fo=0.3)
    poser(fx, bande(rain, 400, 8000), e("splash0") + 0.05, 2.0, 2.8, -22, fi=0.02, fo=0.3)
    poser(fx, whoosh(0.55, 1500, 7000, seed=4), e("wipe"), 0, None, -20)
    poser(fx, tintement(2), e("wipe") + 0.45, 0, None, -24)
    poser(fx, bande(spl, 80, 9000), e("splash1"), 0, None, -9, fi=0.002, fo=0.3)
    # 4. B : plongée dans la croûte, la loupe, les cristaux qui tintent, « road salt »
    wh = norm(lire(f"{P2}/trans_fast_whoosh.wav"))
    poser(fx, bande(wh, 200, 6000), B, 0, 0.6, -24)
    poser(fx, ping(1800, 0.3, 14, 0.3), e("loupe"), 0, None, -22)
    for k, dt in enumerate([0.15, 0.5, 0.85, 1.3, 1.7, 2.05]): poser(fx, tintement(10 + k), e("loupe") + dt, 0, None, -27)
    poser(fx, tock(300, 0.14), e("salt"), 0, None, -17)
    # 5. C : deux gouttes, la tôle ; l'eau gèle et craque ; le thermomètre égrène ; « six below » se pose
    plip = norm(lire(f"{Q}/1317.wav"))
    poser(fx, plip, C + 0.2, 0, None, -22); poser(fx, plip, C + 0.45, 0, None, -24, vitesse=0.85)
    poser(fx, craque(0.6), e("freezeL"), 0, None, -14, fi=0.001)
    clk = norm(lire(f"{P2}/ui_type_soft_click.wav")); c0, c1 = e("cold"), e("six") + 0.25
    for k in range(18): poser(fx, clk, lerp(c0, c1, k / 17), 0, 0.08, -30 + k * 0.4, fi=0.001, fo=0.02)
    poser(fx, ping(660, 0.5, 8, 0.3), e("six") + 0.25, 0, None, -20)
    for k in range(4): poser(fx, plip, C + 2.6 + k * 1.15, 0, None, -28, vitesse=0.9 + 0.08 * k)
    # 6. D : la caméra plonge sous la voiture ; gouttes qui tombent ; « brake line »
    poser(fx, bande(wh, 150, 4000), e("dip"), 0, 0.6, -20, vitesse=0.9)
    drip = lire(f"{Q}/1879.wav"); drip = bande(drip / rms(drip), 200, 9000)
    a0, a1 = D + 0.3, F; n = int((a1 - a0) * SR); seg = np.resize(drip, (n, 2)); u = np.arange(n) / SR
    fx[int(a0 * SR):int(a0 * SR) + n] += seg * (db(-37) * np.clip(u / 0.4, 0, 1) * np.clip((a1 - a0 - u) / 0.3, 0, 1))[:, None]
    poser(fx, tock(420, 0.12), e("brake"), 0, None, -19)
    # 7. E : les barres montent, compteur, ×14
    for k in range(10): poser(fx, clk, e("bar2") + k * 0.12, 0, 0.08, -30 + k * 0.6, fi=0.001, fo=0.02)
    poser(fx, tock(380, 0.12), e("bar1"), 0, None, -22)
    poser(fx, tock(170, 0.25), e("x14"), 0, None, -12); poser(fx, ping(340, 0.4, 10, 0.2), e("x14"), 0, None, -18)
    # 8. F : le jet du nettoyeur (satisfaisant), ✓ ; F2 : le jet sous la voiture, plus sourd
    sh = lire(f"{Q}/1870.wav"); sh = sh / rms(sh)
    def jet_son(a, b, lo, hi, gdb):
        n = int((b - a) * SR); x = bande(np.resize(sh, (n, 2)), lo, hi); u = np.arange(n) / SR
        env = np.clip(u / 0.12, 0, 1) * np.clip((b - a - u) / 0.25, 0, 1) * (1 + 0.15 * np.sin(2 * np.pi * 9 * u))
        fx[int(a * SR):int(a * SR) + n] += x * (db(gdb) * env)[:, None]
    jet_son(F + 0.05, F2, 250, 11000, -25)
    poser(fx, ping(880, 0.4, 9, 0.3), e("ok1"), 0, None, -21)
    jet_son(F2 + 0.05, e("rinseB") + 0.2, 150, 6000, -26)
    for k in range(5): poser(fx, plip, e("rinseA") + 0.2 + k * 0.22, 0, None, -27, vitesse=0.8 + 0.1 * k)
    poser(fx, ping(990, 0.4, 9, 0.3), e("ok2"), 0, None, -21)
    # 9. G : la portière propre brille ; la salière géante (chute A8)
    poser(fx, tintement(31), G + 0.3, 0, None, -26); poser(fx, tintement(32), G + 0.75, 0, None, -28)
    s0 = e("shaker"); poser(fx, bande(wh, 200, 4000), s0 - 0.3, 0, 0.5, -24, vitesse=1.15)
    poser(fx, salière(1.6), s0, 0, None, -19)
    # 10. H : carton (A9), YES / NO
    poser(fx, tock(480), Hh, 0, None, -15)
    poser(fx, ping(740, 0.3, 12, 0.3), e("yesno"), 0, None, -22); poser(fx, ping(988, 0.3, 12, 0.3), e("yesno") + 0.12, 0, None, -23)
    # 11. voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(fx[i:j]) / vref + 1e-9), 20 * np.log10(rms(amb[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance+musique")
    for nom, a0, a1 in [("gerbe 0 s", 0.1, 0.5), ("sous voix A", 1.0, 1.8), ("éponge", e("wipe"), e("wipe") + 0.5), ("cristaux", e("loupe"), e("loupe") + 2.0), ("glace", e("freezeL"), e("freezeL") + 0.4),
                        ("dessous", D + 0.6, e("probe")), ("×14", e("x14"), e("x14") + 0.3), ("jet", F + 0.2, F2), ("jet dessous", F2 + 0.2, e("rinseB")), ("salière", s0, s0 + 1.4), ("carton", Hh + 0.4, DUR - 0.6)]:
        f_, a_ = mes(a0, a1); print(f"  {nom:12s} {f_:6.1f} · {a_:6.1f}")
    # musique seule, sous la voix et dans les respirations
    env = np.abs(vx) > 0.01; i0, i1 = int(1.0 * SR), int((Hh - 0.3) * SR)
    mus = amb[i0:i1]; on = moyenne(env[i0:i1], int(0.3 * SR)) > 0.5
    print(f"  musique sous la voix {20 * np.log10(rms(mus[on]) / vref):.1f} dB · dans les respirations {20 * np.log10(rms(mus[~on]) / vref):.1f} dB")
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
