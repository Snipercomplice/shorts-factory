#!/usr/bin/env python3
"""Bande-son du Reel « le bouchon du réservoir » (essais/bouchon_reservoir/film.html, en_ep115_gascap).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (Mixkit Sound Effects Free License, sans crédit),
pris par tools/sons_mixkit.py dans /mnt/project-files/son/en_ep115_gascap/, provenance dans episodes/en_ep115_gascap/sons.json.
Ici on ne fait que couper, filtrer, boucler, poser et mixer. Partition lue dans timeline.json :
la pluie sur la vitre et la rue dans les bouchons (dedans), le carillon du voyant ; la station la nuit : la pluie sur l'auvent ;
le bouchon tourné vite (froissement, pas de clic), la trappe ; en coupe, la pluie étouffée, le test (une note sourde), la vapeur
qui file (souffle), l'alerte ; le clic du bouchon ; les trajets qui passent (la route sous la pluie, le démarrage) ; le dernier clic,
la trappe, le moteur, la route.
  python3 essais/bouchon_reservoir/voix/montage.py D && python3 essais/bouchon_reservoir/son.py essais/bouchon_reservoir/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep115_gascap"
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y


def rec(nom, mono=False): return lire(f"{SON}/{nom}", mono=mono)


def attaque(x, seuil=0.15):
    m = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    return int(np.argmax(m > seuil * m.max())) / SR


def choc(piste, nom, t, gain, dur=None, lo=None, hi=None):
    x = rec(nom); a = attaque(x)
    if lo or hi: x = bande(x, lo, hi)
    poser(piste, x, t - 0.005, a, a + dur if dur else None, gain, fi=0.001, fo=0.08)


def nappe(nom, debut, lo=None, hi=None):
    x = st(rec(nom)); x = x[int(debut * SR):]
    x = boucle(x, 0.2, len(x) / SR - 0.2, N) if len(x) < N + int(0.5 * SR) else x[:N]
    if lo or hi: x = bande(x, lo, hi)
    return x / rms(x)


def fen(a, b, f=0.04): return ss(a - f, a + f, T) * (1 - ss(b - f, b + f, T))


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    dedans = fen(0, e("station")) + fen(e("dash2"), e("final"))                 # dans la voiture, le matin
    station = fen(e("station"), e("section")) + fen(e("tight"), e("dash2")) + fen(e("final"), e("road"))
    coupe = fen(e("section"), e("tight"))
    route = fen(e("days"), e("final")) + fen(e("road"), DUR + 1)
    # ---- dedans : la pluie sur la vitre, la rue étouffée
    amb += nappe("pluie_vitre_interieur.wav", 2, 60, 6000) * (db(-26) * dedans)[:, None]
    amb += nappe("ville_trafic.wav", 5, 60, 1200) * (db(-32) * (dedans + route))[:, None]
    # ---- la station : la pluie sur l'auvent, la pluie au loin
    amb += nappe("pluie_auvent.wav", 10, 80, 9000) * (db(-25) * station)[:, None]
    amb += nappe("pluie_longue.wav", 30, 200, 7000) * (db(-31) * (station + 0.6 * coupe))[:, None]
    # ---- en coupe : la pluie étouffée, comme de l'intérieur de la caisse
    amb += nappe("pluie_auvent.wav", 40, 60, 700) * (db(-27) * coupe)[:, None]
    # ---- les trajets qui passent : la route sous la pluie
    amb += nappe("route_pluie.wav", 5, 40, 4000) * (db(-27) * route)[:, None]
    # ---- le voyant : un carillon doux
    choc(fx, "ping_metal.wav", e("iconOn"), -17, 0.9, lo=300, hi=5000)
    # ---- à la pompe : le bouchon tourné vite (froissement de plastique, sans clic), la trappe claquée
    choc(fx, "cles.wav", e("spun") - 0.05, -22, 0.6, lo=800, hi=6000)
    choc(fx, "portiere_douce.wav", e("flap"), -12, 0.5, lo=400)
    # ---- en coupe : le test (note sourde), la vapeur qui file (souffle), l'alerte
    choc(fx, "ping_metal.wav", e("pulse"), -24, 1.0, hi=900)
    poser(fx, rec("spray_air.wav"), e("leak"), 0.05, 1.5, -24, fi=0.2, fo=0.4)
    poser(fx, rec("spray_air.wav"), e("leak") + 0.7, 0.05, 1.5, -26, fi=0.2, fo=0.4)
    choc(fx, "ping_metal.wav", e("warn"), -19, 0.8, lo=300, hi=5000)
    # ---- le clic du bouchon (deux fois)
    choc(fx, "cliquet.wav", e("clic1") - 0.02, -8, 0.4)
    choc(fx, "cliquet.wav", e("clic2") - 0.02, -8, 0.4)
    # ---- les trajets : le démarrage au premier, la route ; puis on repart à la fin
    choc(fx, "demarrage_contact.wav", e("days") + 0.1, -18, 1.6)
    choc(fx, "portiere_douce.wav", e("road") - 0.3, -16, 0.5, lo=400)
    choc(fx, "demarrage.wav", e("road") + 0.3, -16, 2.0)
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
