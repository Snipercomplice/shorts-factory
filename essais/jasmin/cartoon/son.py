#!/usr/bin/env python3
"""Bande son du film jasmin (film.html, 19 s) : musique de boîte à musique et bruitages, tout synthétisé (numpy), sans voix.
  python3 essais/jasmin/cartoon/son.py mix.wav
  bash tools/export.sh film_muet.mp4 mix.wav Jasmin dossier      # loudnorm −14 LUFS et fichiers par plateforme
Aucun échantillon extérieur : aucune licence, aucun crédit. Les instants viennent de film.html (window.SHOTS et
les temps de chaque plan, rappelés ci-dessous) ; si l'on retouche le film, on retouche ces temps.
Plan 1 0-3,9 s jeu (pizzicati) ; plan 2 3,9-6,9 s coucher (nappe chaude qui s'éteint, frisson quand le bouton s'éveille) ;
plan 3 6,9-10 s éclosion (chaque pétale = une note qui monte) ; plan 4 10-13,5 s tendresse (il boit) ; plan 5 13,5-19 s
le thème entier, cascade des bouquets, accord final sous la lune, carton."""
import sys, wave
import numpy as np

SR, DUR = 48000, 19.0
rng = np.random.default_rng(7)
N = int(SR * DUR)
L = np.zeros(N); R = np.zeros(N)
A4 = 440.0
def hz(semi): return A4 * 2 ** (semi / 12)          # demi-tons depuis la4
D = {n: i for i, n in enumerate(['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'])}
def note(name):                                      # 'D5', 'F#4'…
    oc = int(name[-1]); return hz(D[name[:-1]] - 9 + (oc - 4) * 12)


def add(x, t0, pan=0.0, gain=1.0):
    i = int(t0 * SR)
    if i >= N: return
    x = x[: N - i] * gain
    L[i:i + len(x)] += x * np.sqrt(0.5 * (1 - pan)); R[i:i + len(x)] += x * np.sqrt(0.5 * (1 + pan))


def tt(d): return np.arange(int(d * SR)) / SR


def box(f, d=1.6, bright=1.0):                       # boîte à musique / célesta : attaque nette, extinction exponentielle
    t = tt(d); e = np.exp(-t * 3.2) * np.clip(t / 0.003, 0, 1)
    return e * (np.sin(2 * np.pi * f * t) + 0.25 * bright * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 6) + 0.08 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 12))


def pluck(f, d=0.5):                                 # pizzicato doux
    t = tt(d); e = np.exp(-t * 9) * np.clip(t / 0.004, 0, 1)
    return e * (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 10))


def pad(chord, d, att=0.8, rel=1.2):                 # nappe : sinus désaccordés, trémolo lent
    t = tt(d); e = np.minimum(np.clip(t / att, 0, 1), np.clip((d - t) / rel, 0, 1)) ** 1.5
    y = sum(np.sin(2 * np.pi * f * (1 + dt) * t + p) for f in chord for dt, p in ((-0.003, 0), (0.003, 1.3), (0.0, 2.1)))
    return e * y / (3 * len(chord)) * (1 + 0.08 * np.sin(2 * np.pi * 0.7 * t))


def noise(d, lo, hi):
    n = int(d * SR); x = rng.standard_normal(n); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    X *= (f > lo) & (f < hi); y = np.fft.irfft(X, n); return y / (np.abs(y).max() + 1e-9)


def env(d, a, r):
    t = tt(d); return np.minimum(np.clip(t / max(a, 1e-4), 0, 1), np.clip((d - t) / max(r, 1e-4), 0, 1))


def gliss(f0, f1, d, shape=2.0):
    t = tt(d); f = f0 * (f1 / f0) ** ((t / d) ** (1 / shape)); return np.sin(2 * np.pi * np.cumsum(f) / SR)


# ---------------- bruitages ----------------
def flutter(d, rate=17, amp=1.0):                    # battements d'ailes : souffle haché
    t = tt(d); return noise(d, 300, 2400) * (0.5 + 0.5 * np.sin(2 * np.pi * rate * t)) ** 2 * env(d, 0.1, 0.2) * amp
def tok(f=1800): t = tt(0.08); return np.sin(2 * np.pi * f * t) * np.exp(-t * 70) + 0.3 * noise(0.08, 2000, 6000) * np.exp(-t * 120)
def fwip(up=True): d = 0.22; return gliss(500 if up else 1500, 1500 if up else 380, d) * env(d, 0.01, 0.12) * 0.6
def boing(f=170):                                    # le bouton qui plie et renvoie : choc sourd puis ressort
    d = 0.6; t = tt(d); thump = np.sin(2 * np.pi * 70 * t) * np.exp(-t * 30)
    spring = np.sin(2 * np.pi * np.cumsum(f * (1 + 0.35 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 4))) / SR) * np.exp(-t * 5)
    return thump * 0.9 + spring * 0.5
