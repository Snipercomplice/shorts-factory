#!/usr/bin/env python3
"""Resserre les pauses de voix.mp3 (silencedetect −32 dB, 0,18 s), pose des silences choisis, accélère d'un facteur fixe :
voix_montee.wav + reperes.json (<key> = début, <key>_fin = fin, segments avec pauses internes mesurées pour caler les
sous-titres sur les vraies pauses). Prise 1 « appui-tête » (Kore conteur, 38,7 s brut ; transcription Gemini 3.5 Flash :
conforme, « Triple A », « twenty eighteen »). Même méthode que essais/cles_porte/voix/montage.py.
Usage : python3 montage.py [atempo=1.12]"""
import subprocess, json, sys, re
AT = float(sys.argv[1]) if len(sys.argv) > 1 else 1.12
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voix.mp3"]))
out = subprocess.run(["ffmpeg","-v","info","-i","voix.mp3","-af","silencedetect=n=-32dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
bounds = [0.0] + [v for p in zip(st, en) for v in p] + [dur]
raw = [(bounds[2*i], bounds[2*i+1]) for i in range(len(bounds)//2)]
raw = [s for s in raw if s[1] - s[0] > 0.1]
assert len(raw) == 23, (len(raw), raw)
# (clé, segments bruts 1..23, texte, silence avant en s, avant atempo)
SEG = [("hook",[1],"Could you break out of your own car?",0),
 ("same",[2],"Same headrest.",0.35),("hit",[3],"Same hit.",0.12),
 ("explodes",[4],"This one explodes.",0.55),
 ("holds",[5,6,7],"This one... just holds.",0.45),
 ("inside",[8],"So what's inside?",0.45),
 ("plastic",[9,10],"A sheet of plastic, glued between two layers of glass.",0.3),
 ("windshield",[11],"That's why a cracked windshield doesn't fall in your lap.",0.45),
 ("aaa",[12,13],"AAA hit this glass with six escape tools.",0.45),("zero",[14,15],"Zero got through.",0.3),
 ("onein3",[16],"And one in three 2018 models had it on the side windows.",0.5),
 ("label",[17],"Check the little label in the corner.",0.45),("tempered",[18,19],"Tempered, or laminated.",0.2),
 ("pillow",[20,21],"Your headrest is a pillow.",0.55),("always",[22],"It always was.",0.15),
 ("question",[23],"What does your window say?",0.5)]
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
