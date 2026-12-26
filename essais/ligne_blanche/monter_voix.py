#!/usr/bin/env python3
"""V2, le pari : pose les phrases entières des deux prises (elle : Kore, lui : Puck), écrit voix_v2/voix_montee.wav, les lèvres et partition.json.
usage : python3 essais/ligne_blanche/monter_voix.py elle.mp3 lui.mp3"""
import sys, os, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
lire = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
X = {"her": lire(sys.argv[1]), "him": lire(sys.argv[2])}; X = {k: v / np.sqrt((v[np.abs(v) > .01] ** 2).mean()) * .1 for k, v in X.items()}
DUR = 27.0
# (qui, début et fin dans la prise, début dans le film)
PH = [("him", 0, 1.32, .05), ("her", 0, 1.38, 1.45), ("him", 2.2, 3.22, 2.85), ("her", 1.82, 2.42, 3.85), ("him", 4.1, 5.95, 4.5), ("her", 2.98, 4.68, 7.1), ("him", 6.76, 9.4, 8.7), ("her", 5.2, 7.05, 11.35), ("him", 9.82, 11.5, 13.2),
      ("her", 7.26, 7.86, 14.95), ("her", 8.62, 11.18, 15.6), ("him", 12.32, 13.0, 18.35), ("her", 11.58, 13.6, 19.1), ("him", 13.42, 15.0, 21.3), ("her", 14.02, 14.9, 22.9), ("her", 15.24, 16.44, 23.75), ("her", 16.9, 17.8, 25.0), ("him", 15.2, 16.0, 26.05)]
P = {k: np.zeros(int(DUR * SR)) for k in X}
for w, a, b, t in PH:
    s = X[w][int(a * SR):int(b * SR)].copy(); n = int(.03 * SR); s[:n] *= np.linspace(0, 1, n); s[-n:] *= np.linspace(1, 0, n); i = int(t * SR); m = min(len(s), int(DUR * SR) - i); P[w][i:i + m] += s[:m]
y = P["her"] + P["him"]; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", f"{H}/voix_v2/voix_montee.wav"], input=y.astype(np.float32).tobytes(), check=True)
lev = {}
for w in P:
    h = SR // 30; e = np.array([np.sqrt((P[w][i * h:(i + 1) * h] ** 2).mean()) for i in range(int(DUR * 30))]); e = np.clip((e - .012) / .13, 0, 1) ** .7; lev[w] = [round(float(v), 2) for v in e]
f = lambda w, s: next(t + s - a for q, a, b, t in PH if q == w and a - .05 <= s < b)
ST = [("him", 0, ["How long is", "*that white line?"]), ("her", 0, ["*Two feet.", "Easy."]), ("him", 2.33, ["Loser buys", "*dinner?"]), ("her", 1.95, ["*Deal."]), ("him", 4.2, ["Okay."]), ("him", 5.25, ["*Stand up."]), ("her", 3.1, ["That is not", "*two feet."]), ("him", 6.9, ["*It's ten."]), ("him", 8.14, ["That's a", "*basketball hoop."]), ("her", 5.3, ["*And they're ALL", "like that?"]), ("him", 9.93, ["*Every single one."]), ("her", 7.4, ["Huh."]), ("her", 8.72, ["So how many lines", "*to that truck?"]), ("him", 12.44, ["*One."]), ("her", 11.7, ["At sixty, that's less than", "*half a second."]), ("him", 13.55, ["Okay, how many", "*do you want?"]), ("her", 14.13, ["*Seven."]), ("her", 15.34, ["That's", "*three seconds."]), ("her", 17.0, ["And you're", "*buying dinner."]), ("him", 15.3, ["*Double or nothing?"])]
st = []
for w, s, l in ST:
    fin = next(t + b - a for q, a, b, t in PH if q == w and a - .05 <= s < b)
    st.append({"t": 0 if not st else round(f(w, s), 2), "l": l, "f": round(fin + .25, 2)})
for i in range(len(st) - 1): st[i]["f"] = min(st[i]["f"], st[i + 1]["t"]) if st[i + 1]["t"] - st[i]["f"] < .25 else st[i]["f"]
ev = dict(gel=.75, deux=1.6, exterieur=4.45, leve0=f("him", 5.35), leve1=f("him", 5.35) + 1.25, dix=f("him", 7.05), panier=f("him", 8.55), ball=f("him", 8.55) + .55, toutes=f("her", 5.8), camion=14.85, dessus=17.0, uneligne=17.3, untrou=17.75, fonce0=19.05, fonce=f("her", 12.56), sept=22.75, trois=f("her", 15.62), fin=99, reprise=98)
pl = [(0, "A"), (1.38, "her", dict(gx=.55, smile=.7, skew=.6, bl=.5, br=.1, lid=.9, tilt=.04), None, dict(gx=.9, smile=.95, skew=.9, lid=.7, bl=.9, br=0), 2.2), (2.8, "him", dict(gx=-.7, smile=.8, skew=-.5, bl=.7, br=.1, lid=.92, tilt=-.04)), (3.76, "her", dict(gx=.7, smile=.9, skew=.4, bl=.2, br=.6, lid=.85, tilt=-.03)),
      (4.45, "C"), (6.95, "her", dict(gx=-.55, gy=-1, lid=1.32, bl=1, br=1, al=.1, ar=.1, open=.32, smile=-.2, tilt=-.05, dy=6), 1.15), (8.62, "C"), (14.85, "her", dict(gx=-.7, gy=-.2, lid=1, bl=.4, br=.4, smile=.1, tilt=-.02), 1.15, dict(gx=.85, gy=0, lid=.72, bl=.9, br=-.1, smile=.75, skew=.8, tilt=.05), 15.2), (15.62, "E"), (17.0, "F"),
      (18.22, "him", dict(gx=-.9, lid=1.15, bl=.7, br=.7, al=.28, ar=.28, smile=-.35, tilt=.04), 1.17, dict(gx=.6, gy=.1, lid=1.0, bl=.8, br=.8, al=.32, ar=.32, smile=-.55, tilt=.05), 18.78), (19.05, "G"), (21.15, "him", dict(gx=.5, lid=1.35, bl=1.1, br=1.1, al=.2, ar=.2, smile=-.3, tilt=.02), 1.15, dict(gx=-.8, lid=1.05, bl=.7, br=.7, al=.25, ar=.25, smile=-.1, tilt=-.03), 21.75), (22.75, "H"), (24.9, "her", dict(gx=.6, lunettes=1, smile=.85, skew=.7, bl=.5, br=.8, tilt=.05)), (25.98, "him", dict(gx=-.7, smile=.55, skew=-.4, bl=1.0, br=.2, lid=1.05, tilt=-.06))]
plans = []
for p in pl:
    d = {"t": p[0], "c": p[1]}
    if len(p) > 2: d["e"] = p[2]
    if len(p) > 3 and p[3]: d["z"] = p[3]
    if len(p) > 4: d["e2"], d["t2"] = p[4], p[5]
    plans.append(d)
for c in st:   # un sous-titre ne déborde pas sur le plan suivant une fois la phrase dite
    for p in plans:
        if c["f"] - .5 < p["t"] < c["f"] and p["t"] > c["t"] + .3: c["f"] = p["t"]
json.dump({"dur": DUR, "ev": {k: round(v, 3) for k, v in ev.items()}, "plans": plans, "st": st, "levres": lev}, open(f"{H}/partition.json", "w"), ensure_ascii=False)
print({k: round(v, 2) for k, v in ev.items()})
