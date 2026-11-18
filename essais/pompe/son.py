#!/usr/bin/env python3
"""Bande-son du Reel 6 « lecteur de carte de la pompe » (film.html, en_ep73_skimmer). Instants = timeline.json exportée par la scène.
Règle son de h (17/11 12:16) : une AMBIANCE de fond qui sublime + des sons NETS sur 2-3 moments clés, jamais un bruitage par geste.
  - ambiance : la ville la nuit au loin (Mixkit 2678, passe-bas), le bourdonnement électrique de la pompe (Mixkit 2132) ;
    la carte qui frôle la fente, la lecture (petit grésillement, Mixkit 2595) restent sous la voix ;
  - net 1 (0,0 s, avant la voix) : le bip de la pompe quand l'écran s'allume (Mixkit 1076, premier bip seul) ;
  - net 2 (« the real one », 13,42 s) : la coque se reclipse (Mixkit 486, claquement de plastique) ;
  - creux (17,3-19,6 s) : la ville et la musique se retirent, il reste le bourdon de la pompe ;
  - pic (19,62 s) : souffle (Mixkit 1492) puis la coque s'arrache (Mixkit 483 + 486 + claquement maison 0,9-6 kHz) ;
    la musique part pleinement.
Enregistrements (Mixkit Sound Effects Free License, sans crédit) : /mnt/project-files/son/en_ep73_skimmer/ (episodes/en_ep73_skimmer/sons.json) ;
musique « Vastness » (Mixkit 292, Stock Music Free License), /mnt/project-files/son/essence/musique/292.mp3.
  python3 essais/pompe/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P = f"{S}/en_ep73_skimmer"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.0
VOIX_DB = -15
haut = lambda x, f=300: bande(x, f, None)


def claque(dur=0.10, seed=5):
    """Éclat maison (bruit filtré 900-6000 Hz, attaque 1 ms, déclin 30 ms) : le haut du spectre que le plastique enregistré n'a pas assez."""
    rng = np.random.default_rng(seed); u = np.arange(int(dur * SR)) / SR
    x = bande(rng.standard_normal((len(u), 2)) * 0.5, 900, 6000) * (np.minimum(1, u / 0.001) * np.exp(-u / 0.030))[:, None]
    return x / np.abs(x).max() * 0.7


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2)); net = np.zeros((N, 2))   # net : les sons nets, hors ducking
    R0 = VOIX_DB - 20
    D, PULL = e("D"), e("pull")
    # ambiance : la ville la nuit, loin (passe-bas), retirée dans le creux, revient après le pic
    ville = bande(lire(f"{P}/ville_nuit.wav"), 80, 2200); ville = boucle(ville, 1.0, 29.0, N, xf=0.8); ville /= rms(ville)
    amb += ville * courbe([(0, R0 - 2), (D - 0.4, R0 - 3), (D + 0.5, R0 - 16), (PULL, R0 - 16), (PULL + 0.4, R0 - 3), (DUR, R0 - 4)], T)[:, None]
    # le bourdon électrique de la pompe : constant, il reste seul dans le creux
    hum = bande(lire(f"{P}/bourdon_electrique.wav"), 90, 3000); hum = boucle(hum, 1.0, 15.0, N, xf=0.6); hum /= rms(hum)
    amb += hum * courbe([(0, -80), (0.05, R0 - 6), (D, R0 - 6), (D + 0.5, R0 - 2), (PULL - 0.05, R0 - 1), (PULL + 0.2, R0 - 8), (DUR, R0 - 9)], T)[:, None]
    # net 1 : le bip de la pompe à 0 s (premier bip seul)
    poser(fx, haut(lire(f"{P}/bip_appareil.wav"), 500), 0.0, 0.02, 0.16, -9, fi=0.001, fo=0.03)
    # la carte frôle la fente, la lecture grésille (sous la voix)
    poser(amb, haut(lire(f"{P}/carte_pose.wav"), 600), e("insert") + 0.35, 0.0, 0.2, R0 + 14, fi=0.001, fo=0.05)
    gl = haut(lire(f"{P}/glitch_electrique.wav"), 1500)
    for k in range(3): poser(amb, gl, e("copy") + 0.45 * k, 0.0, 0.45, R0 + 8 - 2 * k, fi=0.005, fo=0.1)
    # net 2 : la coque se reclipse sur le vrai lecteur
    poser(net, haut(lire(f"{P}/plastique_claque.wav"), 700), e("snap") - 0.059, 0.30, None, -2, fi=0.0005, fo=0.08)
    poser(net, claque(0.07, 9), e("snap") - 0.002, 0, None, -8, fi=0.0005, fo=0.03)
    # retour en arrière
    poser(fx, haut(lire(f"{P}/rembobinage.wav"), 300), e("rew"), 0.62, 1.5, -13, fi=0.05, fo=0.15)
    # la main serre la coque (sous la voix)
    poser(amb, haut(lire(f"{P}/plastique_coup.wav"), 500), e("grab") - 0.12, 0.10, 0.4, R0 + 10, fi=0.001, fo=0.06)
    # pic : souffle puis arrachement
    poser(fx, haut(lire(f"{P}/whoosh_rapide.wav"), 400), PULL - 0.52, 0.50, 1.10, -14, fi=0.05, fo=0.05)
    poser(net, haut(lire(f"{P}/plastique_boite.wav"), 250), PULL - 0.016, 0.38, None, 2, fi=0.0005, fo=0.15)
    poser(net, haut(lire(f"{P}/plastique_claque.wav"), 400), PULL + 0.03 - 0.059, 0.30, None, -3, fi=0.0005, fo=0.08)
    poser(net, claque(), PULL - 0.002, 0, None, 0, fi=0.0005, fo=0.04)
    # musique : Vastness en fond, retirée dans le creux, part pleinement au pic
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -37
    env = courbe([(0, -80), (0.8, -80), (2.4, MB), (D - 0.5, MB), (D + 0.6, -80), (PULL - 0.1, -80), (PULL + 0.05, MB + 6),
                  (PULL + 0.6, MB + 10), (e("G"), MB + 5), (e("carton") - 0.1, MB + 5), (e("carton") + 0.3, MB + 12), (DUR - 0.3, MB + 12), (DUR, -55)], T)[:, None]
    musq = m * env
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-8, fx_db=-6)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    fx += net
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB / voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("bip", 0.0, 0.3), ("reclipse", e("snap"), e("snap") + 0.1), ("ambiance A", 1.0, 4.0), ("creux", D + 0.6, PULL - 0.1),
                        ("arrachement", PULL, PULL + 0.15), ("après le pic", PULL + 0.6, DUR - 0.5)]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int(D * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix (1,5-17,3 s) {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.45:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


def st(x): return np.stack([x, x], 1)


if __name__ == "__main__":
    main()
