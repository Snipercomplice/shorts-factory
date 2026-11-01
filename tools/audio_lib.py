#!/usr/bin/env python3
"""Mesures audio communes aux outils de la vidéo longue (voix_long.py, qa_voice.py --long, mix.py --long) : lecture,
silences, hauteur de voix (F0, autocorrélation normalisée, sans librosa), loudness (pyloudnorm, ITU BS.1770).
Pas d'usage en ligne de commande, sauf l'aperçu : python3 tools/audio_lib.py fichier.wav  (durée, F0, LUFS, silences)"""
import os
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf


def read(path, sr=24000):
    """Fichier audio quelconque → mono float32 à sr Hz."""
    with tempfile.NamedTemporaryFile(suffix=".wav") as t:
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", path, "-ar", str(sr), "-ac", "1", t.name], check=True)
        x, _ = sf.read(t.name, dtype="float32")
    return x


def frames_db(x, sr, hop_s=0.005):
    hop = int(sr * hop_s)
    n = len(x) // hop
    r = np.sqrt((x[: n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9
    return 20 * np.log10(r / (r.max() + 1e-12)), hop_s


def silences(x, sr, thr_db=-40, min_s=0.15):
    """[(début, durée)] des silences de plus de min_s s (seuil relatif à la crête)."""
    db, h = frames_db(x, sr)
    sil = db < thr_db
    out, i, n = [], 0, len(sil)
    while i < n:
        if sil[i]:
            j = i
            while j < n and sil[j]:
                j += 1
            if (j - i) * h >= min_s:
                out.append((round(i * h, 3), round((j - i) * h, 3)))
            i = j
        else:
            i += 1
    return out


def trim(x, sr, thr_db=-45, keep=0.05):
    """Retire les silences de tête et de queue (garde keep s de marge)."""
    db, h = frames_db(x, sr)
    on = np.flatnonzero(db > thr_db)
    if not len(on):
        return x
    a = max(0, int((on[0] * h - keep) * sr))
    b = min(len(x), int(((on[-1] + 1) * h + keep) * sr))
    return x[a:b]


def f0_track(x, sr, fmin=70, fmax=300, win_s=0.04, hop_s=0.01):
    """Hauteur par trame (Hz), NaN pour les trames non voisées : autocorrélation normalisée (méthode « YIN léger »).
    Suffit pour comparer des morceaux d'une même voix (médiane, plage p10-p90), pas pour une analyse fine."""
    win, hop = int(sr * win_s), int(sr * hop_s)
    lo, hi = int(sr / fmax), int(sr / fmin)
    db, _ = frames_db(x, sr, hop_s)
    out = []
    for k in range(0, (len(x) - win - hi) // hop):
        seg = x[k * hop: k * hop + win + hi]
        if k < len(db) and db[k] < -30:
            out.append(np.nan)
            continue
        a = seg[:win] - seg[:win].mean()
        e0 = (a ** 2).sum() + 1e-12
        best, lag = 0.0, 0
        for L in range(lo, hi):
            b = seg[L: L + win] - seg[L: L + win].mean()
            c = (a * b).sum() / np.sqrt(e0 * ((b ** 2).sum() + 1e-12))
            if c > best:
                best, lag = c, L
        out.append(sr / lag if best > 0.6 and lag else np.nan)
    return np.array(out)


def f0_stats(x, sr):
    """(médiane Hz, plage p10-p90 en demi-tons) sur les trames voisées."""
    sub = x[:: max(1, sr // 8000)]   # 8 kHz suffisent pour une voix d'homme (70-300 Hz)
    f = f0_track(sub, sr // max(1, sr // 8000))
    f = f[~np.isnan(f)]
    if len(f) < 20:
        return float("nan"), float("nan")
    p10, p50, p90 = np.percentile(f, [10, 50, 90])
    return float(p50), float(12 * np.log2(p90 / p10))


def semitones(a, b):
    return float(12 * np.log2(a / b))


def lufs(x, sr):
    import pyloudnorm as pyln
    if len(x) < sr * 0.5:
        x = np.pad(x, (0, int(sr * 0.5) - len(x)))
    return float(pyln.Meter(sr).integrated_loudness(x))


def normalize(x, sr, target):
    import pyloudnorm as pyln
    return pyln.normalize.loudness(x, lufs(x, sr), target).astype(np.float32)


def write(path, x, sr):
    if path.endswith(".wav"):
        sf.write(path, x, sr)
        return
    with tempfile.NamedTemporaryFile(suffix=".wav") as t:
        sf.write(t.name, x, sr)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", t.name, "-b:a", "192k", path], check=True)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    x = read(sys.argv[1])
    med, rng = f0_stats(x, 24000)
    sil = silences(x, 24000)
    print(f"{os.path.basename(sys.argv[1])} : {len(x) / 24000:.1f} s, F0 {med:.0f} Hz, plage {rng:.1f} demi-tons, "
          f"{lufs(x, 24000):.1f} LUFS, {len(sil)} silences ≥ 0,15 s (max {max((d for _, d in sil), default=0):.2f} s)")
