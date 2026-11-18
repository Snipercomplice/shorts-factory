#!/usr/bin/env python3
"""Reel « tapis d'hiver » (en_ep74_floormat). Monte voix.mp3 (prise 1 sur 3, Kore, direction du moteur à scripts ;
classée 1re par tools/spectateur.py prises : texte juste, fins tenues 4/5). Coupes aux silences mesurés (silencedetect
−32 dB, 0,1 s) ; temps ajoutés avant « But » et avant le geste. Mots : faster-whisper small.en (mots_bruts.json),
répartis par instant. Sortie : voix_montee.wav + reperes.json. Usage : python3 montage.py"""
import subprocess, json
SEG = [("hook", 0.20, 3.25, 0.06), ("belief", 3.90, 8.67, 0.80), ("but", 8.86, 12.05, 0.55),
       ("reveal", 12.20, 17.34, 0.50), ("geste", 17.70, 20.90, 1.00)]
WORDS = json.load(open("mots_bruts.json"))
rep = {"segments": []}; t = 0.0; filt = []; ins = []
for i, (k, a, b, gap) in enumerate(SEG):
    t += gap; d = b - a; rep[k] = round(t, 3)
    ws = [w for w in WORDS if a - 0.25 <= w["s"] < b]
    mots = [{"w": w["w"], "t": round(t + max(0, w["s"] - a), 3), "f": round(t + min(d, w["e"] - a), 3)} for w in ws]
    rep["segments"].append({"key": k, "a": round(t, 3), "b": round(t + d, 3), "mots": mots})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    filt.append(f"aevalsrc=0:d={gap}:s=24000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d; rep[k + "_fin"] = round(t, 3)
rep["end"] = round(t, 3)
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump(rep, open("reperes.json", "w"), indent=1)
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f} {s["key"]:7s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
print("end", rep["end"])
