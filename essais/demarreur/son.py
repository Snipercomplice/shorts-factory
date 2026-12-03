#!/usr/bin/env python3
"""Bande-son du Reel « dix secondes de démarreur » (essais/demarreur/film.html, en_ep112_crankten).
Bruitages Mixkit réels (licence sans crédit ; provenance : episodes/en_ep112_crankten/sons.json ; fichiers :
/mnt/project-files/son/en_ep112_crankten/), depuis l'avis de h du 3/12 sur les sons de synthèse ; aucune musique.
Partition, lue dans timeline.json : vent du petit matin ; le démarreur qui entraîne sans que le moteur parte, ses compressions
qui ralentissent à mesure que la batterie faiblit (crank_bad) ; le clac du solénoïde et la tension qui s'effondre (click), puis
le vide (nothing) ; le retour en arrière (rewind : souffle inversé) ; l'essai court (crank_good), la clé coupée (off) ; pendant
l'attente un tic régulier qui s'accélère ; le nouvel essai (crank_retry), le moteur qui prend (start) et son ralenti.
Nappe très basse sous la voix, accord qui s'ouvre au démarrage.
  node tools/rendu_html.mjs essais/demarreur/film.html muet.mp4 --timeline essais/demarreur/timeline.json
  python3 essais/demarreur/voix/montage.py A && python3 essais/demarreur/son.py essais/demarreur/mix.wav"""
import sys, os, json, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EVD = {e["name"]: e for e in TL["events"]}
e = lambda k: float(EVD[k]["t"]); fin_ = lambda k: float(EVD[k]["end"])
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
st = lambda y: np.stack([y, y], 1)


SONS = "/mnt/project-files/son/en_ep112_crankten"     # Mixkit (provenance : episodes/en_ep112_crankten/sons.json)


def mk(nom): return lire(f"{SONS}/{nom}.wav")


def chaine_demarreur(piste, x, t0, t1, v0, v1, gain, a=0.12, b=2.55):
    """Le démarreur qui tourne sans partir (Mixkit 1540 « Failed car ignition », 0,12-2,55 s), enchaîné en fondus croisés
    du début à la fin voulus ; la vitesse de lecture glisse de v0 à v1 (plus lent = plus grave = batterie qui faiblit)."""
    t, k = t0, 0
    while t < t1 - 0.05:
        v = v0 + (v1 - v0) * (t - t0) / max(0.01, t1 - t0); long_ = (b - a) / v
        fin = min(long_, t1 - t + 0.04)
        poser(piste, x, t, a, a + fin * v, gain, fi=0.06 if k else 0.01, fo=0.06 if t + fin < t1 - 0.05 else 0.03, vitesse=v)
        t += fin - 0.06; k += 1


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    t_click, t_rew, t_rew1, t_start = e("click"), e("rewind"), fin_("rewind"), e("start")
    echec, demarre, cles, tic, vent, souffle = mk("echec_demarrage"), mk("demarrage"), mk("cles"), mk("tic"), mk("vent_hiver"), mk("souffle")
    # ---- le petit matin : vent d'hiver (Mixkit 1175) ; creux après l'échec, rien pendant le retour en arrière
    creux = 1 - 0.7 * ss(t_click + 0.1, t_click + 0.4, T) * (1 - ss(t_rew - 0.1, t_rew + 0.2, T))
    amb += boucle(vent, 0.5, 12.5, N, 0.5) * (db(-27) * creux)[:, None]
    # ---- l'échec : le démarreur tourne de plus en plus lentement, puis la clé lâchée (trousseau qui tinte), le vide
    chaine_demarreur(fx, echec, 0.0, t_click, 1.0, 0.8, -13)
    poser(fx, cles, t_click - 0.02, 0.1, 1.0, -12, fi=0.01, fo=0.2)
    # ---- retour en arrière : souffle inversé (Mixkit 1471)
    poser(fx, souffle[::-1].copy(), t_rew - 0.25, 0, None, -3, fi=0.02, fo=0.1)
    # ---- l'essai court, la clé coupée
    chaine_demarreur(fx, echec, e("crank_good"), e("off"), 1.0, 0.97, -14)
    poser(fx, cles, e("off") - 0.02, 0.1, 0.9, -14, fi=0.01, fo=0.2)
    # ---- l'attente : un tic d'horloge (Mixkit 1061) qui s'accélère, les 30 s passent vite
    tk, k = e("wait") + 0.12, 0
    while tk < fin_("wait") - 0.2:
        poser(fx, tic, tk - 0.1, 0.05, 0.6, 6 + min(k, 8) * 0.4, fi=0.003, fo=0.05); k += 1; tk += max(0.12, 0.3 * 0.86 ** k)
    # ---- le nouvel essai : Mixkit 1535 « Car ignition » (démarreur puis le moteur prend vers 1,1 s, puis le ralenti)
    PRISE = 1.1
    a0 = PRISE - (t_start - e("crank_retry"))
    poser(fx, demarre, e("crank_retry"), a0, PRISE + 0.75, -6, fi=0.02, fo=0.12)                 # le démarreur, le moteur qui prend
    poser(amb, demarre, t_start + 0.63, PRISE + 0.63, None, -17, fi=0.12, fo=0.6)                # puis le ralenti, sous la voix
    musq = np.zeros((N, 2))
    # ---- voix
    fv = f"{H}/voix/voix_montee.wav"
    if os.path.exists(fv): vx = lire(fv, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    else: vx = np.zeros(N); print("ATTENTION : pas de voix (voix/voix_montee.wav absent), mix sans voix", file=sys.stderr)
    ducking(amb, fx, vx, amb_db=-8, fx_db=-7)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01] if vx.any() else np.ones(1)) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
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
