#!/usr/bin/env python3
"""Reel « ta clé ferme toutes les vitres » (en_ep106_keywindows). Monte la voix choisie (C/voix.mp3 = prise C, Kore,
style vide ; la prise A, première au classement de spectateur.py, est écartée : « still down » y est entendu « still bound »
par deux modèles Whisper, sur la phrase d'accroche). Une coupe par phrase, chaque bord recalé sur le creux d'énergie
le plus proche entre deux mots. Trou de 3,0 s après « Which button? » (3-2-1 sur la clé), 1,6 s après « I hold it. »
(l'anneau se remplit sous le pouce, la vitre commence à monter), 0,6 s avant « Not tonight. » (les vitres redescendent).
Mots : openai-whisper small.en (C/mots.json), raccordés au script mot pour mot.
Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX, window.SUBS, window.MOTS).
Usage : python3 montage.py"""
import subprocess, json, numpy as np

PRISE = "C"
# (premier mot, dernier mot, blanc avant) : indices dans C/mots.json
SEG = [(0, 1, 0.1), (2, 6, 0.25), (7, 15, 0.3), (16, 23, 0.2), (24, 25, 0.25), (26, 26, 3.0), (27, 32, 0.3),
       (33, 34, 0.25), (35, 36, 0.1), (37, 38, 0.1), (39, 40, 0.35), (41, 43, 0.08), (44, 46, 1.6), (47, 51, 0.1),
       (52, 54, 0.1), (55, 56, 0.35), (57, 57, 0.12), (58, 60, 0.15), (61, 63, 0.45), (64, 68, 0.1), (69, 70, 0.5)]
TAIL = 0.9
# relecture séparée du 26/11 (grave) : « Which button? » posait une devinette dont la réponse (« Lock ») est évidente ;
# la phrase est retirée à la voix (segment 4, temps gardé) et la question écrite devient « How? » (le maintien ne se devine pas)
MUETS = {4}
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{PRISE}/voix.mp3", "-f", "s16le", "-ac", "1", "-ar", "48000", "-"],
                     capture_output=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; SR = 48000; DUR = len(x) / SR
W = json.load(open(f"{PRISE}/mots.json"))
SCRIPT = " ".join(l["text"] for l in json.load(open(f"{PRISE}/script.json"))["lines"]).split()
assert len(W) == len(SCRIPT), (len(W), len(SCRIPT))


def rms(t):
    i = int(t * SR); return float(np.sqrt(np.mean(x[max(0, i - 240):i + 240] ** 2) + 1e-12))


def creux(lo, hi):
    c = np.arange(lo, hi, 0.005); return float(min(c, key=rms)) if len(c) else lo


SEUIL = 0.012   # ≈ −38 dBFS : en dessous, silence entre deux mots
def fin_voix(t0, hi):   # premier instant après t0 où l'énergie reste sous le seuil 60 ms, + 120 ms (fricatives finales : « porch »)
    t = t0
    while t < hi:
        if all(rms(t + k * 0.01) < SEUIL for k in range(6)): return min(hi, t + 0.12)
        t += 0.01
    return hi
def debut_voix(t0, lo):   # dernier instant avant t0 où l'énergie est encore sous le seuil, − 40 ms
    t = t0
    while t > lo:
        if all(rms(t - k * 0.01) < SEUIL for k in range(6)): return max(lo, t - 0.04)
        t -= 0.01
    return lo
bords = []
for i, (a, b, _) in enumerate(SEG):
    lo = W[a - 1]["e"] if a else 0.0
    s = debut_voix(W[a]["s"] + 0.05, lo) if a else 0.0
    hi = W[b + 1]["s"] if b + 1 < len(W) else DUR
    e = fin_voix(W[b]["e"] - 0.08, hi)
    bords.append((round(s, 3), round(e, 3)))
t = 0.0; filt = []; ins = []; mots = []
for i, ((a, b, gap), (s, e)) in enumerate(zip(SEG, bords)):
    t += gap; d = e - s
    for k in range(a, b + 1):
        s0 = min(d, max(0, W[k]["s"] - s)); e0 = min(d, max(s0 + 0.05, W[k]["e"] - s))
        mots.append({"w": SCRIPT[k], "t": round(t + s0, 3), "f": round(t + e0, 3)})
    if i in MUETS: filt.append(f"aevalsrc=0:d={d:.3f}:s=48000:c=mono[s{i}]")   # phrase retirée, temps gardé (le film ne bouge pas)
    else: filt.append(f"[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.012,afade=t=out:st={d - 0.03:.3f}:d=0.03[s{i}]")
    filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins += [f"[g{i}]", f"[s{i}]"]; t += d
filt.append(f"aevalsrc=0:d={TAIL}:s=48000:c=mono[gz]"); ins.append("[gz]")
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{PRISE}/voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]",
                "-ac", "1", "-ar", "48000", "voix_montee.wav"], check=True)
T = round(t, 3)
json.dump({"end": T, "mots": mots, "seg": bords}, open("reperes.json", "w"), indent=1)


def at(i):
    return mots[i]


# repères nommés (indices de mots du script)
V = {"pouring": at(1)["t"], "and": at(2)["t"], "down": at(6)["t"], "run": at(11)["t"], "but": at(16)["t"], "key": at(18)["t"],
     "here": at(23)["f"], "which": at(24)["t"], "buttonEnd": at(25)["f"], "lock": at(26)["t"], "lockEnd": at(26)["f"],
     "tapped": at(28)["t"], "doors": at(33)["t"], "lights": at(35)["t"], "thats": at(37)["t"], "itEnd": at(38)["f"],
     "thisTime": at(39)["t"], "hold": at(42)["t"], "holdEnd": at(43)["f"], "inside": at(44)["t"], "motor": at(49)["t"],
     "kicks": at(50)["t"], "on": at(52)["t"], "everyDoor": at(54)["t"], "every": at(55)["t"], "shut": at(57)["t"],
     "from": at(58)["t"], "porch": at(60)["t"], "holdU": at(61)["t"], "unlock": at(62)["t"], "andThey": at(64)["t"],
     "come": at(67)["t"], "downEnd": at(68)["f"], "not": at(69)["t"], "tonight": at(70)["t"], "tonightEnd": at(70)["f"],
     "end": T + TAIL}
grp = []; cur = []
STOP = {"my", "the", "a", "and", "i", "i've", "it", "in", "to", "on", "from", "they", "this"}
for i, m in enumerate(mots):
    if any(SEG[j][0] <= i <= SEG[j][1] for j in MUETS): continue
    cur.append(m)
    nxt_end = i + 1 < len(mots) and mots[i + 1]["w"][-1] in ".,?"
    if m["w"][-1] in ".,?" or (len(cur) >= 4 and m["w"].lower() not in STOP and not (nxt_end and len(cur) < 5)) or len(cur) == 5:
        grp.append([cur[0]["t"], cur[-1]["f"], " ".join(c["w"] for c in cur)]); cur = []
if cur: grp.append([cur[0]["t"], cur[-1]["f"], " ".join(c["w"] for c in cur)])
open("../reperes.js", "w").write("// écrit par voix/montage.py\nwindow.VOIX = " + json.dumps(V) + ";\nwindow.SUBS = " + json.dumps(grp)
                                 + ";\nwindow.MOTS = " + json.dumps(mots) + ";\n")
print("durée", T + TAIL, "s"); print(json.dumps(grp, ensure_ascii=False))
