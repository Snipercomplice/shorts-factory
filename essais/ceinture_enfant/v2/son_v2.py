#!/usr/bin/env python3
"""Bande-son de la ceinture « nouvelle forme » (en_ep80_childbelt_v2), même mix que la v1 (essais/ceinture_enfant/moteur/
son_gabarit.py : ambiance d'habitacle Mixkit 1621 à −32 dB de la voix, sons nets Mixkit 2857/2858/2585, « Vastness » à −34 dB).
Tous les temps viennent de decoupage.json et des mêmes formules qu'objet.js :
  - ouverture : la sangle rentre, un cliquet par « click », verrou sur « won't let go », ciseaux sur « scissors » ; croyance : la main tire, rien ne vient ;
  - coupe : la bobine se vide, le cliquet bascule, puis un cliquet par cran qui rentre, un clic net sur « In. » ;
  - relance : la sangle vide file à fond, butée, un cliquet par cran jusqu'au pic (verrou + interrupteur + coup sourd),
    la main tire en vain, les ciseaux ;
  - geste : clac de la languette ; la bobine rentre (médaillon), le cliquet se relève ; fin : deux touches (s'abonner, envoyer).
  python3 essais/ceinture_enfant/v2/son_v2.py [sortie.wav]"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P = f"{S}/en_ep67_epbbrake"; Q = f"{S}/en_ep62_radiatorcap"; H = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(f"{H}/decoupage.json")); EV = D["events"]; ST = D["textes"]["sous_titres"]
ev = lambda n: [e["t"] for e in EV if e["name"] == n]
t = {e["name"]: e["t"] for e in EV}
def mot(motif, apres=0, defaut=None):
    import re
    return next((a for a, b, l in ST if a >= apres and re.search(motif, l.replace("*", ""))), defaut)
DUR = D["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
son = lambda n: lire(f"{P}/{n}.wav"); rad_ = lambda n: lire(f"{Q}/{n}.wav"); haut = lambda x, f=300: bande(x, f, None)
PL = D["plans"]; pa = lambda ty: next(p for p in PL if p["type"] == ty)
PIC, GESTE, COUPE, APRES = D["pic"], D["geste"][0], t["coupe"], D["apres_pic"]
COUPE_A, MONTEE_A = pa("mecanisme")["a"], pa("montee")["a"]
pull = lambda a, b, d: next((x for x in ev("act_pull") if a - 0.1 <= x < b), d)
T_LACHE = t.get("appui_ouverture", 3.6); T_SCI0 = mot(r"scissors", 0, 6.4); T_TUG0 = PL[1]["a"] + 0.12
T_WIND = mot(r"winds", 0, 1.1); CLICS0 = [a for a, b, l in ST if a < T_LACHE and l.replace("*", "").lower().startswith("click")]   # ouverture refaite (h 19/11 17:31Z)
T_UNW = pull(COUPE_A, MONTEE_A, COUPE_A + 0.2); T_SW = (ev("act_switch") or [COUPE_A + 2])[0]
RENTRE = [T_SW + 0.8 + 0.32 * k for k in range(1, 7)]
T_ONE = mot(r"one way|only goes", COUPE_A, MONTEE_A - 1.6); T_IN = mot(r"^In\.?$", T_ONE, MONTEE_A - 0.6)
T_OUT = pull(MONTEE_A, PIC, MONTEE_A + 1.4); T_W0 = (ev("act_wrap") or [T_OUT + 1.1])[0]
CRANS = [T_W0 + i * (PIC - 0.12 - T_W0) / 3 for i in range(4)]
T_TUG = pull(PIC + 0.3, GESTE, PIC + 1.4); T_SCI1 = mot(r"scissors", PIC, GESTE - 0.6)
T_BUCK = (ev("act_buckle") or [GESTE + 0.8])[0]; T_CLAC = T_BUCK + 0.85
T_STUCK = mot(r"Already", GESTE, GESTE + 4); T_ROLL = (ev("act_roll") or [T_STUCK + 1.4])[0]; T_RESET = (ev("act_reset") or [T_ROLL + 1.3])[0]
T_FOLLOW = (ev("act_follow") or [DUR - 3])[0]; T_SEND = (ev("act_send") or [T_FOLLOW + 0.7])[0]; FIN_A = T_FOLLOW - 0.18


def st(x): return np.stack([x, x], 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix_v2.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    rl = bande(son("camion_roule"), 40, 520); rl = boucle(rl, 0.5, 9.5, N, xf=0.5); rl /= rms(rl)
    g = db(VOIX_DB - 17) * ss(0, 0.02, T) * (1 - ss(FIN_A, FIN_A + 0.4, T) * 0.85)
    g *= np.where((T > COUPE) & (T < MONTEE_A), db(-6), 1.0)
    amb += rl * g[:, None]
    clic = haut(rad_("gear_lock_tap"), 400)[:int(0.19 * SR)]
    cs = lambda f=300: haut(rad_("cloth_slide"), f)
    # ouverture : la sangle rentre (« winds back in »), un cliquet par « click », puis le verrou sur « won't let go » ; les ciseaux sur « scissors »
    c0 = CLICS0[0] if CLICS0 else T_LACHE - 1
    poser(fx, cs(), T_WIND, 0.1, max(0.3, c0 - T_WIND), -9, fi=0.03, fo=0.12)
    for i, c in enumerate(CLICS0): poser(fx, clic, c - 0.01, 0, None, -6 + i * 0.8, fi=0.0003, fo=0.03)
    poser(fx, haut(son("verrou_metal"), 250), T_LACHE - 0.025, 0.2, 0.5, -10, fi=0.0005, fo=0.1)
    poser(fx, haut(rad_("gear_lock_tap"), 600), T_SCI0 - 0.01, 0, 0.19, -5, fi=0.0003, fo=0.04)
    # croyance : la main tire, rien ne vient
    poser(fx, cs(), T_TUG0 - 0.05, 0.3, 0.35, -9, fi=0.01, fo=0.1); poser(fx, clic, T_TUG0 + 0.17, 0, None, -5, fi=0.0003, fo=0.03)
    # coupe
    poser(fx, cs(), T_UNW, 0.1, 1.1, -12, fi=0.03, fo=0.25)
    poser(fx, haut(rad_("gear_lock"), 200), T_SW + 0.18, 0, 0.6, -6, fi=0.0005, fo=0.15)
    for c in RENTRE: poser(fx, clic, c - 0.01, 0, None, -11, fi=0.0003, fo=0.03)
    poser(fx, clic, T_IN - 0.01, 0, None, -4, fi=0.0003, fo=0.03)
    # relance : la sangle vide file, butée, crans jusqu'au pic
    poser(fx, cs(250), T_OUT, 0.0, 0.85, -4, fi=0.03, fo=0.15)
    poser(fx, haut(son("verrou_metal"), 250), T_OUT + 0.85 - 0.025, 0.2, 0.45, -12, fi=0.0005, fo=0.1)
    for i, c in enumerate(CRANS): poser(fx, clic, c - 0.01, 0, None, -9 + i * 0.6, fi=0.0003, fo=0.03)
    poser(fx, haut(son("verrou_metal"), 250), PIC - 0.025 + 0.008, 0.2, 0.75, -1, fi=0.0005, fo=0.15)
    poser(fx, son("interrupteur_tap"), PIC - 0.001, 0, 0.3, -2, fi=0.0003, fo=0.06)
    poser(fx, lire(f"{S}/en_ep61_blowout/impact_blow.wav"), PIC - 0.119, 0, None, -13, fi=0.0005, fo=0.12)
    poser(fx, cs(), T_TUG - 0.05, 0.3, 0.35, -9, fi=0.01, fo=0.1); poser(fx, clic, T_TUG + 0.17, 0, None, -5, fi=0.0003, fo=0.03)
    poser(fx, haut(rad_("gear_lock_tap"), 600), T_SCI1 - 0.01, 0, 0.19, -5, fi=0.0003, fo=0.04)
    # geste : clac de la languette
    poser(fx, haut(son("verrou_metal"), 400), T_CLAC - 0.025, 0.2, 0.6, -2, fi=0.0005, fo=0.12)
    poser(fx, son("interrupteur_tap"), T_CLAC - 0.001, 0, 0.4, 4, fi=0.0003, fo=0.08)
    # remise à zéro : la bobine rentre, le cliquet se relève
    poser(fx, cs(), T_ROLL, 0.1, 1.2, -11, fi=0.03, fo=0.3)
    poser(fx, haut(rad_("gear_lock"), 200), T_RESET + 0.05, 0, 0.5, -7, fi=0.0005, fo=0.12)
    # fin : deux touches
    poser(fx, son("interrupteur_tap"), T_FOLLOW + 0.12, 0, 0.2, -8, fi=0.0003, fo=0.05)
    poser(fx, son("interrupteur_tap"), T_SEND + 0.22, 0, 0.2, -8, fi=0.0003, fo=0.05)
    poser(fx, cs(1200), T_SEND + 0.25, 0.2, 0.45, -16, fi=0.02, fo=0.2)
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -34
    env = courbe([(0, -80), (0.5, -80), (1.8, MB), (PIC - 1.0, MB), (PIC - 0.1, MB - 2), (PIC + 0.05, -60), (APRES + 0.2, -60),
                  (APRES + 0.9, MB + 2), (DUR - 0.6, MB + 2), (DUR, -60)], T)[:, None]
    musq = m * env
    vx = lire(f"{H}/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("cran 1", CLICS0[0], CLICS0[0] + 0.1), ("ciseaux", T_SCI0, T_SCI0 + 0.15), ("sangle file", T_OUT, T_OUT + 0.8), ("pic", PIC, PIC + 0.2), ("clac boucle", T_CLAC, T_CLAC + 0.15),
                        ("remise", T_RESET, T_RESET + 0.3), ("route 0,5-3 s", 0.5, 3.0), ("route coupe", COUPE + 0.5, MONTEE_A - 0.5)]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
