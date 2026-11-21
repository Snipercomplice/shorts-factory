#!/usr/bin/env python3
"""Reel « le bouton du frein à main » (en_ep94_handbrake, lot 02). Monte la voix de la narratrice (narr/voix.mp3, Kore, une
requête, lecture mot pour mot en 32,2 s) : une coupe par souffle sur les silences mesurés (silencedetect −38 dB), 30 à 50 ms de
marge autour de chaque coupe (h 21/11 sur la clé partie v3 : « elle mange ses mots »), tempo 1,04.
Mots horodatés par faster-whisper small.en (narr/mots.json).
Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX, window.SEGS). Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.04
# (début, fin, silence avant) dans narr/voix.mp3
SEG = [(0.17, 2.02, 0.25), (2.14, 3.49, 0.12), (3.82, 5.48, 0.22), (5.71, 7.43, 0.25), (7.78, 9.61, 0.35), (10.23, 11.83, 0.45),
       (12.08, 13.45, 0.18), (13.96, 15.68, 0.45), (16.15, 16.98, 0.35), (17.40, 19.14, 0.30), (19.55, 21.18, 0.30),
       (21.82, 24.19, 0.50), (24.67, 26.61, 0.50), (26.88, 28.28, 0.25), (28.37, 29.30, 0.10), (29.36, 30.35, 0.45),
       (30.81, 31.72, 0.28)]
W = [dict(w, w=w["w"].strip()) for w in json.load(open("narr/mots.json"))]
SCRIPT = " ".join(l["text"] for l in json.load(open("narr/script.json"))["lines"]).split()
t = 0.0; filt = []; ins = []; mots = []
def seg_de(w):   # whisper déborde parfois sur un silence : le mot va au segment le plus proche de son milieu
    m = (w["s"] + w["e"]) / 2
    return min(range(len(SEG)), key=lambda i: 0 if SEG[i][0] <= m <= SEG[i][1] else min(abs(m - SEG[i][0]), abs(m - SEG[i][1])))
for w in W: w["seg"] = seg_de(w)
for i, (a, b, gap) in enumerate(SEG):
    t += gap; d = (b - a) / TEMPO
    for w in W:
        if w["seg"] == i:
            s0 = min(d, max(0, (w["s"] - a) / TEMPO)); e0 = min(d, max(s0 + 0.05, (w["e"] - a) / TEMPO))
            mots.append({"w": w["w"], "t": round(t + s0, 3), "f": round(t + e0, 3)})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={TEMPO},aresample=48000,afade=t=in:d=0.012,afade=t=out:st={d-0.03:.3f}:d=0.03[s{i}]")
    filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins += [f"[g{i}]", f"[s{i}]"]; t += d
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "narr/voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "-ar", "48000", "voix_montee.wav"], check=True)
T = round(t, 3)
N = lambda s: s.strip(".,:?!").lower()
assert len(mots) == len(SCRIPT), (len(mots), len(SCRIPT), [m["w"] for m in mots])
for m, s in zip(mots, SCRIPT):
    assert N(m["w"]) == N(s), (m["w"], s)
    m["w"] = s
json.dump({"end": T, "mots": mots}, open("reperes.json", "w"), indent=1)
def at(word, n=1, fin=False):
    k = 0
    for m in mots:
        if N(m["w"]) == word:
            k += 1
            if k == n: return m["f"] if fin else m["t"]
    raise SystemExit(f"introuvable {word}")
V = {"pressed": at("pressed"), "button": at("button"), "every": at("every"), "pulled": at("pulled"), "handbrakeEnd": at("handbrake", fin=True),
     "so": at("so"), "click1": at("click"), "click1End": at("click", fin=True), "thought": at("thought"), "clicks": at("clicks"), "outEnd": at("out", fin=True),
     "but": at("but"), "each": at("each"), "tooth": at("tooth"), "locking": at("locking"), "brakeEnd": at("brake", fin=True),
     "and": at("and"), "meEnd": at("me", fin=True), "hold": at("hold"), "letgo": at("let"), "teeth": at("teeth"), "teethEnd": at("teeth", fin=True),
     "lever": at("lever"), "drops": at("drops"), "notch": at("notch"), "notchEnd": at("notch", fin=True),
     "hill": at("hill"), "want": at("want"), "notch2End": at("notch", 2, True), "honda": at("honda's"), "lineEnd": at("line", fin=True),
     "pull": at("pull"), "without": at("without"), "button3End": at("button", 3, True), "now": at("now"), "let2": at("let", 2), "click3": at("click", 3), "fin": at("click", 3, True), "end": T}
KEYI = set()
for i, m in enumerate(mots):
    n = N(m["w"])
    if n in ("tooth", "without") or (n == "notch" and i < 60) or (n == "click" and i > 70) or (n == "button" and i < 8): KEYI.add(i)
SEGS = []; cur = []
def flush():
    global cur
    if cur:
        txt = " ".join(f"*{x['w']}*" if x["i"] in KEYI else x["w"] for x in cur).replace("* *", " ")
        SEGS.append([cur[0]["t"], cur[-1]["f"], txt, "narr"]); cur = []
for i, m in enumerate(mots):
    m["i"] = i; cur.append(m)
    nxt = mots[i + 1] if i + 1 < len(mots) else None
    if m["w"][-1] in ".?!:" or (m["w"][-1] == "," and len(cur) > 1): flush()
    elif len(cur) >= 3 and not (nxt and nxt["w"][-1] in ".,?!:" and len(cur) == 3): flush()
flush()
open("../reperes.js", "w").write("// écrit par voix/montage.py\nwindow.VOIX = " + json.dumps(V) + ";\nwindow.SEGS = " + json.dumps(SEGS) + ";\n")
print("durée", T); print(V); print([s[2] for s in SEGS])
