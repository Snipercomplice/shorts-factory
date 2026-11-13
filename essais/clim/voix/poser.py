#!/usr/bin/env python3
"""Pose chaque phrase de la voix calée (voix.mp3) à son repère dans le film voix (28,4 s) → voix_cale.wav.
  python3 essais/clim/voix/poser.py voix.mp3 voix_cale.wav
Phrases de voix.mp3 (silencedetect −38 dB, prise du 13/11) et repère film où elles commencent ; = SUBS et WK de film.html."""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 28.4
PH = [(0.25, 2.45, 0.25), (2.80, 4.93, 6.1), (5.29, 9.89, 9.2), (10.19, 14.28, 14.2), (14.63, 18.84, 18.5), (19.15, 20.70, 23.1), (21.06, 22.45, 25.3)]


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
