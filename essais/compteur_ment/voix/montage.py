#!/usr/bin/env python3
"""Reel « le compteur qui ment » (en_ep92_odometer, sujet choisi par h le 20/11 19:13Z). Monte la voix de la narratrice
(narr/voix.mp3, Kore, une requête, lecture propre en 35,7 s) : coupes aux silences (ffmpeg silencedetect −38 dB), respirations
resserrées, tempo 1,07 ; les deux phrases à chiffres (États-Unis, Europe) à 1,04 de plus ; 1,25 s de silence après « It can. »
(h 20/11 19:50Z : le kilométrage qui monte doit se lire : il monte, reste affiché, puis redescend).
Mots horodatés par faster-whisper small.en (narr/mots.json) ; il écrit les nombres en chiffres (« 60 ,000 », « 450 ,000 »,
« 30 to 50 », « 148. »), « U .S., » et « Petals. » pour « Pedals. » : raccordés au script ici. La ponctuation des sous-titres
vient du script.
Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX, window.SEGS). Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.07
# (début, fin, silence avant[, tempo du segment]) dans narr/voix.mp3 ; 0,20 s de silence en tête : le clic du bouton s'entend seul
SEG = [(0.10, 2.21, 0.20), (2.41, 3.75, 0.12), (4.03, 5.43, 0.20), (5.80, 6.28, 0.18), (6.64, 7.56, 0.12), (8.20, 9.19, 0.42),
       (10.10, 13.82, 1.25, 1.04), (14.51, 15.20, 0.24, 1.04), (15.32, 19.41, 0.06, 1.04), (19.82, 22.89, 0.22),
       (23.21, 23.53, 0.22), (23.81, 25.01, 0.06), (25.43, 26.36, 0.22), (26.48, 27.51, 0.16), (27.84, 28.41, 0.16),
       (28.92, 30.03, 0.28), (30.33, 32.46, 0.20), (33.20, 34.12, 0.36), (34.72, 35.27, 0.22)]
W0 = json.load(open("narr/mots.json")); W0 = W0["words"] if isinstance(W0, dict) else W0
W = []
def part(x, words):   # un jeton de Whisper (un nombre en chiffres) = plusieurs mots du script, répartis selon leur longueur
    n = sum(len(w) for w in words); s = x["s"]
    for w in words:
        d = (x["e"] - x["s"]) * len(w) / n; W.append({"w": w, "s": round(s, 3), "e": round(s + d, 3)}); s += d
seen60 = 0
for w in W0:
    x = dict(w); x["w"] = x["w"].strip(); k = x["w"]
    if k == ".S.,": W[-1]["w"] += k; W[-1]["e"] = x["e"]
    elif k == "60": part(x, ["Sixty"])
    elif k == ",000": part(x, ["thousand"])
    elif k == "450": part(x, ["four", "hundred", "fifty"])
    elif k == "30": part(x, ["thirty"])
    elif k == "50": part(x, ["fifty"])
    elif k == "Petals.": part(x, ["Pedals."])
    elif k == "60.": part(x, ["sixty."])
    elif k == "148.": part(x, ["one", "forty-eight."])
    else: W.append(x)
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
V["found"] = at("found"); V["perfect"] = at("perfect"); V["carEnd"] = at("car", fin=True); V["sixty"] = at("sixty"); V["milesEnd"] = at("miles", fin=True)
V["and"] = at("and"); V["checked"] = at("checked"); V["odometer"] = at("odometer"); V["odometerEnd"] = at("odometer", fin=True)
V["digital"] = at("digital"); V["digitalEnd"] = at("digital", fin=True); V["cant"] = at("can't"); V["backEnd"] = at("back", fin=True)
V["it"] = at("it"); V["can"] = at("can", V["it"]); V["canEnd"] = at("can", V["it"], True)
V["us"] = at("in", V["canEnd"]); V["over"] = at("over"); V["four"] = at("four"); V["thousand2"] = at("thousand", V["four"]); V["yearEnd"] = at("year", fin=True)
V["europe"] = at("in", V["yearEnd"]); V["studies"] = at("studies"); V["thirty"] = at("thirty"); V["fifty"] = at("fifty", V["thirty"]); V["percent"] = at("percent"); V["across"] = at("across"); V["borderEnd"] = at("border", fin=True)
V["and2"] = at("and", V["borderEnd"]); V["digital2"] = at("digital", V["borderEnd"]); V["harder"] = at("harder"); V["catchEnd"] = at("catch", fin=True); V["nothing"] = at("nothing"); V["movesEnd"] = at("moves", fin=True)
V["so"] = at("so"); V["read"] = at("read"); V["insteadEnd"] = at("instead", fin=True); V["oil"] = at("oil"); V["stickerEnd"] = at("sticker", fin=True)
V["service"] = at("service"); V["recordsEnd"] = at("records", fin=True); V["pedals"] = at("pedals"); V["pedalsEnd"] = at("pedals", fin=True)
V["dash"] = at("dash"); V["sixty2"] = at("sixty", V["dash"]); V["sixty2End"] = at("sixty", V["dash"], True); V["sticker2"] = at("sticker", V["dash"]); V["one"] = at("one"); V["fortyEightEnd"] = at("forty-eight", fin=True)
V["bought"] = at("bought"); V["usedEnd"] = at("used", V["bought"], True); V["go"] = at("go"); V["fin"] = at("look", fin=True)
V["end"] = T
KEY = {"digital", "can", "four", "hundred", "fifty", "thousand", "thirty", "harder", "car", "one", "forty-eight", "look"}
SEGS = []; cur = []
def flush():
    global cur
    if cur:
        txt = " ".join(f"*{x['w']}*" if N(x["w"]) in KEY and not (N(x["w"]) in ("thousand", "car", "digital", "fifty") and x["t"] < V["it"]) else x["w"] for x in cur).replace("* *", " ")
        SEGS.append([cur[0]["t"], cur[-1]["f"], txt, cur[0]["who"]]); cur = []
for i, m in enumerate(mots):
    cur.append(m)
    nxt = mots[i + 1] if i + 1 < len(mots) else None
    if m["w"] != "U.S.," and m["w"][-1] in ".,?!:": flush()
    elif len(cur) >= 3 and not (nxt and nxt["w"][-1] in ".,?!:" and len(cur) == 3): flush()
flush()
open("../reperes.js", "w").write("// écrit par voix/montage.py\nwindow.VOIX = " + json.dumps(V) + ";\nwindow.SEGS = " + json.dumps(SEGS) + ";\n")
print("durée", T); print(V); print([s[2] for s in SEGS])
