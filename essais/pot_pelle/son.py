#!/usr/bin/env python3
"""Bande-son du Reel « le pot d'échappement sous la neige » (essais/pot_pelle/film.html, en_ep123_shovelco).
Règle de h du 3/12 : aucun son de synthèse ; enregistrements Mixkit seulement (tools/sons_mixkit.py → /mnt/project-files/son/en_ep123_shovelco/,
provenance episodes/en_ep123_shovelco/sons.json). Nappe : vent d'hiver, musique tendue très basse (Silent Descent). Gestes : la pelle qui pique
et la neige qui retombe sur le pot, le contact et le ralenti, le ventilateur du chauffage, le feu de cheminée, un cœur lent quand les enfants
s'endorment, le papier du rapport, une note par case cochée, un souffle à chaque coupe.
  python3 essais/pot_pelle/voix/montage.py B && node tools/rendu_html.mjs … --timeline essais/pot_pelle/timeline.json && python3 essais/pot_pelle/son.py <sortie.wav>"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep123_shovelco"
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
    cuts = EV["cut"]; S = [0.0] + cuts
    dedans = lambda a, b: ss(a - 0.05, a + 0.1, T) * (1 - ss(b - 0.1, b + 0.05, T))
    insert = dedans(S[3], S[5]) + dedans(S[8], S[9]) + dedans(S[10], S[11])
    # ---- vent d'hiver (plus bas dans les inserts)
    amb += nappe("vent_hiver.wav", 80, 5000, -30, 1 - 0.6 * insert)
    # ---- musique tendue, très basse, qui monte un peu au chiffre puis s'efface avant la boucle
    amb += nappe("musique.mp3", 40, 12000, -31, (1 + 0.5 * dedans(S[8], S[10])) * (1 - ss(DUR - 1.5, DUR, T)), skip=2)
    # ---- moteur au ralenti dès le contact, coupé quand on fait sortir tout le monde ; étouffé dans les inserts
    choc(fx, "contact.wav", e("engine") - 0.15, -17, 1.2)
    on = ss(e("engine"), e("engine") + 0.5, T) * (1 - ss(e("never"), e("never") + 0.8, T))
    amb += nappe("moteur_ralenti.wav", 35, 900, -29, on * (1 - 0.7 * insert), skip=2)
    # ---- le ventilateur du chauffage, au plan de l'habitacle et pendant que le gaz monte
    hab = dedans(S[1], S[2]) + dedans(S[5], S[8])
    amb += nappe("ventilo.wav", 150, 6000, -34, ss(e("heat") - 0.2, e("heat") + 0.4, T) * hab, skip=1)
    # ---- la pelle : elle pique, puis la neige retombe sur le pot
    for t in EV["scoop"]:
        if t - 1.48 > 0: choc(fx, "pelle.wav", t - 1.48, -21, 0.5, lo=200)
        x = bande(rec("pas_neige.wav"), 100, 5000); a = attaque(x)
        poser(fx, x, t - 0.02, a, a + 0.35, -22, fi=0.005, fo=0.15)
    # ---- la cheminée : le feu qui crépite tant qu'elle est à l'écran
    amb += nappe("feu.wav", 120, 9000, -30, dedans(e("rag") - 0.2, S[4]) )
    # ---- un cœur lent quand les enfants s'endorment
    amb += nappe("coeur_lent.wav", 30, 400, -27, ss(e("headache"), e("sleepy"), T) * (1 - ss(S[8] - 0.4, S[8], T)))
    # ---- le rapport du CDC qui glisse à l'écran
    choc(fx, "papier.wav", S[8] + 0.02, -19, 0.6)
    # ---- une note par case cochée
    for k in ("pipe", "engine2", "kids2"):
        choc(fx, "confirmation.wav", e(k) + 0.02, -23)
    # ---- un souffle à chaque coupe (fort pour les inserts, léger dans le monde)
    for k, t0 in enumerate(cuts):
        fort = k + 1 in (3, 5, 8, 9, 10, 11)
        choc(fx, "whoosh.wav" if fort else "whoosh_leger.wav", t0 - 0.18, -21 if fort else -25)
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
