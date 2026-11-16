#!/usr/bin/env python3
"""Reel « l'autre file » : resserre les pauses de voix.mp3 (silencedetect −32 dB, 0,18 s) et accélère d'un facteur fixe : voix_montee.wav + reperes.json.
Prise v1 (Kore « conteur », 45,4 s brut, 117 mots ; texte vérifié par transcription Gemini 3.6 flash : aucun mot manquant ni doublé).
reperes.json : <key> = début du segment, <key>_fin = fin ; segments = [{i, key, text, a, b}] ; end. Vitesse FIXE (h : Kore ≤ ×1,15).
Usage : python3 montage.py [atempo=1.12]"""
import subprocess, json, sys, re
AT = float(sys.argv[1]) if len(sys.argv) > 1 else 1.12
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voix.mp3"]))
out = subprocess.run(["ffmpeg","-v","info","-i","voix.mp3","-af","silencedetect=n=-32dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
bounds = [0.0] + [v for p in zip(st, en) for v in p] + [dur]
segs = [(bounds[2*i], bounds[2*i+1]) for i in range(len(bounds)//2)]
segs = [s for s in segs if s[1] - s[0] > 0.1]
segs = [(max(0, a - 0.04), min(dur, b + 0.04)) for a, b in segs]
# (clé, texte, silence avant en s, avant atempo) ; découpage relu le 16/11 (transcription Gemini clip par clip + nombre de mots par durée)
SEG = [("hook","In traffic,",0),("hook2","the other lane",0.12),("hook3","always moves faster.",0.1),
 ("study","In one study,",0.45),("study2","student drivers watched real traffic.",0.15),("seventy","Seventy percent",0.35),("said","said the next lane was faster.",0.1),
 ("slower","It was actually",0.4),("slower2","slower.",0.1),("why","So why does it feel faster?",0.45),
 ("crawl","When traffic crawls,",0.5),("bunch","cars bunch up,",0.15),("passslow","and they pass you slowly,",0.15),("onebyone","one by one.",0.2),
 ("flow","When it flows, they spread out, and you pass them in seconds.",0.5),("same","Same number of cars,",0.5),("more","but you spend way more time being passed.",0.12),
 ("ahead","And",0.5),("ahead2","you look ahead.",0.15),("vanish","The cars you pass vanish.",0.35),("stay","The ones passing you stay right there.",0.35),
 ("thatswhy","That's why, the second you switch,",0.5),("left","the lane you left seems to take off.",0.12),
 ("verdict","The other lane isn't faster.",0.55),("longer","You just watch it longer.",0.3)]
assert len(segs) == len(SEG), (len(segs), len(SEG), segs)
rep = {"segments": []}; t = 0.0
for i, ((a, b), (key, txt, gap)) in enumerate(zip(segs, SEG)):
    t += gap; rep[key] = round(t / AT, 3)
    rep["segments"].append({"i": i + 1, "key": key, "text": txt, "a": round(t / AT, 3), "b": round((t + b - a) / AT, 3)})
    t += b - a; rep[key + "_fin"] = round(t / AT, 3)
rep["end"] = round(t / AT, 3); rep["atempo"] = AT
filt = []; ins = []
for i, ((a, b), (_, _, gap)) in enumerate(zip(segs, SEG)):
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]")
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,atempo={AT},aresample=48000[o]")
subprocess.run(["ffmpeg","-v","error","-y","-i","voix.mp3","-filter_complex",";".join(filt),"-map","[o]","-ac","1","voix_montee.wav"],check=True)
json.dump(rep, open("reperes.json","w"), indent=1)
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f}  {s["key"]:9s} {s["text"]}')
print("end", rep["end"])
