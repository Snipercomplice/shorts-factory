#!/usr/bin/env python3
"""Pose chaque phrase de la voix calée (voix.mp3) à son repère dans le film voix (24,2 s) → voix_cale.wav.
  python3 essais/pneus/voix/poser.py essais/pneus/voix/voix.mp3 voix_cale.wav
Phrases de voix.mp3 (silencedetect −38 dB, prise du 13/11, après caler.py) et repère film où elles commencent ; = SUBS de film.html."""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 24.2
PH = [(0.24, 2.60, 0.25), (2.79, 5.96, 3.55), (6.31, 9.32, 7.05), (9.63, 12.42, 10.8), (12.68, 14.27, 14.6), (14.63, 16.40, 19.1)]


def main():
    src, out = sys.argv[1], sys.argv[2]
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    y = np.zeros(int(DUR * SR), np.float32); f = int(0.015 * SR); r = np.linspace(0, 1, f, dtype=np.float32)
    for a, b, at in PH:
        seg = x[int((a - 0.05) * SR):int((b + 0.12) * SR)].copy(); seg[:f] *= r; seg[-f:] *= r[::-1]
        i = int((at - 0.05) * SR); y[i:i + len(seg)] += seg
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", out], input=y.tobytes(), check=True)
    print(out)


if __name__ == "__main__":
    main()
