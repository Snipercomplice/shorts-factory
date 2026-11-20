#!/usr/bin/env python3
"""Reel « ce que la caméra de recul ne voit pas » (en_ep88_backupcam). Monte la voix : narratrice (narr/voix.mp3, Kore)
+ le capteur arrière (pan/voix.mp3, Charon) inséré après « already in it » (deux requêtes : le mode deux voix en une requête
est refusé depuis le 20/11). Coupes aux silences mesurés (silencedetect −32 dB), atempo 1,05 (durée de la jauge).
Mots horodatés par faster-whisper small.en. Sortie : voix_montee.wav, reperes.json, ../reperes.js. Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.05
SEG = [("narr", 0.20, 2.17, 0.0), ("narr", 2.60, 4.18, 0.22), ("narr", 4.32, 7.07, 0.24), ("narr", 7.74, 11.86, 0.26),
       ("pan", 0.26, 1.06, 0.28), ("pan", 1.64, 3.36, 0.24), ("narr", 12.48, 18.22, 0.28), ("narr", 18.83, 20.59, 0.26),
       ("narr", 21.42, 24.00, 0.26), ("narr", 24.60, 28.05, 0.36)]
SRC = {"narr": 0, "pan": 1}
W = {k: json.load(open(f"{k}/mots.json")) for k in SRC}
t = 0.0; filt = []; ins = []; mots = []
for i, (k, a, b, gap) in enumerate(SEG):
    t += gap; d = b - a
    for w in W[k]:
        if w["e"] > a + 0.05 and w["e"] <= b + 0.2:
            mots.append({"w": w["w"], "t": round((t + max(0, w["s"] - a)) / TEMPO, 3), "f": round((t + min(d, w["e"] - a)) / TEMPO, 3), "who": k})
    filt.append(f"[{SRC[k]}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    if gap: filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,atempo={TEMPO}[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "narr/voix.mp3", "-i", "pan/voix.mp3", "-filter_complex", ";".join(filt),
                "-map", "[o]", "-ac", "1", "-ar", "48000", "voix_montee.wav"], check=True)
T = round(t / TEMPO, 3)
# whisper : « 30 % » → thirty percent ; « Well, » = « while » ; ponctuation de la question et du geste
fix = {"30": "thirty", "%": "percent", "Well,": "while", "back": "Back", "arrive?": "arrive,"}
for m in mots:
    if m["w"] in fix: m["w"] = fix[m["w"]]
for i, m in enumerate(mots):
    if m["w"] == "out" and i + 1 < len(mots) and mots[i + 1]["w"] == "Back": m["w"] = "out?"
json.dump({"end": T, "mots": mots}, open("reperes.json", "w"), indent=1)

def at(word, after=0.0, fin=False):
    for m in mots:
        if m["w"].strip(".,:?!").lower() == word and m["t"] >= after - 1e-6: return m["f"] if fin else m["t"]
    raise SystemExit(f"introuvable {word}")
V = {}
V["backup"] = at("backup"); V["clear"] = at("clear"); V["clearEnd"] = at("clear", fin=True); V["car"] = at("car"); V["behind"] = at("behind"); V["me"] = at("me", fin=True)
V["trusted"] = at("trusted"); V["screen"] = at("screen"); V["anyone"] = at("anyone"); V["right"] = at("right", V["anyone"])
V["but"] = at("but"); V["suvs"] = at("suvs"); V["cant"] = at("can't"); V["lane"] = at("lane"); V["already"] = at("already"); V["inIt"] = at("it", V["already"], True)
V["dont"] = at("don't"); V["past"] = at("past"); V["panEnd"] = at("suv", V["past"], True)
V["aaa"] = at("aaa"); V["alerts"] = at("alerts"); V["missed"] = at("missed"); V["passing"] = at("passing"); V["thirty"] = at("thirty"); V["time"] = at("time", fin=True)
V["ask"] = at("so", V["time"]); V["how"] = at("how"); V["askEnd"] = at("out", V["how"], True)
V["back"] = at("back", V["askEnd"]); V["arrive"] = at("arrive"); V["while"] = at("while"); V["empty"] = at("empty"); V["emptyEnd"] = at("empty", fin=True)
V["the2"] = at("the", V["emptyEnd"]); V["lying"] = at("lying"); V["sideways"] = at("sideways"); V["fin"] = at("sideways", fin=True)
V["end"] = T
KEY = {"clear", "behind", "trusted", "can't", "lane", "past", "missed", "thirty", "percent", "how", "back", "empty", "sideways"}
SEGS = []; cur = []
def flush():
    global cur
    if cur:
        txt = " ".join(f"*{x['w']}*" if x["w"].strip(".,:?!").lower() in KEY else x["w"] for x in cur).replace("* *", " ")
        SEGS.append([cur[0]["t"], cur[-1]["f"], txt, cur[0]["who"]]); cur = []
for i, m in enumerate(mots):
    cur.append(m); nxt = mots[i + 1] if i + 1 < len(mots) else None
    if m["w"][-1] in ".,?!" or (nxt and nxt["who"] != m["who"]): flush()
    elif len(cur) >= 3 and not (nxt and nxt["w"][-1] in ".,?!" and len(cur) == 3): flush()
flush()
open("../reperes.js", "w").write("// écrit par voix/montage.py\nwindow.VOIX = " + json.dumps(V) + ";\nwindow.SEGS = " + json.dumps(SEGS) + ";\n")
print("durée", T); print(V); print([s[2] for s in SEGS])
