#!/usr/bin/env python3
"""Bande-son du Reel « le procès du voyant de pression » (essais/capteur_pneu/film.html, en_ep122_tpmscold).
Règle de h du 3/12 : aucun son de synthèse ; enregistrements Mixkit seulement (tools/sons_mixkit.py → /mnt/project-files/son/en_ep122_tpmscold/,
provenance episodes/en_ep122_tpmscold/sons.json). Nappe continue (vent froid d'habitacle, musique très basse) ; un aspirateur d'air à chaque plongée, un souffle grave à chaque remontée ;
les tapotements sur le voyant, de petites bulles quand l'air chaud cogne, la route quand on roule, le marteau et le tampon du verdict, la pompe.
  python3 essais/capteur_pneu/voix/montage.py A && python3 essais/capteur_pneu/son.py <sortie.wav>"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep122_tpmscold"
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


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    dedans = ss(e("aug") - 0.3, e("aug"), T) * (1 - ss(e("drive") - 0.3, e("drive"), T))
    route = ss(e("drive") - 0.3, e("drive"), T) * (1 - ss(e("verdict") - 0.3, e("verdict"), T))
    # ---- vent froid dans l'habitacle (hors du pneu), plus sourd dans le pneu
    v = bande(plein(rec("vent_interieur.wav")), 60, 5000); v /= rms(v)
    amb += v * (db(-30) * (1 - 0.6 * dedans - 0.7 * route))[:, None]
    m = plein(rec("musique.mp3")[int(4 * SR):]); m /= rms(m)
    amb += m * (db(-30) * (1 - ss(DUR - 1.2, DUR, T)))[:, None]
    # ---- la route quand on roule
    r = bande(plein(rec("voiture_ville.wav")), 40, 6000); r /= rms(r)
    amb += r * (db(-27) * route)[:, None]
    choc(fx, "voiture_passe.wav", e("drive") - 0.1, -24, 2.5)
    # ---- passages : plongées et remontées
    tr = EV["tr"]
    for k, t0 in enumerate(tr):
        nom, g0 = ("zoom_aspire.wav", -19) if k in (0, 1) else (("souffle_profond.wav", -19) if k in (2, 3) else ("whoosh.wav" if False else "souffle_profond.wav", -24))
        choc(fx, nom, t0 - 0.25, g0, 1.0)
    # ---- tapotements sur le voyant
    for t0 in (e("lying") + 0.12, e("lying") + 0.67, e("q") + 0.72):
        choc(fx, "clic.wav", t0, -22, 0.15)
    # ---- l'air chaud qui cogne : petites bulles, de moins en moins en décembre
    k = 0
    t0 = e("aug") + 0.2
    while t0 < e("drive") - 0.4:
        froid = 1 if t0 > e("colder") else 0
        choc(fx, "bulle.wav", t0, -30 - 6 * froid, 0.2, lo=800)
        t0 += (0.22 if not froid else 0.75) * (0.7 + 0.6 * ((k * 37) % 10) / 10); k += 1
    # ---- le verdict : marteau, puis tampon
    choc(fx, "marteau_bois.wav", e("verdict"), -15, 0.6)
    choc(fx, "coup_bois.wav", e("right") - 0.02, -14, 0.5)
    # ---- le geste : pompe à air, note de confirmation à 35 PSI
    x = rec("pompe_air.wav"); poser(fx, x, e("top") - 0.1, 0.0, 1.0, -20, fi=0.05, fo=0.2)
    choc(fx, "confirmation.wav", e("top") + 0.7, -22)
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
