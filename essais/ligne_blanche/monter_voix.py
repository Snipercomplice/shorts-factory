#!/usr/bin/env python3
"""Pose les phrases entières de la prise Kore (v1) : seules les pauses ENTRE les phrases changent ; écrit voix/voix_montee.wav et partition.json.
usage : python3 essais/ligne_blanche/monter_voix.py prise.mp3"""
import sys, os, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
# (début, fin dans la prise ; début dans le film)
PH = [(0, 1.95, .04), (2.10, 3.45, 2.0), (3.74, 5.80, 3.5), (6.0, 9.62, 5.95), (9.74, 11.55, 9.75), (11.60, 13.0, 12.2), (13.04, 15.75, 13.6), (15.90, 18.9, 16.5), (19.0, 22.5, 19.55), (22.58, 26.04, 22.9)]
DUR = 26.45
y = np.zeros(int(DUR * SR))
for a, b, t in PH:
    s = x[int(a * SR):int(b * SR)].copy(); n = int(.03 * SR); s[:n] *= np.linspace(0, 1, n); s[-n:] *= np.linspace(1, 0, n); i = int(t * SR); m = min(len(s), len(y) - i); y[i:i + m] += s[:m]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", f"{H}/voix/voix_montee.wav"], input=y.astype(np.float32).tobytes(), check=True)
f = lambda s: next(t + s - a for a, b, t in PH if a - .05 <= s < b)   # seconde de la prise -> seconde du film
ST = [(0, ["How long is one of", "*these white lines?"]), (2.2, ["Most people say", "*two feet."]), (3.82, ["Okay, let's", "*stand one up."]), (6.08, ["It's *ten feet."]), (7.94, ["As tall as a", "*basketball hoop."]), (9.84, ["And so are", "*all the others."]), (11.66, ["Now look at the truck", "*I'm following."]), (13.12, ["There's *one line", "between us,"]), (14.64, ["and one gap."]), (15.98, ["At sixty,"]), (16.82, ["I cross that in less than", "*half a second."]), (19.24, ["You want *seven."]), (20.60, ["That gives you", "*three whole seconds."]), (22.70, ["So count yours", "*on the next drive,"]), (24.42, ["then ask", "*whoever's with you..."])]
ST[3] = (6.08, ["*It's ten feet."]); ST[7] = (13.12, ["*There's one line", "between us,"]); ST[8] = (14.64, ["*and one gap."]); ST[11] = (19.24, ["*You want seven."])
st = [{"t": 0 if i == 0 else round(f(s), 2), "l": l} for i, (s, l) in enumerate(ST)]
for i, s in enumerate(st): s["f"] = st[i + 1]["t"] if i + 1 < len(st) else DUR
st[10]["f"] = round(f(19.24) - .16, 2)
ev = dict(gel=1.35, deux=f(2.78), exterieur=3.45, leve0=f(4.50), leve1=f(5.35) + .55, dix=f(6.32), panier=f(8.58), ball=f(9.04) + .1, toutes=f(9.84) + .1, camion=f(11.66) - .05, dessus=f(13.12) - .12, uneligne=f(13.32), untrou=f(14.96), fonce0=f(15.98) - .1, fonce=f(17.0), sept=f(19.24) - .15, trois=f(21.02), fin=f(22.70) - .1, reprise=25.25)
json.dump({"dur": DUR, "ev": {k: round(v, 3) for k, v in ev.items()}, "st": st}, open(f"{H}/partition.json", "w"), indent=1, ensure_ascii=False); print(ev)
