#!/usr/bin/env python3
"""Resserre les pauses de voix.mp3 (silencedetect −32 dB, 0,22 s) et accélère ×1,08 : voix_montee.wav + reperes.json (début de chaque segment parlé).
Usage : python3 montage.py [atempo]"""
import subprocess, json, sys, re
AT = float(sys.argv[1]) if len(sys.argv) > 1 else 1.04
out = subprocess.run(["ffmpeg","-v","info","-i","voix.mp3","-af","silencedetect=n=-32dB:d=0.22","-f","null","-"],capture_output=True,text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]
en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
labels = ["which","a","b","tread","shine","answer","n2419","week","andb","n2626","new","rubber","ford","find","spare","envoi"]
LONG = {"tread","answer","n2419","andb","rubber","find","envoi"}   # début de ligne : pause un peu plus longue
segs = [(en[i] - 0.04, st[i + 1] + 0.04) for i in range(len(en) - 1)]
assert len(segs) == len(labels), (len(segs), len(labels))
parts = []; t = 0.0; rep = {}
for i, (a, b) in enumerate(segs):
    gap = 0 if i == 0 else (0.32 if labels[i] in LONG else 0.2)
    t += gap; rep[labels[i]] = round(t / AT, 3); parts.append((a, b, gap)); t += b - a
rep["end"] = round(t / AT, 3)
filt = []; ins = []
for i, (a, b, gap) in enumerate(parts):
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]")
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,atempo={AT},aresample=48000[o]")
subprocess.run(["ffmpeg","-v","error","-y","-i","voix.mp3","-filter_complex",";".join(filt),"-map","[o]","-ac","1","voix_montee.wav"],check=True)
json.dump(rep, open("reperes.json","w"), indent=1); print(rep)
