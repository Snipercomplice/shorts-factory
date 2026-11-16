#!/usr/bin/env python3
"""Resserre les pauses de voix.mp3 (silencedetect −32 dB, 0,18 s) et accélère d'un facteur fixe : voix_montee.wav + reperes.json.
Prise v1 (Kore « conteur », 32,4 s brut, 85 mots ; texte vérifié par transcription Gemini, aucun mot manquant ni doublé).
Segments parlés fusionnés quand la pause est voulue : « But | pump experts… », « From | you. » (ligne clé).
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
MERGE = [(1, 2), (5, 6)]                     # (indices après filtrage) : « But » + « pump experts… », « From » + « you. »
for i, j in reversed(MERGE): segs[i:j+1] = [(segs[i][0], segs[j][1])]
segs = [(max(0, a - 0.04), min(dur, b + 0.04)) for a, b in segs]
# (clé, texte, silence avant en s, avant atempo)
SEG = [("hook","At the pump, that sign blames your phone.",0),("experts","But pump experts have never traced a single fire to one.",0.3),
 ("rare","Almost two hundred rare fires?",0.3),("static","Static.",0.4),("you","From you.",0.35),
 ("seat","It's cold, so you slide back into your warm seat while it fills.",0.45),
 ("jacket","Your jacket rubs the seat.",0.3),("dry","In dry winter air,",0.25),("volts","that's thousands of volts.",0.12),
 ("door","That's why your car door zaps you in winter.",0.4),
 ("step","You step out,",0.35),("grab","grab the nozzle...",0.12),("spark","and the spark jumps into the fumes.",0.2),
 ("stay","So stay out while it pumps.",0.45),("touch","Or touch the door metal first.",0.25)]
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
