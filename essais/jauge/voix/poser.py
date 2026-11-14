#!/usr/bin/env python3
"""Pose chaque phrase de la prise Kore (voix.mp3) à son repère dans le film voix du Reel flèche de la jauge (28,6 s) → voix_cale.wav.
  python3 essais/jauge/voix/poser.py essais/jauge/voix/voix.mp3 voix_cale.wav
Phrases de voix.mp3 (silencedetect −38 dB, prise du 14/11 15:20) et repère film où elles commencent ; = SUBS de film.html."""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 28.6
PH = [(0.28, 2.77, 0.3), (3.41, 5.27, 3.3), (5.53, 6.48, 5.9), (6.73, 8.83, 7.9), (9.21, 11.41, 10.3), (12.05, 15.92, 13.0), (16.39, 18.30, 17.4), (18.89, 21.01, 20.4), (21.64, 25.11, 23.6)]   # prise Kore du 14/11 15:20, 9 phrases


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
