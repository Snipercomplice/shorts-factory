#!/usr/bin/env python3
"""Bande-son du Reel « bouchon de radiateur » (film.html, format papa). Instants = timeline.json exportée par la scène.
Le 15/11, h avait refusé la 1re version du même sujet aussi pour le son (« ici même le son est pas bien » : bouilloire et
éclaboussure bricolées, aucun moment conçu). Ici, comme pour le pneu : uniquement des enregistrements Mixkit réels,
chacun calé sur son attaque mesurée (pas sur le début du fichier), un son par contact visible :
  - 0,0 s : sifflement réel de gaz sous pression (« mechanical gas release », 98 % de l'énergie > 2 kHz, net au téléphone),
    puis nappe de vapeur en boucle sous la voix ; elle redouble quand la patte tourne (« steam swoosh ») ;
  - la patte se pose (clic métallique), « ✓? » (petit clic) ;
  - la coupe : souffle ; musique coupée avant « Open it » (tension) ; ouverture = clac métallique + couvercle ;
    ébullition éclair (bulles profondes + lave qui bouillonne), geyser (vapeur + éclaboussure + souffle), éclaboussure
    sur l'objectif sur « face » ;
  - page (feuille + feutre), raton (battement de cœur) ;
  - papa : tic-tac pendant « let it cool », la nappe de vapeur s'éteint ; serviette (tissu, calée sur sa pointe à 1,42 s) ;
    trois crans pendant le quart de tour, clac au premier cran ; sifflement doux quand la vapeur s'échappe sur le côté ;
    couvercle retiré, bonne réponse sur le ✓.
Enregistrements (Mixkit Sound Effects Free License, sans crédit) : /mnt/project-files/son/en_ep62_radiatorcap/
(provenance : episodes/en_ep62_radiatorcap/sons.json ; profils mesurés : production/banque_sons_mixkit.json).
Musique : essence/musique/292.mp3 « Vastness » (Mixkit Stock Music Free License), ≈ −20 dB sous la voix.
  python3 essais/bouchon_radiateur/son.py sortie.wav"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P = f"{S}/en_ep62_radiatorcap"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.3           # film.html : VD
VOIX_DB = -15
son = lambda n: lire(f"{P}/{n}.wav")
haut = lambda x, f=300: bande(x, f, None)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    C, D, D2, E = e("C"), e("D"), e("D2"), e("E")
    op, fl, jet, face = e("open"), e("flash"), e("jet"), e("face")
    # 1. musique : « Vastness » ≈ −20 dB sous la voix ; se tait avant l'ouverture (tension) et sur le raton
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -33
    env = courbe([(0, -80), (0.4, -80), (1.3, MB), (op - 0.6, MB), (op - 0.3, -80), (D + 0.1, -80), (D + 0.6, MB), (D2 - 0.1, MB), (D2, -80),
                  (E - 0.05, -80), (E + 0.5, MB), (e("carton") - 0.2, MB), (e("carton") + 0.3, MB + 3), (DUR - 0.5, MB + 3), (DUR, -55)], T)[:, None]
    musq = m * env
    # 2. vapeur : sifflement réel à 0,0 s (attaque mesurée à 0,21 s dans le fichier), puis nappe en boucle sous la voix
    gr = son("gas_release")
    poser(fx, gr, 0.0, 0.21, 1.2, -2, fi=0.0005, fo=0.5)
    bed = boucle(haut(son("lava_hiss"), 500), 0.3, 1.35, N, xf=0.25); bed /= rms(bed)          # nappe : « volcano lava hiss », partie stable
    B0 = VOIX_DB - 21
    hot = courbe([(0, -90), (0.25, -90), (0.6, B0), (e("twist"), B0), (e("twist") + 0.3, B0 + 5), (C - 0.02, B0 + 5), (C, B0 - 6), (op - 0.45, B0 - 6), (op - 0.3, -90),
                  (E - 0.02, -90), (E, B0), (e("cool0"), B0), (e("cool1"), -90), (DUR, -90)], T)
    amb += bed * hot[:, None]
    poser(fx, son("steam_swoosh"), e("twist") + 0.15 - 0.26, 0.26, 1.6, -10, fi=0.05, fo=0.4)
    # 3. la patte se pose sur le bouchon, « ✓? »
    poser(fx, haut(son("gear_lock_tap"), 400), e("land") - 0.09, 0.0, 0.35, -9, fi=0.0005, fo=0.06)
    poser(fx, haut(son("gear_lock_tap"), 400), e("check") - 0.09, 0.0, 0.25, -9, fi=0.0005, fo=0.05)
    # 4. coupe : souffle ; ouverture : clac + couvercle ; ébullition éclair ; geyser ; éclaboussure sur l'objectif
    fw = son("fast_whoosh")
    for t, g_ in ((C, -20), (D, -26), (E, -24)): poser(fx, fw, t - 0.72 + 0.05, 0.4, 1.2, g_, fi=0.02, fo=0.15)
    poser(fx, haut(son("gear_lock"), 400), op - 0.04, 0.0, 0.5, 0, fi=0.0005, fo=0.08); poser(fx, haut(son("hard_pop"), 600), op, 0.0, 0.09, -3, fi=0.0002, fo=0.03); poser(fx, haut(son("dry_pop"), 400), op, 0.1, 0.3, -2, fi=0.0005, fo=0.04)
    poser(fx, son("pot_lid_open"), op + 0.05, 0.15, None, 8, fi=0.002, fo=0.1)
    poser(fx, son("deep_bubbles"), fl - 0.01, 0.0, 1.6, -11, fi=0.002, fo=0.5)
    poser(fx, haut(son("lava_bubbling"), 200), fl, 0.7, 3.4, -13, fi=0.01, fo=0.6)
    poser(fx, son("hard_pop"), jet, 0.0, 0.09, -2, fi=0.0002, fo=0.03)                                       # le bouchon saute
    poser(fx, son("steam_swoosh"), jet - 0.3, 0.0, 1.68, -7, fi=0.02, fo=0.4)
    poser(fx, son("water_splash"), jet - 0.34, 0.0, None, -3, fi=0.002, fo=0.3)
    poser(fx, son("air_whooshes"), jet - 0.08, 0.0, 1.5, -11, fi=0.005, fo=0.4)
    kb = son("kettle_boiling"); poser(fx, haut(kb, 300), jet + 0.1, 50.0, 50.0 + (D - jet), -18, fi=0.2, fo=0.3)
    poser(fx, son("sea_splash"), face - 0.39, 0.0, None, 3, fi=0.002, fo=0.3)
    poser(fx, son("water_splash"), face - 0.34 + 0.05, 0.0, None, -5, fi=0.002, fo=0.3)
    # 5. page du manuel, raton inquiet
    poser(fx, son("page_turn"), D - 0.1, 0, None, 2, fi=0.002, fo=0.05)
    poser(fx, son("marker"), e("hl") + 0.08, 0, 0.6, -14, fi=0.003, fo=0.15)
    poser(fx, son("heartbeat"), D2 + 0.02, 0, 0.6, -12, fi=0.001, fo=0.06)
    # 6. papa : tic-tac (let it cool), serviette, crans, clac au premier cran, vapeur qui s'échappe, couvercle, bonne réponse
    poser(fx, son("clock_tick"), e("cool0") - 0.1, 0.0, 0.0 + (e("cool1") - e("cool0")) + 0.2, -12, fi=0.002, fo=0.15)
    poser(fx, son("cloth_slide"), e("towelLand") - (1.42 - 0.6) + 0.1, 0.6, None, -7, fi=0.05, fo=0.15)
    for k in range(3): poser(fx, haut(son("gear_lock_tap"), 500), e(f"cran{k}") - 0.01, 0.0, 0.15, -15, fi=0.0005, fo=0.04)
    poser(fx, son("gear_lock"), e("stop") - 0.04, 0.0, 0.45, -7, fi=0.0005, fo=0.08); poser(fx, haut(son("gear_lock_tap"), 400), e("stop") - 0.09, 0.0, 0.25, -5, fi=0.0005, fo=0.05)
    poser(fx, gr, e("puff") + 0.05, 0.21, 1.6, -12, fi=0.05, fo=0.6)
    poser(fx, son("pot_lid_open"), e("lift") + 0.05, 0.15, None, 6, fi=0.002, fo=0.1)
    poser(fx, son("correct_tone"), e("ok"), 0, 1.4, -10, fi=0.0005, fo=0.3)
    poser(fx, fw, e("carton") - 0.72 + 0.05, 0.4, 1.2, -26, fi=0.02, fo=0.15)
    # 7. voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-5, fx_db=-9)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[:int(0.05 * SR)] *= courbe([(0, -6), (0.03, -6), (0.05, 0)], T[:int(0.05 * SR)])[:, None]
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · vapeur · musique")
    for nom, a0, a1 in [("sifflement 0 s", 0, 0.3), ("pose", e("land"), e("land") + 0.15), ("ouverture", op, op + 0.25), ("ébullition", fl, fl + 0.3),
                        ("geyser", jet, jet + 0.5), ("visage", face, face + 0.4), ("page", D - 0.1, D + 0.3), ("cœur", D2, D2 + 0.4),
                        ("serviette", e("towelLand") - 0.1, e("towelLand") + 0.1), ("cran", e("stop"), e("stop") + 0.2), ("✓", e("ok"), e("ok") + 0.4)]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((DUR - 0.5) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie); print(sortie)


def st(x): return np.stack([x, x], 1)


if __name__ == "__main__":
    main()
