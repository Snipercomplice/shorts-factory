#!/usr/bin/env python3
"""Pose chaque phrase de la prise Kore (voix.mp3) à son repère dans le film voix du Reel pare-brise embué (28,0 s) → voix_cale.wav.
  python3 essais/buee/voix/poser.py essais/retro/voix/voix.mp3 voix_cale.wav
Phrases de voix.mp3 (silencedetect −38 dB, prise du 14/11, 2e texte) et repère film où elles commencent ; = SUBS de film.html."""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 28.0
PH = [(0.0, 3.63, 0.3), (4.22, 5.87, 4.3), (6.23, 8.77, 6.4), (9.13, 12.18, 9.5), (12.68, 15.49, 13.0), (15.92, 19.03, 16.2), (19.52, 22.47, 20.0), (23.41, 26.82, 23.3)]   # p5 (h 14/11 13:13 : appel au partage), prise séparée collée à 23,41 s de voix.mp3


def main():
    src, out = sys.argv[1], sys.argv[2]
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    y = np.zeros(int(DUR * SR), np.float32); f = int(0.015 * SR); r = np.linspace(0, 1, f, dtype=np.float32)
    for a, b, at in PH:
        seg = x[int(max(0, a - 0.05) * SR):int((b + 0.12) * SR)].copy(); seg[:f] *= r; seg[-f:] *= r[::-1]
        i = int((at - 0.05) * SR); y[i:i + len(seg)] += seg[:len(y) - i]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", out], input=y.tobytes(), check=True)
    print(out)


if __name__ == "__main__":
    main()
