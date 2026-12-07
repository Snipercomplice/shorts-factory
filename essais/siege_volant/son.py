#!/usr/bin/env python3
"""Bande-son du Reel « le siège trop près du volant » (essais/siege_volant/film.html, en_ep125_wheeldistance, test de durée C).
Règle de h du 3/12 : aucun son de synthèse ; enregistrements Mixkit seulement (tools/sons_mixkit.py → /mnt/project-files/son/en_ep125_wheeldistance/,
provenance episodes/en_ep125_wheeldistance/sons.json). Nappe : ville de nuit derrière la vitre, moteur au ralenti, musique tendue très basse.
Gestes : le cran du rail de siège, la détonation de l'airbag (ralentie : une horloge rapide pendant le chrono), l'impact sur la poitrine,
les crans du recul, du dossier et du volant, une note quand la règle tient, un souffle à chaque coupe.
  python3 essais/siege_volant/voix/montage.py A && node tools/rendu_html.mjs … --timeline essais/siege_volant/timeline.json && python3 essais/siege_volant/son.py <sortie.wav>"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep125_wheeldistance"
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
    carte = dedans(C[2], C[3])
    # ---- la ville la nuit et le moteur au ralenti (étouffés sous la carte NHTSA)
    amb += nappe("ville_nuit.wav", 80, 6000, -30, 1 - 0.6 * carte)
    amb += nappe("moteur_ralenti.wav", 35, 900, -30, 1 - 0.6 * carte, skip=2)
    amb += nappe("musique.mp3", 40, 12000, -31, (1 + 0.4 * dedans(e("fires"), C[2])) * (1 - ss(DUR - 1.2, DUR, T)), skip=2)
    # ---- le siège qui avance : crans du rail
    for k in range(3): choc(fx, "clic_mecanique.wav", e("pull") + 0.25 + k * 0.38, -21, 0.3)
    # ---- l'airbag : détonation + souffle ; le chrono au ralenti porte une horloge rapide
    choc(fx, "explosion.wav", e("fires") - 0.02, -16, 1.6, lo=60)
    choc(fx, "whoosh.wav", e("fires") - 0.15, -20)
    amb += nappe("horloge_rapide.wav", 300, 8000, -30, dedans(e("fires"), e("blink") - 0.1) + dedans(e("hits") - 0.6, C[2]))
    choc(fx, "whoosh_leger.wav", e("blink") - 0.1, -24)
    # ---- trop près : il frappe la poitrine
    choc(fx, "explosion.wav", e("hits") - 0.25, -19, 1.0, lo=60)
    choc(fx, "impact.wav", e("hits") + 0.05, -15)
    # ---- la carte
    choc(fx, "whoosh_leger.wav", e("card") - 0.1, -24)
    # ---- reculer, incliner, baisser le volant : un cran chacun
    choc(fx, "clic_mecanique.wav", e("slide") + 0.6, -19, 0.3)
    choc(fx, "clic_plastique.wav", e("lean") + 0.5, -19, 0.3)
    choc(fx, "clic_mecanique.wav", e("tilt") + 0.5, -20, 0.3)
    choc(fx, "confirmation.wav", e("ok") + 0.02, -22)
    # ---- l'airbag qui gonfle à bonne distance : un souffle doux, pas d'impact
    choc(fx, "whoosh.wav", e("soft") - 0.1, -24, lo=150, hi=4000)
    # ---- la boucle : le siège revient
    for k in range(2): choc(fx, "clic_mecanique.wav", e("closer") + 0.35 + k * 0.4, -22, 0.3)
    # ---- un souffle à chaque coupe
    for t0 in C: choc(fx, "whoosh_leger.wav", t0 - 0.18, -27)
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
