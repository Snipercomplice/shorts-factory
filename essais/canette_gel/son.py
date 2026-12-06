#!/usr/bin/env python3
"""Bande-son du Reel « la canette oubliée qui gèle » (essais/canette_gel/film.html, en_ep118_frozensoda).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (Mixkit Sound Effects Free License, sans crédit),
pris par tools/sons_mixkit.py dans /mnt/project-files/son/en_ep118_frozensoda/, provenance dans episodes/en_ep118_frozensoda/sons.json.
Un son par geste de montage : vent dehors, souffle du passage dans la vitre, horloge qui file pendant la nuit en accéléré, scintillement
de l'iris vers les rayons X, métal qui se tord sur les deux « swells », explosion et éclaboussures, portière au matin, goutte sur le nez,
pas dans la neige à la fin.
  python3 essais/canette_gel/voix/montage.py A && python3 essais/canette_gel/son.py essais/canette_gel/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep118_frozensoda"
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y


def rec(nom, mono=False): return lire(f"{SON}/{nom}", mono=mono)


def attaque(x, seuil=0.15):
    m = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    return int(np.argmax(m > seuil * m.max())) / SR


def choc(piste, nom, t, gain, dur=None, lo=None, hi=None, debut=0.0, vitesse=1.0):
    x = rec(nom)[int(debut * SR):]; a = attaque(x)
    if lo or hi: x = bande(x, lo, hi)
    poser(piste, x, t - 0.005, a, a + dur if dur else None, gain, fi=0.001, fo=0.08, vitesse=vitesse)


def pic(piste, nom, t, gain, pic_s, avant, apres):
    """pose l'enregistrement pour que son pic (pic_s, en s dans le fichier) tombe à t"""
    poser(piste, rec(nom), t - avant, max(0, pic_s - avant), pic_s + apres, gain, fi=0.02, fo=0.1)


def nappe(nom, debut, lo=None, hi=None):
    x = st(rec(nom)); x = x[int(debut * SR):]
    x = boucle(x, 0.2, len(x) / SR - 0.2, N) if len(x) < N + int(0.5 * SR) else x[:N]
    if lo or hi: x = bande(x, lo, hi)
    return x / rms(x)


def fen(a, b, f=0.06): return ss(a - f, a + f, T) * (1 - ss(b - f, b + f, T))


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    s1, tl, xr, wh, pop, mat, fin = e("s1"), e("timelapse"), e("xray"), e("whip"), e("pop"), e("morning"), e("ending")
    # ---- le vent d'hiver : fort dehors, étouffé dans la voiture, presque rien pendant les rayons X et l'explosion
    vent = nappe("vent_hiver.wav", 0, 120, 6000)
    lvl = db(-21) * fen(-1, s1) + db(-31) * fen(s1, xr) + db(-38) * fen(xr, pop) + db(-36) * fen(mat, fin) + db(-24) * fen(fin, DUR + 1)
    amb += vent * lvl[:, None]
    amb += nappe("vent_hiver.wav", 4, 60, 700) * (db(-30) * fen(s1, xr))[:, None]      # le même vent, sourd, à travers la caisse
    # ---- les transitions
    pic(fx, "whoosh.wav", s1, -12, 1.09, 0.6, 0.2)
    pic(fx, "whoosh.wav", wh + 0.05, -13, 1.09, 0.6, 0.2)
    pic(fx, "etincelle.wav", xr + 0.15, -15, 0.27, 0.2, 0.6)
    # ---- la nuit en accéléré : l'horloge qui file
    hl = rec("horloge_rapide.wav"); t0 = tl
    while t0 < xr - 0.2:
        poser(fx, hl, t0, 0.09, min(2.25, 0.09 + xr - t0), -19, fi=0.02, fo=0.06); t0 += 2.16
    # ---- le métal qui se tord : sur les deux « swells », puis des craquements de plus en plus serrés jusqu'au POP
    choc(fx, "canette_ecrasee.wav", e("swells1") + 0.05, -9, vitesse=0.8)
    choc(fx, "canette_ecrasee.wav", e("swells2") + 0.05, -7, vitesse=0.7)
    for k, dt in enumerate([0.32, 0.22, 0.14]):
        tt = pop - sum([0.32, 0.22, 0.14][k:]) - 0.05
        if tt > e("swells2") + 0.3: choc(fx, "canette_ecrasee.wav", tt, -14 + 2 * k, vitesse=0.9)
    # ---- l'explosion
    choc(fx, "explosion.wav", pop, -5, 2.5)
    choc(fx, "eclaboussure.wav", pop + 0.05, -9)
    for d in (0.18, 0.32): choc(fx, "eclaboussure_drole.wav", pop + d, -15, 0.5)
    # ---- le matin : la portière qui s'ouvre, la goutte sur le nez
    choc(fx, "portiere.wav", mat + 0.1, -15, 0.4, debut=3.0)
    choc(fx, "goutte.wav", e("drip"), -8, 0.5, debut=0.8)
    # ---- la fin : les pas dans la neige
    amb += nappe("pas_neige.wav", 0.2) * (db(-22) * fen(fin + 0.1, DUR + 1))[:, None]
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx, amb_db=-5, fx_db=-2)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = amb + fx + voixm
    mix[:int(0.1 * SR)] *= np.linspace(0, 1, int(0.1 * SR))[:, None]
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
