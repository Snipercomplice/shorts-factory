#!/usr/bin/env python3
"""Resserre les pauses de voix.mp3 (silencedetect −32 dB) et accélère légèrement : voix_montee.wav + reperes.json (débuts de chaque segment parlé).
Usage : python3 montage.py [atempo]"""
import subprocess, json, sys, re
AT = float(sys.argv[1]) if len(sys.argv) > 1 else 1.05
out = subprocess.run(["ffmpeg","-v","info","-i","voix.mp3","-af","silencedetect=n=-32dB:d=0.25","-f","null","-"],capture_output=True,text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]
en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
END = 35.92   # fin de la voix, avant le bruit 35.96-36.04 (qa)
LINE_BREAKS = {4.55, 7.98, 14.24, 22.19, 28.91, 33.39}   # fin de ligne (p1..p6) : pause plus longue
segs = []; cur = 0.0; segs_t = []
for s, e in zip(st, en):
    segs.append((cur, s + 0.04)); cur = e - 0.04
segs.append((cur, END))
labels = ["p1a","p1b","p2","p3a","p3b","p3c","p3d","p4a","p4b","p4c","p4d","p5a","p5b","p5c","p6a","p6b","p6c","envoi"]
parts = []; t = 0.0; rep = {}
DROP = {"p4a", "p6c"}   # coupés (15/11) : « That's not a size. » et « Still the original? » pour tenir sous 29 s
keep = [i for i in range(len(segs)) if labels[i] not in DROP]
segs = [segs[i] for i in keep]; labels = [labels[i] for i in keep]
for i, (a, b) in enumerate(segs):
    gap = 0 if i == 0 else (0.36 if any(abs(segs[i-1][1]-0.04 - lb) < 0.3 for lb in LINE_BREAKS) else 0.26)
    if labels[i] in ("p4b", "p4c", "p4d", "envoi"): gap = 0.42
    t += gap; rep[labels[i]] = round(t / AT, 3); parts.append((a, b, gap)); t += (b - a)
rep["end"] = round(t / AT, 3)
# construction ffmpeg : concat de segments avec silences
filt = []; ins = []
for i, (a, b, gap) in enumerate(parts):
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]")
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,atempo={AT},aresample=48000[o]")
subprocess.run(["ffmpeg","-v","error","-y","-i","voix.mp3","-filter_complex",";".join(filt),"-map","[o]","-ac","1","voix_montee.wav"],check=True)
json.dump(rep, open("reperes.json","w"), indent=1); print(rep)
