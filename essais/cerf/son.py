#!/usr/bin/env python3
"""Bande-son du Reel « le cerf : freine, ne l'évite pas » (essais/cerf/film.html, en_ep142_deerswerve).
Règles : aucun son de synthèse, Mixkit seulement (provenance episodes/en_ep142_deerswerve/sons.json) ; recherche du 8/12 :
un événement visible = un son à l'image près, le son annonce l'image (craquements avant le cerf), le silence comme coup
(musique coupée sur « Don't », quasi-silence à l'arrêt), pas de souffle automatique sur les coupes.
  python3 essais/cerf/voix/montage.py D && node tools/rendu_html.mjs … --timeline essais/cerf/timeline.json && python3 essais/cerf/son.py <sortie.wav>"""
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
DUR = EV["end"][0] + 0.6; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep142_deerswerve"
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
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2)); mus = np.zeros((N, 2))
    dedans = lambda a, b: ss(a - 0.05, a + 0.1, T) * (1 - ss(b - 0.1, b + 0.05, T))
    C = EV["cut"]; dont = mot("don't"); click = EV["click"][0]
    # bruit de route (on roule) : plans 1-2 et 4 (vu de dehors, plus fort), puis rien à l'arrêt ; un peu dans le plan 7
    amb += nappe("vent_route.wav", 60, 900, -30, dedans(0, C[1]) + 0.6 * dedans(C[6] if len(C) > 6 else click, DUR + 1))
    # forêt la nuit : vent dans les arbres, chouette lointaine, au plan 5 (arrêt) et après
    amb += nappe("vent_foret.wav", 120, 6000, -33, 0.5 * dedans(0, C[1]) + dedans(C[3], DUR + 1))
    amb += nappe("chouette.wav", 300, 5000, -38, dedans(C[3] + 0.6, C[4]) + 0.6 * dedans(click + 0.6, DUR + 1), skip=4)
    # bruine de novembre (visible dans les phares) : à chaque plan où on la voit, plus présente dehors (plan 4)
    amb += nappe("pluie.wav", 400, 9000, -34, dedans(0, C[1]) + 1.4 * dedans(C[2], C[3]) + dedans(C[3], C[4]) + dedans(C[5], DUR + 1), skip=2)
    # musique sombre : jusqu'à « Don't », coupée net ; revient sur novembre ; coupée au déclic des pleins phares
    m = bande(plein(rec("musique.mp3")[int(8 * SR):]), 40, 12000); m /= rms(m)
    env = (1 - ss(dont - 0.03, dont, T)) + 0.9 * ss(C[4], C[4] + 0.6, T) * (1 - ss(click - 0.03, click, T))
    mus += m * (db(-31 - 6) * env)[:, None]
    # gestes et événements, à l'image près
    choc(fx, "branche.wav", EV["crack1"][0], -20, 0.6)                       # le craquement annonce le cerf
    choc(fx, "sabots.wav", EV["land"][0], -20, 0.55)                         # il atterrit sur l'asphalte mouillé
    choc(fx, "battement.wav", C[0] + 0.02, -18, 0.7)                         # les mains : le cœur
    choc(fx, "battement.wav", mot("swerve") + 0.05, -17, 0.7)
    choc(fx, "impact_sourd.wav", dont, -18, 1.2)                             # « Don't. » : coup sourd, musique coupée
    choc(fx, "klaxon.wav", mot("lane") - 0.45, -21, 1.0)                     # le camion d'en face
    choc(fx, "rembobinage.wav", mot("or") - 0.4, -24, 0.45)                  # on rembobine
    choc(fx, "choc_bois.wav", mot("tree") + 0.25, -15)                       # l'arbre
    choc(fx, "verre.wav", mot("tree") + 0.27, -22, 0.8)
    choc(fx, "voiture_passe.wav", C[2] - 0.1, -22, EV["stop"][0] - C[2] + 0.2, lo=60, hi=4000)   # la voiture qui arrive et freine
    choc(fx, "impact_sourd.wav", EV["stop"][0], -26, 0.6, lo=40, hi=400)     # elle s'arrête, l'avant plonge
    choc(fx, "branche.wav", EV["crack2"][0], -19, 0.6)                       # « Another one is close » : à droite, dans le noir
    choc(fx, "commande.wav", click, -16, 0.3)                                # les pleins phares
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx, amb_db=-5, fx_db=-1)
    mus *= 1  # la musique reste basse, sous la voix
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = amb + fx + mus + voixm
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
