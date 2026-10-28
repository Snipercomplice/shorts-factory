#!/usr/bin/env python3
"""Fond sonore « documentaire » + bruitages, pour n'importe quel épisode (tout est synthétisé, sans droits).
Même synthèse que les sound_v3.py des épisodes 1 et 2 ; les repères viennent de sound.json,
écrit par build.mjs à partir de episode.json (transitions, chapitres, mots qui surgissent, « sound.cues »).
Usage : python3 sound.py build/<épisode>/sound.json musique.wav sfx.wav"""
import sys, json, numpy as np, soundfile as sf

SND = json.load(open(sys.argv[1]))
DUR = SND["total"]
SR = 44100
N = int(DUR * SR)
t = np.arange(N) / SR
# variantes de la nappe (« sound.music » dans episode.json) : à changer d'un épisode à l'autre pour
# ne jamais reprendre le fond du short précédent (Melvynx/video-agent-skills, music.md).
MUS = SND.get("music") or {}
rng = np.random.default_rng(MUS.get("seed", 11))

def midi(n): return 440 * 2 ** ((n - 69) / 12)

def lowpass(x, cutoff):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))

def bandnoise(n, lo, hi):
    x = rng.standard_normal(n); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    y = np.fft.irfft(X, n); return y / (np.max(np.abs(y)) + 1e-9)

# ---------------- musique : nappe en ré mineur, basse tenue, pulsation sourde, réverbe
PROGRESSIONS = [
    [(50, 53, 57, 62), (46, 50, 53, 58), (41, 45, 48, 53), (48, 52, 55, 60)],   # 0 : Dm Bb F C (épisodes 1 à 3)
    [(45, 48, 52, 57), (41, 45, 48, 53), (48, 52, 55, 60), (43, 47, 50, 55)],   # 1 : Am F C G
    [(52, 55, 59, 64), (48, 52, 55, 60), (43, 47, 50, 55), (50, 54, 57, 62)],   # 2 : Em C G D
    [(50, 53, 57, 62), (45, 48, 52, 57), (46, 50, 53, 58), (48, 52, 55, 60)],   # 3 : Dm Am Bb C
]
CH = [tuple(n + MUS.get("transpose", 0) for n in c) for c in PROGRESSIONS[MUS.get("progression", 0)]]
BPM = MUS.get("bpm", 76)
BAR = 60 / BPM * 4
music = np.zeros(N)
for b in range(int(DUR / BAR) + 2):
    c = CH[b % 4]; s0 = int(b * BAR * SR); n = int(BAR * 1.6 * SR)
    if s0 >= N: break
    n = min(n, N - s0); tt = np.arange(n) / SR
    env = np.minimum(1, tt / 1.2) * np.minimum(1, (n / SR - tt) / 1.0)
    chord = np.zeros(n)
    for note in c:
        f = midi(note)
        for det in (0.997, 1.003):
            ph = rng.random() * 6.28
            chord += (np.sin(2 * np.pi * f * det * tt + ph) + 0.35 * np.sin(4 * np.pi * f * det * tt + ph) + 0.12 * np.sin(6 * np.pi * f * det * tt)) * 0.035
    music[s0:s0 + n] += chord * env
    fb = midi(c[0] - 12)
    music[s0:s0 + n] += np.sin(2 * np.pi * fb * tt) * env * 0.10
music = lowpass(music, 1800)
beat = 60 / BPM
pulse = np.zeros(N)
for k in range(int(DUR / beat)):
    s = int(k * beat * SR); m = int(0.35 * SR)
    if s + m >= N or k * beat < SND["pulse_from"]: continue
    tt = np.arange(m) / SR
    fr = 38 + 40 * np.exp(-tt * 25)
    pulse[s:s + m] += np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 9) * (0.28 if k % 2 == 0 else 0.16)
