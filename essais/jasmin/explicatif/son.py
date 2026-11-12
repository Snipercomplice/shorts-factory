#!/usr/bin/env python3
"""Bande-son du Reel explicatif jasmin (22 s) : la même famille que le Reel narratif, réglée sur les actions de ce film.
Réutilise les outils de essais/jasmin/cartoon/ambiance.py (mêmes sources Mixkit, mêmes filtres) ; aucune note ajoutée par
nous, aucun bruitage enfantin. Musique « Possible Dreams » (Mixkit n° 599, déjà retenue par h pour le Reel narratif) sous
l'ambiance vivante, sauf --sans-musique.

  python3 essais/jasmin/explicatif/son.py sortie.wav [--src /mnt/project-files/son/jasmin/src] [--sans-musique]
  ffmpeg -i muet.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest essai.mp4

Repères (film.html) : P1 0-2,8 abeille ; P2 2,8-7,0 l'horloge tourne, coucher, éclosion 4,75-6,3 ; P3 7,0-9,8 la lumière tombe ;
P4 9,8-13,2 le ruban de parfum part avec le vent ; P5 13,2-17,4 il atteint le papillon (14,05), qui s'envole (14,6) ;
P6 17,4-22 il arrive, boit (18,45-20,6), les boutons du buisson s'ouvrent (18,75 / 19,05 / 19,3 / 19,55).
"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cartoon"))
import ambiance as A

A.DUR = 22.0; A.N = int(A.SR * A.DUR); A.T = np.arange(A.N) / A.SR
SR, N, T, ss = A.SR, A.N, A.T, A.ss


def bourdon(t0, t1, niveau, pan=0.3):
    """Abeille en vol, à distance : fondamentale vers 210 Hz qui flotte, harmoniques adoucies, souffle d'ailes ; pas de son de dessin animé."""
    n = int((t1 - t0) * SR); u = np.arange(n) / SR
    f = 210 + 14 * np.sin(u * 2.3) + 9 * np.sin(u * 7.1 + 1)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(k * ph) / k ** 1.6 for k in range(1, 9)) * (0.75 + 0.25 * np.sin(u * 31))
    x = A.bande(x + 0.25 * A.rng.standard_normal(n), 140, 2400, 0.5); x /= A.rms(x)
    e = np.minimum(ss(0, 0.25, u), 1 - ss((t1 - t0) - 0.5, t1 - t0, u)) * 10 ** (niveau / 20)
    return np.stack([x * e * (1 - pan) / 2 ** 0.5, x * e * (1 + pan) / 2 ** 0.5], 1)


def main():
    args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and not sys.argv[i - 1].startswith("--")]
    src = sys.argv[sys.argv.index("--src") + 1] if "--src" in sys.argv else "/mnt/project-files/son/jasmin/src"
    sortie = args[0] if args else "son.wav"
    mix = np.zeros((N, 2))

    # 1. l'air du jardin, du début à la fin
    vent = A.bande(A.extrait(A.lire(f"{src}/1237.wav"), 2.0, N), 110, 5000); vent /= A.rms(vent)
    mix += vent * A.courbe([(0, -41), (2.8, -40), (5.0, -45), (7.0, -44), (9.8, -40), (13.2, -40), (17.4, -43), (22, -42)])[:, None]
    # 2. la brise : au coucher, puis c'est elle qui emporte le parfum (P4) et l'amène au papillon (P5)
    br = A.bande(A.lire(f"{src}/2427.wav"), 160, 9000); br /= np.abs(br).max()
    pic = int(np.argmax(A.lisse((br ** 2).sum(1), SR // 4))) / SR
    A.poser(mix, br, 4.2 - pic, -26)
    A.poser(mix, br, 10.6 - pic, -20)
    A.poser(mix, br, 13.9 - pic, -24)
    # 3. les grillons : absents de jour, ils s'éveillent avec la lune
    g1 = A.bande(A.extrait(A.lire(f"{src}/1787.wav"), 14.0, N), 2500, 12000); g1 /= A.rms(g1)
    mix += g1 * A.courbe([(0, None), (5.2, None), (6.6, -45), (9.8, -41), (17.4, -40), (22, -38)])[:, None]
    g2 = A.bande(A.extrait(A.lire(f"{src}/1789.wav"), 16.0, N), 2500, 9000); g2 /= A.rms(g2)
    mix += g2[:, ::-1] * A.courbe([(0, None), (12.5, None), (14.0, -44), (22, -41)])[:, None]
    # 4. l'abeille de P1 (près, à droite), qui repart à gauche
    A.poser(mix, bourdon(0.0, 2.9, -27, pan=0.35), 0.0, 0)
    # 5. le papillon : il s'envole à droite et remonte vers la gauche, puis arrive par la droite et boit en silence
    A.poser(mix, A.ailes(14.6, 17.35, -20, pan=0.5, pan1=-0.2, cadence=14), 14.6, 0)
    A.poser(mix, A.ailes(17.4, 18.5, -17, pan=0.6, pan1=0.15, fin=-24, cadence=13), 17.4, 0)
    # 6. l'éclosion : un souffle d'air clair ; les boutons du buisson : quatre froissements
    A.poser(mix, A.souffle(2.0, 1800, 9000, 1.6), 4.8, -33)
    A.poser(mix, A.souffle(1.8, 500, 3000, 1.3), 4.9, -34)
    for t0, db, pan in ((18.8, -34, 0.5), (19.1, -34, -0.5), (19.35, -36, -0.3), (19.6, -35, 0.3)):
        f = A.souffle(0.7, 2200, 10000, 1.2); f[:, 0] *= 1 - max(pan, 0) * 0.7; f[:, 1] *= 1 + min(pan, 0) * 0.7
        A.poser(mix, f, t0, db)

    musique = "--sans-musique" not in sys.argv
    if musique:                                                     # Possible Dreams : la phrase qui s'ouvre tombe sur l'éclosion (5,0 s)
        mu = A.extrait(A.lire("/mnt/project-files/son/jasmin/musique/599.mp3"), 17.4, N)
        mu *= A.rms(mix) / A.rms(mu) * 10 ** (6.0 / 20)
        mix = mix * 10 ** (-3 / 20) + mu * ss(0, 0.5, T)[:, None]

    mix *= (ss(0, 0.2, T) * (1 - ss(A.DUR - 1.4, A.DUR - 0.05, T)))[:, None]
    mix *= 10 ** ((-1.6 if musique else 0.6) / 20) / np.abs(mix).max()
    k, c = 0.6, 0.84; a = np.abs(mix); mix = np.where(a > k, np.sign(mix) * (k + (c - k) * np.tanh((a - k) / (c - k))), mix)
    pcm = (np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", sortie], input=pcm, check=True)
    print(sortie, f"{A.DUR} s")


if __name__ == "__main__":
    sys.exit(main())
