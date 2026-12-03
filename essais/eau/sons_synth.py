#!/usr/bin/env python3
"""Sources de secours de la bande-son de l'eau (v4, 3/12/2026) : quand les enregistrements Mixkit de
/mnt/project-files/son/ ne sont pas là (projet sans la banque de sons, réseau fermé), `son.py` prend ces sons faits en
numpy, comme les câbles (essais/cables_minutes/son.py). Aucun enregistrement, aucun crédit, aucune musique de tiers.
L'eau = une foule de petites bulles (sinus brefs dont la hauteur monte) sur un souffle filtré ; le verre et les clés =
partiels amortis ; la vitre = moteur électrique (série harmonique + sifflement d'engrenage). La respiration et
l'inspiration de l'original ne sont pas refaites : un souffle humain de synthèse sonne faux, le creux reste sous l'eau.
  from sons_synth import source, nappe_film"""
import numpy as np
from son_canvas import SR, bande, ss, rms

st = lambda y: np.stack([y, y], 1)
pic = lambda y, v=0.7: y / (np.abs(y).max() or 1) * v


def bulles(dur, taux, f_lo, f_hi, tau_lo, tau_hi, seed, glisse=0.3):
    n = int(dur * SR); y = np.zeros((n, 2)); rng = np.random.default_rng(seed)
    for _ in range(int(dur * taux)):
        t0 = rng.random() * dur; f = f_lo * (f_hi / f_lo) ** rng.random(); tau = rng.uniform(tau_lo, tau_hi)
        L = int(min(6 * tau, dur - t0) * SR)
        if L < 16: continue
        u = np.arange(L) / SR; g = np.sin(2 * np.pi * f * (u + glisse * u * u / (2 * tau))) * np.exp(-u / tau) * np.minimum(1, u / 0.0008)
        a = rng.random() ** 2; p = 0.2 + 0.6 * rng.random(); i = int(t0 * SR)
        y[i:i + L, 0] += g * a * (1 - p); y[i:i + L, 1] += g * a * p
    return y


def lent(n, f, seed):
    """Enveloppe lente et irrégulière entre 0 et 1 (bruit lissé)."""
    rng = np.random.default_rng(seed); k = max(4, int(n / SR * f * 4) + 4); pts = rng.random(k)
    x = np.interp(np.linspace(0, k - 1, n), np.arange(k), pts); return x


def souffle(n, lo, hi, seed): return bande(np.random.default_rng(seed).standard_normal((n, 2)), lo, hi)


def eau_qui_coule(dur=12.0):
    n = int(dur * SR); s = souffle(n, 300, 5000, 11); s *= (0.45 + 0.55 * lent(n, 2.5, 12))[:, None]
    b = bulles(dur, 75, 400, 3500, 0.004, 0.02, 13); return pic(s / rms(s) * 0.5 + b / rms(b))


def bulles_longues(dur=5.0): return pic(bulles(dur, 18, 120, 900, 0.015, 0.06, 21, 0.5))


def sous_leau(dur=5.5):
    n = int(dur * SR); s = souffle(n, 40, 420, 31); s *= (0.6 + 0.4 * lent(n, 0.8, 32))[:, None]
    b = bulles(dur, 6, 90, 350, 0.03, 0.1, 33, 0.5); return pic(s / rms(s) + 0.5 * b / rms(b))


def bulles_profondes(dur=2.0):
    n = int(dur * SR); b = bulles(dur, 28, 70, 700, 0.02, 0.08, 41, 0.6); s = souffle(n, 60, 300, 42)
    return pic(b / rms(b) + 0.5 * s / rms(s))


def gerbe(dur, lo, hi, attaque, declin, seed, coup=0.0):
    n = int(dur * SR); u = np.arange(n) / SR; env = np.minimum(1, u / attaque) * np.exp(-u / declin)
    y = souffle(n, lo, hi, seed); y = y / rms(y) * env[:, None]
    g = bulles(dur, 90, 700, 5000, 0.003, 0.012, seed + 1); y += 0.5 * g / rms(g) * (np.minimum(1, u / 0.02) * np.exp(-u / (2.2 * declin)))[:, None]
    if coup: y += st(coup * np.sin(2 * np.pi * (45 * u + 40 * 0.12 * (1 - np.exp(-u / 0.12)))) * np.exp(-u / 0.14))
    return pic(y)


