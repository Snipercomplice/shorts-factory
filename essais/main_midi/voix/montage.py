#!/usr/bin/env python3
"""Reel « la main à midi » (en_ep102_handontop). Monte la voix : prise A (Kore, gemini-3.8-flash-tts, style vide, 19,3 s brut,
mot pour mot, transcription faster-whisper dans mots_A.txt). Une phrase par segment, posée sur la partition de film.html :
« Then » quand la couture s'allume, silence avant le coup, « It opens » juste après le coup, « Nine » quand la main arrive à 9 h.
  python3 essais/main_midi/voix/montage.py   → voix/voix_montee.wav (48 kHz mono)"""
import os, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
# (début, fin) dans la prise, instant de pose dans le film : bords dans les silences mesurés (mots_A.txt)
SEG = [(0.00, 4.60, 0.25), (5.10, 8.25, 4.78), (8.45, 14.65, 9.22), (15.20, 16.25, 16.86), (16.55, 19.20, 18.13)]
DUR = 21.0
a = subprocess.run(["ffmpeg", "-v", "quiet", "-i", f"{H}/prise_A.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
x = np.frombuffer(a, np.float32).astype(np.float64); out = np.zeros(int(DUR * SR))
for a0, a1, at in SEG:
    s = x[int(a0 * SR):int(a1 * SR)].copy(); n = len(s); f = int(0.02 * SR)
    s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); i = int(at * SR); out[i:i + n] += s[:len(out) - i]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", f"{H}/voix_montee.wav"], input=out.tobytes(), check=True)
print(f"{H}/voix_montee.wav")
