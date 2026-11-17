#!/usr/bin/env python3
"""Monte voix.mp3 (prise 1, Kore conteur, gemini-3.8-flash-tts, 27,9 s brut) : coupe aux silences mesurés (silencedetect −32 dB,
0,12 s), resserre les pauses (0,42 s entre deux phrases, 0,15-0,28 s dans une phrase), tempo 1,0 (hauteur gardée).
Mots : faster-whisper small.en (mots_bruts.json, tableau numpy 16 kHz), recalés segment par segment sur les bornes mesurées ;
les temps forts du film se calent sur ces bornes (enveloppe), pas sur les mots (leçon du 17/11).
Sortie : voix_montee.wav + reperes.json (<clé> = début, <clé>_fin = fin, mots horodatés). Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.0
# (clé, début, fin dans voix.mp3, silence avant (s, temps final), nombre de mots Whisper)
SEG = [("hook", 0.28, 1.48, 0.0, 5), ("fix", 1.79, 2.46, 0.28, 3), ("little", 2.77, 4.33, 0.25, 4),
       ("belief", 4.83, 8.39, 0.42, 9), ("but", 9.07, 10.13, 0.42, 5), ("but2", 10.45, 12.73, 0.25, 11),
       ("manual", 13.52, 14.61, 0.45, 3), ("manual2", 14.72, 18.01, 0.16, 9),
       ("trick", 18.43, 19.04, 0.42, 2), ("trick2", 19.36, 20.18, 0.25, 4), ("trick3", 20.33, 21.13, 0.15, 3),
       ("wait", 21.41, 23.57, 0.36, 7), ("wait2", 23.68, 25.33, 0.18, 3), ("send", 25.67, 27.55, 0.42, 8)]
WORDS = json.load(open("mots_bruts.json")); assert len(WORDS) == sum(s[4] for s in SEG), len(WORDS)
rep = {"segments": [], "tempo": TEMPO}; t = 0.0; filt = []; ins = []; n0 = 0
for i, (k, a, b, gap, n) in enumerate(SEG):
    t += gap; d = (b - a) / TEMPO; rep[k] = round(t, 3)
    ws = WORDS[n0:n0 + n]; n0 += n
    s0, e0 = ws[0]["s"], ws[-1]["e"]; f = (d - 0.06) / max(0.1, e0 - s0)
    mots = [{"w": w["w"], "t": round(t + 0.03 + (w["s"] - s0) * f, 3), "f": round(t + 0.03 + (w["e"] - s0) * f, 3)} for w in ws]
    rep["segments"].append({"key": k, "a": round(t, 3), "b": round(t + d, 3), "mots": mots})
    tf = f",atempo={TEMPO}" if TEMPO != 1.0 else ""
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS{tf},afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=24000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d; rep[k + "_fin"] = round(t, 3)
rep["end"] = round(t, 3)
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump(rep, open("reperes.json", "w"), indent=1)
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f} {s["key"]:8s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
print("end", rep["end"])
