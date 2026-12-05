#!/usr/bin/env python3
"""Bande-son du Reel « pleins phares sous la neige » (essais/phares_neige/film.html, en_ep116_highbeamsnow).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (Mixkit Sound Effects Free License, sans crédit),
pris par tools/sons_mixkit.py dans /mnt/project-files/son/en_ep116_highbeamsnow/, provenance dans episodes/en_ep116_highbeamsnow/sons.json.
Ici on ne fait que couper, filtrer, boucler, poser et mixer. Partition lue dans timeline.json :
le vent et le moteur dans l'habitacle tout le film ; le clic des pleins phares, le vent qui monte et le cœur pendant le mur blanc ;
le clic des codes ; le clignotant de la voiture arrêtée ; le freinage (le moteur qui retombe).
  python3 essais/phares_neige/voix/montage.py A && python3 essais/phares_neige/son.py essais/phares_neige/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep116_highbeamsnow"
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y


def rec(nom, mono=False): return lire(f"{SON}/{nom}", mono=mono)


def attaque(x, seuil=0.15):
    m = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    return int(np.argmax(m > seuil * m.max())) / SR


def choc(piste, nom, t, gain, dur=None, lo=None, hi=None):
    x = rec(nom); a = attaque(x)
    if lo or hi: x = bande(x, lo, hi)
    poser(piste, x, t - 0.005, a, a + dur if dur else None, gain, fi=0.001, fo=0.08)


def nappe(nom, debut, lo=None, hi=None):
    x = st(rec(nom)); x = x[int(debut * SR):]
    x = boucle(x, 0.2, len(x) / SR - 0.2, N) if len(x) < N + int(0.5 * SR) else x[:N]
    if lo or hi: x = bande(x, lo, hi)
    return x / rms(x)


def fen(a, b, f=0.04): return ss(a - f, a + f, T) * (1 - ss(b - f, b + f, T))


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    mur = fen(e("wallOn"), e("click2")); cote = 0 * T; dedans = 1 - cote   # plus de plan de côté (v2) : toute la durée dans l habitacle
    roule = 1 - ss(e("brake"), e("stop"), T)
    # ---- dans l'habitacle : le moteur (bas), le vent sur la caisse ; dehors (plan de côté) : le blizzard
    amb += nappe("moteur_quad.wav", 3, 35, 240) * (db(-30) * dedans * (0.35 + 0.65 * roule))[:, None]
    amb += nappe("vent_hiver.wav", 0, 120, 4000) * (db(-27) * dedans * (0.5 + 0.5 * roule) * (1 + 0.8 * mur))[:, None]
    amb += nappe("vent_grave.wav", 2, 40, 900) * (db(-31) * (dedans + 0.5 * cote) * (1 + 1.2 * mur))[:, None]
    amb += nappe("blizzard.wav", 5, 150, 9000) * (db(-25) * (cote + 0.25 * mur))[:, None]
    # ---- les commandes des phares
    choc(fx, "clic_commande.wav", e("click1"), -9, 0.25)
    choc(fx, "clic_commande.wav", e("click2"), -9, 0.25)
    # ---- le mur blanc : le cœur
    for k in range(6): choc(fx, "battement.wav", e("wallOn") + 0.25 + k * 0.55, -12 - k, 0.5)
    # ---- les feux de détresse de la voiture arrêtée : le tic du clignotant, de plus en plus proche
    t0 = np.ceil((e("hazard") + 0.3) / 0.625) * 0.625; k = 0
    while t0 + k * 0.625 < DUR - 0.2:
        tt = t0 + k * 0.625; g = -30 + 14 * float(ss(e("hazard"), e("stop"), np.array([tt]))[0])
        choc(fx, "tic_horloge.wav", tt, g, 0.12, lo=700); k += 1
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx, amb_db=-5, fx_db=-2)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = amb + fx + voixm
    mix[:int(0.15 * SR)] *= np.linspace(0, 1, int(0.15 * SR))[:, None]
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
