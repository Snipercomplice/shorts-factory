#!/usr/bin/env python3
"""Bruitages fabriqués maison (synthèse numpy, aucune licence ni crédit) pour ce que le pack libre n'a pas.
  python3 tools/sfx_maison.py [dossier]      # défaut : /mnt/project-files/son/pack_v1/norm (ou $SOUND_PACK)

Écrit des WAV mono 44,1 kHz, crête 0,98, préfixés « maison_ » (s'utilisent par leur nom dans `son.cues[].file`) :
  maison_clunk     choc métallique lourd et court (verrou de stationnement qui reçoit la voiture, ép. 32) :
                   coup sourd 60-90 Hz + partiels métalliques amortis + bruit filtré, 0,9 s
  maison_ratchet   cliquetis d'un levier de frein de stationnement qu'on tire (6 crans), 0,5 s
  maison_rewind    rembobinage de bande : souffle qui monte en sifflant + crépitement, 1,0 s
  maison_click     petit clic mécanique sec (sélecteur qui entre en P sans charge), 0,12 s
Graine fixe : le même fichier à chaque lancement."""
import os
import sys

import numpy as np
import soundfile as sf

SR = 44100
rng = np.random.default_rng(32)


def t_(d):
    return np.arange(int(d * SR)) / SR


def lowpass(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); p = 0.0
    for i, v in enumerate(x):
        p = (1 - a) * v + a * p; y[i] = p
    return y


def norm(x, peak=0.98):
    return (x / (np.abs(x).max() + 1e-9) * peak).astype(np.float32)


def clunk():
    t = t_(0.9)
    thud = np.sin(2 * np.pi * (85 * t - 20 * t ** 2)) * np.exp(-t * 11)
    metal = sum(a * np.sin(2 * np.pi * f * t + rng.random() * 6) * np.exp(-t * k)
                for f, a, k in [(612, .35, 22), (1340, .25, 30), (2110, .18, 38), (3470, .10, 50)])
    n = lowpass(rng.standard_normal(len(t)), 1800) * np.exp(-t * 40) * 1.6
    body = np.sin(2 * np.pi * 47 * t) * np.exp(-t * 6) * 0.5          # la caisse qui encaisse
    x = thud * 1.0 + metal + n + body
    x[: int(0.003 * SR)] *= np.linspace(0, 1, int(0.003 * SR))
    return norm(np.tanh(x * 4.0))   # saturé : plus de corps à crête égale (le mixage cale la crête des bruitages)


def click_at(n, at, f=3200, k=180, amp=1.0):
    t = t_(0.04)
    c = (np.sin(2 * np.pi * f * t) + 0.6 * rng.standard_normal(len(t))) * np.exp(-t * k) * amp
    i = int(at * SR); n[i:i + len(c)] += c[: max(0, len(n) - i)]


def ratchet():
    n = np.zeros(int(0.5 * SR))
    for k in range(6):
        click_at(n, 0.02 + k * 0.055 + 0.004 * rng.random(), f=2600 + 300 * rng.random(), amp=0.7 + 0.06 * k)
    return norm(n)


def rewind():
    t = t_(1.0)
    f = 900 + 2600 * t ** 1.4
    whistle = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    hiss = lowpass(rng.standard_normal(len(t)), 5000) * 0.6
    flutter = 1 + 0.35 * np.sin(2 * np.pi * 23 * t)
    env = np.minimum(1, t / 0.08) * np.minimum(1, (1 - t) / 0.12)
    x = (whistle + hiss) * flutter * env
    for k in range(14):
        click_at(x, 0.05 + k * 0.065, f=1800, k=400, amp=0.25)
    return norm(x, 0.9)


def click():
    n = np.zeros(int(0.12 * SR)); click_at(n, 0.005, f=2200, k=260)
    t = t_(0.12); n += np.sin(2 * np.pi * 180 * t) * np.exp(-t * 60) * 0.3
    return norm(n, 0.9)


def main(out):
    os.makedirs(out, exist_ok=True)
    for name, fn in [("maison_clunk", clunk), ("maison_ratchet", ratchet), ("maison_rewind", rewind), ("maison_click", click)]:
        p = os.path.join(out, name + ".wav"); sf.write(p, fn(), SR); print(p)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("SOUND_PACK") or "/mnt/project-files/son/pack_v1/norm")
