#!/usr/bin/env python3
"""Bande son du Reel jasmin : voix Kore (segments replacés sur le minutage), musique Mixkit avec automation de volume
(presque rien à l'accroche, montée à la floraison, creux au retrait des fleurs, résolution sur la tasse), bruitages
synthétisés (froissement du tamis, pétales, grillons, vapeur), ducking sous la voix, normalisation en deux passes.
  python3 essais/jasmin/mix.py build/jasmin/voix/kore.wav build/jasmin/musique/593.mp3 build/jasmin/mix.wav"""
import json, subprocess, sys, numpy as np
SR = 48000
voix_f, mus_f, out = sys.argv[1:4]
DUR = 23.0
def load(f, ss=0, t=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', f, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
N = int(DUR * SR); mix = np.zeros((N, 2)); voice = np.zeros((N, 2))
def put(buf, x, at, gain=1.0):
    i = int(at * SR); n = min(len(x), N - i)
    if n > 0: buf[i:i + n] += x[:n] * gain
def fade(x, fi=0.02, fo=0.05):
    x = x.copy(); a = int(fi * SR); b = int(fo * SR)
    if a: x[:a] *= np.linspace(0, 1, a)[:, None]
    if b: x[-b:] *= np.linspace(1, 0, b)[:, None]
    return x
# ---- voix : segments mesurés par silencedetect sur la prise Kore (6/11), replacés sur le minutage du film
SEG = [(0.00, 3.40, 0.40), (4.45, 9.42, 4.30), (10.10, 14.42, 9.80), (15.25, 18.55, 14.40), (19.25, 22.84, 18.70)]
v = load(voix_f)
for a, b, at in SEG: put(voice, fade(v[int(a * SR):int(b * SR)], 0.03, 0.08), at)
voice *= 0.9 / np.abs(voice).max()
# ---- musique : automation en dB (temps, dB), interpolée
m = load(mus_f, 0, DUR + 1)[:N]
auto = [(0, -26), (3.4, -24), (4.2, -17), (9.0, -15), (9.6, -16), (13.8, -15), (14.2, -17), (16.6, -20), (16.9, -30), (17.9, -30), (18.3, -13), (21.0, -12), (21.8, -14), (22.6, -24), (23.0, -45)]
t = np.arange(N) / SR
g = 10 ** (np.interp(t, [a for a, _ in auto], [b for _, b in auto]) / 20)
# ducking : −5 dB sous la voix (enveloppe lissée 80 ms)
env = np.convolve(np.abs(voice).max(1), np.ones(int(0.08 * SR)) / int(0.08 * SR), 'same')
duck = 10 ** (-5 * np.clip(env / 0.15, 0, 1) / 20)
m *= (g * duck)[:, None]
# ---- bruitages synthétisés (sans licence)
rng = np.random.default_rng(7)
def noise(sec): return rng.standard_normal((int(sec * SR), 2))
def bandpass(x, lo, hi):   # filtre FFT simple
    X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, n=len(x), axis=0)
sfx = np.zeros((N, 2))
def rustle(at, dur, lvl, lo=900, hi=6000):
    x = bandpass(noise(dur), lo, hi); e = np.exp(-np.linspace(0, 6, len(x)))[:, None]; put(sfx, x * e * lvl, at)
# accroche : froissement doux du tamis qui se soulève (0-3,2 s)
for k in range(10): rustle(0.1 + k * 0.3, 0.35, 0.05 * (1 - k / 14))
# fleurs posées sur les feuilles : petits frôlements
for k in range(14): rustle(10.25 + k * 0.1, 0.12, 0.035, 1500, 8000)
# nuit : grillons (11,9-13,6 s), lointains
cr = np.zeros((N, 2)); tt = np.arange(int(1.9 * SR)) / SR
chirp = np.sin(2 * np.pi * 4300 * tt) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 28 * tt))) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 2.4 * tt)))
put(cr, np.stack([chirp, chirp * 0.6], 1) * np.hanning(len(chirp))[:, None], 11.85, 0.018); sfx += cr
# tamis secoué : 4,2 Hz, 14,3-16,5 s, plus de grave (feuilles qui tombent)
for k in range(int(2.2 * 4.2)): rustle(14.3 + k / 4.2, 0.2, 0.09, 500, 5000)
# levage : un souffle doux (16,9 s), puis rien = le vide
rustle(16.9, 0.9, 0.06, 300, 2500)
# vapeur : souffle très léger, grave, qui monte avec le plan de la tasse
st = bandpass(noise(4.3), 200, 1200) * 0.012; st *= np.linspace(0, 1, len(st))[:, None] ** 0.5; put(sfx, st, 18.0)
mix = voice + m + sfx
mix[-int(0.8 * SR):] *= np.linspace(1, 0, int(0.8 * SR))[:, None]
mix = np.clip(mix, -1, 1)
raw = out.replace('.wav', '_brut.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', raw], input=mix.astype(np.float32).tobytes(), check=True)
# normalisation en deux passes (leçon 6/11) : mesure puis linéaire, −14 LUFS, crête vraie −2,5 dB
r = subprocess.run(['ffmpeg', '-v', 'info', '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:linear=true", '-ar', str(SR), out], check=True)
print(out, 'mesuré', js['input_i'], 'LUFS →', subprocess.run(['ffmpeg', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.strip().split('\n')[-12:-8])
