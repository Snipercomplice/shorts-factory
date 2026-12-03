#!/usr/bin/env python3
"""Bande-son du Reel « les phares d'en face qui aveuglent » (essais/phares_en_face/film.html), en enregistrements Mixkit
(licence Mixkit Sound Effects Free License, sans crédit ; provenance dans episodes/en_ep111_glare/sons.json ; fichiers hors
dépôt dans /mnt/project-files/son/en_ep111_glare/, repris par `python3 tools/sons_mixkit.py prendre episodes/en_ep111_glare
1621:roulement 1538:passage 718:klaxon 2582:clac 786:tension`). Aucun son de synthèse (h 3/12 18:54 sur le pot :
« Les bruitages sont horribles »). Partition lue dans timeline.json : roulement continu (étouffé comme dans l'habitacle),
nappe de tension qui monte quand je fixe ses phares et culmine sur « gone », clac de la manette aller et retour, klaxon
quand il dérive vers nous, passage de la voiture au croisement, puis le roulement seul.
  node tools/rendu_html.mjs essais/phares_en_face/film.html /tmp/x.mp4 --timeline essais/phares_en_face/timeline.json --frames 0 --out /tmp/f
  ffmpeg -i essais/phares_en_face/voix/prise_B.mp3 -ac 1 -ar 48000 essais/phares_en_face/voix/voix_montee.wav
  python3 essais/phares_en_face/son.py essais/phares_en_face/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
st = lambda y: np.stack([y, y], 1)


SON = "/mnt/project-files/son/en_ep111_glare"
son = lambda n: lire(f"{SON}/{n}.wav")


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    tp, t_gone, t_der, t_edge = e("pass"), e("gone"), e("derive"), e("edge")
    t_on, t_off = EV["clac"][0], EV["clac"][1]
    # ---- roulement continu, étouffé (on est dedans) ; il s'efface un peu sous le voile, revient après le croisement
    r = son("roulement"); r = bande(r[int(0.3 * SR):int(9.4 * SR)], None, 2200)
    rl = boucle(r, 0, len(r) / SR, N, xf=0.4)
    amb += rl / rms(rl) * courbe([(0, -31), (t_gone - 0.5, -31), (t_gone, -35), (t_off, -35), (t_off + 0.6, -31), (DUR, -31)], T)[:, None]
    # ---- tension : la nappe culmine sur « gone » (pic du fichier à 3,86 s), s'éteint quand le regard quitte les phares
    poser(amb, son("tension") * courbe([(0, 1), (t_off - 1.0 - (t_gone - 3.86), 1), (t_edge + 0.2 - (t_gone - 3.86), 0.001)], np.arange(len(son("tension"))) / SR)[:, None], t_gone - 3.86, 0, None, -20, fi=0.3, fo=0.4)
    # ---- la manette des phares, le klaxon, le passage
    poser(fx, son("clac"), t_on - 0.01, 0, 0.25, -6, fi=0.0005, fo=0.05); poser(fx, son("clac"), t_off - 0.01, 0, 0.25, -6, fi=0.0005, fo=0.05)
    kl = son("klaxon"); kl[:, 1] *= 0.6; poser(fx, kl, t_der + 0.45, 0, None, -15, fi=0.005, fo=0.08)
    pa = son("passage").copy(); pa[:, 1] *= 0.45; poser(fx, pa, tp - 1.22, 0, None, -3, fi=0.3, fo=0.5)
    # ---- voix
    fv = f"{H}/voix/voix_montee.wav"; vx = lire(fv, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx, amb_db=-6, fx_db=-2)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    parle = np.abs(np.convolve(vx, np.ones(2400) / 2400, 'same')) > 0.004
    print(f"fond sous la voix (rms, pendant qu'elle parle) : {20 * np.log10(rms((amb + fx)[parle]) / rms(voixm[parle])):+.1f} dB")
    mix = amb + fx + voixm
    mix[-int(0.25 * SR):] *= np.linspace(1, 0, int(0.25 * SR))[:, None]
    mix = mix / np.abs(mix).max() * db(-1.5)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    lufs = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    gain = -14 - lufs
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={gain}dB,aresample=192000,alimiter=limit=0.70:attack=0.5:release=40:level=disabled,aresample=48000", sortie], check=True)
    os.remove(tmp); print(sortie, f"(gain {gain:+.1f} dB)")


if __name__ == "__main__":
    main()