def cles(dur=1.3, seed=51):
    n = int(dur * SR); y = np.zeros(n); rng = np.random.default_rng(seed)
    for t0 in np.sort(rng.uniform(0.1, 1.0, 14)):
        f = rng.uniform(2600, 6800); L = n - int(t0 * SR); u = np.arange(L) / SR
        g = sum(np.sin(2 * np.pi * f * r * u + rng.random() * 6.28) * np.exp(-u * rng.uniform(25, 60)) for r in (1, 1.47, 2.09))
        y[int(t0 * SR):] += g * rng.uniform(0.3, 1) * np.minimum(1, u / 0.0005)
    return pic(st(y))


def verre_marteau(dur=0.3):
    n = int(dur * SR); u = np.arange(n) / SR
    y = 1.4 * bande(np.random.default_rng(61).standard_normal(n), 1500, 8000) * np.exp(-u * 400)
    y += sum(a * np.sin(2 * np.pi * f * u) * np.exp(-u * d) for f, a, d in ((1900, 1, 90), (3300, 0.7, 110), (5200, 0.5, 140), (420, 0.8, 60)))
    return pic(st(y * np.minimum(1, u / 0.0003)), 0.9)


def verre_metal(dur=0.6):
    n = int(dur * SR); u = np.arange(n) / SR
    y = sum(a * np.sin(2 * np.pi * f * u + f) * np.exp(-u * d) for f, a, d in ((2300, 1, 12), (3700, 0.8, 15), (4900, 0.6, 18), (6200, 0.4, 22)))
    return pic(st(y * np.minimum(1, u / 0.0003)))


def interrupteur_tap(dur=0.3):
    n = int(dur * SR); u = np.arange(n) / SR
    y = bande(np.random.default_rng(71).standard_normal(n), 1500, 6000) * np.exp(-u * 170) / 0.3 + 0.6 * np.sin(2 * np.pi * 950 * u) * np.exp(-u * 80)
    return pic(st(y), 0.5)


def vitre_electrique(dur=1.5):
    n = int(dur * SR); u = np.arange(n) / SR; f = 185 * (0.8 + 0.2 * ss(0, 0.18, u)); ph = 2 * np.pi * np.cumsum(f) / SR
    y = sum(np.sin(k * ph + k * k) / k for k in range(1, 16)) + 0.25 * np.sin(7.83 * ph) + 0.5 * bande(np.random.default_rng(81).standard_normal(n), 800, 4000) / 0.3
    y *= 1 + 0.1 * np.sin(2 * np.pi * 27 * u); return pic(st(bande(y, 300, 5000)), 0.5)


def silence(dur=2.0): return np.zeros((int(dur * SR), 2))


SOURCES = {
    "eau_qui_coule.wav": eau_qui_coule, "bulles_longues.wav": bulles_longues, "sous_leau.wav": sous_leau, "bulles_profondes.wav": bulles_profondes,
    "plongeon.wav": lambda: gerbe(1.2, 80, 6000, 0.003, 0.22, 91, coup=1.2), "vague_eclabousse.wav": lambda: gerbe(1.2, 400, 8000, 0.004, 0.25, 93),
    "eclabousse.wav": lambda: gerbe(1.5, 300, 7000, 0.004, 0.35, 95), "cles.wav": cles, "verre_marteau.wav": verre_marteau, "verre_metal.wav": verre_metal,
    "interrupteur_tap.wav": interrupteur_tap, "vitre_electrique.wav": vitre_electrique, "respiration.wav": lambda: silence(6.0), "souffle_surpris.wav": silence,
}
_cache = {}


def source(nom):
    if nom not in _cache: _cache[nom] = SOURCES[nom]()
    return _cache[nom].copy()


def nappe(notes, n, seed):
    """Nappe douce : sinus légèrement désaccordés, souffle lent (même écriture que les câbles). Notre composition."""
    u = np.arange(n) / SR; rng = np.random.default_rng(seed); L = np.zeros(n); R = np.zeros(n)
    for f in notes:
        for dt, ch in ((-0.25, L), (0.25, R), (0.0, L), (0.0, R)):
            ch += np.sin(2 * np.pi * (f * (1 + dt / 100)) * u + rng.random() * 6.28) * (0.75 + 0.25 * np.sin(2 * np.pi * (0.11 + 0.07 * rng.random()) * u + rng.random() * 6.28))
            ch += 0.25 * np.sin(2 * np.pi * 2 * f * u + rng.random() * 6.28)
    y = np.stack([L, R], 1); return y / rms(y)


def nappe_film(n, t_ouvre):
    """Ré-la-ré sombre pendant la noyade ; l'accord s'ouvre (sol-ré-sol-si) quand on crève la surface."""
    u = np.arange(n) / SR; k = ss(t_ouvre - 0.1, t_ouvre + 0.25, u)[:, None]
    return nappe([146.83, 220.0, 293.66], n, 2) * (1 - k) + nappe([196.0, 293.66, 392.0, 493.88], n, 4) * k
