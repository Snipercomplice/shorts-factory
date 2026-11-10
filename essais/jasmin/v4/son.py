#!/usr/bin/env python3
"""Bande son des preuves jasmin V4 (sans voix) : musique Mixkit « Opalescent » et grillons de nuit Mixkit n° 1787.
Aucun son généré. La musique est prise de façon que sa note forte (14,8 s dans le morceau) tombe une image après la
coupe qui révèle la fleur. Niveau : gain fixe mesuré vers −14 LUFS, crête vraie ≤ −1,5 dB.

  python3 essais/jasmin/v4/son.py MUSIQUE.mp3 GRILLONS.wav SORTIE.wav [--version nuit|plante]

  nuit   (défaut) : essais/jasmin/v4/nuit.json   (9,2 s, coupes à 1,3, 3,07 et 5,2 s) : grillons du début à la fin, 7 à 18 dB
                    sous la musique (ils sont tout entiers entre 4 et 8 kHz : un haut-parleur de téléphone les favorise)
  plante          : essais/jasmin/v4/preuve.json (9,4 s, coupe à 5,6 s) : grillons sous la lune seulement
  fichiers : build/jasmin/musique/593.mp3, build/jasmin/sourcing/son/audio/mixkit_sfx_1787.wav"""
import argparse, subprocess
import numpy as np

SR = 48000
VERSIONS = {
    # durée, départ dans le morceau, automation musique [(temps, dB)], automation grillons [(temps, dB)]
    'nuit': (9.2, 9.6,
             [(0, -40), (0.03, -8), (0.3, -5), (1.3, -4), (3.07, -2), (5.0, 0), (7.6, -0.5), (8.4, -6), (9.0, -24), (9.2, -60)],
             [(0, -30), (0.25, -6), (2.4, -1), (8.5, -1), (9.2, -45)]),
    'plante': (9.4, 9.2,
               [(0, -60), (0.35, -5), (2.4, -4), (4.4, -2), (5.4, 0), (8.2, -0.5), (8.7, -2), (9.4, -45)],
               [(0, -70), (2.4, -70), (4.2, -4), (5.52, -4), (5.7, -70), (9.4, -70)]),
}
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('musique')
ap.add_argument('grillons')
ap.add_argument('sortie')
ap.add_argument('--version', choices=sorted(VERSIONS), default='nuit')
a = ap.parse_args()
DUR, DEPART_MUSIQUE, PTS_MUSIQUE, PTS_GRILLONS = VERSIONS[a.version]


def charge(f, ss=0.0, t=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', f, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)


def courbe(points, n):
    """Automation en dB : [(temps, dB), ...] interpolée, rendue en gain linéaire."""
    t = np.arange(n) / SR
    return (10 ** (np.interp(t, [x for x, _ in points], [y for _, y in points]) / 20))[:, None]


N = int(DUR * SR)
m = charge(a.musique, DEPART_MUSIQUE, DUR + 0.5)[:N] * courbe(PTS_MUSIQUE, N)
g = charge(a.grillons, 2.0, DUR)[:N]
g = np.pad(g, ((0, max(0, N - len(g))), (0, 0))) * courbe(PTS_GRILLONS, N)
mix = np.clip(m + g, -1, 1)
brut = a.sortie.replace('.wav', '_brut.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', brut], input=mix.astype(np.float32).tobytes(), check=True)


def mesure(f):
    """Niveau intégré (LUFS) et crête vraie (dBTP) lus dans le résumé ebur128."""
    e = subprocess.run(['ffmpeg', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    e = e[e.rindex('Summary:'):]
    val = lambda cle: float(e.split(cle)[1].split()[0])
    return val('I:'), val('Peak:')


# gain fixe mesuré (une pièce de 10 s est trop courte pour la normalisation dynamique), puis limiteur à −2 dB si la crête
# dépasse : l'encodage AAC remonte la crête vraie de quelques dixièmes, la marge la garde sous −1,5 dB dans le MP4
i0, p0 = mesure(brut)
gain = -14.0 - i0
filtre = 'volume=%.2fdB' % gain + (',alimiter=limit=%.4f:level=false' % (10 ** (-2.0 / 20)) if p0 + gain > -2.0 else '')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', brut, '-af', filtre, '-ar', str(SR), a.sortie], check=True)
i1, p1 = mesure(a.sortie)
print('%s (%s) | avant : %.1f LUFS, crête %.1f dB | gain %.1f dB | après : %.1f LUFS, crête %.1f dB' % (a.sortie, a.version, i0, p0, gain, i1, p1))
