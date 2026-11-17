#!/usr/bin/env python3
"""Resserre les pauses de voix.mp3 (silencedetect −32 dB, 0,18 s) et accélère d'un facteur fixe : voix_montee.wav + reperes.json.
Prise v1 (Kore « conteur », 39,4 s brut, 105 mots ; texte vérifié par transcription Gemini 3.6 flash : aucun mot manquant ni doublé).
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
# (clé, texte, silence avant en s, avant atempo)
SEG = [("hook","In a mirror, your eyes never move.",0),("left","Look at your left eye.",0.35),("right","Now your right.",0.3),
 ("jump","They jump,",0.4),("nothing","and you see nothing in between.",0.2),
 ("friend","Your friend sees them move.",0.4),("cant","You can't.",0.3),
 ("because","Because every time your eyes jump,",0.4),("blur","your brain deletes the blur.",0.15),
 ("count","And they jump over a hundred thousand times a day.",0.4),
 ("gaps","So, why don't you see the gaps?",0.45),("fills","Your brain fills them with what comes next,",0.3),("stretch","stretched back in time.",0.15),
 ("clock","That's why, when you glance at a clock, the first second lasts too long.",0.45),
 ("camera","But your front camera shows you the past,",0.5),("late","a split second late.",0.12),
 ("open","Open it.",0.45),("lookleft","Look left.",0.3),("thenright","Then right.",0.25),("catch","And catch your eyes moving.",0.3)]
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
