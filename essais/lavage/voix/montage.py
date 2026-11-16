#!/usr/bin/env python3
"""Resserre les pauses de voix.mp3 (silencedetect −32 dB, 0,18 s) et accélère d'un facteur fixe : voix_montee.wav + reperes.json.
Prise v1 lavage (Kore « conteur », 34,3 s brut, 87 mots ; texte vérifié par transcription Gemini 3 flash preview, aucun mot manquant ni doublé).
Segments parlés fusionnés quand la pause est voulue : « Salt | keeps… », « So under your car | … », « … reported | fourteen… », « So | yes », « It's | seasoned ».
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
MERGE = [(6, 7), (8, 9), (10, 11), (12, 13), (17, 18)]   # (indices après filtrage)
for i, j in reversed(MERGE): segs[i:j+1] = [(segs[i][0], segs[j][1])]
segs = [(max(0, a - 0.04), min(dur, b + 0.04)) for a, b in segs]
# (clé, texte, silence avant en s, avant atempo)
SEG = [("hook","Should you wash your car in winter?",0),("dirty","It'll just get dirty again tomorrow, right?",0.3),
 ("crust","But that white crust isn't dirt.",0.35),("salt","It's road salt.",0.3),
 ("freeze","And it's freezing, so nothing can rust...",0.4),("right","right?",0.12),
 ("liquid","Salt keeps water liquid down to six below zero.",0.4),
 ("lines","So under your car, that salt water sits right on your brake lines.",0.35),
 ("probe","In one federal probe, salt states reported fourteen times more brake-line failures.",0.35),
 ("yes","So yes:",0.45),("wash","wash it.",0.15),("rinse","And rinse underneath.",0.12),
 ("dirty2","Your car isn't dirty.",0.5),("seasoned","It's seasoned.",0.22),
 ("question","Be honest: do you wash yours in winter?",0.55)]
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
