#!/usr/bin/env python3
"""Bande-son du film jasmin : ambiance de jardin au crépuscule, sans musique ni mélodie.
Piste indépendante de l'image : on ne relance jamais le rendu pour changer le son.

  python3 essais/jasmin/cartoon/ambiance.py sortie.wav [--src /mnt/project-files/son/jasmin/src]
                                           [--musique morceau.mp3 --debut 16.0 --niveau 6]   (musique sous licence, niveau en dB au-dessus de l'ambiance)
  ffmpeg -i film_muet.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest essai.mp4     (écoute : image intacte)
  tools/export.sh film_muet.mp4 sortie.wav Jasmin dossier      (exports par plateforme, après validation du son par h)

Sources (hors dépôt, licence Mixkit Sound Effects Free : commercial, sans crédit ; MANIFEST dans /mnt/project-files/son/jasmin/) :
  1787 grillons d'été, 1789 second chœur de grillons, 2427 brise dans les feuilles, 1237 vent en forêt.
Synthèse maison (bruit filtré, aucune note) : battement d'ailes du papillon, souffle d'éclosion.
Repères du film (17,6 s) : P1 0-2,9 il essaie en vain ; P2 2,9-5,9 le soleil se couche, il s'en va ; P3 5,9-9,0 silence du
crépuscule puis éclosion (6,3-8,6 s) ; P4 9,0-12,1 il revient et boit ; P5 12,1-17,6 il revient, les bouquets s'ouvrent (12,3 / 13,0 / 13,7 s), il monte vers la lune.
Dépendances : numpy, ffmpeg.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 17.6
N = int(SR * DUR)
T = np.arange(N) / SR
rng = np.random.default_rng(7)


def lire(f):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"])
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def bande(x, lo=None, hi=None, pente=0.25):
    """Filtre par FFT, flancs doux (pente en fraction de la fréquence de coupure)."""
    n = len(x); m = 1 << (n - 1).bit_length()                               # longueur en puissance de 2 : FFT rapide
    X = np.fft.rfft(x, n=m, axis=0); f = np.fft.rfftfreq(m, 1 / SR); g = np.ones_like(f)
    if lo: g *= np.clip((f - lo * (1 - pente)) / (lo * pente), 0, 1) ** 2
    if hi: g *= np.clip((hi * (1 + pente) - f) / (hi * pente), 0, 1) ** 2
    return np.fft.irfft(X * (g[:, None] if x.ndim == 2 else g), n=m, axis=0)[:n]


def ss(a, b, x):
    u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)


def lisse(e, k):
    """Moyenne glissante sur 2k+1 échantillons (somme cumulée : rapide sur de longs signaux)."""
    c = np.cumsum(np.pad(e, (k + 1, k), mode="edge")); return (c[2 * k + 1:] - c[:-2 * k - 1]) / (2 * k + 1)


def courbe(points):
    """Enveloppe lissée passant par des points (t, niveau en dB ; None = silence)."""
    ts = [p[0] for p in points]; v = [10 ** (p[1] / 20) if p[1] is not None else 0 for p in points]
    k = int(SR * 0.15); return lisse(lisse(np.interp(T, ts, v), k), k)


def rms(x): return float(np.sqrt((x ** 2).mean())) or 1e-9


def extrait(x, debut, n=N):
    i = int(debut * SR); y = x[i:i + n]
    return y if len(y) == n else np.vstack([y, np.zeros((n - len(y), 2))])


def poser(mix, x, t0, gain_db):
    i = int(t0 * SR)
    if i < 0: x = x[-i:] * ss(0, 0.6, np.arange(len(x) + i) / SR)[:, None]; i = 0      # source entamée : entrée en fondu
    n = min(len(x), N - i)
    if n > 0: mix[i:i + n] += x[:n] * 10 ** (gain_db / 20)


def ailes(t0, t1, niveau, cadence=15.0, pan=0.0, pan1=None, fin=None):
    """Battement feutré d'un papillon de nuit : petites bouffées de bruit sourd, cadence irrégulière. niveau/fin en dB."""
    n = int((t1 - t0) * SR); out = np.zeros((n, 2)); t = 0.0
    while t < t1 - t0 - 0.05:
        L = int(SR * rng.uniform(0.022, 0.034)); b = rng.standard_normal(L) * np.hanning(L) ** 1.5
        u = t / (t1 - t0); g = 10 ** ((niveau + (0 if fin is None else (fin - niveau) * u) + rng.uniform(-3, 1)) / 20)
        p = pan + (0 if pan1 is None else (pan1 - pan) * u); i = int(t * SR)
        if i + L <= n: out[i:i + L, 0] += b * g * (1 - p) / 2 ** 0.5 * 1.4; out[i:i + L, 1] += b * g * (1 + p) / 2 ** 0.5 * 1.4
        t += 1 / cadence * rng.uniform(0.82, 1.2)
        if rng.random() < 0.06: t += rng.uniform(0.08, 0.2)                   # il reprend son souffle
    out = bande(out, 180, 2600, 0.5)
    e = np.minimum(ss(0, 0.18, np.arange(n) / SR), 1 - ss((t1 - t0) - 0.3, t1 - t0, np.arange(n) / SR))
    return out * e[:, None]


def souffle(dur, lo, hi, forme=2.0):
    """Souffle d'air : bruit filtré qui gonfle puis retombe, légèrement différent à gauche et à droite."""
    n = int(dur * SR); x = bande(rng.standard_normal((n, 2)), lo, hi, 0.6); u = np.arange(n) / n
    return x / rms(x) * (np.sin(np.pi * u ** (1 / forme)) ** 2)[:, None]


