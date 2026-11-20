#!/usr/bin/env python3
"""Reel « flocon à 4 °C / 39 °F » (en_ep89_snowflake). Monte la voix de la narratrice (narr/voix.mp3, Kore, 1 requête) :
coupes aux silences mesurés (silencedetect −32 dB), respirations resserrées, prise doublée écartée (« Mazda's manual… »
dit deux fois, « The snowflake knew better » dit trop tôt : 24,99-29,71 s non repris). Tempo 1,0 (28,0 s, forme buée).
Mots horodatés par faster-whisper small.en (narr/mots.json).
Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX, window.SEGS). Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.0
# (début, fin, silence avant) dans narr/voix.mp3
SEG = [(0.20, 1.92, 0.0), (2.37, 4.31, 0.20), (4.94, 6.12, 0.24), (6.45, 8.00, 0.12), (8.65, 9.41, 0.22),
       (10.128, 12.134, 0.26), (12.43, 14.20, 0.18), (14.82, 16.25, 0.26), (17.01, 19.71, 0.26), (19.95, 20.86, 0.16),
       (21.41, 24.55, 0.26), (30.25, 31.28, 0.26), (31.69, 34.46, 0.16), (34.99, 35.94, 0.28), (36.33, 37.43, 0.18)]
W = json.load(open("narr/mots.json"))
t = 0.0; filt = []; ins = []; mots = []
for i, (a, b, gap) in enumerate(SEG):
    t += gap; d = b - a
    for w in W:
        if w["e"] > a + 0.05 and w["s"] < b and w["e"] <= b + 0.25:
            mots.append({"w": w["w"], "t": round((t + max(0, w["s"] - a)) / TEMPO, 3), "f": round((t + min(d, w["e"] - a)) / TEMPO, 3), "who": "narr"})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    if gap: filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,atempo={TEMPO}[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "narr/voix.mp3", "-filter_complex", ";".join(filt),
                "-map", "[o]", "-ac", "1", "-ar", "48000", "voix_montee.wav"], check=True)
T = round(t / TEMPO, 3)
# faster-whisper a entendu « warn it for? » : le script dit « warn at four? »
for i, m in enumerate(mots):
    if m["w"] == "for?" and mots[i - 1]["w"] == "it": mots[i - 1]["w"] = "at"; m["w"] = "four?"
json.dump({"end": T, "mots": mots}, open("reperes.json", "w"), indent=1)

def at(word, after=0.0, fin=False):
    for m in mots:
        if m["w"].strip(".,:?!").lower() == word and m["t"] >= after - 1e-6: return m["f"] if fin else m["t"]
    raise SystemExit(f"introuvable {word}")
V = {}
V["snowflake"] = at("snowflake"); V["dash"] = at("dash"); V["dashEnd"] = at("dash", fin=True); V["was"] = at("was"); V["four"] = at("four"); V["celsius"] = at("celsius"); V["celsiusEnd"] = at("celsius", fin=True)
V["water"] = at("water"); V["zero"] = at("zero"); V["so"] = at("so"); V["kept"] = at("kept"); V["speed"] = at("speed"); V["anyone"] = at("anyone"); V["right"] = at("right"); V["rightEnd"] = at("right", fin=True)
V["but"] = at("but"); V["reads"] = at("reads"); V["air"] = at("air"); V["bridge"] = at("bridge"); V["already"] = at("already"); V["colder"] = at("colder"); V["colderEnd"] = at("colder", fin=True)
V["ask"] = at("so", V["colder"]); V["warn"] = at("warn"); V["askEnd"] = at("four", V["warn"], True)
V["because"] = at("because"); V["cold"] = at("cold"); V["above"] = at("above"); V["below"] = at("below"); V["freezes2"] = at("freezes", V["below"]); V["first"] = at("first"); V["firstEnd"] = at("first", fin=True)
V["mazda"] = at("mazda's"); V["manual"] = at("manual"); V["warns"] = at("warns"); V["icy"] = at("icy"); V["roadsEnd"] = at("roads", fin=True)
V["snowOn"] = at("snowflake", V["roadsEnd"]); V["slow"] = at("slow"); V["before"] = at("before"); V["bridge2"] = at("bridge", V["before"]); V["notOn"] = at("not"); V["itEnd"] = at("it", V["notOn"], True)
V["road"] = at("road"); V["wet"] = at("wet"); V["wetEnd"] = at("wet", fin=True); V["knew"] = at("knew"); V["fin"] = at("better", fin=True)
V["end"] = T
KEY = {"four", "zero", "air", "colder", "above", "below", "icy", "before", "wet"}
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
print("durée", T); print(V); print([s[2] for s in SEGS])
