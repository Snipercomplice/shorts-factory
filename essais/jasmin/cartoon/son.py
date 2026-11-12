#!/usr/bin/env python3
"""Bande son du film jasmin (film.html, 19 s) : cordes, harpe, verre, vent et grillons, tout synthétisé (numpy), sans voix.
  python3 essais/jasmin/cartoon/son.py mix.wav
  python3 essais/jasmin/cartoon/son.py mix.wav --preprod      # piste temporaire de l'animatic (variante PREPROD de film.html, 17,6 s)
  bash tools/export.sh film_muet.mp4 mix.wav Jasmin dossier      # loudnorm −14 LUFS et fichiers par plateforme
Aucun échantillon extérieur : aucune licence, aucun crédit. Les instants viennent de film.html (window.SHOTS et
les temps de chaque plan, rappelés ci-dessous) ; si l'on retouche le film, on retouche ces temps.
Plan 1 0-3,9 s jeu (pizzicati) ; plan 2 3,9-6,9 s coucher (nappe chaude qui s'éteint, frisson quand le bouton s'éveille) ;
plan 3 6,9-10 s éclosion (chaque pétale = une note qui monte) ; plan 4 10-13,5 s tendresse (il boit) ; plan 5 13,5-19 s
le thème entier, cascade des bouquets, accord final sous la lune, carton."""
import sys, wave
import numpy as np

PP = '--preprod' in sys.argv                          # mêmes décalages que film.html : plan 1 raccourci de 1 s, plan 4 de 0,4 s
SR, DUR = 48000, (17.6 if PP else 19.0)
rng = np.random.default_rng(7)
N = int(SR * DUR)
L = np.zeros(N); R = np.zeros(N)
A4 = 440.0
def hz(semi): return A4 * 2 ** (semi / 12)          # demi-tons depuis la4
D = {n: i for i, n in enumerate(['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'])}
def note(name):                                      # 'D5', 'F#4'…
    oc = int(name[-1]); return hz(D[name[:-1]] - 9 + (oc - 4) * 12)


def add(x, t0, pan=0.0, gain=1.0):
    if PP:
        if 2.5 <= t0 < 3.75: return                   # les deux contacts n'existent plus
        t0 -= 0.0 if t0 < 2.5 else 1.0 if t0 < 13.1 else 1.4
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


# ---------------- timbres « élégants » (version du 12/11 : plus de bruitages comiques) ----------------
def harp(f, d=2.4, soft=1.0):                         # harpe / piano feutré : attaque douce, partiels qui s'éteignent vite
    t = tt(d); e = np.exp(-t * 1.6) * np.clip(t / 0.008, 0, 1)
    y = sum(a * np.sin(2 * np.pi * f * k * (1 + 0.0004 * k * k) * t) * np.exp(-t * (1.5 + 2.2 * k)) for k, a in ((1, 1.0), (2, 0.45 * soft), (3, 0.18 * soft), (4, 0.08 * soft)))
    return e * y
def strings(chord, d, att=1.2, rel=1.6):              # cordes : harmoniques en 1/n, vibrato lent, chœur
    t = tt(d); e = np.minimum(np.clip(t / att, 0, 1), np.clip((d - t) / rel, 0, 1)) ** 2
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t) * np.clip(t / 1.5, 0, 1); y = 0
    for f in chord:
        for dt in (-0.004, 0.0, 0.004):
            ph = 2 * np.pi * np.cumsum(f * (1 + dt) * vib) / SR
            y = y + sum(np.sin(k * ph + k) / k ** 1.6 for k in range(1, 7))
    return e * y / (3 * len(chord))
def glass(chord, d, att=0.6, rel=1.4):                # verre / harmonique aiguë : la lune, la nuit
    t = tt(d); e = np.minimum(np.clip(t / att, 0, 1), np.clip((d - t) / rel, 0, 1)) ** 2
    return e * sum(np.sin(2 * np.pi * f * t + i) * (0.6 + 0.4 * np.sin(2 * np.pi * (0.3 + 0.1 * i) * t)) for i, f in enumerate(chord)) / len(chord)
def wind(d, lo=150, hi=900): t = tt(d); return noise(d, lo, hi) * (0.55 + 0.45 * np.sin(2 * np.pi * 0.23 * t + 1)) * env(d, 1.0, 1.0)
def crickets(d, f=4300):                              # grillons du soir : trilles régulières, très bas
    t = tt(d); trill = (np.sin(2 * np.pi * 30 * t) > 0.2) * ((t * 1.7) % 1 < 0.45)
    return np.sin(2 * np.pi * f * t) * trill * env(d, 1.2, 0.8)
def wings(d, rate=11): t = tt(d); return noise(d, 200, 1100) * (0.5 + 0.5 * np.sin(2 * np.pi * rate * t)) ** 3 * env(d, 0.15, 0.3)


