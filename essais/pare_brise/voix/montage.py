#!/usr/bin/env python3
"""Resserre les pauses de voix.mp3 (silencedetect −32 dB, 0,22 s) et accélère ×1,2 : voix_montee.wav + reperes.json (début de chaque segment parlé).
Prise v5.1 (gemini-2.5-flash-preview-tts, Kore, 29,9 s, 62 mots : audit DA de h 15/11 20:36, cible 22 s) : 13 segments parlés, la prise commence et finit par de la parole (bornes [0]+silences+[dur]).
Usage : python3 montage.py [atempo]"""
import subprocess, json, sys, re
AT = float(sys.argv[1]) if len(sys.argv) > 1 else 1.2
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voix.mp3"]))
out = subprocess.run(["ffmpeg","-v","info","-i","voix.mp3","-af","silencedetect=n=-32dB:d=0.22","-f","null","-"],capture_output=True,text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]
en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
labels = ["years","why","cost","boil","frozen","intact","chip","point","camera","recal","spray","scraper","envoi"]
LONG = {"cost","boil","intact","camera","spray","envoi"}   # début de phrase : pause un peu plus longue
bounds = [0.0] + [v for p in zip(st, en) for v in p] + [dur]
segs = [(max(0, bounds[2*i] - 0.04), min(dur, bounds[2*i+1] + 0.04)) for i in range(len(bounds)//2)]
segs = [s for s in segs if s[1] - s[0] > 0.12]   # silence de tête ou de queue = segment vide
assert len(segs) == len(labels), (len(segs), len(labels), segs)
parts = []; t = 0.0; rep = {}
for i, (a, b) in enumerate(segs):
    gap = 0 if i == 0 else (0.5 if labels[i] == "point" else 0.26 if labels[i] in LONG else 0.14)   # « point » = la réponse : silence avant (methode_retention C3)
    t += gap; rep[labels[i]] = round(t / AT, 3); parts.append((a, b, gap)); t += b - a; rep[labels[i] + "_fin"] = round(t / AT, 3)   # fin du segment parlé (sous-titres)
rep["end"] = round(t / AT, 3)
filt = []; ins = []
for i, (a, b, gap) in enumerate(parts):
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]")
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,atempo={AT},aresample=48000[o]")
subprocess.run(["ffmpeg","-v","error","-y","-i","voix.mp3","-filter_complex",";".join(filt),"-map","[o]","-ac","1","voix_montee.wav"],check=True)
json.dump(rep, open("reperes.json","w"), indent=1); print(rep)