def squeak(d=0.5): t = tt(d); return gliss(900, 1300, d, 1) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t)) * env(d, 0.05, 0.1) * 0.25
def snore(d): t = tt(d); return noise(d, 120, 700) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.9 * t - 1.5)) ** 3 * 0.35
def chirp(f): d = 0.12; return gliss(f, f * 1.5, d, 1) * env(d, 0.01, 0.06) * 0.35
def sigh(): d = 0.6; return gliss(900, 420, d, 1.4) * env(d, 0.08, 0.3) * 0.22 + noise(d, 400, 1800) * env(d, 0.1, 0.4) * 0.12
def whoosh(d=0.5, lo=300, hi=3000): t = tt(d); return noise(d, lo, hi) * np.sin(np.pi * t / d) ** 2
def shimmer(d): t = tt(d); return sum(np.sin(2 * np.pi * f * t) for f in (note('A6'), note('E7'), note('C#7'))) / 3 * (0.5 + 0.5 * np.sin(2 * np.pi * 14 * t)) * env(d, 0.08, 0.2)
def plip(f): d = 0.07; return gliss(f, f * 1.8, d, 1) * env(d, 0.005, 0.05)


def main(out):
    # ---- plan 1 : jeu ----
    add(snore(2.5), 0.0, -0.5, 0.5); add(snore(0.35) * env(0.35, 0.1, 0.1), 3.6, -0.5, 0.5)
    add(flutter(0.55, 18), 0.0, 0.5, 0.35)
    add(fwip(), 0.55, 0.2, 0.7)
    add(tok(1900), 0.95, -0.1, 0.8); add(tok(2100), 1.20, -0.1, 0.8)
    add(squeak(0.5), 1.56, 0.0, 1.0)
    add(fwip(False), 2.06, 0.2, 0.8)
    add(pluck(note('D3'), 0.4), 2.16, 0, 0.6); add(pluck(note('C#3'), 0.5), 2.3, 0, 0.6)   # il boude
    add(whoosh(0.18, 600, 3000), 2.4, 0.3, 0.3)
    add(boing(170), 2.55, -0.2, 1.0); add(boing(150), 3.10, -0.2, 1.2)
    add(whoosh(0.35, 400, 2500), 3.21, 0.4, 0.4)
    for k, f in enumerate((2400, 2800, 2600)): add(chirp(f), 3.55 + k * 0.11, 0.3, 0.8)
    mel1 = [('D5', 0.0), ('F#5', 0.25), ('A5', 0.5), ('F#5', 0.75), ('B5', 1.25), ('A5', 1.5), ('G5', 2.0)]   # pizzicati malicieux
    for n_, t0 in mel1: add(pluck(note(n_), 0.45), 0.15 + t0, 0.15, 0.32)
    for t0, n_ in ((0.15, 'D3'), (0.65, 'A2'), (1.15, 'D3'), (1.65, 'A2')): add(pluck(note(n_), 0.6), t0, -0.1, 0.4)
    # ---- plan 2 : le coucher ----
    add(sigh(), 3.95, 0.3, 1.0)
    add(flutter(1.2, 12, 0.7) * np.linspace(1, 0.2, int(1.2 * SR)), 4.7, 0.5, 0.35)
    add(pad([note('D3'), note('A3'), note('F#4')], 2.2, 0.6, 0.9), 3.9, 0, 0.55)                 # lumière chaude
    add(pad([note('B2'), note('F#3'), note('D4')], 1.4, 0.5, 0.7), 5.0, 0, 0.45)
    for k, (n_, t0) in enumerate((('A4', 3.95), ('F#4', 4.45), ('E4', 4.95), ('D4', 5.45))): add(box(note(n_), 1.4, 0.6), t0, -0.2, 0.25)
    add(pad([note('G2'), note('D3'), note('B3')], 1.3, 0.3, 0.6), 5.75, 0, 0.35)                 # le soleil a disparu : silence feutré
    add(shimmer(0.5), 5.88, -0.3, 0.35)
    add(gliss(note('D5'), note('A5'), 0.35, 1.5) * env(0.35, 0.02, 0.2) * 0.25, 6.1, -0.3)
    add(box(note('A5'), 1.6), 6.5, -0.3, 0.35)
    # ---- plan 3 : l'éclosion, chaque pétale une note ----
    add(pad([note('G2'), note('D3'), note('A3'), note('E4')], 3.3, 1.0, 1.0), 6.9, 0, 0.4)
    scale = ['D5', 'E5', 'F#5', 'A5', 'B5', 'D6', 'E6', 'F#6', 'A6', 'B6']
    times = [6.9 + 0.55 + i * 0.17 for i in range(7)] + [6.9 + 0.55 + 6 * 0.17 * 0.6 + 0.35 + j * 0.1445 for j in range(3)]
    for i, (n_, t0) in enumerate(zip(scale, sorted(times))): add(box(note(n_), 1.8), t0, -0.4 + 0.08 * i, 0.32)
    add(whoosh(1.1, 1500, 7000) * 0.4, 8.9, 0.2, 0.35)                                           # le parfum
    add(flutter(0.9, 14, 0.25), 9.05, 0.6, 0.25)
    # ---- plan 4 : il boit enfin ----
    add(pad([note('D3'), note('A3'), note('F#4'), note('A4')], 3.6, 0.8, 1.2), 10.0, 0, 0.4)
    add(flutter(0.75, 16), 10.0, 0.5, 0.35)
    add(fwip(), 10.6, 0.1, 0.6)
    for k in range(8): add(plip(1200 + 120 * (k % 3)), 10.75 + k * 0.125, -0.1, 0.35)
    for k, n_ in enumerate(('F#6', 'A6', 'D7')): add(box(note(n_), 1.0), 11.0 + k * 0.28, 0.1, 0.22)
    add(gliss(700, 520, 0.4, 1.3) * env(0.4, 0.05, 0.2) * 0.15, 11.78, 0.1)
    for n_, t0 in (('A5', 11.95), ('D6', 12.4), ('F#6', 12.8)): add(box(note(n_), 1.6), t0, 0.4, 0.33)
    add(whoosh(0.45, 400, 4000), 13.15, 0.5, 0.5)
    # ---- plan 5 : le jardin ----
    tc = lambda c: 13.5 + (c - 11.6) * 4.2 / 5.4                                                  # temps composé du plan 5 → temps réel
    add(pad([note('D3'), note('A3'), note('D4'), note('F#4')], 5.6, 1.2, 1.8), 13.45, 0, 0.5)
    add(pad([note('B2'), note('F#3'), note('D4')], 2.0, 0.8, 1.0), 15.2, 0, 0.25)
    theme = [('F#5', 0.0), ('A5', 0.33), ('D6', 0.66), ('C#6', 1.33), ('B5', 1.66), ('A5', 2.0), ('F#5', 2.66), ('G5', 3.0), ('A5', 3.33)]
    for n_, t0 in theme: add(box(note(n_), 2.0), 13.55 + t0, 0.0, 0.3)
    blooms = [12.3, 12.45, 12.58, 12.72, 12.86, 13.0, 13.14, 13.27, 13.38, 13.5, 13.7, 13.82, 13.93, 14.04]
    for k, c in enumerate(blooms): add(box(note(['D6', 'E6', 'F#6', 'A6', 'B6'][k % 5]), 1.0, 1.3), tc(c), -0.6 + 1.2 * (k % 7) / 6, 0.14)
    for k in range(11): add(box(note(['A6', 'B6', 'D7', 'E7', 'F#7'][k % 5]), 0.8, 1.4), tc(14.35 + k * 0.105), -0.3 + 0.06 * k, 0.1)   # l'arche fleurit
    add(whoosh(1.6, 200, 1500) * env(1.6, 1.0, 0.4), tc(13.9), 0, 0.25)                         # le voile quitte la lune
    add(pad([note('D2'), note('A2'), note('D3'), note('F#3'), note('A3'), note('E4')], 3.2, 0.4, 2.4), tc(15.9), 0, 0.55)   # accord sous la lune
    add(box(note('D6'), 3.0), tc(15.95), 0, 0.35); add(box(note('A6'), 3.0), tc(15.98), 0.1, 0.22)
    add(box(note('F#6'), 2.5), 17.55, 0.0, 0.25); add(box(note('D7'), 2.0), 17.7, 0.1, 0.14)         # le carton
    # ---- sortie ----
    m = np.stack([L, R], 1); fade = np.clip((DUR - np.arange(N) / SR) / 0.6, 0, 1); m *= fade[:, None]
    m /= np.abs(m).max() / 10 ** (-1 / 20)
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype(np.int16).tobytes())
    print(out, f"{DUR} s")


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'mix.wav')
