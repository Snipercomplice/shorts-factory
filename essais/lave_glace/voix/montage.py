#!/usr/bin/env python3
"""Échantillon pince n° 1 « lave-glace à l'eau ». Monte voix.mp3 (prise 1, Kore conteur, lue mot pour mot ; la fin
« Nothing else » répétée par Kore est coupée) + envoi/voix.mp3 (prise séparée, 2e phrase gardée, comme la pince).
Mots : faster-whisper small.en (mots_bruts.json, envoi/mots_bruts.json). Coupes aux silences mesurés (silencedetect −38 dB) ;
pauses resserrées (voix dès 0,25 s). Sortie : voix_montee.wav + reperes.json. Usage : python3 montage.py"""
import subprocess, json
# (clé, source, début, fin, silence avant)
SEG = [("hook1", "m", 0.27, 2.20, 0.25), ("hook2", "m", 2.88, 3.46, 0.30), ("belief", "m", 4.16, 7.52, 0.38),
       ("but", "m", 8.25, 12.56, 0.50), ("wipers", "m", 12.82, 16.25, 0.28), ("manual", "m", 16.85, 21.99, 0.40),
       ("dad", "m", 22.71, 27.33, 0.50), ("envoi", "e", 2.17, 5.00, 0.35)]
SRC = {"m": "voix.mp3", "e": "envoi/voix.mp3"}
WORDS = {"m": json.load(open("mots_bruts.json")), "e": json.load(open("envoi/mots_bruts.json"))}
rep = {"segments": []}; t = 0.0; filt = []; ins = []
for i, (k, s, a, b, gap) in enumerate(SEG):
    t += gap; d = b - a; rep[k] = round(t, 3)
    ws = [w for w in WORDS[s] if a - 0.12 <= w["s"] < b - 0.05]
    rep["segments"].append({"key": k, "a": round(t, 3), "b": round(t + d, 3),
        "mots": [{"w": w["w"], "t": round(t + max(0, w["s"] - a), 3), "f": round(t + min(d, w["e"] - a), 3)} for w in ws]})
    idx = 0 if s == "m" else 1
    filt.append(f"[{idx}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=24000,afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    filt.append(f"aevalsrc=0:d={gap}:s=24000:c=mono[g{i}]"); ins += [f"[g{i}]", f"[s{i}]"]; t += d; rep[k + "_fin"] = round(t, 3)
rep["end"] = round(t, 3)
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC["m"], "-i", SRC["e"], "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump(rep, open("reperes.json", "w"), indent=1)
for sg in rep["segments"]: print(sg["key"], sg["a"], sg["b"], " ".join(f"{m['w']}@{m['t']}" for m in sg["mots"]))
print("fin", rep["end"])
