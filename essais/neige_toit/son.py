#!/usr/bin/env python3
"""Bande-son du Reel « Do you really need to clear the snow off your roof? » (film.html). Instants = timeline.json exportée par la scène.
Plan son du pitch (v2) : le suspense passe par l'oreille, l'image reste lisible son coupé.
- O3 (0-2,5 s) : roulement d'autoroute, la plaque qui craque en se décollant, souffle qui monte, puis retour en arrière (souffle à l'envers).
- L'allée : vent d'hiver feutré, raclements nets de la brosse sur le verre (satisfaisant, proche).
- Trois feux rouges : à chaque freinage, crissement de la plaque qui glisse, plus long et plus grave à chaque fois (compte à rebours sonore).
- Avant l'avalanche : tout se coupe ≈ 0,5 s (musique comprise), puis « whump » lourd et étouffé, essuie-glaces qui forcent (caoutchouc).
- Autoroute : flocons qui tintent, souffle qui monte, impact sourd sur NOTRE pare-brise, essuie-glaces.
- Fin : la plaque poussée du toit (crissement long, chute), deux coups de brosse, l'étiquette qui égrène jusqu'à $1,000.
Musique « Vastness » AUDIBLE (h 16/11 17:22) : ≈ −20 dB sous la voix pendant qu'elle parle, ≈ −14 dB dans les respirations ; mesuré et imprimé.
Enregistrements Mixkit (Mixkit Sound Effects Free License, sans crédit ; provenance : sons.json) dans /mnt/project-files/son/neige_toit/ :
539 « Footsteps on the snow », 1175 « Winter wind loop », 2498 « Body impact falling into the sand », 1494 « Sand swish », 719 « Car double horn »,
2658 « Wind blowing ambience », 1627 « Truck in highway passing by », 2182 « Wood hard hit » ; réutilisés : essuie_glaces/src/1009 « Rubber squeaking »,
descente/src/1561 « Cars starting » (ralenti), pack_v2 (whoosh, clic) ; musique essence/musique/292.mp3 « Vastness » (Mixkit Stock Music Free License).
Tintements (flocons, cristaux) : synthèse numpy.
  node tools/rendu_html.mjs essais/neige_toit/film.html x --frames 0 --out /tmp/x --timeline essais/neige_toit/timeline.json
  python3 essais/neige_toit/son.py sortie.wav"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P2 = f"{S}/pack_v2/norm"; Q = f"{S}/neige_toit"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = json.load(open(f"{H}/timeline.json"))["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.3          # film.html : VD
VOIX_DB = -15
lerp = lambda a, b, u: a + (b - a) * u


def tintement(seed=1, lo=3200, hi=5200):
    r = np.random.default_rng(seed); f = r.uniform(lo, hi)
    a = ping(f, 0.5, 11, 0.5); b = ping(f * 1.5, 0.35, 16, 0.2); a[:len(b)] += b * 0.4
    return norm(a)


def boucle_seg(x, a0, a1, lo=None, hi=None):
    """x en boucle de a0 à a1 (s), normalisé en RMS, filtré."""
    n = int((a1 - a0) * SR); seg = np.resize(x / rms(x), (n, 2))
    return bande(seg, lo, hi) if (lo or hi) else seg


def poser_boucle(piste, x, a0, a1, gdb, lo=None, hi=None, fi=0.3, fo=0.3):
    if a1 <= a0: return
    seg = boucle_seg(x, a0, a1, lo, hi); n = len(seg); u = np.arange(n) / SR
    env = np.clip(u / fi, 0, 1) * np.clip((a1 - a0 - u) / fo, 0, 1)
    i = int(a0 * SR); piste[i:i + n] += seg[:len(piste) - i] * (db(gdb) * env[:len(piste) - i])[:, None]


TAU_ = 2 * np.pi
IMP = [float(v) for v in os.environ.get('IMP', '-14 -24 -4 -3 5 0 0 -8').split()]   # gains (dB) : chute de sable, grave, bois, craquement ; saturation ; attaque sèche, corps > 300 Hz, claquement


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    B, C, D, E, F, Hh = e("B"), e("C"), e("D"), e("E"), e("F"), e("H")
    whump, rew = e("whump"), e("rewind")
    # 1. musique AUDIBLE : base −29 dBFS (voix −15), le ducking la baisse sous la voix ; coupée 0,5 s avant l'avalanche, reprise après
    mu = lire(f"{S}/essence/musique/292.mp3"); o = int(6 * SR)
    m = mu[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    musq = m * courbe([(0, -31), (1.0, -29), (rew, -29), (rew + 0.15, -33), (B + 0.4, -29), (whump - 0.55, -29), (whump - 0.45, -70), (whump + 0.5, -70),
                       (whump + 1.4, -29), (Hh - 0.3, -29), (Hh + 0.4, -25), (DUR - 0.5, -25), (DUR, -45)], T)[:, None]
    # 2. ambiances : autoroute (roulement d'habitacle + souffle), allée et rue (vent d'hiver), silence avant l'avalanche
    truck = lire(f"{Q}/camion_autoroute.wav"); wind = lire(f"{Q}/vent_hiver.wav"); gust = lire(f"{Q}/vent_souffle.wav")
    idle = lire(f"{S}/descente/src/1561.wav")[int(7.6 * SR):int(11.6 * SR)]
    for a0, a1 in [(0, rew + 0.1), (E, F)]:
        poser_boucle(amb, truck[int(4 * SR):int(14 * SR)], a0, a1, -31, 40, 1400, fi=0.02, fo=0.1)
        poser_boucle(amb, gust[int(10 * SR):int(30 * SR)], a0, a1, -35, 200, 6000, fi=0.02, fo=0.1)
    poser_boucle(amb, wind, B, C + 0.2, -36, 120, 7000, fi=0.1, fo=0.2)
    poser_boucle(amb, wind, C, whump - 0.5, -38, 120, 7000, fi=0.1, fo=0.05)
    poser_boucle(amb, idle, C, D, -40, 40, 900, fi=0.2, fo=0.1)
    poser_boucle(amb, wind, whump + 0.1, E, -38, 120, 7000, fi=0.5, fo=0.1)
    poser_boucle(amb, wind, F, Hh + 0.3, -37, 120, 7000, fi=0.1, fo=0.3)
    # 3. O3 : la plaque craque en se décollant, souffle qui monte jusqu'à l'arrêt sur image ; retour en arrière
    crunch = norm(lire(f"{Q}/neige_pas.wav")); wh = norm(lire(f"{P2}/trans_fast_whoosh.wav"))
    poser(fx, bande(crunch, 150, 6000), e("lift0"), 1.0, 1.6, -18, fi=0.01, fo=0.1)
    sw = whoosh(rew - e("fly0"), 300, 5000, seed=3); sw *= np.linspace(0.2, 1, len(sw))[:, None] ** 2
    poser(fx, sw, e("fly0"), 0, None, -15, fi=0.05, fo=0.01)
    poser(fx, bande(wh[::-1].copy(), 200, 7000), rew, 0, None, -16, fi=0.01, fo=0.08)
    for k in range(5): poser(fx, tock(900 - 120 * k, 0.05), rew + 0.02 + k * 0.03, 0, None, -26)
    # 4. l'allée : coups de brosse sur le verre (satisfaisants), ✓, la plaque qui scintille
    br = norm(lire(f"{Q}/brosse_sable.wav"))
    for k, n in enumerate(["brush1", "brush2", "brush3", "brush4"]): poser(fx, bande(br, 300, 11000), e(n) + [-0.05, 0.06, 0.0, 0.01][k], 0.05, 0.75, -15 - k, fi=0.01, fo=0.12, vitesse=1.0 + 0.06 * k)
    poser(fx, ping(880, 0.4, 9, 0.3), e("ok_ws"), 0, None, -18)
    for k, dt in enumerate([0.0, 0.25, 0.5, 0.8]): poser(fx, tintement(10 + k, 4000, 6500), e("roof_q") + dt, 0, None, -27)
    # 5. trois feux rouges : la plaque crisse en glissant, plus long et plus grave à chaque freinage (compte à rebours sonore)
    for k, n in enumerate(["brake1", "brake2", "brake3"]):
        poser(fx, bande(crunch, 80, 5000 - 1000 * k), e(n) + [0.03, -0.09, 0.03][k], 1.0, 1.0 + [0.45, 0.6, 0.58][k], [-16, -21, -15][k], fi=0.02, fo=0.15, vitesse=0.9 - 0.1 * k)
        poser(fx, tock(140, 0.18), e(n) - 0.02, 0, None, -24)            # la caisse qui plonge
    # 6. carrefour : silence, « whump » lourd et étouffé, essuie-glaces qui forcent ; la voiture qui croise klaxonne
    thud = norm(lire(f"{Q}/chute_sable.wav")); wood = norm(lire(f"{Q}/choc_bois.wav"))
    # menace dans le silence : deux petits craquements de la lèvre, la masse qui part (souffle court)
    poser(fx, bande(crunch, 300, 7000), e("slip1"), 1.05, 1.22, -28, fi=0.003, fo=0.05)
    poser(fx, bande(crunch, 250, 7000), e("slip2"), 1.10, 1.30, -26, fi=0.003, fo=0.05, vitesse=0.9)
    poser(fx, whoosh(0.14, 400, 6000, seed=11), e("drop"), 0, None, -25, fi=0.01, fo=0.01)
    # le choc : couches regroupées puis saturées ensemble, pour un son dense (faible facteur de crête) qui passe au-dessus de la voix
    # malgré le limiteur final et qui garde du corps au-dessus de 400 Hz (haut-parleur de téléphone)
    imp = np.zeros((N, 2))
    poser(imp, bande(thud, 30, 2200), whump, 0, None, IMP[0], fi=0.002, fo=0.2, vitesse=0.8)
    ts_ = np.arange(int(0.55 * SR)) / SR; sub = np.sin(TAU_ * np.cumsum(70 - 28 * (1 - np.exp(-ts_ * 6))) / SR) * np.exp(-ts_ * 7) * np.minimum(1, ts_ / 0.003)
    poser(imp, np.stack([sub, sub], 1), whump, 0, None, IMP[1], fi=0.001, fo=0.1)   # couche grave sous 120 Hz (70 → 42 Hz) : le poids de la plaque
    poser(imp, bande(wood, 60, 1800), whump + 0.01, 0, None, IMP[2], fi=0.002, fo=0.1)
    poser(imp, bande(crunch, 150, 5000), whump + 0.01, 1.0, 1.5, IMP[3], fi=0.01, fo=0.2, vitesse=0.7)
    poser(imp, bande(crunch, 1000, 6000), whump, 1.0, 1.25, IMP[5], fi=0.001, fo=0.08)   # attaque sèche 1-6 kHz : ce qu'entend un haut-parleur de téléphone
    poser(imp, bande(thud, 300, 4000), whump, 0, None, IMP[6], fi=0.001, fo=0.15, vitesse=0.9)   # corps du choc au-dessus de 300 Hz
    tc_ = np.arange(int(0.15 * SR)) / SR; crack = bande(np.random.default_rng(7).standard_normal(len(tc_)), 1200, 5500) * np.exp(-tc_ * 35) * np.minimum(1, tc_ / 0.002)
    crack = bande(np.tanh(4 * crack / (np.abs(crack).max() or 1)) / np.tanh(4), 1000, 6000)   # saturé (facteur de crête bas) puis refiltré : sans harmoniques aiguës, pas de crête vraie qui déborde après AAC
    poser(imp, np.stack([crack, crack * 0.9], 1), whump, 0, None, IMP[7], fi=0.0005, fo=0.03)   # claquement net (attaque 2 ms) sur l'image du contact
    pk = np.abs(imp).max() or 1; imp = np.tanh(IMP[4] * imp / pk) / np.tanh(IMP[4]) * pk
    imp = bande(imp, None, 7000)                         # la saturation crée des aigus qui font déborder la crête vraie : on les retire
    ui = T - whump; imp *= np.where(ui < 0.015, 1.0, 0.25 + 0.75 * np.exp(-np.clip(ui - 0.015, 0, None) * 14))[:, None] * np.where(ui < 0.2, 1.0, np.exp(-np.clip(ui - 0.2, 0, None) * 6))[:, None]   # le coup sec d'abord, puis la masse qui se tasse
    fx += imp
    poser(fx, whoosh(1.3, 1500, 10000, seed=12) * np.linspace(1, 0, int(1.3 * SR))[:, None] ** 2, whump + 0.02, 0, None, -19, fi=0.003, fo=0.2)   # poudre qui retombe
    for k in range(6): poser(fx, bande(crunch, 200, 6000), whump + 0.35 + k * 0.11, 1.0 + 0.07 * k, 1.07 + 0.07 * k, -27 - k, fi=0.003, fo=0.03)   # blocs qui retombent sur le capot
    rub = norm(lire(f"{S}/essuie_glaces/src/1009.wav"))
    w0 = e("wipers"); per = np.pi / 1.6
    for k in range(int((E - w0) / per) + 1): poser(fx, bande(rub, 300, 6000), w0 + k * per, 0, 0.5, -15, fi=0.02, fo=0.1, vitesse=0.95 + 0.05 * (k % 2))
    horn = norm(lire(f"{Q}/klaxon_double.wav"))
    poser(fx, bande(horn, 200, 5000), e("cross") + 0.25, 0, None, -19, fi=0.005, fo=0.1)
    poser(fx, whoosh(0.9, 150, 2500, seed=7), e("cross") + 0.1, 0, None, -24)
    poser(fx, tock(170, 0.25), e("blind"), 0, None, -16)
    # 7. autoroute : flocons qui tintent, la plaque part, impact sourd sur NOTRE pare-brise, essuie-glaces
    for k in range(6): poser(fx, tintement(40 + k, 5000, 8000), e("flakes") + k * 0.22, 0, None, -31)
    poser(fx, bande(crunch, 150, 6000), e("lift"), 1.0, 1.7, -16, fi=0.01, fo=0.1)
    sw2 = whoosh(e("hit") - e("lift"), 300, 5000, seed=5); sw2 *= np.linspace(0.2, 1, len(sw2))[:, None] ** 2
    poser(fx, sw2, e("lift"), 0, None, -14, fi=0.05, fo=0.005)
    poser(fx, bande(thud, 30, 3000), e("hit"), 0, None, -4, fi=0.001, fo=0.25, vitesse=0.85)
    poser(fx, bande(wood, 30, 300), e("hit"), 0, None, -9, fi=0.001, fo=0.1)
    for k in range(3): poser(fx, bande(rub, 300, 6000), e("wipersE") + k * 0.6, 0, 0.5, -15, fi=0.02, fo=0.1)
    # 8. la plaque poussée du toit (crissement long, satisfaisant), sa chute ; deux coups de brosse ; ✓ ✓
    poser(fx, bande(crunch, 100, 7000), e("push"), 1.0, 1.0 + (e("fall") - e("push")) + 0.1, -15, fi=0.02, fo=0.1, vitesse=0.95)
    poser(fx, bande(thud, 40, 3000), e("fall"), 0, None, -10, fi=0.002, fo=0.2)
    poser(fx, ping(880, 0.4, 9, 0.3), e("ok_roof"), 0, None, -21)
    for k, n in enumerate(["ws1", "ws2", "ws3"]): poser(fx, bande(br, 300, 11000), e(n) - 0.03, 0.05, 0.5, -16, fi=0.01, fo=0.1, vitesse=1.15)
    poser(fx, ping(990, 0.4, 9, 0.3), e("ok_glass"), 0, None, -21)
    # 9. A8 : le chapeau (un tintement) ; l'étiquette qui égrène jusqu'à $1,000 (clics qui montent), « ding » final
    poser(fx, tintement(60, 3000, 4000), e("hat"), 0, None, -25)
    clk = norm(lire(f"{P2}/ui_type_soft_click.wav")); c0, c1 = e("tag"), e("tag_end")
    for k in range(20): poser(fx, clk, lerp(c0, c1, (k / 19) ** 0.8), 0, 0.08, -22 + k * 0.3, fi=0.001, fo=0.02)
    poser(fx, ping(1320, 0.6, 7, 0.3), c1, 0, None, -19); poser(fx, ping(660, 0.6, 7, 0.2), c1, 0, None, -23)
    # 10. carton (A9), YES / NO
    poser(fx, tock(480), Hh, 0, None, -15)
    poser(fx, ping(740, 0.3, 12, 0.3), e("yesno"), 0, None, -22); poser(fx, ping(988, 0.3, 12, 0.3), e("yesno") + 0.12, 0, None, -23)
    # 11. voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx); ducking(musq, np.zeros_like(musq), vx)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = amb + musq + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(fx[i:j]) / vref + 1e-9), 20 * np.log10(rms(amb[i:j] + musq[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance+musique")
    for nom, a0, a1 in [("autoroute 0 s", 0.05, 0.6), ("vol O3", 1.5, rew), ("brosse", e("brush1"), e("brush1") + 0.6), ("freinage 1", e("brake1"), e("brake1") + 0.5),
                        ("freinage 3", e("brake3"), e("brake3") + 0.8), ("silence", whump - 0.45, whump - 0.02), ("whump", whump, whump + 0.4), ("essuie-glaces", e("wipers"), e("wipers") + 1.4),
                        ("klaxon", e("cross") + 0.25, e("cross") + 0.9), ("impact", e("hit"), e("hit") + 0.4), ("poussée toit", e("push"), e("fall")), ("étiquette", c0, c1), ("carton", Hh + 0.4, DUR - 0.6)]:
        f_, a_ = mes(a0, a1); print(f"  {nom:14s} {f_:6.1f} · {a_:6.1f}")
    env = np.abs(vx) > 0.01; i0, i1 = int(1.0 * SR), int((Hh - 0.3) * SR)
    on = moyenne(env[i0:i1], int(0.3 * SR)) > 0.5
    for nom, x in [("musique", musq[i0:i1]), ("ambiances", amb[i0:i1])]:
        print(f"  {nom} sous la voix {20 * np.log10(rms(x[on]) / vref):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on]) / vref):.1f} dB")
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
