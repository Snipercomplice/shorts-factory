#!/usr/bin/env python3
"""Pose chaque phrase de la prise Kore (voix_grille/voix.mp3, 15/11, voix réécrite selon la grille rétention) à son repère dans le film (31,6 s) → voix_cale.wav.
  python3 essais/buee/voix_grille/poser.py essais/buee/voix_grille/voix.mp3 voix_cale.wav
Phrases de voix.mp3 (silencedetect −38 dB, 0,22 s) et repère film où elles commencent ; = SUBS de film.html et repères de son.py.
Pauses resserrées par rapport à la prise (hook, « manuals warn », « Dad's trick ») : le geste de papa tombe à 22,95 s = 72,6 % du film."""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 31.6
PH = [(0.0, 2.955, 0.30),        # Ever had your windshield fog up on a cold morning?
      (3.457, 4.582, 3.55),      # Think about what you did.
      (4.941, 6.048, 5.05),      # Heat all the way up,
      (6.301, 7.819, 6.40),      # recirculation on... right?
      (8.444, 12.920, 8.60),     # But that fog is your own breath, turning into water on the cold glass.
      (13.175, 17.255, 13.40),   # Recirculation traps that breath inside, so every breath adds more.
      (17.780, 22.359, 17.85),   # And car manuals warn: heat on recirculation can fog up the windshield.
      (22.926, 23.782, 22.95),   # Dad's trick:
      (24.004, 27.668, 24.00),   # recirc off, and the A/C on. Even with the heat up.
      (28.110, 31.296, 28.05)]   # Now send this to someone whose windshield is always foggy.


def main():
    src, out = sys.argv[1], sys.argv[2]
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    y = np.zeros(int(DUR * SR), np.float32); f = int(0.015 * SR); r = np.linspace(0, 1, f, dtype=np.float32)
    for a, b, at in PH:
        seg = x[int(max(0, a - 0.05) * SR):int(min(len(x) / SR, b + 0.12) * SR)].copy(); seg[:f] *= r; seg[-f:] *= r[::-1]
        i = int((at - 0.05) * SR); y[i:i + len(seg)] += seg[:len(y) - i]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", out], input=y.tobytes(), check=True)
    print(out)


if __name__ == "__main__":
    main()
