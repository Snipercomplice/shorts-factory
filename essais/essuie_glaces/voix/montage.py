#!/usr/bin/env python3
"""Resserre les pauses de voix.mp3 (silencedetect −32 dB, 0,18 s) et accélère d’un facteur fixe : voix_montee.wav + reperes.json.
Prise v1 (Kore « conteur », 25,6 s brut, 61 mots, 16 segments parlés). reperes.json : <key> = début du segment, <key>_fin = fin ;
segments = [{i, key, text, a, b}] (texte des sous-titres) ; end. Respiration voulue après « something has to give ». Vitesse FIXE (h : Kore ≤ ×1,15).
Usage : python3 montage.py [atempo=1.12]"""
import subprocess, json, sys, re
AT = float(sys.argv[1]) if len(sys.argv) > 1 else 1.12
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voix.mp3"]))
out = subprocess.run(["ffmpeg","-v","info","-i","voix.mp3","-af","silencedetect=n=-32dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
bounds = [0.0] + [v for p in zip(st, en) for v in p] + [dur]
segs = [(max(0, bounds[2*i] - 0.04), min(dur, bounds[2*i+1] + 0.04)) for i in range(len(bounds)//2)]
segs = [s for s in segs if s[1] - s[0] > 0.12]
# (clé, texte, silence avant en s, avant atempo)
SEG = [("hook","Frosted windshield.",0),("first","First move?",0.15),("on","Wipers on.",0.12),
 ("froze","But overnight, that rubber froze to the glass.",0.35),
 ("pulls","The motor pulls anyway.",0.3),("give","The blade can't move... so something has to give.",0.15),
 ("mazda","Mazda's manual warns:",0.5),("damage","run them frozen, and you can damage the rubber",0.12),("motor","and the motor.",0.1),
 ("so","So",0.4),("before","before you start the car:",0.06),("off","wiper lever off.",0.12),
 ("defrost","Defrost",0.4),("ten","about ten minutes.",0.08),("heat","Let the heat free the blades.",0.25),
 ("wipe","Then wipe.",0.45)]
assert len(segs) == len(SEG), (len(segs), len(SEG), segs)
print("atempo", AT)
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
