#!/usr/bin/env python3
"""Reel capot qui fume (en_ep68_hoodfire). Monte voix.mp3 (prise 1, Kore « urgence », gemini-3.8-flash-tts, 36,8 s brut, 77 mots) :
coupe aux silences mesurés (silencedetect −32 dB, 0,12 s), pose des pauses courtes (0,15-0,55 s ; resserrées le 17/11 16:40 pour 24-27 s), tempo 1,08 (la prise est lente).
Mots : faster-whisper small.en (mots_bruts.json), recalés segment par segment sur les bornes mesurées.
Sortie : voix_montee.wav + reperes.json (<clé> = début, <clé>_fin = fin, mots horodatés). Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.08
# (clé, début, fin dans voix.mp3, silence avant (temps final), nombre de mots Whisper)
SEG = [("smoke", 0.28, 1.57, 0.0, 4), ("fingers", 2.14, 3.63, 0.20, 5), ("dont", 4.28, 4.81, 0.45, 1),
       ("instinct", 5.75, 7.95, 0.55, 6), ("lid", 8.74, 11.34, 0.25, 10), ("lift", 12.05, 12.52, 0.20, 2),
       ("air", 13.07, 14.92, 0.20, 7), ("front", 15.48, 17.24, 0.50, 8), ("usfa", 18.30, 19.78, 0.25, 4),
       ("word", 20.20, 21.05, 0.20, 3), ("donot", 21.53, 23.06, 0.25, 4), ("engine", 24.08, 24.71, 0.30, 2),
       ("out", 25.28, 25.98, 0.30, 2), ("feet", 26.63, 27.65, 0.15, 3), ("phone", 28.10, 29.24, 0.15, 3),
       ("car", 30.13, 30.58, 0.25, 2), ("repl", 31.02, 31.63, 0.20, 1), ("you", 32.35, 32.66, 0.30, 1),
       ("not", 33.28, 33.62, 0.20, 1)]
# « Send this to the friend who'd peek anyway. » retiré (h 17/11 16:30 : l'envie d'envoyer doit naître dès 3 s, sans dire d'envoyer)
WORDS = json.load(open("mots_bruts.json"))[:sum(s[4] for s in SEG)]
rep = {"segments": [], "tempo": TEMPO}; t = 0.0; filt = []; ins = []; n0 = 0
for i, (k, a, b, gap, n) in enumerate(SEG):
    t += gap; d = (b - a) / TEMPO; rep[k] = round(t, 3)
    ws = WORDS[n0:n0 + n]; n0 += n
    s0, e0 = ws[0]["s"], ws[-1]["e"]; f = (d - 0.06) / max(0.1, e0 - s0)
    mots = [{"w": w["w"], "t": round(t + 0.03 + (w["s"] - s0) * f, 3), "f": round(t + 0.03 + (w["e"] - s0) * f, 3)} for w in ws]
    rep["segments"].append({"key": k, "a": round(t, 3), "b": round(t + d, 3), "mots": mots})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={TEMPO},afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=24000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d; rep[k + "_fin"] = round(t, 3)
rep["end"] = round(t, 3)
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump(rep, open("reperes.json", "w"), indent=1)
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f} {s["key"]:9s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
print("end", rep["end"])
