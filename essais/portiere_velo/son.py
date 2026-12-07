#!/usr/bin/env python3
"""Bande-son du Reel « la portière et le cycliste » (essais/portiere_velo/film.html, en_ep124_dutchreach).
Règle de h du 3/12 : aucun son de synthèse ; enregistrements Mixkit seulement (tools/sons_mixkit.py → /mnt/project-files/son/en_ep124_dutchreach/,
provenance episodes/en_ep124_dutchreach/sons.json). Nappe : ville au crépuscule, musique Hazy After Hours très basse. Gestes : la portière,
le vélo qui pédale et passe, la sonnette, le choc sourd, le klaxon, la page du Highway Code, une note par case cochée, un souffle à chaque coupe.
  python3 essais/portiere_velo/voix/montage.py A && node tools/rendu_html.mjs … --timeline essais/portiere_velo/timeline.json && python3 essais/portiere_velo/son.py <sortie.wav>"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep124_dutchreach"
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y


def rec(nom, mono=False): return lire(f"{SON}/{nom}", mono=mono)


def attaque(x, seuil=0.15):
    m = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    return int(np.argmax(m > seuil * m.max())) / SR


def choc(piste, nom, t, gain, dur=None, lo=None, hi=None):
    x = rec(nom); a = attaque(x)
    if lo or hi: x = bande(x, lo, hi)
    poser(piste, x, t - 0.005, a, a + dur if dur else None, gain, fi=0.001, fo=0.08)


def plein(x):
    x = st(x)
    return boucle(x, 0.3, len(x) / SR - 0.3, N) if len(x) < N + int(0.6 * SR) else x[:N]


def nappe(nom, lo, hi, gdb, env, skip=0.0):
    x = bande(plein(rec(nom)[int(skip * SR):]), lo, hi); x /= rms(x)
    return x * (db(gdb - 6) * env)[:, None]


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    dedans = lambda a, b: ss(a - 0.05, a + 0.1, T) * (1 - ss(b - 0.1, b + 0.05, T))
    cuts = EV["cut"]; dedans = lambda a, b: ss(a - 0.05, a + 0.1, T) * (1 - ss(b - 0.1, b + 0.05, T))
    dehors = 1 - dedans(0, cuts[0]) * 0.5 - dedans(cuts[4], cuts[5]) * 0.5 - dedans(cuts[5], cuts[6]) - dedans(cuts[6], cuts[7]) * 0.5 - dedans(cuts[8], cuts[9])
    # ---- la ville au crépuscule tout le film (étouffée dans l'habitacle et sur les pages)
    amb += nappe("ville.wav", 60, 9000, -27, 0.45 + 0.55 * np.clip(dehors, 0, 1), skip=3)
    amb += nappe("musique.mp3", 40, 12000, -31, 1 - ss(DUR - 1.5, DUR, T), skip=1)
    # ---- l'ouverture : la poignée, la portière qui s'ouvre
    choc(fx, "portiere.wav", e("swing") - 0.05, -17, 0.8)
    # ---- le vélo : pédalage pendant qu'il approche, sonnette, passage
    amb += nappe("velo_pedale.wav", 200, 9000, -27, dedans(e("bike") - 0.3, e("now")) + dedans(e("now"), e("hit")) * 1.4, skip=0.5)
    x = rec("velo_passe.wav"); a = attaque(x); poser(fx, x, e("bikelane") - 0.2, a, a + 2.2, -18, fi=0.02, fo=0.4)
    x = rec("velo_passe.wav"); poser(fx, x, e("ago") - 0.3, a, a + 1.8, -20, fi=0.02, fo=0.4)
    choc(fx, "sonnette.wav", e("notime") - 0.1, -20, 0.8)
    # ---- le choc (stylisé, sourd) et la voiture qui klaxonne pour l'écart
    choc(fx, "choc_metal.wav", e("hit") + 0.05, -19, 0.8)
    choc(fx, "whoosh.wav", e("hit") - 0.1, -22)
    choc(fx, "klaxon.wav", e("traffic") - 0.05, -21, 0.9)
    x = rec("voiture_passe.wav"); poser(fx, x, e("swerve") - 0.2, 2.0, 4.5, -21, fi=0.05, fo=0.3)
    # ---- la page du Highway Code
    choc(fx, "papier.wav", e("so2") + 0.05, -19, 0.6)
    # ---- une note par case cochée
    for k in ("far", "turn", "look2", "open3"):
        choc(fx, "confirmation.wav", e(k) + 0.02, -23)
    choc(fx, "portiere.wav", e("pass") + 0.4, -22, 0.7)
    # ---- un souffle à chaque coupe
    for k, t0 in enumerate(cuts):
        fort = k in (2, 3, 5, 8)
        choc(fx, "whoosh.wav" if fort else "whoosh_leger.wav", t0 - 0.18, -22 if fort else -26)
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
