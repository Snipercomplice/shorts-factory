#!/usr/bin/env python3
"""Bande-son du Reel « le verglas qui fait taire les pneus » (essais/verglas_silence/film.html, en_ep117_blackicequiet).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (Mixkit Sound Effects Free License, sans crédit),
pris par tools/sons_mixkit.py dans /mnt/project-files/son/en_ep117_blackicequiet/, provenance dans episodes/en_ep117_blackicequiet/sons.json.
Le son porte le sujet (Highway Code, règle 231 : « When travelling on ice, tyres make virtually no noise ») :
le chuintement des pneus sur le mouillé tout le début, coupé net au mot « nothing » ; ensuite seulement le moteur, un vent grave
et le cœur ; les voitures d'en face passent avec leur souffle (après le silence, sans chuintement).
  python3 essais/verglas_silence/voix/montage.py A && python3 essais/verglas_silence/son.py essais/verglas_silence/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep117_blackicequiet"
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y


def rec(nom, mono=False): return lire(f"{SON}/{nom}", mono=mono)


def nappe(nom, debut, lo=None, hi=None):
    x = st(rec(nom)); x = x[int(debut * SR):]
    x = boucle(x, 0.2, len(x) / SR - 0.2, N) if len(x) < N + int(0.5 * SR) else x[:N]
    if lo or hi: x = bande(x, lo, hi)
    return x / rms(x)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    hush = e("hush"); mouille = 1 - ss(hush - 0.02, hush + 0.05, T); glace = 1 - mouille
    remis = ss(e("recover"), e("brake") + 0.8, T)
    # ---- les pneus sur le mouillé : le chuintement (aigus) et le grondement de roulement (graves), coupés net au silence
    amb += nappe("route_pluie.wav", 6, 900, 9000) * (db(-22) * mouille)[:, None]
    amb += nappe("route_pluie.wav", 6, 40, 300) * (db(-27) * mouille)[:, None]
    # ---- le moteur, tout le film (un peu plus présent dans le silence, puis plus bas pied levé)
    amb += nappe("moteur_quad.wav", 3, 35, 220) * (db(-31) * (1 + 0.5 * glace) * (1 - 0.35 * remis))[:, None]
    # ---- un vent grave, qui monte dans le silence
    amb += nappe("vent_grave.wav", 2, 40, 900) * (db(-33) * (1 + 1.4 * glace))[:, None]
    # ---- le vent d'hiver dehors : il prend la place du chuintement dans le silence, et monte sur la dernière phrase
    fin = ss(e("when"), e("end"), T)
    amb += nappe("vent_hiver.wav", 0, 300, 5000) * (db(-34) * glace * (1 + 1.2 * fin))[:, None]
    # ---- le cœur, du silence jusqu'au pied levé
    coeur = nappe("coeur_lent.wav", 2, 30, 1200) * (db(-20) * glace * (1 - 0.7 * remis + 0.6 * ss(e("when"), e("iceEnd"), T)))[:, None]
    fx += coeur
    # ---- les voitures d'en face : le passage (pic de l'enregistrement à 9,6 s) aligné sur le croisement
    vp = st(rec("voiture_passe.wav"))
    for k, tp in enumerate(EV.get("pass", [])):
        sur_glace = tp > hush
        x = bande(vp, 60, 700) if sur_glace else bande(vp, 80, 9000)
        poser(fx, x, tp - 3.6, 6.0, 11.0, -16 if not sur_glace else -19, fi=0.4, fo=0.4)
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx, amb_db=-4, fx_db=-2)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = amb + fx + voixm
    mix[:int(0.15 * SR)] *= np.linspace(0, 1, int(0.15 * SR))[:, None]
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
