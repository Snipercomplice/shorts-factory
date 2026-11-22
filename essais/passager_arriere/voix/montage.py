#!/usr/bin/env python3
"""Reel « le passager arrière sans ceinture » (en_ep96_backseat). Monte la voix de la narratrice (narr/voix.mp3, Kore,
une requête, 29,3 s brut). Gemini a répété « And I wait for the click. » en fin de prise (27,6-28,4 s) : la répétition
est coupée. Une coupe par souffle, silences choisis pour l'image : la question tient jusqu'à 3,5 s (barre de 3 s),
un temps après « folds » pour voir le dossier céder avant « Me. ». Tempo 1,0 (h 21/11 : pas d'accélération).
Mots horodatés par faster-whisper small.en (narr/mots.json) ; il écrit « 3 » et « Head on » : raccordés au script ici.
Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX, window.SEGS). Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.0
SEG = [(0.37, 1.25, 0.20), (1.62, 3.81, 0.25), (4.28, 5.76, 0.45), (6.06, 6.46, 0.35), (7.23, 9.44, 0.50), (9.69, 10.87, 0.20),
       (11.29, 12.02, 0.45), (12.28, 13.44, 0.15), (13.70, 14.73, 0.10), (15.22, 16.40, 0.25), (17.09, 17.33, 1.00),
       (17.78, 18.17, 0.35), (18.72, 19.78, 0.40), (20.13, 20.86, 0.20), (21.64, 22.57, 0.60), (22.86, 23.95, 0.10),
       (24.14, 25.01, 0.12), (25.20, 26.97, 0.30)]
W = []
for w in json.load(open("narr/mots.json")):
    x = dict(w); x["w"] = x["w"].strip()
    if x["s"] > SEG[-1][1]: continue                       # la répétition de fin
    if x["w"] == "on" and W and W[-1]["w"] == "Head": W[-1]["w"] = "Head-on"; W[-1]["e"] = x["e"]; continue
    x["w"] = {"3": "Three"}.get(x["w"], x["w"]); W.append(x)
SCRIPT = " ".join(l["text"] for l in json.load(open("narr/script.json"))["lines"]).split()
t = 0.0; filt = []; ins = []; mots = []
def seg_de(w):
    m = (w["s"] + w["e"]) / 2
    return min(range(len(SEG)), key=lambda i: 0 if SEG[i][0] <= m <= SEG[i][1] else min(abs(m - SEG[i][0]), abs(m - SEG[i][1])))
for w in W: w["seg"] = seg_de(w)
for i, (a, b, gap) in enumerate(SEG):
    t += gap; d = (b - a) / TEMPO
    for w in W:
        if w["seg"] == i:
            s0 = min(d, max(0, (w["s"] - a) / TEMPO)); e0 = min(d, max(s0 + 0.05, (w["e"] - a) / TEMPO))
            mots.append({"w": w["w"], "t": round(t + s0, 3), "f": round(t + e0, 3)})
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
V = {"three": at("three"), "something": at("something"), "kill": at("kill"), "meEnd": at("me", fin=True),
     "not1": at("not"), "phone": at("phone"), "not2": at("not", 2), "coffee": at("coffee"), "him": at("him"), "himEnd": at("him", fin=True),
     "always": at("i"), "belt": at("belt"), "business": at("business", fin=True), "body": at("body"), "choice": at("choice"), "choiceEnd": at("choice", fin=True),
     "head": at("head-on"), "crashEnd": at("crash", fin=True), "flies": at("flies"), "forward": at("forward"), "into": at("into"), "seat1": at("seat"), "seat1End": at("seat", fin=True),
     "and": at("and"), "folds": at("folds"), "foldsEnd": at("folds", fin=True),
     "me2": at("me", 2), "belted": at("belted"), "odds": at("odds"), "dying": at("dying"), "more": at("more"), "double": at("double"), "doubleEnd": at("double", fin=True),
     "so": at("so"), "before": at("before"), "start": at("start"), "check": at("check"), "mirror": at("mirror"), "mirrorEnd": at("mirror", fin=True),
     "wait": at("wait"), "click": at("click"), "fin": at("click", fin=True), "end": T}
KEYI = {i for i, m in enumerate(mots) if N(m["w"]) in ("him", "folds", "double", "click")}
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
