#!/usr/bin/env python3
"""Reel capot qui fume (en_ep68_hoodfire). Monte voix.mp3 (v3 : prise Kore « urgence » narratrice, gemini-3.8-flash-tts, 25,9 s brut, 71 mots ; la v1, voix d'homme, est voix_v1_homme.mp3) :
coupe aux silences mesurés (silencedetect −32 dB, 0,12 s), pose des pauses courtes (0,1-0,5 s), tempo 1,0 (débit naturel).
Mots : faster-whisper small.en (mots_bruts.json), recalés segment par segment sur les bornes mesurées.
Sortie : voix_montee.wav + reperes.json (<clé> = début, <clé>_fin = fin, mots horodatés). Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.0
# v3 (17/11 17:10, narration réécrite en parlé naturel, narratrice) : prise Kore « urgence » v2, 25,9 s brut, 71 mots Whisper.
# Les clés gardent les noms de la v1 (reperes_v1.json) pour que film.html recale ses temps par VMAP.
# (clé, début, fin dans voix.mp3, silence avant (temps final), nombre de mots Whisper)
SEG = [("smoke", 0.00, 2.07, 0.0, 7), ("fingers", 2.48, 3.67, 0.25, 5), ("dont", 3.74, 4.24, 0.40, 1),
       ("instinct", 4.92, 6.62, 0.50, 7), ("lid", 7.34, 9.26, 0.35, 11), ("lift", 9.87, 10.40, 0.25, 2),
       ("air", 10.76, 12.13, 0.20, 6), ("front", 12.13, 13.07, 0.35, 3), ("usfa", 13.77, 14.80, 0.40, 4),
       ("word", 14.80, 15.68, 0.0, 2), ("donot", 16.04, 17.17, 0.25, 4), ("engine", 17.68, 18.69, 0.35, 3),
       ("out", 18.72, 19.97, 0.30, 3), ("feet", 19.97, 21.13, 0.10, 4), ("phone", 21.40, 22.27, 0.15, 2),
       ("car", 22.86, 23.32, 0.35, 2), ("repl", 23.32, 24.13, 0.0, 3), ("you", 24.68, 24.98, 0.40, 1),
       ("not", 24.98, 25.56, 0.0, 1)]
WORDS = json.load(open("mots_bruts.json")); assert len(WORDS) == sum(s[4] for s in SEG), len(WORDS)
rep = {"segments": [], "tempo": TEMPO}; t = 0.0; filt = []; ins = []; n0 = 0
for i, (k, a, b, gap, n) in enumerate(SEG):
    t += gap; d = (b - a) / TEMPO; rep[k] = round(t, 3)
    ws = WORDS[n0:n0 + n]; n0 += n
    s0, e0 = ws[0]["s"], ws[-1]["e"]; f = (d - 0.06) / max(0.1, e0 - s0)
    mots = [{"w": w["w"], "t": round(t + 0.03 + (w["s"] - s0) * f, 3), "f": round(t + 0.03 + (w["e"] - s0) * f, 3)} for w in ws]
    rep["segments"].append({"key": k, "a": round(t, 3), "b": round(t + d, 3), "mots": mots})
    # deux segments jointifs (gap 0, même instant de coupe) se recollent sans fondu : pas de trou dans le mot
    jp = gap == 0 and i > 0 and abs(SEG[i - 1][2] - a) < 1e-6; jn = i + 1 < len(SEG) and SEG[i + 1][3] == 0 and abs(SEG[i + 1][1] - b) < 1e-6
    fi = "" if jp else ",afade=t=in:d=0.012"; fo = "" if jn else f",afade=t=out:st={d-0.02:.3f}:d=0.02"
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={TEMPO}{fi}{fo}[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=24000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d; rep[k + "_fin"] = round(t, 3)
rep["end"] = round(t, 3)
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump(rep, open("reperes.json", "w"), indent=1)
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f} {s["key"]:9s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
print("end", rep["end"])