music += pulse
music += lowpass(bandnoise(N, 2500, 9000), 8000) * 0.008 * (0.5 + 0.5 * np.sin(2 * np.pi * t / 7))
ir_n = int(2.2 * SR)
ir = rng.standard_normal(ir_n) * np.exp(-np.arange(ir_n) / SR * 2.5); ir /= np.sqrt((ir ** 2).sum())
wet = np.fft.irfft(np.fft.rfft(music, 2 * N) * np.fft.rfft(ir, 2 * N), 2 * N)[:N]
music = music * 0.75 + wet * 0.35
fi = int(0.6 * SR); music[:fi] *= np.linspace(0, 1, fi)
fo = int(2.0 * SR); music[-fo:] *= np.linspace(1, 0, fo)
music /= np.max(np.abs(music)) + 1e-9

# ---------------- bruitages
def whoosh(dur=0.7, lo=300, hi=6000):
    n = int(dur * SR); tt = np.arange(n) / SR
    x = bandnoise(n, lo, hi)
    env = np.sin(np.pi * tt / dur) ** 2
    out = np.zeros(n); seg = n // 12
    for i in range(12):
        c = lo + (hi - lo) * np.sin(np.pi * (i + 0.5) / 12)
        out[i * seg:(i + 1) * seg] = lowpass(x[i * seg:(i + 1) * seg], c)
    return out * env

def impact(dur=1.4):
    n = int(dur * SR); tt = np.arange(n) / SR
    boom = np.sin(2 * np.pi * np.cumsum(30 + 90 * np.exp(-tt * 18)) / SR) * np.exp(-tt * 4.5)
    crack = bandnoise(n, 800, 7000) * np.exp(-tt * 30)
    return boom * 0.9 + crack * 0.35

def tick(dur=0.06):
    n = int(dur * SR); tt = np.arange(n) / SR
    return bandnoise(n, 2000, 8000) * np.exp(-tt * 90)

def riser(dur=1.0):
    n = int(dur * SR); tt = np.arange(n) / SR
    x = bandnoise(n, 400, 8000) * (tt / dur) ** 2
    tone = np.sin(2 * np.pi * np.cumsum(200 + 600 * (tt / dur) ** 2) / SR) * (tt / dur) ** 3 * 0.3
    return x * 0.6 + tone

def hiss(dur=0.7):
    n = int(dur * SR); tt = np.arange(n) / SR
    return bandnoise(n, 3500, 12000) * np.minimum(1, tt / 0.03) * np.exp(-tt * 2.5)

def hum(dur=1.0):
    n = int(dur * SR); tt = np.arange(n) / SR
    env = np.minimum(1, tt / 0.6) * np.minimum(1, (dur - tt) / 0.3)
    return (np.sin(2 * np.pi * 100 * tt) + 0.4 * np.sin(2 * np.pi * 200 * tt) + 0.15 * bandnoise(n, 1500, 4000)) * env

def wind(dur=2.0):   # souffle d'air continu, pour les plans d'aérodynamique
    n = int(dur * SR); tt = np.arange(n) / SR
    env = np.minimum(1, tt / 0.4) * np.minimum(1, (dur - tt) / 0.5)
    return lowpass(bandnoise(n, 150, 2500), 1200) * env * (0.7 + 0.3 * np.sin(2 * np.pi * tt * 0.8))

SFX = {"whoosh": whoosh, "impact": impact, "tick": tick, "riser": riser, "hiss": hiss, "hum": hum, "wind": wind}
sfx = np.zeros(N)
for c in SND["cues"]:
    make = SFX[c["sfx"]]
    x = make(c["dur"]) if "dur" in c else make()
    s = int(max(0.0, c["at"]) * SR)
    if s >= N: continue
    e = min(N, s + len(x)); sfx[s:e] += x[: e - s] * c.get("gain", 0.5)
sfx /= np.max(np.abs(sfx)) + 1e-9

sf.write(sys.argv[2], np.stack([music, music], 1).astype(np.float32), SR)
sf.write(sys.argv[3], np.stack([sfx, sfx], 1).astype(np.float32), SR)
print("ok", round(DUR, 2), len(SND["cues"]), "bruitages")
