#!/usr/bin/env python3
"""Contrôle d'attention (R26, h 25/11) : à chaque instant du Reel, quelque chose d'utile à entendre ou à voir.

  python3 tools/attention.py film.mp4                 # vidéo avec son
  python3 tools/attention.py muet.mp4 --son mix.wav   # avant export (tools/export.sh l'appelle ainsi)

Mesures sur la bande « téléphone » (passe-haut 300 Hz : ce que rend un haut-parleur de téléphone ; un grondement
grave seul n'y compte pas), par fenêtres de 0,1 s, comparées aux passages forts (90e centile = la voix).
Bloquant (code de sortie 1), hors des 3 dernières secondes (la fin peut respirer) :
- PASSAGE CALME : plus de 1,2 s à 15 dB ou plus sous les passages forts = ni voix ni son net. Une ambiance
  discrète ne suffit pas, une caméra qui glisse non plus (cas mesuré ci-dessous).
- TROU DE SON : plus de 1,0 s à 30 dB ou plus sous les passages forts.
- IMAGE FIGÉE : plus de 1,0 s où rien ne bouge (différence moyenne entre images < 0,15 sur 0-255, gris 90×160).
Avertissement : passage calme dans les 3 dernières secondes, image figée de 0,5 à 1,0 s.
Une pause voulue se défend dans CONTROLE.md (ligne R26) et s'exporte avec ATTENTION_OK="raison" (tools/export.sh).

Pourquoi : « 20 ou 30 » (en_ep103, 25/11), version publiée : pause du pari 7,4-10,0 s avec une ambiance à
−32/−37 dB au téléphone (≈ 20 dB sous la voix) et des voitures qui roulent ; la rétention Instagram a perdu
13 points (53 % → 40 %) pendant ces 2,6 s, puis est restée plate jusqu'à 21 s. h 25/11 13:07 : « il faut toujours
quelque chose de pertinent à entendre ou voir sinon le consommateur passe au suivant ».
Étalonnage (exports publiés) : 20 ou 30 → bloque 7,4-10,0 s ; buée, compteur, rétro dégivrage v1, passager v4 →
0 bloquant. Leur pause « devine » est un 3-2-1 : un bip et un chiffre chaque seconde, blancs de 0,6-0,9 s entre
deux (d'où TROU_MAX = 1,0 s) ; la fin calme du passager (27,8-30,6 s) reste un avertissement.
Ce contrôle mesure l'absence ; il ne dit pas si ce qu'on entend ou voit est pertinent (ça reste au relecteur).
Dépendances : ffmpeg, numpy.
"""
import argparse, json, subprocess, sys
import numpy as np

SR = 16000
FEN = 0.1          # s
ECART_DB = 30.0    # sous le 90e centile = trou
TROU_MAX = 1.0     # s (le 3-2-1 du rétro et du passager laisse des blancs de 0,6-0,9 s entre les bips)
CALME_DB = 15.0    # sous le 90e centile = ni voix ni son net
CALME_MAX = 1.2    # s
FIN_LIBRE = 3.0    # s
FIGE_MAX = 1.0     # s
FIGE_AVERT = 0.5   # s
SEUIL_MVT = 0.15


def bande_telephone(src):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", src, "-vn", "-ac", "1", "-ar", str(SR),
                                   "-af", "highpass=f=300,highpass=f=300", "-f", "f32le", "-"])
    return np.frombuffer(raw, np.float32)


def niveaux(x):
    n = int(SR * FEN)
    k = len(x) // n
    if k == 0:
        return None, None
    rms = np.sqrt(np.mean(x[:k * n].reshape(k, n) ** 2, axis=1) + 1e-12)
    db = 20 * np.log10(rms)
    return db, float(np.percentile(db, 90))


def plages_sous(db, seuil, duree_min):
    out, debut = [], None
    for i, b in enumerate(list(db < seuil) + [False]):
        if b and debut is None:
            debut = i
        elif not b and debut is not None:
            if (i - debut) * FEN > duree_min:
                out.append((debut * FEN, i * FEN, float(np.mean(db[debut:i]))))
            debut = None
    return out


def figes(video):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                            "stream=r_frame_rate", "-of", "json", video]))["streams"][0]
    a, b = j["r_frame_rate"].split("/"); fps = int(a) / int(b)
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", video, "-vf", "scale=90:160,format=gray",
                                   "-f", "rawvideo", "-"])
    g = np.frombuffer(raw, np.uint8).reshape(-1, 160, 90).astype(np.float32)
    d = np.abs(np.diff(g, axis=0)).mean(axis=(1, 2))
    duree = len(g) / fps
    plages, run = [], 0
    for i, v in enumerate(list(d) + [1e9]):
        if v < SEUIL_MVT:
            run += 1
        else:
            if run / fps > FIGE_AVERT:
                plages.append(((i - run) / fps, i / fps))
            run = 0
    return plages, duree


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--son", help="piste son séparée (sinon le son de la vidéo)")
    a = ap.parse_args()

    bloquants = []
    print(f"== attention : {a.video}" + (f" + {a.son}" if a.son else ""))
    plages, duree = figes(a.video)
    fin = duree - FIN_LIBRE
    db, ref = niveaux(bande_telephone(a.son or a.video))
    if ref is None:
        bloquants.append("aucun son")
    else:
        print(f"  bande téléphone (> 300 Hz) : passages forts {ref:.1f} dB ; calme = sous {ref - CALME_DB:.1f} dB ;"
              f" trou = sous {ref - ECART_DB:.1f} dB")
        for t0, t1, m in plages_sous(db, ref - CALME_DB, CALME_MAX):
            txt = f"PASSAGE CALME {t0:.1f}-{t1:.1f} s ({t1 - t0:.1f} s, {m:.1f} dB au téléphone : ni voix ni son net)"
            (bloquants.append(txt) if t0 < fin else print("  avertissement (fin) : " + txt))
        for t0, t1, m in plages_sous(db, ref - ECART_DB, TROU_MAX):
            txt = f"TROU DE SON {t0:.1f}-{t1:.1f} s ({t1 - t0:.1f} s, {m:.1f} dB au téléphone)"
            (bloquants.append(txt) if t0 < fin else print("  avertissement (fin) : " + txt))

    for t0, t1 in plages:
        if t0 >= fin:
            continue
        if t1 - t0 > FIGE_MAX:
            bloquants.append(f"IMAGE FIGÉE {t0:.2f}-{t1:.2f} s ({t1 - t0:.2f} s)")
        else:
            print(f"  avertissement : image figée {t0:.2f}-{t1:.2f} s ({t1 - t0:.2f} s)")

    for b in bloquants:
        print("  BLOQUANT : " + b)
    print(f"== {len(bloquants)} bloquant(s)" + ("" if bloquants else " : quelque chose à entendre et à voir partout"))
    sys.exit(1 if bloquants else 0)


if __name__ == "__main__":
    main()
