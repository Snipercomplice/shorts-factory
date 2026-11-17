#!/usr/bin/env python3
"""Resserre les pauses de voix.mp3 (silencedetect −32 dB, 0,18 s), pose des silences choisis, accélère d'un facteur fixe :
voix_montee.wav + reperes.json (<key> = début, <key>_fin = fin, segments avec pauses internes mesurées pour caler les
sous-titres sur les vraies pauses). Prise 1 « pneu qui éclate » (Kore conteur, 25,6 s brut ; transcription Gemini 3.5 Flash conforme).
Même méthode que essais/appui_tete/voix/montage.py.
Usage : python3 montage.py [atempo=1.12]"""
import subprocess, json, sys, re
AT = float(sys.argv[1]) if len(sys.argv) > 1 else 1.04
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voix.mp3"]))
out = subprocess.run(["ffmpeg","-v","info","-i","voix.mp3","-af","silencedetect=n=-32dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
bounds = [0.0] + [v for p in zip(st, en) for v in p] + [dur]
raw = [(bounds[2*i], bounds[2*i+1]) for i in range(len(bounds)//2)]
raw = [s for s in raw if s[1] - s[0] > 0.1]
assert len(raw) == 13, (len(raw), raw)
# (clé, segments bruts 1..13, texte, silence avant en s, avant atempo)
SEG = [("bang",[1],"Bang.",0),
 ("hook",[2],"Your tire just blew out at highway speed.",0.3),
 ("belief",[3,4],"Your foot goes straight for the brake... right?",0.45),
 ("but",[5],"But a blown tire already drags the car to one side.",0.45),
 ("slam",[6],"Slam the brakes on top of that, and the car can spin or roll.",0.25),
 ("michelin",[7,8],"Michelin says it plainly: don't brake hard.",0.45),
 ("trick",[9,10,11,12],"Dad's trick: both hands tight, stay on the gas for a second, keep it straight... then ease off and coast to the shoulder.",0.5),
 ("send",[13],"Now send this to someone who drives the highway.",0.5)]
segs = [(max(0, raw[ix[0]-1][0] - 0.04), min(dur, raw[ix[-1]-1][1] + 0.04)) for _, ix, _, _ in SEG]
rep = {"segments": []}; t = 0.0
for i, ((a, b), (key, _, txt, gap)) in enumerate(zip(segs, SEG)):
    t += gap; rep[key] = round(t / AT, 3)
    rep["segments"].append({"i": i + 1, "key": key, "text": txt, "a": round(t / AT, 3), "b": round((t + b - a) / AT, 3)})
    t += b - a; rep[key + "_fin"] = round(t / AT, 3)
rep["end"] = round(t / AT, 3); rep["atempo"] = AT
filt = []; ins = []
for i, ((a, b), (_, _, _, gap)) in enumerate(zip(segs, SEG)):
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]")
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,atempo={AT},aresample=48000[o]")
subprocess.run(["ffmpeg","-v","error","-y","-i","voix.mp3","-filter_complex",";".join(filt),"-map","[o]","-ac","1","voix_montee.wav"],check=True)
out = subprocess.run(["ffmpeg","-v","info","-i","voix_montee.wav","-af","silencedetect=n=-32dB:d=0.035","-f","null","-"],capture_output=True,text=True).stderr
ps = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]; pe = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
for sg in rep["segments"]: sg["pauses"] = [round((x + y) / 2, 3) for x, y in zip(ps, pe) if sg["a"] + 0.15 < x and y < sg["b"] - 0.15]
json.dump(rep, open("reperes.json","w"), indent=1)
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f}  {s["key"]:10s} {s["text"]}  pauses {s["pauses"]}')
print("end", rep["end"])
