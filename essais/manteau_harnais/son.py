#!/usr/bin/env python3
"""Bande-son du Reel « la doudoune sous le harnais » (essais/manteau_harnais/film.html, en_ep124_coatharness, test de durée L).
Règle de h du 3/12 : aucun son de synthèse ; enregistrements Mixkit seulement (tools/sons_mixkit.py → /mnt/project-files/son/en_ep124_coatharness/,
provenance episodes/en_ep124_coatharness/sons.json). Nappe : vent d'hiver dehors, musique tendue très basse. Gestes : la portière, le clic de la boucle,
la sangle qu'on tire, le choc du crash, l'air chassé, le souffle du vide, le papier de la carte AAP, le pincement, une note par case cochée, un souffle à chaque coupe.
  python3 essais/manteau_harnais/voix/montage.py B && node tools/rendu_html.mjs … --timeline essais/manteau_harnais/timeline.json && python3 essais/manteau_harnais/son.py <sortie.wav>"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep124_coatharness"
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
    C = EV["cut"]
    # ---- vent d'hiver par la portière ouverte (plus bas pendant les rayons X et la carte)
    xr = dedans(C[0], C[1]) + dedans(C[2], C[3]) + dedans(C[3], C[4])
    amb += nappe("vent_hiver.wav", 80, 5000, -28, 1 - 0.55 * np.clip(xr, 0, 1))
    # ---- musique tendue très basse, qui monte au crash et s'efface avant la boucle
    amb += nappe("musique.mp3", 40, 12000, -31, (1 + 0.5 * dedans(e("crash"), C[3])) * (1 - ss(DUR - 1.5, DUR, T)), skip=2)
    # ---- portière au tout début (on installe l'enfant) et à la fin (on referme)
    choc(fx, "portiere.wav", 0.05, -21, 0.6)
    # ---- clic de la boucle, sangles serrées
    choc(fx, "clic_plastique.wav", e("buckle"), -17, 0.4)
    choc(fx, "clic_mecanique.wav", e("snug") - 0.1, -19, 0.4)
    x = bande(rec("fouille.wav"), 300, 8000); a = attaque(x); poser(fx, x, e("snug") - 0.6, a, a + 0.6, -24, fi=0.02, fo=0.15)
    # ---- l'air chassé de la doudoune : un souffle sourd
    choc(fx, "whoosh_leger.wav", e("air") - 0.1, -22, lo=150, hi=3000)
    # ---- le crash : choc + impact ; le manteau qui s'aplatit ; le vide ; l'enfant projeté
    choc(fx, "choc_metal.wav", e("crash") - 0.02, -15, 1.4)
    choc(fx, "whoosh.wav", e("crash") - 0.2, -18); choc(fx, "impact.wav", e("crash") - 0.01, -16)
    choc(fx, "whoosh_leger.wav", e("flattens") - 0.1, -23, lo=150, hi=2500)
    amb += nappe("coeur_lent.wav", 30, 400, -25, ss(e("loose") - 0.3, e("loose"), T) * (1 - ss(e("thrown") + 0.8, e("thrown") + 1.4, T)))
    choc(fx, "whoosh.wav", e("thrown") - 0.2, -20)
    # ---- la carte de l'AAP qui tombe
    choc(fx, "papier.wav", e("card") + 0.05, -19, 0.6)
    # ---- le test du pincement : la sangle qu'on pince, le pli qui reste
    x = bande(rec("fouille.wav"), 400, 8000); a = attaque(x); poser(fx, x, e("pinch") - 0.05, a, a + 0.4, -23, fi=0.01, fo=0.1)
    choc(fx, "clic_mecanique.wav", e("snug3") - 0.05, -20, 0.4)
    # ---- une note par case cochée
    for k in ("r1", "r2", "r3"):
        choc(fx, "confirmation.wav", e(k) + 0.02, -23)
    # ---- un souffle à chaque coupe (sauf celle du crash, déjà couverte)
    for k, t0 in enumerate(C):
        if abs(t0 - e("crash")) < 0.6: continue
        choc(fx, "whoosh_leger.wav", t0 - 0.18, -26)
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
