#!/usr/bin/env python3
"""Bande-son du Reel « la portière qui mord » (essais/portiere_zap/film.html, en_ep119_doorzap).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (Mixkit Sound Effects Free License, sans crédit),
pris par tools/sons_mixkit.py dans /mnt/project-files/son/en_ep119_doorzap/, provenance dans episodes/en_ep119_doorzap/sons.json.
  python3 essais/portiere_zap/voix/montage.py A && python3 essais/portiere_zap/son.py essais/portiere_zap/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep119_doorzap"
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
    z0, rw, sl, ch, mc, zap, tr, gr, dr, fin = (e(k) for k in ["zap0", "rewind", "slide", "charge", "macro", "zap", "trick", "grip", "drain", "end_shot"])
    # ---- dehors : le vent d'hiver ; dans la vue « charges » : le bourdon électrique
    dehors = fen(-1, ch) + fen(mc, dr) + fen(fin, DUR + 1)
    amb += nappe("vent_hiver.wav", 0, 150, 6000) * (db(-32) * dehors)[:, None]
    amb += nappe("bourdon.wav", 0.5, 60, 3000) * (db(-31) * (fen(ch, mc) * (0.6 + 0.6 * ss(ch, mc, T)) + fen(dr, fin) * (1 - ss(dr, fin, T))))[:, None]
    # ---- l'ouverture : la décharge
    choc(fx, "gresillement.wav", z0, -8, 0.25)
    choc(fx, "zap_eclair.wav", z0, -9, 0.7, debut=1.6)
    # ---- retours en arrière
    pic(fx, "rembobinage.wav", rw + 0.35, -10, 0.39, 0.3, 0.9)
    pic(fx, "rembobinage.wav", tr + 0.15, -17, 0.39, 0.2, 0.5)
    # ---- la glissade : le frottement sur le siège, les charges qui crépitent
    poser(fx, rec("frottement.wav"), sl + 0.1, 0.1, 2.4, -17, fi=0.1, fo=0.3)
    for k in range(6): choc(fx, "gresillement.wav", sl + 0.4 + k * 0.45, -25 + k, 0.3)
    # ---- le raton se remplit : la montée, des grésillements de plus en plus serrés
    pic(fx, "whoosh_electrique.wav", ch + 0.1, -15, 0.8, 0.4, 0.5)
    choc(fx, "charge_monte.wav", ch + 0.4, -15, 1.4, debut=0.3)
    tt, k = ch + 1.6, 0
    while tt < mc - 0.2: choc(fx, "gresillement.wav", tt, -24 + 0.5 * k, 0.25); tt += max(0.18, 0.55 - 0.05 * k); k += 1
    # ---- ZAP
    choc(fx, "gresillement.wav", zap, -5, 0.3)
    choc(fx, "zap_fort.wav", zap + 0.01, -9, 0.9, lo=250, debut=3.5)
    # ---- la charge s'écoule : un dernier glissement doux puis le silence du bourdon qui s'éteint
    pic(fx, "whoosh_electrique.wav", dr + 0.1, -18, 0.8, 0.4, 0.5)
    # ---- fin : au loin, hors champ, quelqu'un d'autre prend la décharge (petit, filtré, comme à distance)
    choc(fx, "zap_eclair.wav", e("pop"), -21, 0.35, lo=500, hi=3500, debut=1.6)
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx, amb_db=-8, fx_db=-4)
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
