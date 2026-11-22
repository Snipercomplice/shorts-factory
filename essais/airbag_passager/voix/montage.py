#!/usr/bin/env python3
"""Reel « le siège qui décide de l'airbag » (en_ep98_airbagseat). Monte la prise choisie (narr/prise_A.mp3, Kore,
gemini-2.5-flash-preview-tts, 22/11 ; transcrite mot pour mot par faster-whisper small.en dans narr/mots_A.json).
Le débit de la prise est gardé (tempo 1,0) ; on n'ajoute du silence qu'aux endroits où l'image a besoin d'un temps :
après « off. » (le voyant reste seul), avant « So why her? » (creux avant le pic), entre les trois gestes de la fin,
et avant « On! ». Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX, window.SEGS).
Usage : python3 montage.py [A|B|C]"""
import json, subprocess, sys
P = sys.argv[1] if len(sys.argv) > 1 else "A"
W = [dict(w, w=w["w"].strip()) for w in json.load(open(f"narr/mots_{P}.json"))]
SCRIPT = " ".join(l["text"] for l in json.load(open("narr/script.json"))["lines"]).split()
N = lambda s: s.strip(".,:?!").lower().replace("’", "'")
FIX = {"19": "nineteen", "child's": "child"}
assert len(W) == len(SCRIPT), (len(W), len(SCRIPT))
for w, s in zip(W, SCRIPT):
    assert FIX.get(N(w["w"]), N(w["w"])) == N(s), (w["w"], s)
    w["w"] = s
# silence ajouté APRÈS le mot (index du mot dans le script, secondes)
def idx(word, n=1):
    k = 0
    for i, w in enumerate(W):
        if N(w["w"]) == word:
            k += 1
            if k == n: return i
    raise SystemExit(word)
GAPS = {idx("front"): 0.15, idx("off"): 0.35, idx("kid"): 0.3, idx("out", 2): 0.45, idx("straight"): 0.25, idx("car", 2): 0.45, idx("flipped"): 0.2}
cuts = sorted(GAPS)   # on coupe au milieu du silence qui suit chaque mot concerné
bounds = [0.0] + [round((W[i]["e"] + W[i + 1]["s"]) / 2, 3) for i in cuts] + [W[-1]["e"] + 0.35]
filt, ins, t, mots, seg = [], [], 0.0, [], 0
for k in range(len(bounds) - 1):
    a, b = bounds[k], bounds[k + 1]
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.01,afade=t=out:st={b-a-0.02:.3f}:d=0.02[s{k}]"); ins.append(f"[s{k}]")
    for w in W:
        if a <= (w["s"] + w["e"]) / 2 < b: mots.append({"w": w["w"], "t": round(t + w["s"] - a, 3), "f": round(t + w["e"] - a, 3)})
    t += b - a
    if k < len(cuts):
        gap = GAPS[cuts[k]]; filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{k}]"); ins.append(f"[g{k}]"); t += gap
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"narr/prise_{P}.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "-ar", "48000", "voix_montee.wav"], check=True)
json.dump({"prise": P, "end": round(t, 3), "mots": mots}, open("reperes.json", "w"), indent=1)
def at(word, n=1, fin=False):
    k = 0
    for m in mots:
        if N(m["w"]) == word:
            k += 1
            if k == n: return m["f"] if fin else m["t"]
    raise SystemExit(f"introuvable {word}")
V = {"front": at("front", fin=True), "switched": at("switched"), "off1": at("off"), "offEnd": at("off", fin=True), "nineteen": at("nineteen"),
     "honestly": at("honestly"), "light1": at("light"), "broken1": at("broken"), "ignored": at("ignored"), "turns": at("turns"), "decision": at("decision"),
     "reads": at("reads"), "whoever": at("whoever's"), "child": at("child"), "shuts": at("shuts"), "purpose": at("purpose"), "kill": at("kill"), "kidEnd": at("kid", fin=True),
     "why": at("so", 2), "her": at("her", 2), "because2": at("because", 2), "cushion": at("cushion"), "hunched": at("hunched"), "seat3": at("seat", 3), "doesnt": at("doesn't"), "adult": at("adult"), "adultEnd": at("adult", fin=True),
     "pulled": at("pulled"), "outEnd": at("out", 2, fin=True), "sat": at("sat"), "straightEnd": at("straight", fin=True), "restarted": at("restarted"), "carEnd": at("car", 2, fin=True),
     "flipped": at("flipped"), "on": at("on", 4), "onEnd": at("on", 4, fin=True), "end": round(t, 3)}
# sous-titres : un groupe de 2 à 4 mots, coupé aux virgules et aux points ; *mot* = orange
HI = {"off.", "decision.", "cushion,", "On."}
groups, cur = [], []
for m in mots:
    cur.append(m)
    if m["w"][-1] in ".,?!" or len(cur) == 4:
        groups.append(cur); cur = []
if cur: groups.append(cur)
SEGS = [[g[0]["t"], g[-1]["f"], " ".join(f"*{m['w']}*" if m["w"] in HI else m["w"] for m in g)] for g in groups]
open("../reperes.js", "w").write("// écrit par voix/montage.py\nwindow.VOIX = " + json.dumps(V) + ";\nwindow.SEGS = " + json.dumps(SEGS) + ";\n")
print("durée", round(t, 2), "s ;", len(mots), "mots ;", len(SEGS), "sous-titres")
