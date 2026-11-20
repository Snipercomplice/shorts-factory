#!/usr/bin/env python3
"""Reel « jauge d'huile lue trop tôt » (en_ep86_dipstick). Monte la voix : narratrice (narr/voix.mp3, Kore, 1 requête)
+ le carter (pan/voix.mp3, Charon, 1 requête) inséré après « draining down ». Le mode deux voix en une requête est refusé
par gemini-3.8-flash-tts (400 « speech_metadata.speaker » exigé, 20/11) : deux requêtes séparées.
Coupes aux silences mesurés (silencedetect −32 dB) ; mots horodatés par faster-whisper small.en (narr/mots.json, pan/mots.json).
Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX, window.SEGS). Usage : python3 montage.py"""
import subprocess, json
# (source, début, fin, silence avant)
SEG = [("narr", 0.00, 4.06, 0.0), ("narr", 4.55, 11.30, 0.28), ("pan", 0.33, 2.90, 0.30),
       ("narr", 11.86, 22.20, 0.30), ("narr", 23.00, 25.56, 0.50)]
SRC = {"narr": 0, "pan": 1}
W = {k: json.load(open(f"{k}/mots.json")) for k in SRC}
t = 0.0; filt = []; ins = []; mots = []; segs = []
for i, (k, a, b, gap) in enumerate(SEG):
    t += gap; d = b - a
    for w in W[k]:
        if w["e"] > a + 0.05 and w["s"] < b:
            mots.append({"w": w["w"], "t": round(t + max(0, w["s"] - a), 3), "f": round(t + min(d, w["e"] - a), 3), "who": k})
    segs.append({"src": k, "a": round(t, 3), "b": round(t + d, 3)})
    filt.append(f"[{SRC[k]}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    if gap: filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "narr/voix.mp3", "-i", "pan/voix.mp3", "-filter_complex", ";".join(filt),
                "-map", "[o]", "-ac", "1", "-ar", "48000", "voix_montee.wav"], check=True)
for m in mots:
    if m["w"] == "Warn's": m["w"] = "warns"   # whisper entend parfois « Warn's »
for m in mots:
    if m["who"] == "pan" and m["w"] == "up": m["w"] = "up."
json.dump({"end": round(t, 3), "segments": segs, "mots": mots}, open("reperes.json", "w"), indent=1)

# repères : début de chaque mot clé
def at(word, after=0.0, fin=False):
    for m in mots:
        if m["w"].strip(".,:?!").lower() == word and m["t"] >= after - 1e-6: return m["f"] if fin else m["t"]
    raise SystemExit(f"introuvable {word}")
V = {}
V["said"] = at("said"); V["low"] = at("low"); V["now"] = at("now"); V["over"] = at("over"); V["line"] = at("line")
V["between"] = at("between"); V["poured"] = at("poured"); V["quart"] = at("quart"); V["anyone"] = at("anyone"); V["right"] = at("right")
V["but"] = at("but"); V["wasnt"] = at("wasn't"); V["oil"] = at("oil", V["but"]); V["draining"] = at("draining"); V["down"] = at("down", fin=True)
V["hold"] = at("hold"); V["still"] = at("still", V["hold"]); V["filling"] = at("filling"); V["panEnd"] = at("up", V["filling"], True)
V["honda"] = at("honda"); V["overfilling"] = at("overfilling"); V["leaks"] = at("leaks"); V["engine"] = at("engine"); V["damage"] = at("damage", fin=True)
V["so"] = at("so"); V["when"] = at("when"); V["askEnd"] = at("it", V["when"], True)
V["engOff"] = at("engine", V["askEnd"]); V["flat"] = at("flat"); V["wait"] = at("wait"); V["five"] = at("five"); V["minutes"] = at("minutes", fin=True)
V["wipe"] = at("wipe"); V["dip"] = at("dip"); V["read"] = at("read"); V["readEnd"] = at("read", fin=True)
V["the2"] = at("the", V["readEnd"]); V["wrong"] = at("wrong"); V["early"] = at("early"); V["fin"] = at("early", fin=True)
V["end"] = round(t, 3)
# sous-titres : 1-4 mots, coupés à la ponctuation ; mots clés en orange (*…*)
KEY = {"oil", "low", "over", "line", "quart", "wasn't", "draining", "still", "filling", "damage", "when", "wait", "five", "minutes", "early"}
SEGS = []; cur = []
def flush():
    global cur
    if cur:
        txt = " ".join(f"*{x['w']}*" if x["w"].strip(".,:?!").lower() in KEY else x["w"] for x in cur).replace("* *", " ")
        SEGS.append([cur[0]["t"], cur[-1]["f"], txt, cur[0]["who"]]); cur = []
for i, m in enumerate(mots):
    cur.append(m)
    w = m["w"]; nxt = mots[i + 1] if i + 1 < len(mots) else None
    if w[-1] in ".,?!" or len(cur) == 3 or (nxt and nxt["who"] != m["who"]):
        flush(); continue
flush()
if False:
        txt = " ".join(f"*{x['w']}*" if x["w"].strip(".,:?!").lower() in KEY else x["w"] for x in cur).replace("* *", " ")
        SEGS.append([cur[0]["t"], cur[-1]["f"], txt, cur[0]["who"]]); cur = []
open("../reperes.js", "w").write("// écrit par voix/montage.py\nwindow.VOIX = " + json.dumps(V) + ";\nwindow.SEGS = " + json.dumps(SEGS) + ";\n")
print("durée", round(t, 2)); print(V)
