#!/usr/bin/env python3
"""Reel « le bouton qui dégivre aussi tes rétroviseurs » (en_ep101_mirrordefrost). Monte la voix (narr/voix.mp3 = prise A,
Kore, gemini-3.8-flash-tts, 30,7 s brut, mot pour mot). Une coupe par phrase ; chaque bord de segment est recalé sur le
creux d'énergie le plus proche (± 0,12 s) pour ne pas manger de syllabe. Trou de 2,4 s après « Find it. » pour le 3-2-1
(le spectateur cherche le bouton), temps avant « and the ice » (creux puis pic). Tempo 1,0.
Mots : faster-whisper small.en (narr/mots.json), raccordés au script. Sortie : voix_montee.wav, reperes.json, ../reperes.js.
Usage : python3 montage.py"""
import subprocess, json, numpy as np
SEG = [(0.0, 0.98, 0.1), (1.6, 2.25, 0.25), (2.85, 5.75, 0.25), (6.15, 9.58, 0.4), (10.08, 10.58, 0.35), (11.1, 12.55, 2.4),
       (12.95, 13.45, 0.3), (13.82, 15.2, 0.2), (16.2, 17.92, 0.6), (18.5, 20.45, 0.35), (20.55, 22.85, 0.1), (23.2, 23.9, 0.6),
       (24.4, 26.6, 0.7), (27.05, 29.18, 0.6), (29.2, 30.95, 0.35)]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "narr/voix.mp3", "-f", "s16le", "-ac", "1", "-ar", "48000", "-"], capture_output=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; SR = 48000; DUR = len(x) / SR
def rms(t): i = int(t * SR); return float(np.sqrt(np.mean(x[max(0, i - 240):i + 240] ** 2) + 1e-12))
def snap(t, lo, hi): c = [t + k * 0.01 for k in range(-12, 13) if lo <= t + k * 0.01 <= hi]; return min(c, key=rms) if c else t
S2 = []
for i, (a, b, gp) in enumerate(SEG):
    lo = SEG[i - 1][1] if i else 0.0; hi = SEG[i + 1][0] if i + 1 < len(SEG) else DUR
    S2.append((round(snap(a, lo, a + 0.06), 3), round(snap(b, b - 0.06, hi), 3), gp))
SEG = S2
W = [dict(w, w=w["w"].strip()) for w in json.load(open("narr/mots.json"))]
SCRIPT = " ".join(l["text"] for l in json.load(open("narr/script.json"))["lines"]).split()
assert len(W) == len(SCRIPT), (len(W), len(SCRIPT))
t = 0.0; filt = []; ins = []; mots = []
def seg_de(w):
    m = (w["s"] + w["e"]) / 2
    return min(range(len(SEG)), key=lambda i: 0 if SEG[i][0] <= m <= SEG[i][1] else min(abs(m - SEG[i][0]), abs(m - SEG[i][1])))
for i, (a, b, gap) in enumerate(SEG):
    t += gap; d = b - a
    for w, s in zip(W, SCRIPT):
        if seg_de(w) == i:
            s0 = min(d, max(0, w["s"] - a)); e0 = min(d, max(s0 + 0.05, w["e"] - a))
            mots.append({"w": s, "t": round(t + s0, 3), "f": round(t + e0, 3)})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.012,afade=t=out:st={d-0.03:.3f}:d=0.03[s{i}]")
    filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins += [f"[g{i}]", f"[s{i}]"]; t += d
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "narr/voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "-ar", "48000", "voix_montee.wav"], check=True)
T = round(t, 3)
assert len(mots) == len(SCRIPT)
json.dump({"end": T, "mots": mots, "seg": SEG}, open("reperes.json", "w"), indent=1)
# repères nommés pour le film
def at(word, n=1):
    k = 0
    for m in mots:
        if m["w"].strip(".,:?!…").lower() == word.lower():
            k += 1
            if k == n: return m
    raise KeyError(word)
V = {"card": at("card")["t"], "my": at("my", 2)["t"], "find": at("find")["t"], "findEnd": at("it", 1)["f"] if False else at("find")["f"] + 0.3,
     "not": at("not")["t"], "this": at("this", 2)["t"], "rear": at("rear")["t"], "defroster": at("defroster")["t"],
     "defrosterEnd": at("defroster")["f"], "thought": at("thought")["t"], "but": at("but")["t"], "behind": at("behind")["t"],
     "heater": at("heater")["t"], "button": at("button", 2)["t"], "one": at("one", 2)["t"], "press": at("press")["t"],
     "ice": at("ice")["t"], "middle": at("middle")["t"], "out": at("out")["f"], "if": at("if")["t"], "heated": at("heated", 2)["t"],
     "myCard": at("my", 3)["t"], "wallet": at("wallet")["t"], "end": T}
# sous-titres : groupes de 2-4 mots, coupés aux virgules et points
grp = []; cur = []
STOP = {"my", "the", "a", "for", "with", "to", "each", "in", "and", "i'm", "it", "behind", "there's", "your"}
for i, m in enumerate(mots):
    cur.append(m)
    nxt_end = i + 1 < len(mots) and mots[i + 1]["w"][-1] in ".,…"
    if m["w"][-1] in ".,…" or (len(cur) >= 4 and m["w"].lower() not in STOP and not (nxt_end and len(cur) < 5)) or len(cur) == 6:
        grp.append([cur[0]["t"], cur[-1]["f"], " ".join(c["w"] for c in cur)]); cur = []
if cur: grp.append([cur[0]["t"], cur[-1]["f"], " ".join(c["w"] for c in cur)])
open("../reperes.js", "w").write("// écrit par voix/montage.py\nwindow.VOIX = " + json.dumps(V) + ";\nwindow.SUBS = " + json.dumps(grp) + ";\nwindow.MOTS = " + json.dumps(mots) + ";\n")
print("durée", T, "s ;", V)
