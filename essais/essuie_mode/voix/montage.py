#!/usr/bin/env python3
"""Reel « le mode caché des essuie-glaces » (en_ep107_wipermode). Monte la voix (narr/voix.mp3 = prise B, Kore,
gemini-3.8-flash-tts, style vide, 28,6 s brut, mot pour mot). Une coupe par phrase, bords recalés sur le creux
d'énergie le plus proche (± 0,12 s) ; les blancs entre phrases sont réécrits (GAPS) : courts partout (R26), un temps
avant « So how » (la question se resserre) et avant « My car » (on passe dans l'habitacle), et un trou de 0,62 s entre « the arm » et « chips » : l'éclat
y tombe seul, sans voix dessus (ecoute_mix : un choc posé sur la voix ne se détache pas). Tempo 1,0.
Mots : openai-whisper small.en (narr/mots.json), raccordés au script mot pour mot. Sortie : voix_montee.wav, reperes.json, ../reperes.js.
Usage : python3 montage.py"""
import subprocess, json, numpy as np
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "narr/voix.mp3", "-f", "s16le", "-ac", "1", "-ar", "48000", "-"], capture_output=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; SR = 48000; DUR = len(x) / SR
def rms(t): i = int(t * SR); return float(np.sqrt(np.mean(x[max(0, i - 240):i + 240] ** 2) + 1e-12))
def snap(t, lo, hi): c = [t + k * 0.01 for k in range(-12, 13) if lo <= t + k * 0.01 <= hi]; return min(c, key=rms) if c else t
W = json.load(open("narr/mots.json"))
SCRIPT = " ".join(l["text"] for l in json.load(open("narr/script.json"))["lines"]).split()
assert len(W) == len(SCRIPT), (len(W), len(SCRIPT))
# phrases = groupes de mots jusqu'à . ? !
PH = []; cur = []
for i, s in enumerate(SCRIPT):
    cur.append(i)
    if s[-1] in ".?!" or (i + 1 < len(SCRIPT) and SCRIPT[i + 1] == "chips" and SCRIPT[i] == "arm"): PH.append(cur); cur = []
if cur: PH.append(cur)
# blanc AVANT chaque phrase (s)
GAPS = {0: 0.08}
DEF = 0.28
SPECIAL = {"chips": 0.62, "So": 0.45, "My": 0.55, "Smart.": 0.3, "Three": 0.32}
SEG = []
for k, ph in enumerate(PH):
    a = W[ph[0]]["s"] - 0.05; b = W[ph[-1]]["e"] + 0.09
    lo = W[PH[k - 1][-1]]["e"] if k else 0.0; hi = W[PH[k + 1][0]]["s"] if k + 1 < len(PH) else DUR
    a = snap(max(lo, a), lo, a + 0.05); b = snap(min(hi, b), b - 0.05, hi)
    first = SCRIPT[ph[0]]
    gap = GAPS.get(k, SPECIAL.get(first, DEF))
    if first == "Three" and k > 6: gap = 0.42
    SEG.append((round(max(0, a), 3), round(b, 3), gap, ph))
t = 0.0; filt = []; ins = []; mots = []
for i, (a, b, gap, ph) in enumerate(SEG):
    t += gap; d = b - a
    for j in ph:
        w = W[j]; s0 = min(d, max(0, w["s"] - a)); e0 = min(d, max(s0 + 0.05, w["e"] - a))
        mots.append({"w": SCRIPT[j], "t": round(t + s0, 3), "f": round(t + e0, 3)})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.012,afade=t=out:st={d-0.03:.3f}:d=0.03[s{i}]")
    filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins += [f"[g{i}]", f"[s{i}]"]; t += d
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "narr/voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "-ar", "48000", "voix_montee.wav"], check=True)
T = round(t, 3)
json.dump({"end": T, "mots": mots, "seg": [s[:3] for s in SEG]}, open("reperes.json", "w"), indent=1)
def at(word, n=1, end=False):
    k = 0
    for m in mots:
        if m["w"].strip(".,:?!…").lower() == word.lower():
            k += 1
            if k == n: return m["f"] if end else m["t"]
    raise KeyError(word)
V = {"snow": at("snow"), "pull": at("pull"), "up": at("up"), "like": at("like"), "right": at("right"), "smart": at("smart"),
     "freeze": at("freeze"), "but": at("but"), "hide": at("hide"), "under": at("under"), "pull2": at("pull", 2), "chips": at("chips"),
     "paint": at("paint"), "three": at("three"), "row": at("row", end=True), "so2": at("so", 2), "out": at("out"), "my": at("my", 2),
     "hidden": at("hidden"), "mode": at("mode"), "engine": at("engine"), "off": at("off"), "push": at("push"), "stalk": at("stalk"),
     "hold": at("hold"), "holdEnd": at("hold", end=True), "climb": at("climb"), "glass": at("glass", 2), "outFrom": at("out", 2),
     "hood2": at("hood", 2), "now": at("now"), "lift": at("lift"), "clean": at("clean", end=True), "three2": at("three", 2),
     "chips2": at("chips", 2), "it": at("it"), "two": at("two"), "seconds": at("seconds", end=True), "end": T}
grp = []; cur = []
for i, m in enumerate(mots):
    cur.append(m)
    if m["w"][-1] in ".,?!" or i + 1 == len(mots):
        if len(cur) > 5:
            h = (len(cur) + 1) // 2
            grp.append([cur[0]["t"], cur[h - 1]["f"], " ".join(c["w"] for c in cur[:h])]); cur = cur[h:]
        grp.append([cur[0]["t"], cur[-1]["f"], " ".join(c["w"] for c in cur)]); cur = []
open("../reperes.js", "w").write("// écrit par voix/montage.py\nwindow.VOIX = " + json.dumps(V) + ";\nwindow.SUBS = " + json.dumps(grp) + ";\nwindow.MOTS = " + json.dumps(mots) + ";\n")
print("durée", T, "s"); print(json.dumps(V)); [print(g) for g in grp]
