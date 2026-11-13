#!/usr/bin/env python3
"""Cale la prise Kore brute du Reel pneus : pauses de plus de 0,40 s ramenées à 0,40 s, puis tempo +6 % (atempo).
  python3 essais/pneus/voix/caler.py voix_brute.mp3 voix.mp3"""
import re, subprocess, sys
import numpy as np

SR, MAX, TEMPO = 48000, 0.40, 1.06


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
