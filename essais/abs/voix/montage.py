#!/usr/bin/env python3
"""Reel « pédale ABS, deux relances, le petit frère » (en_ep90_abspedal). Monte la voix de la narratrice (narr/voix.mp3, Kore,
2e requête après l'ajout de la personne demandé par h le 20/11 17:32Z) : coupes aux silences, respirations resserrées.
Gemini a lu les notes à voix haute à partir de la réplique 5 puis repris : répliques 1 à 4 au début du fichier (0-13,8 s),
répliques 5 à 8 dans la reprise (62,5-81,4 s). Tempo 1,03 (1re phrase : 1,10).
Mots horodatés par faster-whisper small.en (narr/mots.json) ; la ponctuation des sous-titres vient du script.
Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX, window.SEGS). Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.03
# (début, fin, silence avant[, tempo propre]) dans narr/voix.mp3. La 1re phrase est resserrée (×1,07 de plus) : trois mots de plus
# avant « on ice » depuis l'ajout du petit frère ; la respiration après « broke. » est allongée (0,42 s) pour laisser entendre le grognement seul.
SEG = [(0.35, 2.66, 0.0, 1.07), (3.04, 4.83, 0.26), (4.97, 5.72, 0.42), (6.26, 7.79, 0.26), (8.62, 10.53, 0.32), (10.73, 12.40, 0.16),
       (13.02, 13.83, 0.30), (62.51, 65.10, 0.28), (65.36, 67.80, 0.18), (68.12, 71.14, 0.30), (71.42, 72.71, 0.14),
       (73.31, 74.11, 0.28), (74.34, 75.33, 0.12), (75.65, 76.58, 0.14), (77.21, 78.51, 0.30), (78.61, 79.53, 0.14), (80.39, 81.38, 0.34)]
W = json.load(open("narr/mots.json")); W = W["words"] if isinstance(W, dict) else W
SCRIPT = " ".join(l["text"] for l in json.load(open("narr/script.json"))["lines"]).split()
t = 0.0; filt = []; ins = []; mots = []
for i, (a, b, gap, *tp) in enumerate(SEG):
    tp = tp[0] if tp else 1.0; t += gap; d = (b - a) / tp
    for w in W:
        if w["e"] > a + 0.05 and w["s"] < b and w["e"] <= b + 0.25:
            mots.append({"w": w["w"].strip(), "t": round((t + max(0, w["s"] - a) / tp) / TEMPO, 3), "f": round((t + min(d, (w["e"] - a) / tp)) / TEMPO, 3), "who": "narr"})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,atempo={tp},afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    if gap: filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,atempo={TEMPO}[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "narr/voix.mp3", "-filter_complex", ";".join(filt),
                "-map", "[o]", "-ac", "1", "-ar", "48000", "voix_montee.wav"], check=True)
T = round(t / TEMPO, 3)
assert len(mots) == len(SCRIPT), (len(mots), len(SCRIPT), [m["w"] for m in mots])
for m, s in zip(mots, SCRIPT):
    assert m["w"].strip(".,:?!").lower() == s.strip(".,:?!").lower(), (m["w"], s)
    m["w"] = s
json.dump({"end": T, "mots": mots}, open("reperes.json", "w"), indent=1)

def at(word, after=0.0, fin=False):
    for m in mots:
        if m["w"].strip(".,:?!").lower() == word and m["t"] >= after - 1e-6: return m["f"] if fin else m["t"]
    raise SystemExit(f"introuvable {word}")
V = {}
V["brother"] = at("brother"); V["braked"] = at("braked"); V["ice"] = at("ice"); V["pedal"] = at("pedal"); V["growled"] = at("growled"); V["brokeEnd"] = at("broke", fin=True)
V["so"] = at("so"); V["let"] = at("let"); V["goEnd"] = at("go", fin=True); V["and"] = at("and"); V["stopped"] = at("stopped"); V["downEnd"] = at("down", fin=True)
V["that"] = at("that"); V["itself"] = at("itself"); V["rapidly"] = at("rapidly"); V["pumping"] = at("pumping"); V["meEnd"] = at("him", fin=True)
V["why"] = at("why"); V["askEnd"] = at("that", V["why"], True)
V["because"] = at("because"); V["locked"] = at("locked"); V["slides"] = at("slides"); V["slidesEnd"] = at("slides", fin=True); V["turning"] = at("turning"); V["steer"] = at("steer"); V["steerEnd"] = at("steer", fin=True)
V["hondas"] = at("honda's"); V["dont"] = at("don't"); V["pump"] = at("pump"); V["hold"] = at("hold"); V["down2End"] = at("down", V["hold"], True)
V["press"] = at("press"); V["keep"] = at("keep"); V["steer2"] = at("steer", V["keep"]); V["aroundEnd"] = at("around", fin=True)
V["pedal2"] = at("pedal", V["aroundEnd"]); V["broken"] = at("broken"); V["it"] = at("it", V["broken"]); V["working"] = at("working"); V["workEnd"] = at("working", fin=True); V["nobody"] = at("nobody"); V["fin"] = at("him", V["nobody"], True)
V["end"] = T
KEY = {"broke", "stopped", "itself", "locked", "steer", "hold", "working"}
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
