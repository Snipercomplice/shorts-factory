#!/usr/bin/env python3
"""Bande-son du Reel « capot qui fume » (film.html, en_ep68_hoodfire). Instants = timeline.json exportée par la scène.
Règle son de h (17/11 12:16) : une AMBIANCE de fond qui sublime + des sons NETS sur 3 moments clés seulement.
  - ambiance : le feu sous le capot (Mixkit 1331 « big fire flame burning », passe-bas = le feu enfermé) + crépitements
    (Mixkit 1329) + le moteur qui tourne au ralenti (moteur_hum, déjà au dépôt) + circulation lointaine (road_traffic) ;
    « Vastness » ≈ −20 dB sous la voix ;
  - « Don't. » : tout se tait d'un coup (l'image se fige) : le silence est l'accent, il repart au dégel ;
  - net 1 (0,0 s) : un éclat sec du feu (hard_pop) dans le crépitement ; v3 : le capot qui saute (claquement + bouffée) juste avant « Don't. », coupé net par le silence ;
  - net 2 (la flamme double, dans le trou de voix après « fresh air ») : souffle de feu (Mixkit 1348) + le feu qui grandit ;
  - net 3 (le bouton START, dans le trou après « Engine off ») : clic (Mixkit 2585) et le moteur se tait.
Enregistrements (Mixkit Sound Effects Free License, sans crédit) : /mnt/project-files/son/en_ep68_hoodfire/ (provenance :
episodes/en_ep68_hoodfire/sons.json) et en_ep67_epbbrake/, en_ep65_dadsays/, en_ep62_radiatorcap/, en_ep61_blowout/.
  python3 essais/capot/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P = f"{S}/en_ep68_hoodfire"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.6          # film.html : VD
VOIX_DB = -15
son = lambda n: lire(f"{P}/{n}.wav")
haut = lambda x, f=300: bande(x, f, None)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    dont, thaw, C, D, E1, E2, press = e("dont"), e("thaw"), e("C"), e("D"), e("E1"), e("E2"), e("press")
    # silence du gel : tout l'environnement se coupe en 25 ms sur « Don't. » et revient au dégel
    gel = 1 - ss(dont - 0.01, dont + 0.015, T) * (1 - ss(thaw - 0.05, thaw + 0.3, T))
    # le feu enfermé : grondement filtré, plus fort et plus clair quand le capot s'ouvre (plan C) puis lointain (plan E2)
    feu = bande(son("feu_grandit"), 60, 2400); feu = boucle(feu, 1.0, 7.8, N, xf=0.6); feu /= rms(feu)
    g_feu = courbe([(0, -31), (C - 0.05, -31), (C + 0.1, -31), (e("flare") - 0.03, -29), (e("flare") + 0.05, -15), (e("front") + 0.8, -17), (D - 0.05, -22), (D + 0.1, -34),
                    (E1, -36), (E2, -32), (e("burst"), -32), (e("burst") + 0.8, -22), (DUR, -24)], T)
    amb += feu * (db(VOIX_DB) * g_feu)[:, None] * gel[:, None]
    cr = son("crepitement"); cr = boucle(cr, 0.0, 13.8, N, xf=0.4); cr = haut(cr, 900); cr /= np.abs(cr).max()          # crépitements épars : normalisés à la crête, pas au RMS (sinon les crêtes écrasent le mix)
    g_cr = courbe([(0, -9), (C, -9), (C + 0.1, -11), (D, -11), (D + 0.1, -14), (E2, -12), (DUR, -10)], T)
    amb += cr * (db(VOIX_DB) * g_cr)[:, None] * gel[:, None]
    # moteur au ralenti jusqu'au bouton (plans A, B, E1 ; sourd sous la page et le schéma)
    mo = bande(lire(f"{S}/en_ep65_dadsays/moteur_hum.wav"), 40, 900); mo = boucle(mo, 2.0, 30.0, N, xf=0.8); mo /= rms(mo)
    g_mo = courbe([(0, -29), (C - 0.05, -29), (C + 0.1, -40), (E1 - 0.05, -40), (E1 + 0.1, -28), (press, -28), (press + 0.04, -90)], T)
    amb += mo * (db(VOIX_DB) * g_mo)[:, None] * gel[:, None]
    # circulation lointaine (bord de route)
    rt = bande(lire(f"{S}/en_ep61_blowout/road_traffic.wav"), 80, 3000); rt = boucle(rt, 3.0, 60.0, N, xf=1.0); rt /= rms(rt)
    g_rt = courbe([(0, -34), (C - 0.05, -34), (C + 0.1, -70), (E2 - 0.05, -70), (E2 + 0.2, -27), (DUR, -27)], T)
    amb += rt * (db(VOIX_DB) * g_rt)[:, None] * gel[:, None]
    # net 1 : éclat sec du feu à 0 s
    craq = haut(son("crepitement"), 1200)                       # le craquement le plus fort du fichier (pic à 1,282 s)
    poser(fx, craq, 0.0, 1.242, 1.42, 14, fi=0.0003, fo=0.06)
    poser(fx, haut(lire(f"{S}/en_ep62_radiatorcap/hard_pop.wav"), 600), 0.02 - 0.005, 0, None, 0, fi=0.0003, fo=0.08)
    poser(fx, haut(lire(f"{S}/en_ep62_radiatorcap/dry_pop.wav"), 1500), 0.32 - 0.037, 0, None, -6, fi=0.0003, fo=0.05)
    # v3 : le capot saute d'un cran (manette tirée) juste avant « Don't. » : claquement métallique + bouffée de feu, coupés net par le gel
    latch = e("latch")
    poser(fx, haut(lire(f"{S}/en_ep67_epbbrake/verrou_metal.wav"), 400), latch - 0.225, 0.2, 0.6, 12, fi=0.0005, fo=0.05)
    poser(fx, son("souffle_feu"), latch - 0.101, 0.85, 1.25, -5, fi=0.005, fo=0.1)
    poser(fx, haut(lire(f"{S}/en_ep62_radiatorcap/hard_pop.wav"), 700), latch - 0.005, 0, None, 6, fi=0.0003, fo=0.06)
    poser(fx, haut(son("crepitement"), 1200), latch - 0.04, 1.242, 1.42, 10, fi=0.0003, fo=0.06)
    # net 2 : la flamme double (pic calé sur l'instant)
    poser(fx, son("souffle_feu"), e("flare") - 0.101, 0.85, 1.25, 4, fi=0.01, fo=0.15)   # v3 : coupé avant « right at you »
    poser(fx, haut(lire(f"{S}/en_ep62_radiatorcap/hard_pop.wav"), 700), e("flare") - 0.005, 0, None, 10, fi=0.0003, fo=0.08)
    poser(fx, craq, e("flare") - 0.04, 1.242, 1.42, 16, fi=0.0003, fo=0.06)
    # net 3 : le bouton START, le moteur se tait
    poser(fx, haut(lire(f"{S}/en_ep67_epbbrake/interrupteur_tap.wav"), 400), press - 0.001, 0, 0.4, 18, fi=0.0003, fo=0.08)
    poser(fx, haut(lire(f"{S}/en_ep67_epbbrake/verrou_metal.wav"), 500), press - 0.225, 0.2, 0.6, 4, fi=0.0005, fo=0.12)
    fx *= gel[:, None]          # le gel coupe aussi les bruitages (la bouffée du capot s'arrête net sur « Don't. »)
    # musique : Vastness en fond ; absente pendant le gel ; se retire sous la page ; revient au carton
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -35
    env = courbe([(0, -80), (0.4, -80), (1.6, MB), (dont, MB), (dont + 0.02, -80), (thaw, -80), (thaw + 0.8, MB), (press, MB), (press + 0.05, MB - 4),
                  (e("carton") + 0.1, MB - 2), (e("carton") + 0.7, MB + 2), (DUR - 0.5, MB + 2), (DUR, -55)], T)[:, None]
    musq = m * env
    # voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("éclat 0 s", 0.0, 0.2), ("flamme", e("flare"), e("flare") + 0.3), ("START", press, press + 0.12), ("gel", dont + 0.05, thaw - 0.05),
                        ("plan A", 0.5, 3.5), ("plan C", C + 0.5, e("air")), ("plan E2", E2 + 0.5, e("burst"))]:
        print(f"  {nom:12s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


def st(x): return np.stack([x, x], 1)


if __name__ == "__main__":
    main()
