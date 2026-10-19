#!/usr/bin/env python3
"""Fond sonore « documentaire » + bruitages calés sur l'image (sans droits : tout est synthétisé ici).
- nappe grave et lente (ré mineur), pulsation sourde, pas de batterie ni d'arpège
- souffles sur les transitions, impact à l'explosion, montée avant le calcul final
Usage : python3 sound_v3.py timeline.json musique.wav sfx.wav"""
import sys, json, numpy as np, soundfile as sf

TL = json.load(open(sys.argv[1]))
L = {x["key"]: x for x in TL["lines"]}
S = lambda k: L[k]["start"]; E = lambda k: L[k]["end"]; D = lambda k: E(k) - S(k)
DUR = TL["total"]
SR = 44100
N = int(DUR * SR)
t = np.arange(N) / SR
rng = np.random.default_rng(11)

def midi(n): return 440 * 2 ** ((n - 69) / 12)

def lowpass(x, cutoff):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))

def bandnoise(n, lo, hi):
    x = rng.standard_normal(n); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    y = np.fft.irfft(X, n); return y / (np.max(np.abs(y)) + 1e-9)

# ---------------- musique
CH = [(50, 53, 57, 62), (46, 50, 53, 58), (41, 45, 48, 53), (48, 52, 55, 60)]   # Dm Bb F C
BAR = 60 / 76 * 4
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
    # basse tenue
    fb = midi(c[0] - 12)
    music[s0:s0 + n] += np.sin(2 * np.pi * fb * tt) * env * 0.10
music = lowpass(music, 1800)
# pulsation sourde (comme un cœur mécanique), entre après l'accroche
beat = 60 / 76
pulse = np.zeros(N)
for k in range(int(DUR / beat)):
    s = int(k * beat * SR); m = int(0.35 * SR)
    if s + m >= N or k * beat < S("intro"): continue
    tt = np.arange(m) / SR
    fr = 38 + 40 * np.exp(-tt * 25)
    pulse[s:s + m] += np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 9) * (0.28 if k % 2 == 0 else 0.16)
music += pulse
# texture aérienne très légère
music += lowpass(bandnoise(N, 2500, 9000), 8000) * 0.008 * (0.5 + 0.5 * np.sin(2 * np.pi * t / 7))
# réverbe
ir_n = int(2.2 * SR)
ir = rng.standard_normal(ir_n) * np.exp(-np.arange(ir_n) / SR * 2.5); ir /= np.sqrt((ir ** 2).sum())
wet = np.fft.irfft(np.fft.rfft(music, 2 * N) * np.fft.rfft(ir, 2 * N), 2 * N)[:N]
music = music * 0.75 + wet * 0.35
fi = int(0.6 * SR); music[:fi] *= np.linspace(0, 1, fi)
fo = int(2.0 * SR); music[-fo:] *= np.linspace(1, 0, fo)
music /= np.max(np.abs(music)) + 1e-9

# ---------------- bruitages
sfx = np.zeros(N)
def add(x, at, gain):
    s = int(at * SR)
    if s >= N: return
    e = min(N, s + len(x)); sfx[s:e] += x[: e - s] * gain

def whoosh(dur=0.7, lo=300, hi=6000):
    n = int(dur * SR); tt = np.arange(n) / SR
    x = bandnoise(n, lo, hi)
    env = np.sin(np.pi * tt / dur) ** 2
    # balayage : filtre qui s'ouvre puis se referme
    out = np.zeros(n); seg = n // 12
    for i in range(12):
        c = lo + (hi - lo) * np.sin(np.pi * (i + 0.5) / 12)
        part = lowpass(x[i * seg:(i + 1) * seg], c)
        out[i * seg:(i + 1) * seg] = part
    return out * env

def impact(dur=1.4):
    n = int(dur * SR); tt = np.arange(n) / SR
    boom = np.sin(2 * np.pi * np.cumsum(30 + 90 * np.exp(-tt * 18)) / SR) * np.exp(-tt * 4.5)
    crack = bandnoise(n, 800, 7000) * np.exp(-tt * 30)
    return boom * 0.9 + crack * 0.35

def tick():
    n = int(0.06 * SR); tt = np.arange(n) / SR
    return bandnoise(n, 2000, 8000) * np.exp(-tt * 90)

def riser(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    x = bandnoise(n, 400, 8000) * (tt / dur) ** 2
    tone = np.sin(2 * np.pi * np.cumsum(200 + 600 * (tt / dur) ** 2) / SR) * (tt / dur) ** 3 * 0.3
    return x * 0.6 + tone

I0 = S("intro")
import os, re
W = json.load(open("words.json")) if os.path.exists("words.json") else []
def wt(prefix, key, nth=0):
    c = [w for w in W if w["key"] == key and re.sub(r"[^a-zàâäéèêëîïôöùûüç0-9]", "", w["w"].lower()).startswith(prefix)]
    return c[nth]["start"] if c else None
BOOM_T = wt("boum", "power") or (S("power") + 0.5 * D("power"))
INJ_T = wt("pulvérise", "power") or (S("power") + 0.3)
IGN_T = wt("senflamme", "power") or (INJ_T + 0.8)
M0 = S("math")
ANS_A = wt("écrasant", "math") or (M0 + 1.5)
ANS_B = wt("litre", "math") or (M0 + 4.0)
def hiss(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    return bandnoise(n, 3500, 12000) * np.minimum(1, tt / 0.03) * np.exp(-tt * 2.5)
def hum(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    env = np.minimum(1, tt / 0.6) * np.minimum(1, (dur - tt) / 0.3)
    return (np.sin(2 * np.pi * 100 * tt) + 0.4 * np.sin(2 * np.pi * 200 * tt) + 0.15 * bandnoise(n, 1500, 4000)) * env
add(whoosh(0.6), 2.05 - 0.35, 0.25)              # bascule voiture -> 4 cylindres
add(whoosh(0.9, 150, 4000), I0 - 0.35, 0.7)      # plongée dans le cylindre
add(hiss(0.7), INJ_T, 0.35)                       # pulvérisation
add(whoosh(0.5, 150, 3000), IGN_T - 0.1, 0.45)    # inflammation spontanée
add(impact(), BOOM_T - 0.02, 0.9)                 # BOUM
for k in ("adm", "comp", "power", "exh"):
    add(tick(), S(k), 0.5)
add(hum(max(0.8, M0 - S("crank") - 0.6)), S("crank") + 0.5, 0.12)   # bougie de préchauffage qui chauffe
add(whoosh(0.55, 200, 7000), M0 - 0.2, 0.6)       # balayage vers les graphiques
add(tick(), ANS_A, 0.6)
add(riser(1.0), ANS_B - 1.0, 0.3)
add(impact(1.0) * 0.6, ANS_B + 0.9, 0.55)         # « +13 % »
for pre, key in (("comment", "hook"), ("vingt", "comp"), ("cinq", "spark"), ("seul", "power"), ("froid", "crank")):
    tt = wt(pre, key)
    if tt: add(tick(), tt, 0.6)
sfx /= np.max(np.abs(sfx)) + 1e-9

sf.write(sys.argv[2], np.stack([music, music], 1).astype(np.float32), SR)
sf.write(sys.argv[3], np.stack([sfx, sfx], 1).astype(np.float32), SR)
print("ok", round(DUR, 2))
