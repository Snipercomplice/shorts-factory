#!/usr/bin/env python3
"""Resserre les pauses de voix.mp3 (silencedetect −32 dB, 0,18 s) et accélère d'un facteur fixe : voix_montee.wav + reperes.json.
Prise 1 neige sur le toit (Kore « conteur », 41,3 s brut, 92 mots ; texte vérifié par 3 transcriptions Gemini : « a thousand-dollar fine » dit au lieu de « a thousand dollars », gardé).
Segments fusionnés : « That's | why… », « In New Jersey, | if it hits… ».
reperes.json : <key> = début du segment, <key>_fin = fin ; segments = [{i, key, text, a, b}] ; end. Vitesse FIXE (h : Kore ≤ ×1,15).
Usage : python3 montage.py [atempo=1.12]"""
import subprocess, json, sys, re
AT = float(sys.argv[1]) if len(sys.argv) > 1 else 1.15
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voix.mp3"]))
out = subprocess.run(["ffmpeg","-v","info","-i","voix.mp3","-af","silencedetect=n=-32dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
bounds = [0.0] + [v for p in zip(st, en) for v in p] + [dur]
segs = [(bounds[2*i], bounds[2*i+1]) for i in range(len(bounds)//2)]
segs = [s for s in segs if s[1] - s[0] > 0.1]
MERGE = [(9, 10), (18, 19)]   # (indices après filtrage)
for i, j in reversed(MERGE): segs[i:j+1] = [(segs[i][0], segs[j][1])]
segs = [(max(0, a - 0.04), min(dur, b + 0.04)) for a, b in segs]
# (clé, texte, silence avant en s, avant atempo)
SEG = [("hook","Do you really need to clear the snow off your roof?",0),("driveway","It started in your driveway.",0.3),
 ("did","You did the windshield.",0.3),("stays","The roof stays.",0.15),
 ("red1","First red light.",0.45),("moves","It moves.",0.45),("red2","Second.",0.4),("more","More.",0.4),
 ("red3","Third.",0.45),("why","That's why roof snow lands on your windshield the moment you brake.",1.15),
 ("blind","Blind, mid-intersection.",0.22),("highway","And on the highway, it doesn't blow off in flakes.",0.4),
 ("chunks","It flies off in chunks.",0.2),("onto","Onto the car behind you.",0.12),
 ("roof1","Roof first.",0.42),("glass","Then the glass.",0.2),
 ("hat","Your car was wearing a hat.",0.42),("nj","In New Jersey, if it hits another car, that hat costs up to a thousand-dollar fine.",0.3),
 ("question","Be honest:",0.55),("clear","do you clear yours?",0.12)]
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
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f}  {s["key"]:8s} {s["text"]}')
print("end", rep["end"])
