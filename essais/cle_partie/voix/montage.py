#!/usr/bin/env python3
"""Reel « la clé partie avec elle » (en_ep93_keygone). Monte la voix de la narratrice (narr/voix.mp3, Kore, une requête,
lecture mot pour mot en 30,0 s). Prise 2 du 21/11 (h : « la réaction est un peu robotique ») : jeu dirigé phrase par phrase
(incrédule, insouciante, grimace, panique) et quatre « no » ajoutés quand la voiture refuse de redémarrer.
Une coupe par souffle, silences choisis pour l'image (0,30 s en tête : la portière claque seule ; 1,30 s après « switched it
off » : le bouton, les trois bips du refus, puis « No. »). Deux pauses internes resserrées (« So… I kept driving », « later, I »).
Tempo 1,08. Prise 3 du 21/11 (h : recette en fonctions) : phrases liées, relance « And here's the trap », silences resserrés.
Mots horodatés par faster-whisper small.en (narr/mots.json) ; il écrit « push -button » et « 30 ,000 » : raccordés au script ici.
Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX, window.SEGS). Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.08
# (début, fin, silence avant) dans narr/voix.mp3, bornes prises sur les silences mesurés (silencedetect −38 dB)
SEG = [(0.00, 3.45, 0.30), (3.86, 6.27, 0.35), (6.73, 8.44, 0.35), (8.69, 12.32, 0.35), (12.46, 13.20, 0.18), (13.66, 14.67, 0.35),
       (14.99, 15.94, 0.50), (16.16, 17.12, 0.18), (17.40, 18.60, 0.30), (19.76, 20.12, 1.30), (20.33, 22.22, 0.35),
       (22.36, 23.79, 0.16), (25.14, 27.93, 0.55), (28.12, 29.19, 0.22), (29.36, 30.74, 0.22)]
W0 = json.load(open("narr/mots.json")); W = []
for w in W0:
    x = dict(w); x["w"] = x["w"].strip()
    if x["w"] in ("-button", "button") and W and W[-1]["w"].startswith("push"): W[-1]["w"] = "push-button"; W[-1]["e"] = x["e"]; continue
    x["w"] = {"30": "thirty", ",000": "thousand"}.get(x["w"], x["w"])
    W.append(x)
SCRIPT = " ".join(l["text"] for l in json.load(open("narr/script.json"))["lines"]).split()
t = 0.0; filt = []; ins = []; mots = []
def seg_de(w):   # whisper déborde parfois sur un silence : le mot va au segment le plus proche de son milieu
    m = (w["s"] + w["e"]) / 2
    return min(range(len(SEG)), key=lambda i: 0 if SEG[i][0] <= m <= SEG[i][1] else min(abs(m - SEG[i][0]), abs(m - SEG[i][1])))
for w in W: w["seg"] = seg_de(w)
for i, (a, b, gap) in enumerate(SEG):
    t += gap; d = (b - a) / TEMPO
    for w in W:
        if w["seg"] == i:
            s0 = min(d, max(0, (w["s"] - a) / TEMPO)); e0 = min(d, max(s0 + 0.05, (w["e"] - a) / TEMPO))
            mots.append({"w": w["w"], "t": round(t + s0, 3), "f": round(t + e0, 3)})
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
     "no": at("no"), "no2": at("no", 2), "noEnd": at("no", 4, True), "mykey": at("my", 3), "thirty": at("thirty"), "feet": at("feet"), "feetEnd": at("feet", fin=True),
     "if": at("if"), "beep": at("beeps"), "door": at("door"), "doorEnd": at("door", fin=True), "dont": at("don't"), "off2End": at("off", 2, True), "drive2": at("drive", 2), "fin": at("spare", fin=True), "end": T}
KEYI = set()
for i, m in enumerate(mots):
    n = N(m["w"])
    if (n == "bag") or n == "nothing" or n == "start" or n == "trap" or n in ("thirty", "thousand", "feet") or n == "don't": KEYI.add(i)
SEGS = []; cur = []
def flush():
    global cur
    if cur:
        txt = " ".join(f"*{x['w']}*" if x["i"] in KEYI else x["w"] for x in cur).replace("* *", " ")
        SEGS.append([cur[0]["t"], cur[-1]["f"], txt, "narr"]); cur = []
for i, m in enumerate(mots):
    m["i"] = i; cur.append(m)
    nxt = mots[i + 1] if i + 1 < len(mots) else None
    if m["w"][-1] in ".?!:" or (m["w"][-1] == "," and len(cur) > 1 and N(m["w"]) != "no"): flush()
    elif len(cur) >= 3 and not (nxt and nxt["w"][-1] in ".,?!:" and len(cur) == 3): flush()
flush()
open("../reperes.js", "w").write("// écrit par voix/montage.py\nwindow.VOIX = " + json.dumps(V) + ";\nwindow.SEGS = " + json.dumps(SEGS) + ";\n")
print("durée", T); print(V); print([s[2] for s in SEGS])
