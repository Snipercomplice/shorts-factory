#!/usr/bin/env python3
"""Bande-son du Reel « duel : le frein à main la nuit de gel » (essais/frein_gele/film.html, en_ep121_frozenbrake).
Règle de h du 3/12 : aucun son de synthèse ; enregistrements Mixkit seulement (tools/sons_mixkit.py → /mnt/project-files/son/en_ep121_frozenbrake/,
provenance episodes/en_ep121_frozenbrake/sons.json). Nappe continue (vent, musique très basse) et un son pour chaque geste et chaque mouvement de caméra :
ta voiture qui arrive et se gare, les crans du frein à main, la cale posée, les pas du voisin, l'horloge de la nuit, la glace qui prend dans le frein,
au matin le grattoir, la portière et le départ du voisin, ton moteur qui tourne et force sans bouger, une note sur chaque geste du manuel.
  python3 essais/frein_gele/voix/montage.py A && python3 essais/frein_gele/son.py <sortie.wav>"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep121_frozenbrake"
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
    # ---- vent d'hiver tout le film, plus fort la nuit
    v = bande(plein(rec("vent_hiver.wav")), 80, 5000); v /= rms(v)
    nuit = ss(e("night"), e("night", 1), T) * (1 - ss(e("morning"), e("morning") + 0.6, T))
    amb += v * (db(-31) * (1 + 0.6 * nuit))[:, None]
    # ---- musique douce très basse
    m = plein(rec("musique.mp3")[int(4 * SR):]); m /= rms(m)
    amb += m * (db(-30) * (1 - ss(DUR - 1.2, DUR, T)))[:, None]
    # ---- ta voiture arrive sur la neige fondue et se gare
    x = bande(rec("voiture_arrive.wav"), 40, 6000)
    poser(fx, x, 0.0, 6.0, 6.0 + e("park") + 0.7, -17, fi=0.05, fo=0.6)
    # ---- les crans du frein à main
    x = rec("clic_mecanique.wav"); poser(fx, x, e("yank") - 0.02, 0.08, 1.0, -16, fi=0.002, fo=0.08)
    # ---- le voisin : pas dans la neige, la cale posée, il rentre
    x = rec("pas_neige.wav"); poser(fx, x, e("nb0") - 0.3, 0.0, 1.3, -26, fi=0.05, fo=0.2)
    choc(fx, "caisse_posee.wav", e("block") + 0.25, -20, 0.4, lo=120)
    x = rec("clic_mecanique.wav"); poser(fx, x, e("lets"), 1.9, 2.5, -22, fi=0.002, fo=0.08)
    poser(fx, rec("pas_neige.wav"), e("lazy"), 3.7, 5.6, -28, fi=0.1, fo=0.4)
    # ---- souffles aux grands mouvements de caméra
    for t0, nom, gdb in [(e("two") - 0.15, "whoosh.wav", -17), (e("yank") - 0.4, "whoosh_leger.wav", -23), (e("nb0") - 0.35, "whoosh_leger.wav", -22), (e("right") - 0.2, "whoosh.wav", -21),
                         (e("inside") - 0.3, "whoosh.wav", -19), (e("morning") - 0.1, "whoosh.wav", -20), (e("you") - 0.4, "whoosh_leger.wav", -22)]:
        choc(fx, nom, t0, gdb)
    # ---- l'horloge de la nuit qui file
    c0, c1 = e("night"), e("night", 1)
    hr = st(bande(rec("horloge_rapide.wav"), 300, 8000)); n = int((c1 - c0 + 0.3) * SR)
    hr = boucle(hr, 0.1, len(hr) / SR - 0.1, n); hr /= rms(hr)
    env = ss(c0 - 0.05, c0 + 0.2, T) * (1 - ss(c1, c1 + 0.3, T))
    pist = np.zeros((N, 2)); i0 = int(c0 * SR); pist[i0:i0 + n] = hr[:N - i0]
    fx += pist * (db(-30) * env)[:, None]
    # ---- la glace qui prend dans le frein, puis le verrou
    for k, t0 in enumerate([e("ice") - 0.02, e("ice") + 0.22, e("locks") + 0.05, e("locks") + 0.35]):
        choc(fx, "glacon.wav", t0, -21 - 2 * (k % 2), 0.6, lo=1500)
    # ---- au matin : grattoir, portière, contact, il part
    s0, s1 = e("scrape"), e("scrape", 1); k = 0
    while s0 + k * np.pi / 13 < s1 - 0.1:
        nom = "grattoir_plastique.wav" if k % 2 else "grattoir.wav"
        x = bande(rec(nom), 900, 9000); a = attaque(x)
        poser(fx, x, s0 + k * np.pi / 13, a, a + 0.22, -21 if k % 2 else -19, fi=0.01, fo=0.06); k += 1
    choc(fx, "portiere.wav", e("door") - 0.2, -16, 0.6)
    x = bande(rec("voitures_demarrent.wav"), 40, 7000); poser(fx, x, e("drive") - 0.1, 0.1, 2.0, -20, fi=0.02, fo=0.5)
    # ---- toi : contact, le moteur tourne ; il force, la voiture ne bouge pas
    choc(fx, "contact.wav", e("engine") - 0.15, -16, 1.0)
    mot = bande(plein(rec("moteur_ralenti.wav")[int(2 * SR):]), 35, 900); mot /= rms(mot)
    amb += mot * (db(-28) * ss(e("engine"), e("engine") + 0.4, T) * (1 - 0.4 * ss(e("even") + 1, DUR, T)))[:, None]
    x = bande(rec("voitures_demarrent.wav"), 40, 6000); poser(fx, x, e("budge") - 0.35, 1.0, 2.4, -19, fi=0.05, fo=0.4)
    # ---- le manuel : une note par geste coché
    for k in ("P", "blockw", "release"):
        choc(fx, "confirmation.wav", e(k) + 0.02, -23)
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
