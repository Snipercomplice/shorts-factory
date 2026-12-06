#!/usr/bin/env python3
"""Bande-son du Reel « duel : chauffer le moteur à l'arrêt » (essais/chauffe_duel/film.html, en_ep120_idlewarmup).
Règle de h du 3/12 : aucun son de synthèse ; tout vient d'enregistrements Mixkit (licence sans crédit), pris par
tools/sons_mixkit.py dans /mnt/project-files/son/en_ep120_idlewarmup/, provenance dans episodes/en_ep120_idlewarmup/sons.json.
Leçon du viral DfubOH-megn (6/12) : le son ne s'arrête jamais ; une nappe continue (vent d'hiver + musique douce + moteur qui
tourne) sous la voix, et un son pour chaque mouvement de caméra et chaque geste.
Partition (timeline.json) : ton moteur au ralenti tout le film (plus fort quand la caméra est près de toi), le grattoir du voisin,
sa portière et son démarrage ; un souffle à chaque grand mouvement de caméra ; l'horloge qui file pendant tes 10 minutes ;
des cliquetis de glace sur les pièces gelées ; le carburant qui coule sur « cup » ; une note de confirmation sur le verdict.
  python3 essais/chauffe_duel/voix/montage.py A && python3 essais/chauffe_duel/son.py essais/chauffe_duel/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep120_idlewarmup"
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
    pres_toi = (1 - ss(e("now") - 0.1, e("now") + 0.8, T)) + ss(e("q") - 0.8, e("q"), T)          # caméra près de ta voiture
    suit = ss(e("now"), e("now") + 0.8, T) * (1 - ss(e("q") - 0.8, e("q"), T))                     # caméra qui suit le voisin
    # ---- le vent d'hiver, tout le film
    v = bande(plein(rec("vent_hiver.wav")), 80, 5000); v /= rms(v)
    amb += v * db(-31)
    # ---- musique douce, tout le film, très basse
    m = plein(rec("musique.mp3")[int(4 * SR):]); m /= rms(m)
    amb += m * (db(-30) * (1 - ss(DUR - 1.2, DUR, T)))[:, None]
    # ---- ton moteur au ralenti : présent tout le film, plus fort quand on est près de toi
    mot = bande(plein(rec("moteur_ralenti.wav")[int(2 * SR):]), 35, 900); mot /= rms(mot)
    amb += mot * (db(-30) * (0.35 + 0.65 * np.clip(pres_toi, 0, 1)))[:, None]
    # ---- le voisin : grattoir (un coup par aller ou retour du bras), portière, contact, il part
    s0, s1 = e("scrape"), e("scrape", 1); k = 0
    while s0 + k * np.pi / 13 < s1 - 0.1:
        nom = "grattoir_plastique.wav" if k % 2 else "grattoir.wav"
        x = bande(rec(nom), 900, 9000); a = attaque(x)
        poser(fx, x, s0 + k * np.pi / 13, a, a + 0.22, -21 if k % 2 else -19, fi=0.01, fo=0.06); k += 1
    choc(fx, "portiere.wav", e("door"), -14, 0.8)
    choc(fx, "contact.wav", e("door") + 0.25, -17, 1.2)
    # sa voiture qui roule, quand la caméra le suit : le même ralenti, plus haut et plus clair
    rou = bande(plein(rec("moteur_ralenti.wav")[int(9 * SR):]), 60, 2500); rou /= rms(rou)
    amb += rou * (db(-29) * suit)[:, None]
    # ---- un souffle à chaque grand mouvement de caméra
    for t0, nom, gdb in [(e("scrape") - 0.55, "whoosh_leger.wav", -22), (e("who") - 0.35, "whoosh_leger.wav", -21), (e("first") + 0.15, "whoosh_leger.wav", -21),
                         (e("now") - 0.1, "whoosh.wav", -18), (e("q") - 0.75, "whoosh.wav", -20)]:
        choc(fx, nom, t0, gdb)
    # ---- l'horloge qui file pendant tes 10 minutes
    c0, c1 = e("clock"), e("clock", 1)
    hr = st(bande(rec("horloge_rapide.wav"), 300, 8000)); n = int((c1 - c0 + 0.3) * SR)
    hr = boucle(hr, 0.1, len(hr) / SR - 0.1, n); hr /= rms(hr)
    env = ss(c0 - 0.05, c0 + 0.2, T) * (1 - ss(c1, c1 + 0.3, T))
    pist = np.zeros((N, 2)); i0 = int(c0 * SR); pist[i0:i0 + n] = hr[:N - i0]
    fx += pist * (db(-30) * env)[:, None]
    # ---- la glace sur les pièces gelées
    for kk, gdb in (("gearbox", -24), ("tires", -24), ("bearings", -23), ("frozen", -19)):
        choc(fx, "glacon.wav", e(kk) + 0.05, gdb, 0.7, lo=1500)
    # ---- le carburant qui coule sur « cup »
    x = rec("versement.wav"); poser(fx, x, e("cup") - 0.15, 3.0, 4.6, -22, fi=0.1, fo=0.35)
    # ---- le verdict
    choc(fx, "confirmation.wav", e("right") + 0.02, -19)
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
