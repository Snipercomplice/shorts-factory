#!/usr/bin/env python3
"""Bande-son du Reel « la bouteille qui fait loupe » (essais/bouteille_loupe/film.html, en_ep141_bottlelens).
Règle de h du 3/12 : aucun son de synthèse ; enregistrements Mixkit seulement (tools/sons_mixkit.py → /mnt/project-files/son/en_ep141_bottlelens/,
provenance episodes/en_ep141_bottlelens/sons.json). Nappe : la ville en journée (étouffée, on est dans la voiture), oiseaux à Boise, vent d'hiver
sur le plan givré, musique basse. Gestes : le crépitement du point chaud, le papier qui brûle, les crans du bouton du four, le souffle de la
résistance, la bouteille qu'on glisse, un souffle à chaque coupe.
  python3 essais/bouteille_loupe/voix/montage.py B && node tools/rendu_html.mjs … --timeline essais/bouteille_loupe/timeline.json && python3 essais/bouteille_loupe/son.py <sortie.wav>"""
import sys, os, json, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json")
MOTS = json.load(open(f"{H}/voix/mots.json"))["mots"]
def mot(w, n=0):
    k = -1
    for m in MOTS:
        if ''.join(c for c in m[2].lower() if c.isalnum() or c == "'") == w:
            k += 1
            if k == n: return m[0]
    raise KeyError(w)
DUR = EV["end"][0]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep141_bottlelens"
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y
def rec(nom, mono=False): return lire(f"{SON}/{nom}", mono=mono)
def attaque(x, seuil=0.15):
    m = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    return int(np.argmax(m > seuil * m.max())) / SR
def choc(piste, nom, t, gain, dur=None, lo=None, hi=None, skip=None):
    x = rec(nom); a = attaque(x) if skip is None else skip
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
    C = EV["cut"]   # v3 : the (optique), like (loupe), two (brûlures), firefighters, freezing (givre), so (main), never (boucle)
    siege = dedans(0, C[0]) + dedans(C[5], DUR + 1)                  # habitacle au soleil : ville étouffée
    amb += nappe("ville_jour.wav", 80, 2500, -33, siege + 0.6 * dedans(C[2], C[3]))
    amb += nappe("oiseaux_matin.wav", 300, 9000, -35, 0.7 * dedans(C[3], C[4]), skip=20)
    amb += nappe("vent_hiver.wav", 60, 8000, -27, dedans(C[4], C[5]))
    amb += nappe("musique.mp3", 40, 12000, -31, (1 - ss(DUR - 1.2, DUR, T)), skip=1)
    # le crépitement du point chaud monte de « smoke » à « burning », revient sur la loupe, les brûlures, le papier, le givre
    chaud = 0.35 * dedans(0.85, C[0]) + 0.9 * dedans(mot("smoke") - 0.3, C[0]) * ss(mot("smoke") - 0.3, mot("burning"), T) \
        + 0.6 * dedans(mot("tiny"), C[2]) + dedans(C[2], C[3]) + dedans(mot("straight") - 0.8, C[4]) \
        + 0.5 * dedans(mot("doesn't"), C[5]) + 0.5 * dedans(C[6], DUR + 1)
    amb += nappe("crepitement.wav", 900, 9000, -29, chaud)
    choc(fx, "plastique.wav", 0.55, -22, 0.4)                          # la bouteille tombe sur le siège
    choc(fx, "souffle_feu.wav", mot("burning") - 0.1, -28, 1.4, lo=100)
    choc(fx, "papier.wav", C[3] + 0.1, -24)
    choc(fx, "papier_froisse.wav", mot("straight") + 0.2, -26, 1.2)
    choc(fx, "souffle_feu.wav", mot("straight") - 0.1, -30, 1.4, lo=100)
    choc(fx, "pas_neige.wav", C[4] + 0.1, -30, 1.0)
    choc(fx, "plastique.wav", mot("goes", 1) + 0.05, -22, 0.4)
    choc(fx, "papier.wav", mot("goes", 1) + 0.15, -26, 0.8, lo=200)
    for c in C: choc(fx, "whoosh_leger.wav", c - 0.18, -27)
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
