#!/usr/bin/env python3
"""Reel galette (en_ep70_spare). Monte voix.mp3 (prise 1, Kore, profil « confidence », 24,1 s brut, F0 médian 182 Hz) :
coupes aux silences mesurés (silencedetect −32 dB, 0,1 s), pauses resserrées, tempo 1,04 (hauteur gardée) pour tenir 27 s avec le carton.
Mots : openai-whisper small.en (mots_bruts.json), rangés par segment selon leur temps, recalés sur les bornes.
Sortie : voix_montee.wav + reperes.json. Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.04
SEG = [("hook", 0.20, 5.12, 0.0), ("belief", 5.58, 8.38, 0.55), ("but", 8.64, 12.36, 0.60),
       ("auth", 12.62, 15.45, 0.40), ("auth2", 15.74, 17.99, 0.32), ("geste", 18.25, 23.84, 0.55)]
WORDS = json.load(open("mots_bruts.json"))
rep = {"segments": [], "tempo": TEMPO}; t = 0.0; filt = []; ins = []
for i, (k, a, b, gap) in enumerate(SEG):
    t += gap; d = (b - a) / TEMPO; rep[k] = round(t, 3)
    ws = [w for w in WORDS if a - 0.25 <= (w["s"] + w["e"]) / 2 < b]
    s0, e0 = max(ws[0]["s"], a), min(ws[-1]["e"], b); f = (d - 0.06) / max(0.1, e0 - s0)
    mots = [{"w": w["w"], "t": round(t + 0.03 + max(0, w["s"] - s0) * f, 3), "f": round(t + 0.03 + (min(w["e"], b) - s0) * f, 3)} for w in ws]
    rep["segments"].append({"key": k, "a": round(t, 3), "b": round(t + d, 3), "mots": mots})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={TEMPO},afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=24000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d; rep[k + "_fin"] = round(t, 3)
assert sum(len(s["mots"]) for s in rep["segments"]) == len(WORDS)
rep["end"] = round(t, 3)
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump(rep, open("reperes.json", "w"), indent=1)
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f} {s["key"]:7s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
print("end", rep["end"])
