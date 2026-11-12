#!/usr/bin/env python3
"""Cale la prise Kore brute sur le film voix : pauses de plus de 0,45 s ramenées à 0,45 s, puis tempo +8 % (atempo).
  python3 essais/jasmin/explicatif/voix/caler.py voix_brute.mp3 voix.mp3
Prise du 12/11 : 29,2 s brute → 25,5 s ; les phrases commencent à 0,23 / 5,03 / 8,17 / 10,07 / 14,75 / 17,96 / 22,35 s,
d'où la table WK de film.html et son.py."""
import re, subprocess, sys
import numpy as np

SR, MAX, TEMPO = 48000, 0.45, 1.08


def main():
    src, out = sys.argv[1], sys.argv[2]
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32).copy()
    log = subprocess.run(["ffmpeg", "-i", src, "-af", "silencedetect=n=-38dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(v) for v in re.findall(r"silence_start: ([0-9.]+)", log)]; en = [float(v) for v in re.findall(r"silence_end: ([0-9.]+)", log)]
    parts, cur = [], 0.0
    for a, b in zip(st, en):
        if b - a > MAX and a > 0.05:
            parts.append(x[int(cur * SR):int((a + MAX / 2) * SR)]); cur = b - MAX / 2
    parts.append(x[int(cur * SR):])
    y, n = parts[0], int(0.02 * SR); r = np.linspace(0, 1, n)
    for p in parts[1:]:
        y = np.concatenate([y[:-n], y[-n:] * (1 - r) + p[:n] * r, p[n:]])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={TEMPO}",
                    "-ar", str(SR), "-b:a", "192k", out], input=y.astype(np.float32).tobytes(), check=True)
    print(out)


if __name__ == "__main__":
    main()
