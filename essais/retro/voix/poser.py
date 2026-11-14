#!/usr/bin/env python3
"""Pose chaque phrase de la prise Kore (voix.mp3) à son repère dans le film voix du Reel rétroviseur (23,3 s) → voix_cale.wav.
  python3 essais/retro/voix/poser.py essais/retro/voix/voix.mp3 voix_cale.wav
Phrases de voix.mp3 (silencedetect −38 dB, prise du 14/11) et repère film où elles commencent ; = SUBS de film.html."""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 23.3
PH = [(0.0, 3.15, 0.25), (3.43, 4.59, 4.0), (5.01, 7.32, 5.65), (7.98, 10.76, 8.65), (11.13, 12.88, 11.7), (13.41, 17.56, 13.8), (17.97, 20.01, 19.3)]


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
