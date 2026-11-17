#!/usr/bin/env python3
"""Reel « le second radiateur » (en_ep71_heater, Reel 4 du test d'ouverture, bras É, 1re forme T1-T7).
Monte voix.mp3 (prise 2, Kore, profil « confidence » de tools/voix_gemini.py, 24,4 s brut, 68 mots, F0 médian 170 Hz ;
prise 1 écartée : « froze » entendu « phrase » par trois modèles Whisper). Coupes aux silences mesurés (silencedetect −32 dB,
0,1 s), tempo 1,0 ; un temps de 0,55 s avant « It's your heater. » (la révélation). Mots : faster-whisper small.en
(mots_bruts.json), recalés par segment. Sortie : voix_montee.wav + reperes.json. Usage : python3 montage.py"""
import subprocess, json
# (clé, début, fin dans voix.mp3, silence avant (s), nombre de mots)
SEG = [("hook", 0.27, 5.62, 0.35, 17), ("belief", 6.09, 11.35, 0.45, 16), ("but", 11.70, 15.75, 0.40, 12),
       ("reveal", 16.21, 18.93, 0.40, 7), ("heater", 19.41, 20.26, 0.55, 3), ("geste", 20.67, 24.03, 0.35, 13)]
WORDS = json.load(open("mots_bruts.json")); assert len(WORDS) == sum(s[4] for s in SEG), len(WORDS)
rep = {"segments": []}; t = 0.0; filt = []; ins = []; n0 = 0
for i, (k, a, b, gap, n) in enumerate(SEG):
    t += gap; d = b - a; rep[k] = round(t, 3)
    ws = WORDS[n0:n0 + n]; n0 += n
    s0, e0 = max(ws[0]["s"], a), ws[-1]["e"]; f = (d - 0.06) / max(0.1, e0 - s0)
    mots = [{"w": w["w"], "t": round(t + 0.03 + max(0, w["s"] - s0) * f, 3), "f": round(t + 0.03 + (w["e"] - s0) * f, 3)} for w in ws]
    rep["segments"].append({"key": k, "a": round(t, 3), "b": round(t + d, 3), "mots": mots})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=24000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d; rep[k + "_fin"] = round(t, 3)
rep["end"] = round(t, 3)
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump(rep, open("reperes.json", "w"), indent=1)
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f} {s["key"]:7s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
print("end", rep["end"])
