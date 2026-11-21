#!/usr/bin/env python3
"""Bande-son du Reel « la clé partie avec elle » (film.html, en_ep93_keygone). Instants = timeline.json exportée par la scène
(node tools/rendu_html.mjs essais/cle_partie/film.html x.mp4 --timeline essais/cle_partie/timeline.json).
Règle de mix (h 17/11) : une AMBIANCE qui porte le film + des sons NETS sur 3 moments :
  - ambiance : dépose-minute la nuit (ville, un carillon d'aérogare lointain), puis le roulement dans l'habitacle, la station ;
    moteur coupé = presque rien (le creux) ; le ciel : souffle d'air ; « Vastness » ≈ −19 dB sous la voix, absente du creux ;
  - net 1 (`shut`, 0,10 s) : la portière claque, seule avant la voix ;
  - net 2 (`fail`) : le bouton, puis trois bips secs dans le silence : la voiture refuse ;
  - net 3 (`P`) : le souffle et le coup sourd du passage au ciel ;
  - à peine audibles : les bips du message, le glissement vers le bouton, le clic du lien, le doigt qui coupe.
Enregistrements (Mixkit Sound Effects Free License, usage commercial sans crédit, lue le 12/11) : /mnt/project-files/son/.
  python3 essais/cle_partie/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15


def net(f, lo=None, hi=None, avant=0.004):
    """Le son coupé juste avant son attaque (premier échantillon au-dessus de 12 % de la crête), normalisé à la crête."""
    x = lire(f); x = bande(x, lo, hi) if lo or hi else x
    m = np.abs(x).max(1) if x.ndim > 1 else np.abs(x); i = int(np.argmax(m > 0.12 * m.max())); i = max(0, i - int(avant * SR))
    x = x[i:]; return x / (np.abs(x).max() or 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    shut, B, go, C, D, stop, press, press2, fail, P, E_, shut2, home = (e(k) for k in ("shut", "B", "go", "C", "D", "stop", "press", "press2", "fail", "P", "E", "shut2", "home"))
    # ---- ambiance
    ville = boucle(bande(lire(f"{S}/en_ep73_skimmer/ville_nuit.wav"), 60, 5000), 1.0, 28.0, N, xf=1.0); ville /= rms(ville)
    g_ville = courbe([(0, -19), (shut, -19), (shut + 0.25, -27), (go, -27), (go + 2.5, -44), (e("arrive"), -44), (stop, -30), (press, -30), (press + 0.2, -46), (P - 0.05, -46), (P, -80), (E_ - 0.05, -80), (E_, -21), (shut2, -21), (shut2 + 0.25, -28), (home, -28), (DUR, -42)], T)
    amb += ville * (g_ville * db(VOIX_DB))[:, None]
    route = boucle(bande(lire(f"{S}/en_ep61_blowout/road_traffic.wav"), 45, 900), 5.0, 60.0, N, xf=1.5); route /= rms(route)
    g_route = courbe([(0, -80), (go, -60), (go + 2.5, -20), (D, -20), (D + 0.4, -17), (e("arrive"), -19), (stop, -30), (press, -30), (press + 0.12, -80), (E_, -80), (home - 0.3, -60), (home + 0.8, -19), (DUR, -19)], T)
    amb += route * (g_route * db(VOIX_DB))[:, None]
    ciel = boucle(bande(lire(f"{S}/en_ep67_epbbrake/moteur_whoosh.wav"), 90, 2600), 1.0, 6.5, N, xf=0.8); ciel /= rms(ciel)
    amb += ciel * (courbe([(0, -80), (P - 0.1, -80), (P + 0.15, -19), (E_ - 0.25, -21), (E_, -80), (DUR, -80)], T) * db(VOIX_DB))[:, None]
    poser(fx, bande(lire(f"{S}/en_ep61_blowout/airport_ding.wav"), 300, 6000), 0.95, 0.0, 2.6, -31, fi=0.02, fo=1.2)
    # ---- net 1 : la portière
    porte = net(f"{S}/en_ep61_blowout/door_slam.wav", 220, 9000); grave = net(f"{S}/en_ep61_blowout/door_slam.wav", 35, 300)
    claque = net(f"{S}/en_ep73_skimmer/plastique_claque.wav", 900, 9000); verrou = net(f"{S}/en_ep61_blowout/gear_lock_tap.wav", 700, 9000)
    poser(fx, porte, shut - 0.004, 0.0, 0.6, -8, fi=0.001, fo=0.3); poser(fx, grave, shut - 0.004, 0.0, 0.5, -14, fi=0.001, fo=0.25)
    poser(fx, claque, shut - 0.004, 0.0, 0.3, -4, fi=0.001, fo=0.15); poser(fx, verrou, shut - 0.004, 0.0, 0.25, -6, fi=0.001, fo=0.1)
    # ---- le message : deux bips, puis un troisième ; plus rien
    bip = net(f"{S}/cle_relais/bip.wav", 400, 7000)
    for i, k in enumerate(EV["beep"]): poser(fx, bip, k - 0.004, 0.0, 0.16, -13 if i < 2 else -16, fi=0.001, fo=0.05)
    poser(fx, net(f"{S}/pack_v2/norm/trans_small_sweep.wav"), B - 0.05, 0.0, 0.4, -24, fi=0.02, fo=0.15)
    # ---- le bouton vu de près ; le lien
    poser(fx, net(f"{S}/pack_v2/norm/trans_tech_slide.wav"), C - 0.02, 0.0, 0.6, -23, fi=0.02, fo=0.2)
    poser(fx, net(f"{S}/pack_v2/norm/ui_click_tone.wav", 300, 6000), e("link") - 0.004, 0.0, 0.3, -17, fi=0.001, fo=0.1)
    # ---- une heure plus tard
    poser(fx, net(f"{S}/pack_v2/norm/trans_fast_whoosh.wav", 200, 6000), D - 0.05, 0.0, 0.9, -21, fi=0.03, fo=0.3)
    # ---- elle coupe : le clic du bouton, le moteur se tait (creux)
    tap = net(f"{S}/en_ep67_epbbrake/interrupteur_tap.wav")
    poser(fx, tap, press - 0.004, 0.0, 0.25, -9, fi=0.001, fo=0.1)
    # ---- net 2 : elle rappuie ; trois bips secs, plus graves
    poser(fx, tap, press2 - 0.004, 0.0, 0.25, -7, fi=0.001, fo=0.1)
    poser(fx, verrou, fail - 0.004, 0.0, 0.2, -6, fi=0.001, fo=0.08)
    for i in range(3): poser(fx, bip, fail + 0.02 + i * 0.15, 0.0, 0.11, -6, fi=0.0005, fo=0.03, vitesse=0.82)
    for k in EV.get("jab", []): poser(fx, tap, k - 0.004, 0.0, 0.12, -15, fi=0.001, fo=0.05)   # « no, no, no » : elle martèle, rien
    # ---- net 3 : le ciel
    poser(fx, net(f"{S}/pack_v2/norm/trans_fast_swoosh.wav", 200, 8000), P - 0.22, 0.0, 0.9, -8, fi=0.04, fo=0.4)
    poser(fx, grave, P - 0.004, 0.0, 0.6, -12, fi=0.001, fo=0.35); poser(fx, net(f"{S}/en_ep61_blowout/whoosh_impact.wav", 700, 9000), P - 0.004, 0.0, 1.2, -5, fi=0.001, fo=0.6)
    poser(fx, claque, P - 0.004, 0.0, 0.3, -5, fi=0.001, fo=0.15); poser(fx, net(f"{S}/en_ep61_blowout/impact_blow.wav", 500, 8000), P - 0.004, 0.0, 0.5, -7, fi=0.001, fo=0.3)
    # ---- retour à la portière ; le bip ; le doigt s'arrête (rien) ; la route
    poser(fx, net(f"{S}/pack_v2/norm/trans_short_sweep.wav"), E_ - 0.12, 0.0, 0.4, -20, fi=0.02, fo=0.15)
    poser(fx, porte, shut2 - 0.004, 0.0, 0.6, -13, fi=0.001, fo=0.3); poser(fx, claque, shut2 - 0.004, 0.0, 0.3, -11, fi=0.001, fo=0.15)
    for i in range(2): poser(fx, bip, e("beepE") - 0.004 + i * 0.17, 0.0, 0.16, -13, fi=0.001, fo=0.05)
    # ---- musique : Vastness ; elle se retire au creux, revient au ciel
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = VOIX_DB - 19
    env = courbe([(0, -80), (0.6, -80), (1.8, MB), (press - 0.1, MB), (press + 0.15, -70), (P - 0.1, -70), (P + 0.1, MB + 3), (E_, MB + 3), (E_ + 0.4, MB), (DUR - 0.4, MB + 1), (DUR, -60)], T)[:, None]
    musq = m * env
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-6)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("portière", shut, shut + 0.25), ("bips", e("beep"), e("beep") + 0.35), ("route", 8.0, 9.5), ("creux", press + 0.3, press2 - 0.1), ("refus", fail, fail + 0.45), ("ciel", P, P + 0.4), ("fin", DUR - 1.5, DUR - 0.1)]:
        print(f"  {nom:10s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(2.0 * SR), int((press - 0.3) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.5:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