def main(out):
    N_ = note
    # fond continu : un même souffle de vent du début à la fin (homogène), les grillons arrivent avec le soir
    add(wind(DUR), 0.0, 0.0, 0.10)
    add(crickets(13.5, 4300), 5.6, -0.6, 0.018); add(crickets(13.0, 4700), 6.2, 0.6, 0.014)
    # ---- plan 1 : l'attente (une question, pas une blague) ----
    add(strings([N_('B2'), N_('F#3'), N_('D4')], 4.2, 1.0, 1.0), 0.0, 0, 0.30)
    for n_, t0 in (('F#4', 0.25), ('B4', 0.75), ('C#5', 1.25), ('D5', 1.9), ('C#5', 2.55), ('A4', 3.2)):   # motif suspendu
        add(harp(N_(n_), 2.6), t0, 0.15, 0.36)
    add(wings(0.8), 0.0, 0.5, 0.10); add(wings(0.6), 2.4, 0.4, 0.08)
    add(harp(N_('B2'), 1.4, 0.4), 2.55, -0.2, 0.22); add(harp(N_('B2'), 1.4, 0.4), 3.10, -0.2, 0.26)   # les deux contacts : notes graves feutrées
    # ---- plan 2 : le soleil descend, la lune se lève ----
    add(strings([N_('G2'), N_('D3'), N_('B3'), N_('F#4')], 2.4, 0.9, 1.0), 3.8, 0, 0.32)              # lumière chaude
    for n_, t0 in (('B4', 4.0), ('A4', 4.55), ('F#4', 5.1)): add(harp(N_(n_), 2.4), t0, -0.2, 0.32)    # le soleil descend
    add(wings(1.0) * np.linspace(1, 0, int(1.0 * SR)), 4.7, 0.5, 0.08)
    add(strings([N_('E2'), N_('B2'), N_('G3'), N_('D4')], 1.8, 0.6, 1.0), 5.4, 0, 0.30)               # il a disparu
    add(glass([N_('D6'), N_('A6'), N_('E7')], 2.6, 0.7, 1.6), 5.65, 0.4, 0.13)                         # la lune se lève
    add(harp(N_('D5'), 2.6), 5.75, 0.4, 0.30); add(harp(N_('A5'), 2.6), 6.05, 0.4, 0.26)
    add(harp(N_('E5'), 2.0), 6.35, 0.0, 0.22)                                                           # le bouton frémit
    # ---- plan 3 : l'éclosion, un pétale = une note, arpège qui monte ----
    add(strings([N_('D3'), N_('A3'), N_('E4'), N_('F#4')], 3.5, 1.4, 1.2), 6.85, 0, 0.34)
    scale = ['D4', 'F#4', 'A4', 'B4', 'D5', 'E5', 'F#5', 'A5', 'B5', 'D6']
    times = [6.9 + 0.55 + i * 0.17 for i in range(7)] + [6.9 + 0.55 + 6 * 0.17 * 0.6 + 0.35 + j * 0.1445 for j in range(3)]
    for i, (n_, t0) in enumerate(zip(scale, sorted(times))): add(harp(N_(n_), 2.8), t0, -0.4 + 0.08 * i, 0.26)
    add(glass([N_('A5'), N_('E6'), N_('F#6')], 2.0, 0.6, 1.2), 8.7, 0.2, 0.08)                         # le parfum
    # ---- plan 4 : il revient et boit ----
    add(strings([N_('B2'), N_('F#3'), N_('D4'), N_('A4')], 1.9, 0.8, 0.8), 10.0, 0, 0.30)
    add(wings(0.8), 10.0, 0.5, 0.08)
    for n_, t0 in (('F#5', 10.75), ('E5', 11.15), ('D5', 11.55), ('A5', 12.1)): add(harp(N_(n_), 2.4), t0, 0.1, 0.30)   # il boit : mélodie tendre
    add(strings([N_('G2'), N_('D3'), N_('B3'), N_('F#4')], 1.8, 0.6, 1.0), 11.8, 0, 0.30)
    for n_, t0 in (('B5', 12.45), ('D6', 12.85)): add(harp(N_(n_), 2.2), t0, 0.4, 0.26)                  # il découvre les autres fleurs
    add(wind(0.9, 300, 1800) * 0.6, 12.95, 0.4, 0.12)                                                    # son envol, un souffle
    # ---- plan 5 : le jardin ----
    tc = lambda c: 13.5 + (c - 11.6) * 4.2 / 5.4
    add(strings([N_('D2'), N_('A2'), N_('D3'), N_('F#3'), N_('A3'), N_('E4')], 5.6, 1.0, 2.0), 13.4, 0, 0.38)
    theme = [('F#5', 0.0), ('A5', 0.45), ('D6', 0.9), ('C#6', 1.6), ('B5', 2.05), ('A5', 2.5)]
    for n_, t0 in theme: add(harp(N_(n_), 2.8), 13.6 + t0, 0.0, 0.28)
    blooms = [12.3, 12.58, 12.86, 13.14, 13.38, 13.7, 13.93]
    for k, c in enumerate(blooms): add(harp(N_(['D6', 'E6', 'F#6', 'A6', 'B6'][k % 5]), 1.6, 0.5), tc(c), -0.6 + 1.2 * (k % 7) / 6, 0.09)
    add(glass([N_('D6'), N_('F#6'), N_('A6'), N_('E7')], 3.4, 1.0, 2.0), tc(14.4), 0, 0.10)          # l'arche fleurit
    add(strings([N_('G2'), N_('D3'), N_('B3'), N_('F#4'), N_('A4')], 2.6, 0.8, 1.6), 16.4, 0, 0.26)   # le carton : Worth the wait.
    add(harp(N_('D5'), 3.0), 16.6, 0.0, 0.28); add(harp(N_('A5'), 3.0), 16.75, 0.1, 0.22); add(harp(N_('F#6'), 2.5), 17.3, 0.0, 0.18)
    # ---- sortie ----
    m = np.stack([L, R], 1); fade = np.clip((DUR - np.arange(N) / SR) / 0.6, 0, 1); m *= fade[:, None]
    m /= np.abs(m).max() / 10 ** (-1 / 20)
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype(np.int16).tobytes())
    print(out, f"{DUR} s")


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'mix.wav')
