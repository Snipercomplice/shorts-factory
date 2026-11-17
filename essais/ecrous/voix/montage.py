#!/usr/bin/env python3
"""Resserre les pauses de voix.mp3 (silencedetect −32 dB, 0,22 s) et accélère ×AT : voix_montee.wav + reperes.json.
Prise v1 (Kore, 27,7 s brut, 82 mots, 9 phrases, 17 segments parlés).
sa phrase (table SEG ci-dessous, vérifiée sur les durées : ≈ 0,3 s par mot). reperes.json : <key> = début de la phrase,
<key>_fin = fin ; s<n> / s<n>_fin = chaque segment (texte des cartons du haut) ; end.
Silence avant la réponse (methode_retention C3) : 0,5 s avant « Flip the order. », 0,35 s avant « With the tire… ».
Usage : python3 montage.py [atempo=1.1]"""
import subprocess, json, sys, re
AT = float(sys.argv[1]) if len(sys.argv) > 1 else 1.12
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voix.mp3"]))
out = subprocess.run(["ffmpeg","-v","info","-i","voix.mp3","-af","silencedetect=n=-32dB:d=0.22","-f","null","-"],capture_output=True,text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
bounds = [0.0] + [v for p in zip(st, en) for v in p] + [dur]
segs = [(max(0, bounds[2*i] - 0.04), min(dur, bounds[2*i+1] + 0.04)) for i in range(len(bounds)//2)]
segs = [s for s in segs if s[1] - s[0] > 0.12]
# (phrase, texte du segment) dans l'ordre des 33 segments détectés
SEG = [("hook","Flat tire."),("hook","First move:"),("hook","jack the car up..."),("hook","right?"),
 ("push","Then you put the wrench"),("push","on the nut, and push."),
 ("turns","And the wheel"),("turns","just"),("turns","turns with you."),
 ("harder","So you push harder..."),("harder","on a car sitting on one little jack."),
 ("warn","Kia's manual warns it can easily roll off."),
 ("order","Flip the order."),
 ("road","With the tire still on the ground, the road holds the wheel for you."),
 ("gesture","Loosen every nut half a turn."),("gesture","Then jack it up."),
 ("envoi","Send this to someone who's never changed a tire.")]
assert len(segs) == len(SEG), (len(segs), len(SEG), segs)
SIL = {"order": 0.5, "road": 0.35, "envoi": 0.3, "turns": 0.2}      # silences voulus avant certaines phrases
parts = []; t = 0.0; rep = {"segments": []}
for i, ((a, b), (key, txt)) in enumerate(zip(segs, SEG)):
    new = i == 0 or SEG[i-1][0] != key
    gap = 0 if i == 0 else (SIL.get(key, 0.28) if new else 0.14)
    t += gap
    if new: rep[key] = round(t / AT, 3)
    rep["segments"].append({"i": i + 1, "key": key, "text": txt, "a": round(t / AT, 3), "b": round((t + b - a) / AT, 3)})
    parts.append((a, b, gap)); t += b - a; rep[key + "_fin"] = round(t / AT, 3)
rep["end"] = round(t / AT, 3)
filt = []; ins = []
for i, (a, b, gap) in enumerate(parts):
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]")
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,atempo={AT},aresample=48000[o]")
subprocess.run(["ffmpeg","-v","error","-y","-i","voix.mp3","-filter_complex",";".join(filt),"-map","[o]","-ac","1","voix_montee.wav"],check=True)
json.dump(rep, open("reperes.json","w"), indent=1)
for k, v in rep.items():
    if k != "segments" and not k.endswith("_fin"): print(k, v, rep.get(k + "_fin"))
print("end", rep["end"])
