#!/usr/bin/env python3
"""Bande son du film jasmin V5 (19,2 s) : voix Kore (trois phrases), musique Mixkit « Opalescent », grillons Mixkit n° 1787.
La musique part à 10,96 s dans le morceau : sa note la plus forte (15,46 s) tombe sur l'éclosion (coupe à 4,47 s) et
chaque coupe se pose une image avant une note. La musique s'efface de 8 dB sous la voix. Grillons 8 dB plus bas qu'en
V4 (un haut-parleur de téléphone les favorise). Niveau : gain fixe mesuré vers −14 LUFS, crête vraie ≤ −1,5 dB.

  python3 essais/jasmin/v5/son.py MUSIQUE.mp3 GRILLONS.wav DOSSIER_VOIX SORTIE.wav
  fichiers : build/jasmin/musique/593.mp3, build/jasmin/sourcing/son/audio/mixkit_sfx_1787.wav, build/jasmin/v5/voix"""
import subprocess, sys, os
import numpy as np

SR, DUR, DEPART = 48000, 19.2, 10.96
VOIX = [(1, 1.40), (2, 4.69), (3, 10.49)]        # (phrase, instant où le fichier commence) : parole à 1,65, 5,0 et 10,7 s
MUSIQUE = [(0, -40), (0.04, 2), (1.45, 2), (1.75, -11), (4.2, -11), (4.42, 0), (4.95, -2), (5.15, -11), (8.4, -11),
           (9.0, -4), (10.55, -5), (10.75, -11), (14.6, -11), (15.1, -1), (18.4, -1), (19.2, -60)]
GRILLONS = [(0, -40), (0.3, -12), (18.4, -12), (19.2, -50)]
GAIN_VOIX = 3.0
musique, grillons, dvoix, sortie = sys.argv[1:5]


def charge(f, ss=0.0, t=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', f, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)


def courbe(points, n):
    t = np.arange(n) / SR
    return (10 ** (np.interp(t, [x for x, _ in points], [y for _, y in points]) / 20))[:, None]


N = int(DUR * SR)
m = charge(musique, DEPART, DUR + 0.5)[:N] * courbe(MUSIQUE, N)
g = charge(grillons, 2.0, DUR)[:N]
g = np.pad(g, ((0, max(0, N - len(g))), (0, 0))) * courbe(GRILLONS, N)
v = np.zeros((N, 2))
for k, t0 in VOIX:
    x = charge(os.path.join(dvoix, 'phrase%d.wav' % k))
    i = int(t0 * SR); x = x[:N - i]
    v[i:i + len(x)] += x * 10 ** (GAIN_VOIX / 20)
mix = np.clip(m + g + v, -1, 1)
brut = sortie.replace('.wav', '_brut.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', brut], input=mix.astype(np.float32).tobytes(), check=True)


def mesure(f):
    e = subprocess.run(['ffmpeg', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    e = e[e.rindex('Summary:'):]
    val = lambda cle: float(e.split(cle)[1].split()[0])
    return val('I:'), val('Peak:')


i0, p0 = mesure(brut)
gain = -14.0 - i0
filtre = 'volume=%.2fdB' % gain + (',alimiter=limit=%.4f:level=false' % (10 ** (-2.0 / 20)) if p0 + gain > -2.0 else '')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', brut, '-af', filtre, '-ar', str(SR), sortie], check=True)
i1, p1 = mesure(sortie)
print('%s | avant : %.1f LUFS, crête %.1f dB | gain %.1f dB | après : %.1f LUFS, crête %.1f dB' % (sortie, i0, p0, gain, i1, p1))
