#!/usr/bin/env python3
"""Resserre les pauses de voix.mp3 (silencedetect −32 dB, 0,18 s), pose des silences choisis, accélère d'un facteur fixe :
voix_montee.wav + reperes.json. Prise 1 « clés près de la porte » (Kore conteur, 34,2 s brut ; texte vérifié par
transcription Gemini 3 Flash : conforme). reperes.json : <key> = début, <key>_fin = fin ; segments ; end.
Usage : python3 montage.py [atempo=1.15]
v5 (h 16/11 22:17, « décroché à 3 s ») : « Three a.m. » retiré (SKIP) ; pauses internes de chaque phrase (−32 dB, 35 ms)
écrites dans reperes.json → les sous-titres coupent sur une vraie pause, pas au prorata des lettres."""
import subprocess, json, sys, re
AT = float(sys.argv[1]) if len(sys.argv) > 1 else 1.15
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voix.mp3"]))
out = subprocess.run(["ffmpeg","-v","info","-i","voix.mp3","-af","silencedetect=n=-32dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
bounds = [0.0] + [v for p in zip(st, en) for v in p] + [dur]
segs = [(bounds[2*i], bounds[2*i+1]) for i in range(len(bounds)//2)]
segs = [s for s in segs if s[1] - s[0] > 0.1]
MERGE = [(20, 21), (15, 16), (12, 13), (9, 10), (6, 7), (3, 4)]   # indices après filtrage, de la fin vers le début
for i, j in MERGE: segs[i:j+1] = [(segs[i][0], segs[j][1])]
segs = [(max(0, a - 0.04), min(dur, b + 0.04)) for a, b in segs]
# (clé, texte, silence avant en s, avant atempo)
SEG = [("hook","Do you leave your keys by the front door?",0),
 ("am","Three a.m.",0.45),("leaving","Your car is leaving.",0.25),("never","Your key never left the house.",0.3),
 ("why","That's why your door opens the second you grab it.",0.4),("asks","The car asks, is my key close?",0.15),
 ("box","So one guy holds a box by your car,",0.4),("another","another, by your door.",0.2),
 ("answers","Your key answers through the wall.",0.4),("yes","The car hears yes.",0.2),
 ("nicb","Investigators tried this on thirty-five cars.",0.75),("drove","Eighteen drove away.",0.2),
 ("door","Keys away from the door.",0.5),("pouch","Or a pouch you've tested at your car.",0.15),
 ("retriever","Your key's a golden retriever.",0.5),("anyone","It answers anyone.",0.15),
 ("question","Where are your keys right now?",0.5)]
assert len(segs) == len(SEG), (len(segs), len(SEG), segs)
SKIP = {"am"}
keep = [i for i, x in enumerate(SEG) if x[0] not in SKIP]; segs = [segs[i] for i in keep]; SEG = [SEG[i] for i in keep]
SEG[1] = (SEG[1][0], SEG[1][1], 0.35)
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
out = subprocess.run(["ffmpeg","-v","info","-i","voix_montee.wav","-af","silencedetect=n=-32dB:d=0.035","-f","null","-"],capture_output=True,text=True).stderr
ps = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]; pe = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
for sg in rep["segments"]: sg["pauses"] = [round((x + y) / 2, 3) for x, y in zip(ps, pe) if sg["a"] + 0.15 < x and y < sg["b"] - 0.15]
json.dump(rep, open("reperes.json","w"), indent=1)
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f}  {s["key"]:9s} {s["text"]}  pauses {s["pauses"]}')
print("end", rep["end"])
