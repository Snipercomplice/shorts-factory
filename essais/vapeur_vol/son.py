#!/usr/bin/env python3
"""Bande-son du Reel « la vapeur qui signale la clé » (essais/vapeur_vol/film.html, en_ep140_warmuptheft, essai aux règles du 7/12).
Règle de h du 3/12 : aucun son de synthèse ; enregistrements Mixkit seulement (tools/sons_mixkit.py → /mnt/project-files/son/en_ep140_warmuptheft/,
provenance episodes/en_ep140_warmuptheft/sons.json). Nappe : vent d'hiver, moteur au ralenti dehors, musique basse. Gestes : la porte de la maison, la carte, la portière,
le départ, le compteur, le papier de l'assurance, le bip et le verrou de la télécommande, un souffle à chaque coupe.
  python3 essais/vapeur_vol/voix/montage.py A && node tools/rendu_html.mjs … --timeline essais/vapeur_vol/timeline.json && python3 essais/vapeur_vol/son.py <sortie.wav>"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep140_warmuptheft"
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
    dehors = 1 - dedans(C[4], C[6])                       # la carte de la ville et la cuisine : pas de vent ni de moteur
    moteur = dedans(0, C[2]) + dedans(C[3], e("drives") + 1.2) + dedans(C[6], DUR + 1)
    amb += nappe("vent_hiver.wav", 60, 8000, -29, 0.25 + 0.75 * dehors)
    amb += nappe("moteur_ralenti.wav", 35, 900, -29, moteur * (1 - 0.5 * dedans(e("card"), C[3])), skip=2)
    amb += nappe("musique.mp3", 40, 12000, -31, (1 - ss(DUR - 1.2, DUR, T)), skip=2)
    choc(fx, "porte_maison.wav", e("inside") + 0.15, -24, 1.6, hi=6000)
    choc(fx, "papier.wav", e("card") + 0.05, -22)
    choc(fx, "portiere_ouvre.wav", e("opens") - 0.15, -18, 1.4)
    choc(fx, "passage.wav", e("drives") - 0.2, -20, 2.8, lo=60, hi=5000)
    amb += nappe("horloge_rapide.wav", 300, 8000, -31, dedans(e("counted"), e("n230") + 0.6))
    choc(fx, "confirmation.wav", e("n230") + 0.02, -24)
    choc(fx, "papier.wav", C[5] + 0.05, -20)
    choc(fx, "whoosh_leger.wav", e("negligence") - 0.15, -26)
    choc(fx, "bip.wav", e("remote") + 0.1, -26)
    choc(fx, "verrou.wav", e("locked"), -20, 0.9)
    choc(fx, "bip.wav", e("locked") + 0.05, -24)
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
