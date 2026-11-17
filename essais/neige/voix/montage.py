#!/usr/bin/env python3
"""Resserre les pauses de voix.mp3 (silencedetect −32 dB, 0,18 s) et accélère pour finir à END_S : voix_montee.wav + reperes.json.
Prise v1 (Kore, 29,0 s brut, 80 mots, 7 phrases, 13 segments parlés). reperes.json : <key> = début de la phrase, <key>_fin = fin ;
segments = [{i, key, text, a, b}] (texte des sous-titres) ; end. Silence voulu avant « Tell it you've got this » (blueprint de h 16/11 : 0,3 s).
Usage : python3 montage.py [fin_s=21.8]"""
import subprocess, json, sys, re
END = float(sys.argv[1]) if len(sys.argv) > 1 else 21.8
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voix.mp3"]))
out = subprocess.run(["ffmpeg","-v","info","-i","voix.mp3","-af","silencedetect=n=-32dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
bounds = [0.0] + [v for p in zip(st, en) for v in p] + [dur]
segs = [(max(0, bounds[2*i] - 0.04), min(dur, bounds[2*i+1] + 0.04)) for i in range(len(bounds)//2)]
segs = [s for s in segs if s[1] - s[0] > 0.12]
SEG = [("hook","Stuck in snow,"),("hook","you floor the gas..."),("hook","and your car gives you less power."),
 ("protect","It's not failing."),("protect","It's trying to protect you."),
 ("sensor","Inside the hub, sensors see three dead wheels and one spinning fast."),("sensor","Just like an icy highway spinout."),
 ("brake","So the computer brakes that wheel, and cuts your power."),
 ("tell","Tell it you've got this."),
 ("manual","Even Toyota's manual says:"),("manual","you may need to turn traction control off to rock the vehicle free."),
 ("back","Once you're moving,"),("back","turn it right back on.")]
assert len(segs) == len(SEG), (len(segs), len(SEG), segs)
SIL = {"tell": 0.42, "protect": 0.3, "back": 0.3}      # silences voulus avant certaines phrases (avant atempo)
parts = []; t = 0.0
for i, ((a, b), (key, txt)) in enumerate(zip(segs, SEG)):
    new = i == 0 or SEG[i-1][0] != key
    gap = 0 if i == 0 else (SIL.get(key, 0.24) if new else 0.12)
    parts.append((a, b, gap)); t += gap + b - a
AT = round(t / END, 3); print("atempo", AT)
rep = {"segments": []}; t = 0.0
for i, ((a, b, gap), (key, txt)) in enumerate(zip(parts, SEG)):
    new = i == 0 or SEG[i-1][0] != key
    t += gap
    if new: rep[key] = round(t / AT, 3)
    rep["segments"].append({"i": i + 1, "key": key, "text": txt, "a": round(t / AT, 3), "b": round((t + b - a) / AT, 3)})
    t += b - a; rep[key + "_fin"] = round(t / AT, 3)
rep["end"] = round(t / AT, 3); rep["atempo"] = AT
filt = []; ins = []
for i, (a, b, gap) in enumerate(parts):
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=48000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]")
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,atempo={AT},aresample=48000[o]")
subprocess.run(["ffmpeg","-v","error","-y","-i","voix.mp3","-filter_complex",";".join(filt),"-map","[o]","-ac","1","voix_montee.wav"],check=True)
json.dump(rep, open("reperes.json","w"), indent=1)
for k, v in rep.items():
    if k not in ("segments","end","atempo") and not k.endswith("_fin"): print(k, v, rep.get(k + "_fin"))
print("end", rep["end"])
