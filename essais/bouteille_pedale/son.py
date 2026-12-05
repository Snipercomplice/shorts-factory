#!/usr/bin/env python3
"""Bande-son du Reel « la bouteille sous la pédale » (essais/bouteille_pedale/film.html, en_ep114_bottlepedal).
Règle de h du 3/12 (après le pot : « Les bruitages sont horribles ») : aucun son de synthèse. Tout vient d'enregistrements Mixkit
(Mixkit Sound Effects Free License, sans crédit), pris par tools/sons_mixkit.py dans /mnt/project-files/son/en_ep114_bottlepedal/,
provenance dans episodes/en_ep114_bottlepedal/sons.json. Ici on ne fait que couper, filtrer, boucler, poser et mixer.
Partition, lue dans timeline.json : la route entendue de l'habitacle (camion filtré) et le ralenti (moteur de quad très bas), la
ville la nuit au loin ; la pédale qui bute sur la bouteille (choc de plastique + l'eau qui bouge) ; le souvenir en plein jour (la
même route, plus claire) : la bouteille qui tombe et roule ; chaque freinage la pousse (l'eau, le roulement) ; le pied qui écrase
(choc sourd, battements de cœur) ; elle saute (clic et choc de plastique), la route qui ralentit jusqu'à l'arrêt, le coup de
suspension, le silence, le klaxon d'en face ; sous le siège : la fouille et les objets qui tombent.
  python3 essais/bouteille_pedale/voix/montage.py B && python3 essais/bouteille_pedale/son.py essais/bouteille_pedale/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep114_bottlepedal"
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y


def rec(nom, mono=False): return lire(f"{SON}/{nom}", mono=mono)


def attaque(x, seuil=0.15):
    """Instant (s) de la première attaque d'un enregistrement : on pose le son sur l'image à cet instant, pas au début du fichier."""
    m = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    return int(np.argmax(m > seuil * m.max())) / SR


def choc(piste, nom, t, gain, dur=None, lo=None, hi=None):
    x = rec(nom); a = attaque(x)
    if lo or hi: x = bande(x, lo, hi)
    poser(piste, x, t - 0.005, a, a + dur if dur else None, gain, fi=0.001, fo=0.08)


def boucle_n(x, n):
    x = st(x)
    return boucle(x, 0.2, len(x) / SR - 0.2, n) if len(x) < n + int(0.5 * SR) else x[:n]


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    f0, f1, t_stop, t_seat = e("flash0"), e("flash1"), e("stop"), e("seat0")
    souvenir = ss(f0 - 0.05, f0 + 0.1, T) * (1 - ss(f1 - 0.1, f1 + 0.05, T))
    roule = (1 - ss(e("pop") + 0.1, t_stop, T)) * (1 - ss(t_seat - 0.2, t_seat, T))
    # ---- la route entendue de l'habitacle : le camion qui roule, sans ses aigus ; plus claire dans le souvenir
    route = boucle_n(rec("route_camion.wav"), N); r_nuit = bande(route, 40, 900); r_jour = bande(route, 60, 3500)
    r_nuit /= rms(r_nuit); r_jour /= rms(r_jour)
    amb += r_nuit * (db(-24) * roule * (1 - souvenir))[:, None] + r_jour * (db(-27) * souvenir)[:, None]
    # ---- le moteur au ralenti, très bas, tout le film (on l'entend surtout quand la route se tait)
    mot = bande(rec("moteur_quad.wav")[int(3 * SR):int(3 * SR) + N], 35, 260); mot = st(mot); mot = np.pad(mot, ((0, max(0, N - len(mot))), (0, 0)))[:N]; mot /= rms(mot)
    amb += mot * (db(-36) * (1 - souvenir))[:, None]
    # ---- la ville la nuit, loin
    ville = bande(rec("ville_nuit.wav")[int(20 * SR):int(20 * SR) + N], 150, 3000); ville = np.pad(ville, ((0, max(0, N - len(ville))), (0, 0)))[:N]; ville /= rms(ville)
    amb += ville * (db(-38) * (1 - souvenir) * (1 - 0.5 * ss(t_seat, t_seat + 0.5, T)))[:, None]
    # ---- la pédale bute sur la bouteille
    choc(fx, "plastique_choc.wav", e("bute"), -6, 0.5)
    choc(fx, "eau_bouteille.wav", e("bute") + 0.03, -14, 0.7)
    # ---- le souvenir : elle tombe, rebondit, roule sous le siège
    choc(fx, "plastique_choc.wav", e("drop"), -9, 0.5)
    choc(fx, "eau_bouteille.wav", e("drop") + 0.02, -13, 0.6)
    poser(fx, rec("roulement_plastique.wav"), e("roll"), attaque(rec("roulement_plastique.wav")), None, -14, fi=0.02, fo=0.3)
    # ---- chaque freinage la pousse un peu plus
    for k in ("k1", "k2", "k3"):
        choc(fx, "eau_bouteille.wav", e(k) + 0.05, -15, 0.45)
        choc(fx, "plastique_coup.wav", e(k) + 0.25, -20, 0.3, hi=3000)
    # ---- le pied qui écrase : un choc sourd, le cœur
    choc(fx, "bois_coup.wav", e("stomp"), -8, 0.4, hi=2500)
    choc(fx, "plastique_coup.wav", e("stomp") + 0.01, -12, 0.3)
    for k in range(3): choc(fx, "battement.wav", e("stomp") + 0.5 + k * 0.62, -11, 0.6)
    # ---- elle saute : la pédale va au plancher, la route ralentit jusqu'à l'arrêt, la caisse plonge
    choc(fx, "clic_plastique.wav", e("pop"), -8, 0.25)
    choc(fx, "plastique_choc.wav", e("pop") + 0.35, -10, 0.5)
    choc(fx, "eau_bouteille.wav", e("pop") + 0.05, -13, 0.6)
    choc(fx, "bois_coup.wav", t_stop, -10, 0.35, hi=900)
    # ---- le klaxon d'en face
    choc(fx, "klaxon.wav", e("honk"), -14, 0.9, lo=200)
    # ---- sous le siège : la fouille, puis ce qui traîne
    poser(fx, rec("fouille_plastique.wav"), t_seat + 0.4, 0.2, 2.2, -18, fi=0.1, fo=0.3)
    choc(fx, "objets_plastique.wav", e("grab"), -14, 1.2)
    choc(fx, "eau_bouteille.wav", e("grab") + 0.1, -15, 0.6)
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx, amb_db=-5, fx_db=-2)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = amb + fx + voixm
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    mix = mix / np.abs(mix).max() * db(-1.5)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    lufs = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    gain = -14 - lufs
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={gain}dB,aresample=192000,alimiter=limit=0.70:attack=0.5:release=40:level=disabled,aresample=48000", sortie], check=True)
    os.remove(tmp); print(sortie, f"(gain {gain:+.1f} dB)")


if __name__ == "__main__":
    main()
