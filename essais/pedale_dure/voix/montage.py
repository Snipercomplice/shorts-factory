#!/usr/bin/env python3
"""Resserre les pauses de voix.mp3 (silencedetect −32 dB, 0,18 s) et accélère pour finir à END_S : voix_montee.wav + reperes.json.
Prise v1 (Kore « conteur », 35,0 s brut, 83 mots, 17 segments parlés). reperes.json : <key> = début du segment, <key>_fin = fin ;
segments = [{i, key, text, a, b}] (texte des sous-titres) ; end. Respiration voulue avant « Don't. » (ligne clé).
Usage : python3 montage.py [fin_s=25.0]"""
import subprocess, json, sys, re
END = float(sys.argv[1]) if len(sys.argv) > 1 else 25.0
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voix.mp3"]))
out = subprocess.run(["ffmpeg","-v","info","-i","voix.mp3","-af","silencedetect=n=-32dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
bounds = [0.0] + [v for p in zip(st, en) for v in p] + [dur]
segs = [(max(0, bounds[2*i] - 0.04), min(dur, bounds[2*i+1] + 0.04)) for i in range(len(bounds)//2)]
segs = [s for s in segs if s[1] - s[0] > 0.12]
# (clé, texte, silence avant en s, avant atempo)
SEG = [("hook","Ever felt your brake pedal sink when you start the car?",0),("why","Why?",0.2),
 ("can","Behind it sits a big can.",0.3),("suck","The engine sucks the air out of it.",0.14),
 ("press","Press,",0.3),("rush","and outside air rushes in behind a diaphragm, pushing along with your foot.",0.1),
 ("off","Engine off?",0.34),("nosuck","No more suction.",0.2),("spend","Every press spends what's left...",0.2),("stone","until the pedal turns to stone.",0.2),
 ("dies","So if your engine ever dies while driving,",0.4),("instinct","your instinct says pump.",0.12),
 ("dont","Don't.",0.5),("burns","Pumping burns the last of it.",0.34),
 ("work","Your brakes still work.",0.4),("hard","Press hard,",0.18),("hold","and hold.",0.18)]
assert len(segs) == len(SEG), (len(segs), len(SEG), segs)
t = sum(g + b - a for (a, b), (_, _, g) in zip(segs, SEG))
AT = round(t / END, 3); print("atempo", AT)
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