def main():
    args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and not sys.argv[i - 1].startswith("--")]
    src = sys.argv[sys.argv.index("--src") + 1] if "--src" in sys.argv else "/mnt/project-files/son/jasmin/src"
    sortie = args[0] if args else "ambiance.wav"
    mix = np.zeros((N, 2))

    # 1. l'air du jardin : vent de fond, du début à la fin, plus calme pendant le silence du crépuscule
    vent = bande(extrait(lire(f"{src}/1237.wav"), 2.0), 110, 5000); vent /= rms(vent)
    mix += vent * courbe([(0, -41), (2.9, -40), (5.0, -45), (6.3, -46), (8.0, -42), (17.6, -41)])[:, None]

    # 2. la brise dans les feuilles : une première quand le soleil descend, la grande pendant l'éclosion (plan 3)
    br = bande(lire(f"{src}/2427.wav"), 160, 9000); br /= np.abs(br).max()
    pic = int(np.argmax(lisse((br ** 2).sum(1), SR // 4))) / SR                 # sommet de la rafale dans la source
    poser(mix, br, 4.3 - pic, -25)
    poser(mix, br, 7.7 - pic, -20)

    # 3. les grillons : absents de jour, ils s'éveillent quand la lune monte, se taisent un instant avant l'éclosion
    g1 = bande(extrait(lire(f"{src}/1787.wav"), 14.0), 2500, 12000); g1 /= rms(g1)
    mix += g1 * courbe([(0, None), (4.3, None), (5.4, -45), (6.6, -46), (9.0, -41), (12.1, -39), (17.6, -37)])[:, None]
    g2 = bande(extrait(lire(f"{src}/1789.wav"), 16.0), 2500, 9000); g2 /= rms(g2)
    mix += g2[:, ::-1] * courbe([(0, None), (11.8, None), (13.4, -43), (17.6, -41)])[:, None]

    # 4. les ailes du papillon : près de nous au plan 1, il s'éloigne au plan 2, revient au plan 5 et monte vers la lune
    poser(mix, ailes(0.15, 1.05, -15, pan=0.25), 0.15, 0)
    poser(mix, ailes(1.3, 2.4, -14, pan=0.2), 1.3, 0)
    poser(mix, ailes(2.9, 4.4, -16, pan=0.3, pan1=0.7, fin=-36, cadence=13), 2.9, 0)
    poser(mix, ailes(8.3, 9.0, -34, pan=0.5, fin=-24), 8.3, 0)
    poser(mix, ailes(9.0, 10.3, -18, pan=0.4, pan1=0.1, fin=-26, cadence=13), 9.0, 0)   # il revient, se pose sur la fleur et boit en silence
    poser(mix, ailes(12.1, 14.3, -16, pan=-0.2, pan1=0.25), 12.1, 0)
    poser(mix, ailes(14.3, 16.1, -18, pan=0.25, pan1=0.0, fin=-36, cadence=13), 14.3, 0)

    # 5. l'éclosion : un souffle d'air clair qui s'ouvre avec les pétales (aucune note)
    poser(mix, souffle(2.6, 1800, 9000, 1.6), 6.4, -33)
    poser(mix, souffle(2.2, 500, 3000, 1.3), 6.6, -34)
    # les trois bouquets du plan 5 : trois petits froissements de pétales, de gauche à droite puis au loin
    for t0, db, pan in ((12.25, -33, -0.5), (12.95, -33, 0.5), (13.65, -37, 0.0)):
        f = souffle(0.75, 2200, 10000, 1.2); f[:, 0] *= 1 - max(pan, 0) * 0.7; f[:, 1] *= 1 + min(pan, 0) * 0.7
        poser(mix, f, t0, db)
    # l'arche fleurit : une dernière brise, très douce
    poser(mix, br, 15.2 - pic, -29)

    # musique facultative, posée SOUS l'ambiance vivante : --musique fichier --debut secondes (instant de la source placé à 0 s)
    if "--musique" in sys.argv:
        mu = extrait(lire(sys.argv[sys.argv.index("--musique") + 1]), float(sys.argv[sys.argv.index("--debut") + 1]) if "--debut" in sys.argv else 0)
        mu *= rms(mix) / rms(mu) * 10 ** ((float(sys.argv[sys.argv.index("--niveau") + 1]) if "--niveau" in sys.argv else 6.0) / 20)
        mix = mix * 10 ** (-3 / 20) + mu * ss(0, 0.5, T)[:, None]

    # entrée et sortie douces, marge de crête
    mix *= (ss(0, 0.25, T) * (1 - ss(DUR - 1.3, DUR - 0.05, T)))[:, None]
    mix *= 10 ** ((-1.6 if "--musique" in sys.argv else 0.6) / 20) / np.abs(mix).max()                              # vise environ −16 LUFS : une ambiance reste sous le niveau d'une musique
    k, c = 0.6, 0.84; a = np.abs(mix); mix = np.where(a > k, np.sign(mix) * (k + (c - k) * np.tanh((a - k) / (c - k))), mix)   # crêtes arrondies, plafond −1,5 dB
    pcm = (np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", sortie], input=pcm, check=True)
    print(sortie, f"{DUR} s")


if __name__ == "__main__":
    sys.exit(main())
