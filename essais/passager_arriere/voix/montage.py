#!/usr/bin/env python3
"""Reel « le passager arrière sans ceinture » (en_ep96_backseat). Monte la voix de la narratrice (narr/voix.mp3, Kore,
une requête, 29,3 s brut). Prise 2 (22/11 12:20) : première phrase du pitch rétablie mot pour mot ; Gemini a lu des consignes après « click » (32-44 s),
coupées ; pauses internes de l'accroche resserrées à 0,05 s. Une coupe par souffle, silences choisis pour l'image : la question tient jusqu'à 3,5 s (barre de 3 s),
un temps après « folds » pour voir le dossier céder avant « Me. ». Tempo 1,0 (h 21/11 : pas d'accélération).
Mots horodatés par faster-whisper small.en (narr/mots.json) ; il écrit « 3 » et « Head on » : raccordés au script ici.
Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX, window.SEGS). Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.0
SEG = [(0.0, 0.94, 0.20), (1.64, 2.68, 0.20), (2.91, 3.37, 0.06), (3.51, 4.08, 0.05), (4.21, 4.70, 0.05), (5.32, 5.83, 0.40),
       (6.29, 7.04, 0.25), (7.70, 8.03, 0.35), (9.13, 12.08, 0.45), (12.41, 13.07, 0.15), (13.21, 14.01, 0.10), (14.56, 15.24, 0.45),
       (15.89, 16.85, 0.15), (17.12, 18.30, 0.10), (18.75, 20.55, 0.25), (21.30, 21.64, 0.35), (22.25, 22.61, 0.35), (23.18, 24.22, 0.40),
       (24.51, 25.79, 0.20), (26.56, 27.08, 0.60), (27.68, 28.58, 0.10), (28.88, 29.58, 0.12), (30.25, 31.61, 0.30)]
W = []
for w in json.load(open("narr/mots.json")):
    x = dict(w); x["w"] = x["w"].strip()
    if x["s"] > SEG[-1][1]: continue                       # la répétition de fin
    if x["w"] == "on" and W and W[-1]["w"] == "Head": W[-1]["w"] = "Head-on"; W[-1]["e"] = x["e"]; continue
    if x["w"] == "seat" and W and W[-1]["w"] == "back": W[-1]["w"] = "back-seat"; W[-1]["e"] = x["e"]; continue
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
V = {"three": at("three"), "something": at("something"), "kill": at("kill"), "meEnd": at("driver", fin=True),
     "not1": at("not"), "phone": at("phone"), "not2": at("not", 2), "coffee": at("coffee"), "him": at("him"), "himEnd": at("him", fin=True),
     "always": at("i"), "belt": at("belt"), "business": at("business", fin=True), "body": at("body"), "choice": at("choice"), "choiceEnd": at("choice", fin=True),
     "head": at("head-on"), "crashEnd": at("crash", fin=True), "flies": at("flies"), "forward": at("forward"), "into": at("into"), "seat1": at("seat"), "seat1End": at("seat", fin=True),
     "and": at("and"), "folds": at("folds"), "foldsEnd": at("folds", fin=True),
     "me2": at("me"), "belted": at("belted"), "odds": at("odds"), "dying": at("dying"), "more": at("more"), "double": at("double"), "doubleEnd": at("double", fin=True),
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
