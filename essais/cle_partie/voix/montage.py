#!/usr/bin/env python3
"""Reel « la clé partie avec elle » (en_ep93_keygone). Monte la voix de la narratrice (narr/voix.mp3, Kore, une requête,
lecture mot pour mot en 26,9 s) : une coupe par phrase, silences choisis pour l'image (0,30 s en tête : la portière claque
seule ; 1,5 s avant « My key was at thirty thousand feet » : le bouton, le démarreur muet). Tempo 1,0.
Mots horodatés par faster-whisper small.en (narr/mots.json) ; il écrit « push -button » et « 30 ,000 » : raccordés au script ici.
Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX, window.SEGS). Usage : python3 montage.py"""
import subprocess, json
# (début, fin, silence avant) dans narr/voix.mp3
SEG = [(0.00, 1.72, 0.30), (2.04, 3.94, 0.35), (4.36, 5.26, 0.50), (5.54, 6.10, 0.32), (6.74, 7.66, 0.60), (8.02, 9.06, 0.45),
       (9.54, 12.70, 0.55), (13.08, 13.66, 0.38), (14.18, 17.64, 0.60), (18.94, 21.28, 1.50), (22.06, 24.58, 0.90),
       (24.82, 25.66, 0.32), (25.88, 26.62, 0.34)]
W0 = json.load(open("narr/mots.json")); W = []
for w in W0:
    x = dict(w); x["w"] = x["w"].strip()
    if x["w"] == "-button": W[-1]["w"] += x["w"]; W[-1]["e"] = x["e"]; continue
    x["w"] = {"30": "thirty", ",000": "thousand"}.get(x["w"], x["w"])
    W.append(x)
SCRIPT = " ".join(l["text"] for l in json.load(open("narr/script.json"))["lines"]).split()
t = 0.0; filt = []; ins = []; mots = []
for i, (a, b, gap) in enumerate(SEG):
    t += gap; d = b - a
    for w in W:
        if w["s"] >= a - 0.02 and w["e"] <= b + 0.02:
            mots.append({"w": w["w"], "t": round(t + max(0, w["s"] - a), 3), "f": round(t + min(d, w["e"] - a), 3)})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.012,afade=t=out:st={d-0.03:.3f}:d=0.03[s{i}]")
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
V = {"dropped": at("dropped"), "airportEnd": at("airport", fin=True), "my": at("my", 2), "key1": at("key"), "bag": at("bag"), "bagEnd": at("bag", fin=True),
     "beeped": at("beeped"), "five": at("five"), "secondsEnd": at("seconds", fin=True), "then": at("then"), "nothing": at("nothing"), "nothingEnd": at("nothing", fin=True),
     "so": at("so"), "drivingEnd": at("driving", fin=True), "because": at("because"), "push": at("push-button"), "needs": at("needs"), "start": at("start"), "startEnd": at("start", fin=True),
     "not": at("not"), "driveEnd": at("drive", fin=True), "hour": at("an"), "stopped": at("stopped"), "gas": at("gas"), "gasEnd": at("gas", fin=True), "switched": at("switched"), "off": at("off"), "offEnd": at("off", fin=True),
     "mykey": at("my", 3), "thirty": at("thirty"), "feet": at("feet"), "feetEnd": at("feet", fin=True),
     "if": at("if"), "beep": at("beep"), "door": at("door"), "doorEnd": at("door", fin=True), "dont": at("don't"), "off2End": at("off", 2, True), "drive2": at("drive", 2), "fin": at("spare", fin=True), "end": T}
KEYI = set()
for i, m in enumerate(mots):
    n = N(m["w"])
    if (n == "bag") or n == "nothing" or n == "start" or n in ("thirty", "thousand", "feet") or n == "don't": KEYI.add(i)
SEGS = []; cur = []
def flush():
    global cur
    if cur:
        txt = " ".join(f"*{x['w']}*" if x["i"] in KEYI else x["w"] for x in cur).replace("* *", " ")
        SEGS.append([cur[0]["t"], cur[-1]["f"], txt, "narr"]); cur = []
for i, m in enumerate(mots):
    m["i"] = i; cur.append(m)
    nxt = mots[i + 1] if i + 1 < len(mots) else None
    if m["w"][-1] in ".,?!:": flush()
    elif len(cur) >= 3 and not (nxt and nxt["w"][-1] in ".,?!:" and len(cur) == 3): flush()
flush()
open("../reperes.js", "w").write("// écrit par voix/montage.py\nwindow.VOIX = " + json.dumps(V) + ";\nwindow.SEGS = " + json.dumps(SEGS) + ";\n")
print("durée", T); print(V); print([s[2] for s in SEGS])
