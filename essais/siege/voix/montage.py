#!/usr/bin/env python3
"""Reel siège couché (en_ep69_reclined). Monte voix.mp3 (prise 2, Kore, profil « confidence » de tools/voix_gemini.py, 22,3 s brut,
72 mots Whisper ; prise 1 écartée : F0 médian 157 Hz, trop grave, cf. capot 132 Hz « devenu un homme » ; prise 2 174 Hz, frein 184 Hz).
Coupes aux silences mesurés (silencedetect −32 dB, 0,1 s), tempo 1,0 (débit naturel) ; un trou de 0,55 s après « But in a crash, »
pour le choc (son net dans un trou de voix, leçon du 17/11). Mots : openai-whisper small.en (mots_bruts.json), recalés par segment.
Sortie : voix_montee.wav + reperes.json. Usage : python3 montage.py"""
import subprocess, json
# (clé, début, fin dans voix.mp3, silence avant (s), nombre de mots)
SEG = [("hook", 0.22, 4.50, 0.0, 16), ("belief", 5.22, 9.10, 0.70, 17), ("but", 9.66, 10.80, 0.62, 4),
       ("but2", 10.96, 14.28, 0.55, 11), ("auth", 14.95, 18.50, 0.62, 12), ("geste", 18.64, 22.02, 0.55, 12)]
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
