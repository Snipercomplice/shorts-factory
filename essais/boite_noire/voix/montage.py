#!/usr/bin/env python3
"""Reel « ta voiture a une boîte noire » (en_ep91_blackbox, Reel « chef » demandé par h le 20/11 18:03Z). Monte la voix de la
narratrice (narr/voix.mp3, Kore, une requête, lecture propre en 33,0 s) : coupes aux silences, respirations resserrées, tempo 1,05.
Mots horodatés par faster-whisper small.en (narr/mots.json) ; il écrit « rear -ended », « 30. », « 47. », « U .S. », « half -second. »
et entend « A cop » sur la prise entière (« The cop » sur l'extrait seul, small.en et base.en) : ces mots sont raccordés au script ici.
La ponctuation des sous-titres vient du script.
Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX, window.SEGS). Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.05
# (début, fin, silence avant) dans narr/voix.mp3 ; 0,28 s de silence en tête : le choc (0,10 s) s'entend seul avant « You just rear-ended someone »
SEG = [(0.24, 1.64, 0.28), (1.91, 2.44, 0.22), (2.58, 4.22, 0.05), (4.48, 5.22, 0.26), (5.48, 6.27, 0.22), (6.75, 8.26, 0.42),
       (8.81, 12.39, 0.45), (12.58, 14.88, 0.22), (15.59, 16.44, 0.50), (16.73, 19.04, 0.28), (19.69, 20.98, 0.40),
       (21.88, 23.95, 0.40), (24.16, 26.21, 0.22), (26.52, 27.91, 0.36), (28.17, 29.11, 0.20), (29.92, 30.70, 0.50), (31.46, 32.29, 0.40)]
W0 = json.load(open("narr/mots.json")); W0 = W0["words"] if isinstance(W0, dict) else W0
W = []
for w in W0:
    x = dict(w); x["w"] = x["w"].strip()
    if x["w"] in ("-ended", ".S."): W[-1]["w"] += x["w"]; W[-1]["e"] = x["e"]; continue
    x["w"] = {"30.": "thirty.", "47.": "Forty-seven.", "-second.": "second.", "A": "The"}.get(x["w"], x["w"])
    W.append(x)
SCRIPT = " ".join(l["text"] for l in json.load(open("narr/script.json"))["lines"]).split()
t = 0.0; filt = []; ins = []; mots = []
for i, (a, b, gap, *tp) in enumerate(SEG):
    tp = tp[0] if tp else 1.0; t += gap; d = (b - a) / tp
    for w in W:
        if w["e"] > a + 0.05 and w["s"] < b - 0.02 and w["e"] <= b + 0.25:
            mots.append({"w": w["w"], "t": round((t + max(0, w["s"] - a) / tp) / TEMPO, 3), "f": round((t + min(d, (w["e"] - a) / tp)) / TEMPO, 3), "who": "narr"})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,atempo={tp},afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    if gap: filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,atempo={TEMPO}[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "narr/voix.mp3", "-filter_complex", ";".join(filt),
                "-map", "[o]", "-ac", "1", "-ar", "48000", "voix_montee.wav"], check=True)
T = round(t / TEMPO, 3)
N = lambda s: s.strip(".,:?!").lower()
assert len(mots) == len(SCRIPT), (len(mots), len(SCRIPT), [m["w"] for m in mots])
for m, s in zip(mots, SCRIPT):
    assert N(m["w"]) == N(s), (m["w"], s)
    m["w"] = s
json.dump({"end": T, "mots": mots}, open("reperes.json", "w"), indent=1)

def at(word, after=0.0, fin=False):
    for m in mots:
        if N(m["w"]) == word and m["t"] >= after - 1e-6: return m["f"] if fin else m["t"]
    raise SystemExit(f"introuvable {word}")
V = {}
V["rear"] = at("rear-ended"); V["someoneEnd"] = at("someone", fin=True); V["cop"] = at("cop"); V["fast"] = at("fast"); V["goingEnd"] = at("going", fin=True)
V["say"] = at("say"); V["thirty"] = at("thirty"); V["thirtyEnd"] = at("thirty", fin=True); V["anyone"] = at("anyone"); V["wouldEnd"] = at("would", fin=True)
V["but"] = at("but"); V["already"] = at("already"); V["answered"] = at("answered"); V["answeredEnd"] = at("answered", fin=True)
V["its"] = at("its"); V["black"] = at("black"); V["saved"] = at("saved"); V["five"] = at("five"); V["crashEnd"] = at("crash", fin=True)
V["speed"] = at("speed"); V["gas"] = at("gas"); V["brake"] = at("brake", V["gas"]); V["seatbelt"] = at("seatbelt"); V["seatbeltEnd"] = at("seatbelt", fin=True)
V["fortyseven"] = at("forty-seven"); V["fortysevenEnd"] = at("forty-seven", fin=True); V["no"] = at("no"); V["until"] = at("until"); V["last"] = at("last"); V["half"] = at("half"); V["secondEnd"] = at("second", fin=True)
V["so"] = at("so"); V["who"] = at("who"); V["askEnd"] = at("that", V["who"], True)
V["by"] = at("by"); V["law"] = at("law"); V["yours"] = at("yours"); V["yoursEnd"] = at("yours", fin=True); V["police"] = at("police"); V["consent"] = at("consent"); V["court"] = at("court"); V["orderEnd"] = at("order", fin=True)
V["and"] = at("and", V["orderEnd"]); V["both"] = at("both"); V["waysEnd"] = at("ways", fin=True); V["it"] = at("it", V["waysEnd"]); V["prove"] = at("prove"); V["braked"] = at("braked"); V["brakedEnd"] = at("braked", fin=True)
V["five2"] = at("five", V["brakedEnd"]); V["seconds2End"] = at("seconds", V["brakedEnd"], True); V["what"] = at("what"); V["yours2"] = at("yours", V["what"]); V["fin"] = at("say", V["what"], True)
V["end"] = T
KEY = {"already", "five", "forty-seven", "half", "who", "yours", "prove"}
SEGS = []; cur = []
def flush():
    global cur
    if cur:
        txt = " ".join(f"*{x['w']}*" if N(x["w"]) in KEY else x["w"] for x in cur).replace("* *", " ")
        SEGS.append([cur[0]["t"], cur[-1]["f"], txt, cur[0]["who"]]); cur = []
for i, m in enumerate(mots):
    cur.append(m)
    nxt = mots[i + 1] if i + 1 < len(mots) else None
    if m["w"] != "U.S." and m["w"][-1] in ".,?!:": flush()
    elif len(cur) >= 3 and not (nxt and nxt["w"][-1] in ".,?!:" and len(cur) == 3): flush()
flush()
open("../reperes.js", "w").write("// écrit par voix/montage.py\nwindow.VOIX = " + json.dumps(V) + ";\nwindow.SEGS = " + json.dumps(SEGS) + ";\n")
print("durée", T); print(V); print([s[2] for s in SEGS])
