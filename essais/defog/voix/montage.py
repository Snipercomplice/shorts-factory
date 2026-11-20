#!/usr/bin/env python3
"""Reel « buée malgré le chauffage » (en_ep87_defog). Monte la voix de la narratrice (narr/voix.mp3, Kore, 1 requête) :
coupes aux silences mesurés (silencedetect −32 dB), respirations resserrées, puis atempo 1,05 pour tenir la durée de la
jauge (même forme, h 20/11). Mots horodatés par faster-whisper small.en (narr/mots.json).
Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX, window.SEGS). Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.05
# (début, fin, silence avant) dans narr/voix.mp3
SEG = [(0.20, 2.26, 0.0), (2.58, 3.72, 0.20), (4.12, 8.04, 0.24), (8.64, 13.22, 0.26), (13.66, 15.16, 0.26),
       (15.80, 19.75, 0.26), (20.30, 23.78, 0.26), (24.13, 25.20, 0.26), (25.55, 29.10, 0.18), (29.52, 32.20, 0.36)]
W = json.load(open("narr/mots.json"))
t = 0.0; filt = []; ins = []; mots = []
for i, (a, b, gap) in enumerate(SEG):
    t += gap; d = b - a
    for w in W:
        if w["e"] > a + 0.05 and w["s"] < b:
            mots.append({"w": w["w"], "t": round((t + max(0, w["s"] - a)) / TEMPO, 3), "f": round((t + min(d, w["e"] - a)) / TEMPO, 3), "who": "narr"})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    if gap: filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,atempo={TEMPO}[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "narr/voix.mp3", "-filter_complex", ";".join(filt),
                "-map", "[o]", "-ac", "1", "-ar", "48000", "voix_montee.wav"], check=True)
T = round(t / TEMPO, 3)
for m in mots:
    if m["w"].strip(".,") == "AC": m["w"] = m["w"].replace("AC", "A/C")
json.dump({"end": T, "mots": mots}, open("reperes.json", "w"), indent=1)

def at(word, after=0.0, fin=False):
    for m in mots:
        if m["w"].strip(".,:?!").lower() == word and m["t"] >= after - 1e-6: return m["f"] if fin else m["t"]
    raise SystemExit(f"introuvable {word}")
V = {}
V["windshield"] = at("windshield"); V["fogging"] = at("fogging"); V["heat"] = at("heat"); V["full"] = at("full"); V["fullEnd"] = at("full", fin=True)
V["so"] = at("so"); V["cranked"] = at("cranked"); V["wiped"] = at("wiped"); V["anyone"] = at("anyone"); V["right"] = at("right")
V["but"] = at("but"); V["doesnt"] = at("doesn't"); V["dry"] = at("dry"); V["air"] = at("air", V["dry"]); V["breath"] = at("breath")
V["hitting"] = at("hitting"); V["cold"] = at("cold"); V["glass"] = at("glass"); V["glassEnd"] = at("glass", fin=True)
V["ask"] = at("so", V["glass"]); V["dries"] = at("dries"); V["askEnd"] = at("it?", V["dries"], True) if False else at("it", V["dries"], True)
V["ac"] = at("a/c"); V["its"] = at("its"); V["coil"] = at("coil"); V["pulls"] = at("pulls"); V["water"] = at("water"); V["first"] = at("first", fin=True)
V["mazda"] = at("mazda's"); V["manual"] = at("manual"); V["run"] = at("run"); V["weather"] = at("weather"); V["defog"] = at("defog"); V["defogEnd"] = at("defog", fin=True)
V["defrost"] = at("defrost"); V["acOn"] = at("a/c", V["defrost"]); V["outside"] = at("outside"); V["keep"] = at("keep"); V["high"] = at("high"); V["highEnd"] = at("high", fin=True)
V["heater"] = at("heater"); V["fine"] = at("fine"); V["cant"] = at("can't"); V["fin"] = at("air", V["cant"], True)
V["end"] = T
KEY = {"fogging", "full", "wiped", "doesn't", "dry", "cold", "glass", "dries", "a/c", "water", "weather", "defrost", "outside", "can't"}
SEGS = []; cur = []
def flush():
    global cur
    if cur:
        txt = " ".join(f"*{x['w']}*" if x["w"].strip(".,:?!").lower() in KEY else x["w"] for x in cur).replace("* *", " ")
        SEGS.append([cur[0]["t"], cur[-1]["f"], txt, cur[0]["who"]]); cur = []
for i, m in enumerate(mots):
    cur.append(m)
    nxt = mots[i + 1] if i + 1 < len(mots) else None
    if m["w"][-1] in ".,?!": flush()
    elif len(cur) >= 3 and not (nxt and nxt["w"][-1] in ".,?!" and len(cur) == 3): flush()
flush()
open("../reperes.js", "w").write("// écrit par voix/montage.py\nwindow.VOIX = " + json.dumps(V) + ";\nwindow.SEGS = " + json.dumps(SEGS) + ";\n")
print("durée", T); print(V)
