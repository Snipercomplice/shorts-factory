#!/usr/bin/env python3
"""Reel « la sortie cachée » (en_ep95_doorrelease, lot 02 n° 6). Monte la voix de la narratrice (narr/voix.mp3, Kore, une
requête, lue mot pour mot en 31,8 s) : une coupe par souffle sur les silences mesurés (silencedetect −38 dB), 40 ms de marge
autour de chaque coupe (h 21/11 : « elle mange ses mots »), tempo 1,04.
Mots horodatés par faster-whisper small.en (narr/mots.json ; « press » et « Alexis » corrigés à la main en « pressed », « a Lexus »).
Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX, window.SEGS). Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.04
# (début, fin, silence avant) dans narr/voix.mp3
SEG = [(0.09, 2.05, 0.30), (2.42, 3.65, 0.12), (4.09, 5.13, 0.30), (5.70, 6.40, 0.42), (6.93, 8.34, 0.35), (8.76, 9.75, 0.20),
       (9.96, 10.73, 0.18), (10.78, 11.67, 0.06), (12.11, 12.79, 0.40), (12.87, 14.28, 0.06), (14.69, 15.33, 0.35),
       (15.82, 17.53, 0.40), (17.64, 18.92, 0.08), (19.13, 19.68, 0.25), (20.19, 21.30, 0.40), (21.67, 22.59, 0.22),
       (22.74, 24.19, 0.10), (24.65, 25.21, 0.35), (25.70, 27.95, 0.35), (28.71, 31.50, 0.40)]
W = [dict(w, w=w["w"].strip()) for w in json.load(open("narr/mots.json"))]
SCRIPT = " ".join(l["text"] for l in json.load(open("narr/script.json"))["lines"]).split()
t = 0.0; filt = []; ins = []; mots = []
def seg_de(w):
    m = (w["s"] + w["e"]) / 2
    return min(range(len(SEG)), key=lambda i: 0 if SEG[i][0] <= m <= SEG[i][1] else min(abs(m - SEG[i][0]), abs(m - SEG[i][1])))
for w in W: w["seg"] = seg_de(w)
W[40]["seg"] = 12; W[57]["seg"] = 16   # « in » et « at » : collés à la suite de leur phrase
for i, (a, b, gap) in enumerate(SEG):
    t += gap; d = (b - a) / TEMPO
    for w in W:
        if w["seg"] == i:
            s0 = min(d, max(0, (w["s"] - a) / TEMPO)); e0 = min(d, max(s0 + 0.05, (w["e"] - a) / TEMPO))
            mots.append({"w": w["w"], "t": round(t + s0, 3), "f": round(t + e0, 3), "seg": i})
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
print([(m["w"], m["seg"]) for m in mots])
json.dump({"end": T, "mots": mots}, open("reperes.json", "w"), indent=1)
def at(word, n=1, fin=False):
    k = 0
    for m in mots:
        if N(m["w"]) == word:
            k += 1
            if k == n: return m["f"] if fin else m["t"]
    raise SystemExit(f"introuvable {word}")
V = {"died": at("died"), "pressed": at("pressed"), "nothing": at("nothing"), "nothingEnd": at("nothing", fin=True), "electric": at("electric"),
     "just": at("just"), "needs": at("needs"), "powerEnd": at("power", fin=True), "but": at("but"), "hidden": at("hidden"), "hiddenEnd": at("hidden", fin=True),
     "tesla": at("tesla"), "lever": at("lever"), "front": at("front"), "pull": at("pull"), "upEnd": at("up", fin=True),
     "back": at("back"), "under": at("under"), "bottom": at("bottom"), "pocketEnd": at("pocket", fin=True), "cable": at("cable"), "cableEnd": at("cable", fin=True),
     "lexus": at("lexus"), "pull2": at("pull", 2), "twice": at("twice"), "twiceEnd": at("twice", fin=True), "find": at("find"), "battery2": at("battery", 2), "fin": at("works", fin=True), "end": T}
KEYW = {"nothing", "power", "hidden", "lever", "cable", "twice"}
SEGS = []; cur = []
def flush():
    global cur
    if cur:
        txt = " ".join(f"*{x['w']}*" if N(x["w"]) in KEYW else x["w"] for x in cur).replace("* *", " ")
        SEGS.append([cur[0]["t"], cur[-1]["f"], txt, "narr"]); cur = []
for i, m in enumerate(mots):
    cur.append(m)
    nxt = mots[i + 1] if i + 1 < len(mots) else None
    if m["w"][-1] in ".?!:" or (m["w"][-1] == "," and len(cur) > 1) or (nxt and nxt["seg"] != m["seg"]): flush()
    elif len(cur) >= 3 and not (nxt and nxt["w"][-1] in ".,?!:" and len(cur) == 3): flush()
flush()
open("../reperes.js", "w").write("// écrit par voix/montage.py\nwindow.VOIX = " + json.dumps(V) + ";\nwindow.SEGS = " + json.dumps(SEGS) + ";\n")
print("durée", T); print(V); print([s[2] for s in SEGS])
