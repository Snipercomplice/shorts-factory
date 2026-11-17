#!/usr/bin/env python3
"""Bande-son du Reel « pneu qui éclate » (film.html, format papa). Instants = timeline.json exportée par la scène.
Retour de h (17/11) : « les bruits "tinn" tu peux choisir bien mieux » → plus aucune synthèse : chaque son est un
enregistrement Mixkit réel, mesuré (attaque, queue, part 1-5 kHz audible au téléphone). Référence de h (Reel
« bouncingball0 », 4,35 M de vues, mesuré le 17/11) : chaque contact visible a son son, court et net, calé à l'image près ;
le rythme porte le récit. Appliqué ici :
  - 0,0 s : l'éclatement = 3 couches réelles (claquement « shatter shot » 0-0,35 s, « hard pop » pour l'attaque, corps
    grave d'« explosion hit ») ; la musique n'entre qu'après ;
  - le caoutchouc qui bat : un « thwack » (début d'un coup de poing réel, 60 ms) à chaque tour de la roue dessinée,
    rythme calculé sur la même phase que l'image (flap) : rapide sur l'autoroute, il ralentit jusqu'à l'arrêt en F ;
  - tête-à-queue : tourbillon réel « swirling whoosh », silence de la musique juste avant, coup sourd à l'arrêt ;
    Mixkit n'a aucun crissement de pneu (cherché : tire, skid, brake, screech) : pas de crissement plutôt qu'un faux ;
  - page Michelin (page qui tourne, feutre), raton inquiet (battement de cœur, musique coupée) ;
  - le geste : « clac » métallique quand les pattes serrent, tic-tac d'une seconde puis cloche de comptoir réelle ;
  - fin : moteur qui ralentit sur « ease off », warnings = vrai tic-tac de relais calé sur le clignotement, carton =
    « correct answer tone » (la bonne réponse, après le « ✓? » douteux du début).
Enregistrements Mixkit (Mixkit Sound Effects Free License, sans crédit) dans /mnt/project-files/son/en_ep61_blowout/
(provenance : episodes/en_ep61_blowout/sons.json). Musique : essence/musique/292.mp3 « Vastness » (Mixkit Stock Music
Free License), ≈ −20 dB sous la voix.
  node tools/rendu_html.mjs essais/pneu_eclate/film.html x --frames 0 --out /tmp/x --timeline essais/pneu_eclate/timeline.json
  python3 essais/pneu_eclate/son.py sortie.wav"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P = f"{S}/en_ep61_blowout"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.3           # film.html : VD
VOIX_DB = -15
son = lambda n: lire(f"{P}/{n}.wav")
haut = lambda x, f=300: bande(x, f, None)            # retire le grave inutile au téléphone (et qui masque la voix)


def vitesse(t):
    """Copie de speed(t) de film.html (même formule), pour le rythme du caoutchouc."""
    sm = lambda a, b, x: (lambda u: u * u * u * (u * (u * 6 - 15) + 10))(np.clip((x - a) / (b - a), 0, 1))
    if t < e("C"): return 2400 - 150 * ss(0.2, 3, t)
    if t < e("D"): return 2250 if t < e("slam") else 2250 * (1 - ss(e("slam"), e("stop"), t))
    if t < e("F"): return 2100
    return 2100 * (1 - sm(e("ease"), e("halt"), t))


def battements(a, b, k0, k1):
    """Instants où un lambeau de caoutchouc claque : passages de sin(flap) par 0 en montant, flap = t·(k0 + k1·v/2250) (film.html)."""
    ts = np.arange(a, b, 0.001); ph = np.array([t * (k0 + k1 * vitesse(t) / 2250) for t in ts]); s = np.sin(ph)
    return [ts[i] for i in range(1, len(ts)) if s[i - 1] < 0 <= s[i]]


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    A1, B, C, D, D2, E1, E2, F = (e(k) for k in ("A1", "B", "C", "D", "D2", "E1", "E2", "F"))
    slam, spin, stop, halt = e("slam"), e("spin"), e("stop"), e("halt")
    # 1. musique : nappe « Vastness » ≈ −20 dB sous la voix ; entre après le coup, se tait avant le tête-à-queue et sur le raton
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -33
    env = courbe([(0, -80), (0.35, -80), (1.2, MB), (spin - 0.5, MB), (spin - 0.42, -80), (stop + 0.1, -80), (stop + 0.6, MB),
                  (D2 - 0.1, MB), (D2, -80), (E1 - 0.05, -80), (E1 + 0.4, MB), (e("carton") - 0.2, MB), (e("carton") + 0.3, MB + 3), (DUR - 0.5, MB + 3), (DUR, -55)], T)[:, None]
    musq = m * env
    # 2. route : grondement d'autoroute (Road traffic, bande 80-2500 Hz) ; plus fort vu de dessus, absent sur la page et le raton,
    #    il suit la vitesse en F et s'éteint à l'arrêt (il ne reste que le tic-tac des warnings)
    rt = son("road_traffic"); route = boucle(bande(rt, 80, 2500), 2, 60, N); route /= rms(route)
    v = np.array([vitesse(t) for t in T[::480]]); v = np.interp(T, T[::480], v) / 2400
    R0 = VOIX_DB - 22                                                                                   # ≈ −22 dB sous la voix
    rg = courbe([(0, R0), (A1 - 0.02, R0), (A1, R0 + 3), (B - 0.02, R0 + 3), (B, R0 - 4), (C - 0.02, R0 - 4), (C, R0 + 3), (D - 0.02, R0 + 3), (D, -90), (E1 - 0.02, -90),
                 (E1, R0), (E2 - 0.02, R0), (E2, R0 - 4), (F - 0.02, R0 - 4), (F, R0 + 2), (DUR, R0 + 2)], T)
    amb += route * (rg * np.clip(v, 0, 1) ** 1.5)[:, None]
    # 3. 0,0 s : l'éclatement (claquement + attaque + corps grave), puis les débris qui retombent
    poser(fx, son("shatter_shot"), 0.0, 0, 0.35, 0, fi=0.0002, fo=0.12)
    poser(fx, son("hard_pop"), 0.0, 0.0, 0.09, -1, fi=0.0002, fo=0.03)
    poser(fx, bande(son("explosion_hit"), 90, None), 0.0, 1.17, 1.9, -13, fi=0.0005, fo=0.4)
    fx[:int(0.06 * SR)] *= courbe([(0, -7), (0.03, -7), (0.06, 0)], T[:int(0.06 * SR)])[:, None]   # crête vraie : la normalisation de l'export remonte la 1re attaque du fichier
    # 4. le caoutchouc qui bat : un « thwack » réel (attaque d'un coup de poing, passe-haut pour le téléphone) à chaque tour
    pn = son("punches"); th = haut(pn[int(1.33 * SR):int(1.45 * SR)], 200)
    coups = [(t, -16) for t in battements(0.3, A1, 34, 0)]                                             # A0 : sous le volant, plus sourd
    coups += [(t, -12) for t in battements(A1, B, 34, 0)]                                              # A : gros plan sur la roue
    coups += [(t, -13) for t in battements(C, spin, 8, 26)]                                            # C : la voiture tire
    coups += [(t, -14 - 6 * (t - spin)) for t in battements(spin, stop, 8, 26)]                        # le tête-à-queue l'éteint
    coups += [(t, -13 - 4 * (1 - vitesse(t) / 2100)) for t in battements(F, halt, 6, 26)]              # F : il ralentit jusqu'à l'arrêt
    for k, (t, g_) in enumerate(coups): poser(fx, th, t, 0, None, g_ - 4 + (1.5 if k % 2 else 0), fi=0.0005, fo=0.05)
    # 5. coupes : souffles courts (whoosh réel)
    fw = son("fast_whoosh")
    for t, g_ in ((A1, -20), (B, -24), (C, -22), (E1, -24), (E2, -26), (F, -22)): poser(fx, fw, t - 0.72 + 0.05, 0.4, 1.2, g_, fi=0.02, fo=0.15)
    # 6. B : le pied quitte l'accélérateur et tape le frein ; « ✓? » = petit clic
    poser(fx, son("wood_hit"), e("toBrake") + 0.42, 0.04, 0.3, -12, fi=0.0005, fo=0.08)
    poser(fx, haut(son("gear_lock_tap"), 400), e("check"), 0.06, 0.2, -12, fi=0.0005, fo=0.05)
    # 7. C : PULL = la voiture tire (souffle qui glisse) ; coup de frein (pied + bruit sourd) ; tête-à-queue ; arrêt
    poser(fx, son("speeding_swoosh"), C + 0.3, 0.2, 1.2, -20, fi=0.05, fo=0.3)
    poser(fx, son("wood_hit"), slam, 0.04, 0.3, -14, fi=0.0005, fo=0.08); poser(fx, son("hard_pop"), slam, 0, 0.09, -14, fi=0.0002, fo=0.03)
    poser(fx, son("swirling_whoosh"), spin + 0.6 - 1.97, 0.6, 2.49, -9, fi=0.05, fo=0.3)
    poser(fx, son("impact_blow"), stop - 0.18, 0.1, 0.59, -8, fi=0.002, fo=0.1); poser(fx, son("hard_pop"), stop, 0, 0.09, -12, fi=0.0002, fo=0.03)
    # 8. D : la page tourne, le feutre surligne ; D2 : battement de cœur sur le raton inquiet (musique coupée)
    poser(fx, son("page_turn"), D - 0.1, 0, None, 0, fi=0.002, fo=0.05)
    poser(fx, son("marker"), e("hl"), 0, 0.6, -16, fi=0.003, fo=0.15)
    poser(fx, son("heartbeat"), D2 + 0.02, 0, 0.45, -11, fi=0.001, fo=0.06)
    # 9. E1 : les pattes serrent le volant (deux « clac » métalliques, une patte puis l'autre)
    poser(fx, son("gear_lock"), e("grip") - 0.07, 0, 0.32, -6, fi=0.0005, fo=0.05)
    # 10. E2 : frein barré (pop sec), une seconde de tic-tac, cloche de comptoir quand l'anneau se ferme
    poser(fx, son("dry_pop"), E2 + 0.15, 0.1, 0.3, -16, fi=0.0005, fo=0.04)
    pt = son("perc_tick"); r0, r1 = e("ring0"), e("ring1")
    for j in range(4): poser(fx, pt, r0 + j * (r1 - r0) / 4, 0.25 * j, 0.25 * j + 0.12, -15, fi=0.0005, fo=0.03)
    poser(fx, son("service_bell"), r1, 0, None, -7, fi=0.0002, fo=0.2)
    # 11. F : STRAIGHT (souffle), on lâche l'accélérateur (moteur qui ralentit), changement de voie, warnings, carton
    poser(fx, son("engine_slow_whoosh"), e("ease") - 0.3, 1.6, 4.4, -19, fi=0.1, fo=0.6)
    poser(fx, son("speeding_swoosh"), e("lane0"), 0.3, 1.6, -22, fi=0.08, fo=0.4)
    for k in range(40):
        if f"haz{k}" not in EV: break
        poser(fx, pt, e(f"haz{k}"), 0.0, 0.12, -14, fi=0.0005, fo=0.03); poser(fx, pt, e(f"haz{k}") + 0.4, 0.25, 0.37, -17, fi=0.0005, fo=0.03)
    poser(fx, son("correct_tone"), e("carton") + 0.05, 0, 1.4, -10, fi=0.0005, fo=0.3)
    # 12. voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-5, fx_db=-6)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · route · musique")
    for nom, a0, a1 in [("éclatement", 0, 0.3), ("caoutchouc A", A1, B), ("frein", slam, slam + 0.2), ("tête-à-queue", spin, stop), ("arrêt", stop, stop + 0.25),
                        ("page", D - 0.1, D + 0.3), ("cœur", D2, D2 + 0.4), ("clac", e("grip") - 0.05, e("grip") + 0.25), ("cloche", r1, r1 + 0.3),
                        ("warnings", e("haz2"), e("haz2") + 0.5), ("carton", e("carton"), e("carton") + 0.4)]:
        print(f"  {nom:13s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref):.1f} dB")
    print(f"  {len(coups)} claquements de caoutchouc")
    ecrire(mix, sortie); print(sortie)


def st(x): return np.stack([x, x], 1)


if __name__ == "__main__":
    main()
