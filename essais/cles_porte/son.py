#!/usr/bin/env python3
"""Bande-son du Reel « Do you leave your keys by the front door? » (film.html). Instants = timeline.json exportée par la scène.
Variable du Reel : l'accroche. Le son porte le premier déclencheur : à 0,0 s le double bip d'ouverture d'une voiture (le bruit que
chacun reconnaît comme celui de SA voiture), puis les phares qui claquent, le démarreur et le moteur qui fonce sur nous, coupé net au
noir (silence 0,35 s, musique comprise). Relance R1 (≈ 7 s) : souffle de la main qui jaillit, claquement sec de la poignée.
Relance R2 (≈ 17,4 s) : claquement des phares, moteur qui rugit.
Code sonore de l'explication : la question de la voiture = ping montant doux (bleu) ; la réponse de la clé = double blip (orange) ;
le relais = tic-tic de données ; « oui » = le même double bip qu'à 0 s (la boucle se ferme).
Musique « Vastness » AUDIBLE (h 16/11 17:22) : ≈ −20 dB sous la voix, ≈ −14 dB dans les respirations ; mesuré et imprimé.
Enregistrements Mixkit (Mixkit Sound Effects Free License, sans crédit), déjà dans /mnt/project-files/son/ :
portiere/src/1131 (clic mécanique : relais des phares), portiere/src/1539 (loquet de portière : la poignée), pack_v2/src/mixkit/1538
(voiture qui passe vite : l'approche), 1559 (démarreur), 1566 (moteur qui démarre : R2), 1558 (clés qui tintent), 1490 (whoosh),
2356 (pop sec), demarrage/src/1175 (vent d'hiver), musique essence/musique/292.mp3 « Vastness » (Mixkit Stock Music Free License).
Synthèse maison (numpy) : bip de déverrouillage, pings de la question, blips de la réponse, données du relais, horloge.
  node tools/rendu_html.mjs essais/cles_porte/film.html x --frames 0 --out /tmp/x --timeline essais/cles_porte/timeline.json
  python3 essais/cles_porte/son.py sortie.wav"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; MK = f"{S}/pack_v2/src/mixkit"; PO = f"{S}/portiere/src"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = json.load(open(f"{H}/timeline.json"))["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.9          # film.html : VD
VOIX_DB = -15
TAU_ = 2 * np.pi


def chirp(f=2650, dur=0.075):
    """Bip de déverrouillage : onde presque carrée, très brève, filtrée comme un petit transducteur (1,5-7 kHz : audible au téléphone)."""
    u = np.arange(int(dur * SR)) / SR
    x = np.tanh(5 * np.sin(TAU_ * f * u)) * np.minimum(1, u / 0.002) * np.clip((dur - u) / 0.01, 0, 1)
    x = bande(x, 1500, 7000)
    return np.stack([x, x], 1) * 0.6


def claque():
    """Claquement sec 1-5 kHz (relais des phares) : attaque 1 ms, audible au téléphone."""
    u = np.arange(int(0.06 * SR)) / SR; x = bande(np.random.default_rng(11).standard_normal(len(u)), 1000, 5000) * np.exp(-u * 70) * np.minimum(1, u / 0.001)
    x = norm(x); return np.stack([x, x], 1)


def question(f0=1180, f1=1560, dur=0.32):
    """La voiture demande « ma clé ? » : glissando montant doux (bleu)."""
    u = np.arange(int(dur * SR)) / SR; f = f0 + (f1 - f0) * np.clip(u / (dur * 0.6), 0, 1)
    x = np.sin(TAU_ * np.cumsum(f) / SR) * np.exp(-u * 7) * np.minimum(1, u / 0.004)
    x += 0.25 * np.sin(TAU_ * np.cumsum(2 * f) / SR) * np.exp(-u * 12)
    return np.stack([x, x], 1) * 0.5


def blip2(f=1760):
    """La clé répond : deux blips courts (orange)."""
    a = ping(f, 0.09, 30, 0.4); b = ping(f * 1.26, 0.12, 26, 0.4); out = np.zeros((int(0.25 * SR), 2))
    out[:len(a)] += a; i = int(0.1 * SR); out[i:i + len(b)] += b
    return out


def donnees(dur=0.35, seed=3):
    """Le relais : tic-tic de données, rapide et fin."""
    r = np.random.default_rng(seed); out = np.zeros((int(dur * SR), 2)); k = 0.0
    while k < dur - 0.02:
        t_ = tock(r.uniform(2400, 3600), 0.018); i = int(k * SR); out[i:i + len(t_)] += t_ * r.uniform(0.5, 1.0); k += r.uniform(0.025, 0.045)
    return out


def bourdon(dur, f=118):
    """Le boîtier s'allume : bourdonnement électrique bas, harmoniques au-dessus de 300 Hz pour le téléphone."""
    u = np.arange(int(dur * SR)) / SR
    x = sum(np.sin(TAU_ * f * h * u) / h for h in (1, 3, 5, 7, 9)) * (0.6 + 0.4 * np.sin(TAU_ * 6 * u))
    x = bande(x, 250, 3000) * np.minimum(1, u / 0.05) * np.clip((dur - u) / 0.2, 0, 1)
    return np.stack([x, x], 1) * 0.3


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    B, C, D, R2, E, F, F2, G, Hh = (e(k) for k in ("B", "C", "D", "R2", "E", "F", "F2", "G", "H"))
    # 1. musique : entre à 0,4 s (après le bip, pour qu'il sonne seul), coupée au noir, reprise à 3 h du matin
    mu = lire(f"{S}/essence/musique/292.mp3"); o = int(6 * SR)
    m = mu[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    musq = m * courbe([(0, -70), (0.35, -70), (0.6, -30), (e("pass") - 0.1, -29), (e("pass") + 0.05, -36), (B + 0.5, -29),
                       (Hh - 0.3, -29), (Hh + 0.4, -25), (DUR - 0.5, -25), (DUR, -45)], T)[:, None]
    # 2. ambiance de nuit : vent d'hiver très bas, dehors seulement
    wind = lire(f"{S}/demarrage/src/1175.wav")
    for a0, a1, gdb in [(0, C, -37), (D, R2 + 0.05, -37), (R2, E, -40)]:
        seg = boucle(wind, 0.5, 12.5, int((a1 - a0) * SR) + 1); poser(amb, bande(seg, 150, 6000), a0, 0, None, gdb, fi=0.02, fo=0.05)
    # 3. O1 : double bip de déverrouillage (sur les deux clignotements) + relais des clignotants
    clk = norm(lire(f"{PO}/1131.wav"))
    for k in ("chirp", "blink2"):
        poser(fx, chirp(), e(k), 0, None, -7, fi=0.0005, fo=0.005)
        poser(fx, bande(clk, 400, 9000), max(0, e(k) - 0.04), 0.40 + max(0, 0.04 - e(k)), 0.55, -18, fi=0.001, fo=0.02)
    # O2 : phares qui claquent, démarreur, moteur qui fonce, coupé net au noir
    poser(fx, bande(clk, 300, 9000), e("lights") - 0.04, 0.40, 0.6, -3, fi=0.0005, fo=0.03)
    poser(fx, claque(), e("lights"), 0, None, -10, fi=0.0003, fo=0.02)
    poser(fx, tock(150, 0.2), e("lights"), 0, None, -16)
    st = norm(lire(f"{MK}/1559_car_start_ignition.wav")); poser(fx, bande(st, 80, 9000), e("roll") - 0.5, 0.24, 1.1, -12, fi=0.01, fo=0.05)
    rev = norm(lire(f"{MK}/1566_car_engine_start.wav")); poser(fx, bande(rev, 60, 9000), e("roll") + 0.1, 0.18, 2.0, -11, fi=0.01, fo=0.05)
    drv = norm(lire(f"{MK}/1538_car_fast_drive_by.wav"))           # le passage : pic du fichier (1,22 s) sur l'instant où elle nous frôle
    poser(fx, bande(drv, 60, 10000), e("pass") + 0.12 - 1.22 + 0.3, 0.3, None, -5, fi=0.3, fo=0.6)
    sw = whoosh(e("pass") + 0.15 - e("roll"), 400, 7000, seed=3); sw *= np.linspace(0.1, 1, len(sw))[:, None] ** 3
    poser(fx, sw, e("roll"), 0, None, -12, fi=0.05, fo=0.01)
    poser(fx, whoosh(0.5, 500, 9000, seed=4), e("pass"), 0, None, -8, fi=0.01, fo=0.2)
    # 4. B : la voiture qui s'en va dans l'allée, l'horloge, la poussée vers la fenêtre
    poser(fx, ping(1900, 0.12, 30, 0.2), e("B") + 0.25, 0, None, -24)
    poser(fx, bande(drv, 60, 5000), e("gone") + 0.5, 2.0, 3.7, -24, fi=0.4, fo=0.8)
    poser(fx, whoosh(0.7, 300, 3000, seed=8), e("push"), 0, None, -24)
    # 5. C, relance R1 : souffle de la main qui jaillit, claquement de la poignée, la question
    lat = norm(lire(f"{PO}/1539.wav"))
    sw = whoosh(e("grab") - e("swoosh") + 0.02, 500, 9000, seed=5); sw *= np.linspace(1, 0.4, len(sw))[:, None]
    poser(fx, sw, e("swoosh"), 0, None, -5, fi=0.003, fo=0.003)
    poser(fx, bande(lat, 300, 10000), e("grab") - 0.02, 0.50, 0.64, 0, fi=0.0005, fo=0.03)
    tc_ = np.arange(int(0.08 * SR)) / SR; crack = bande(np.random.default_rng(7).standard_normal(len(tc_)), 1200, 5500) * np.exp(-tc_ * 50) * np.minimum(1, tc_ / 0.001)
    crack = norm(crack); poser(fx, np.stack([crack, crack], 1), e("grab"), 0, None, -12, fi=0.0003, fo=0.02)
    poser(fx, tock(110, 0.15), e("grab"), 0, None, -16)
    poser(fx, question(), e("ask1") + 0.16, 0, None, -16)
    for k in ("ask2", "ask3"): poser(fx, question(), e(k), 0, None, -19)
    poser(fx, whoosh(1.0, 200, 2500, seed=9), e("zoomOut"), 0, None, -26)
    # 6. D : retour en arrière (souffle à l'envers + tics d'horloge), les boîtiers, la chaîne, « oui »
    wh = norm(lire(f"{MK}/1490_trans_fast_whoosh.wav"))
    poser(fx, bande(wh[::-1].copy(), 200, 7000), D, 0, None, -18, fi=0.01, fo=0.08)
    for k in range(4): poser(fx, tock(1500 - 120 * k, 0.03), D + 0.03 + k * 0.08, 0, None, -24)
    poser(fx, bourdon(R2 - e("th1")), e("th1"), 0, None, -30); poser(fx, bourdon(R2 - e("th2"), 131), e("th2"), 0, None, -31)
    poser(fx, question(), e("q"), 0, None, -17)
    poser(fx, donnees(0.35, 3), e("relay1"), 0, None, -20)
    poser(fx, question(1300, 1700, 0.3), e("relay2"), 0, None, -18)
    poser(fx, blip2(), e("answer"), 0, None, -12); poser(fx, blip2(), e("answer2"), 0, None, -15)
    poser(fx, donnees(0.35, 5), e("relay3"), 0, None, -20)
    poser(fx, blip2(1600), e("relay4"), 0, None, -17)
    for dt in (0.0, 0.2): poser(fx, chirp(), e("unlock") + dt, 0, None, -19, fi=0.0005, fo=0.005)
    # 7. R2 : phares qui claquent, moteur qui rugit vers nous
    poser(fx, bande(clk, 300, 9000), e("R2on") - 0.04, 0.40, 0.6, -2, fi=0.0005, fo=0.03)
    poser(fx, claque(), e("R2on"), 0, None, -6, fi=0.0003, fo=0.02)
    poser(fx, bande(rev, 220, 9000), e("R2on") + 0.04, 0.22, 1.0, -10, fi=0.005, fo=0.15)
    poser(fx, whoosh(E - e("R2on"), 400, 6000, seed=13) * np.linspace(0.3, 1, int((E - e("R2on")) * SR))[:, None], e("R2on"), 0, None, -14, fi=0.02, fo=0.01)
    # 8. E : les 35 voitures (pops), 18 qui partent (petits passages), compteur
    pop = norm(lire(f"{MK}/2356_list_dry_pop.wav"))
    for k in range(35): poser(fx, pop, e("pop") + k * 0.035, 0, 0.12, -21 + (k % 3), fi=0.001, fo=0.02, vitesse=1.0 + 0.01 * (k % 5))
    for k in range(18):
        poser(fx, whoosh(0.32, 600, 6000, seed=20 + k), e("drove") + 0.12 + k * 0.07, 0, None, -21)
        poser(fx, tock(1200 + 30 * k, 0.03), e("drove") + 0.1 + k * 0.07, 0, None, -22)
    # 9. F : le boîtier qui appelle, la clé qui s'éloigne (tintement de clés) ; F2 : la poignée, la question, rien ne répond, ✓
    for k in range(3): poser(fx, question(1100, 1400, 0.25), F + 0.3 + 0.3 * k, 0, None, -27)
    keys = norm(lire(f"{MK}/1558_car_keys.wav")); poser(fx, bande(keys, 400, 12000), e("keymove") - 0.3, 0.3, 1.15, -16, fi=0.01, fo=0.2)
    poser(fx, whoosh(0.8, 300, 4000, seed=21), e("keymove"), 0, None, -24)
    poser(fx, bande(lat, 300, 10000), e("pull") - 0.04, 0.48, 0.8, -8, fi=0.0005, fo=0.05)
    poser(fx, question(), e("ask4"), 0, None, -17); poser(fx, question(), e("ask4") + 0.45, 0, None, -21)
    poser(fx, ping(880, 0.4, 9, 0.3), e("ok"), 0, None, -17); poser(fx, ping(1320, 0.4, 9, 0.3), e("ok") + 0.09, 0, None, -20)
    # 10. G : la clé golden retriever ; chaque appel, elle répond ; elle frétille (clés qui tintent)
    for k in ("call1", "call2", "call3", "call4"):
        poser(fx, question(), e(k), 0, None, -20); poser(fx, blip2(), e(k) + 0.45, 0, None, -15)
    poser(fx, bande(keys, 400, 12000), e("dog") - 0.32, 0.3, 1.15, -15, fi=0.01, fo=0.2, vitesse=1.08)
    poser(fx, bande(keys, 400, 12000), e("call3") + 0.2, 0.3, 1.0, -19, fi=0.01, fo=0.2, vitesse=1.15)
    # 11. carton (A9)
    poser(fx, tock(480), Hh, 0, None, -15)
    for k in range(3): poser(fx, pop, e("chips") + k * 0.12, 0, 0.12, -20, fi=0.001, fo=0.02, vitesse=1.0 + 0.05 * k)
    # 12. voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx, amb_db=-6, fx_db=-3); ducking(musq, np.zeros_like(musq), vx)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = amb + musq + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(fx[i:j]) / vref + 1e-9), 20 * np.log10(rms(amb[i:j] + musq[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance+musique")
    for nom, a0, a1 in [("bip 0 s", 0.0, 0.3), ("phares", e("lights"), e("lights") + 0.2), ("moteur fonce", e("pass") - 0.6, e("pass")), ("passage", e("pass"), e("gone")),
                        ("main R1", e("swoosh"), e("grab") + 0.25), ("relais", e("q"), e("unlock")), ("bip oui", e("unlock"), e("unlock") + 0.3),
                        ("R2", e("R2on"), E), ("NICB", e("drove"), e("drove") + 1.4), ("pochette", e("pull"), e("ok") + 0.4), ("retriever", G, Hh), ("carton", Hh + 0.4, DUR - 0.6)]:
        f_, a_ = mes(a0, a1); print(f"  {nom:14s} {f_:6.1f} · {a_:6.1f}")
    env = np.abs(vx) > 0.01; i0, i1 = int(1.0 * SR), int((Hh - 0.3) * SR)
    on = moyenne(env[i0:i1], int(0.3 * SR)) > 0.5
    for nom, x in [("musique", musq[i0:i1]), ("ambiances", amb[i0:i1])]:
        print(f"  {nom} sous la voix {20 * np.log10(rms(x[on]) / vref):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on]) / vref):.1f} dB")
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
