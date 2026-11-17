#!/usr/bin/env python3
"""Monte voix.mp3 (prise 1, Kore conteur, 27,4 s brut, transcription Gemini conforme) : coupe aux bornes mesurées
(silencedetect −32 dB + enveloppe 20 ms + mots faster-whisper base.en), resserre trois pauses, sans accélération.
Sortie : voix_montee.wav + reperes.json (<key> = début, <key>_fin = fin, mots horodatés pour les sous-titres).
Usage : python3 montage.py"""
import subprocess, json
# (clé, début, fin dans voix.mp3, silence avant)
SEG = [("hook", 0.16, 4.33, 0.0), ("belief", 4.48, 5.50, 0.22), ("but", 6.15, 13.52, 0.45),
       ("manual", 13.92, 17.12, 0.42), ("trick", 17.88, 23.90, 0.50), ("send", 24.53, 27.14, 0.50)]
# mots faster-whisper (temps bruts, ±0,1 s) recalés segment par segment sur les bornes mesurées
WORDS = json.load(open("mots_bruts.json")); N = [13, 5, 24, 9, 17, 10]
assert len(WORDS) == sum(N), len(WORDS)
rep = {"segments": []}; t = 0.0; filt = []; ins = []
for i, (k, a, b, gap) in enumerate(SEG):
    t += gap; rep[k] = round(t, 3)
    n0 = sum(N[:i]); ws = WORDS[n0:n0 + N[i]]
    # recalage linéaire : premier mot = début du segment, dernier mot = fin
    s0, e0 = ws[0]["s"], ws[-1]["e"]; f = (b - a - 0.08) / max(0.1, e0 - s0)
    mots = [{"w": w["w"], "t": round(t + 0.04 + (w["s"] - s0) * f, 3), "f": round(t + 0.04 + (w["e"] - s0) * f, 3)} for w in ws]
    rep["segments"].append({"key": k, "a": round(t, 3), "b": round(t + b - a, 3), "mots": mots})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b-a-0.02}:d=0.02[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=24000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += b - a; rep[k + "_fin"] = round(t, 3)
rep["end"] = round(t, 3)
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump(rep, open("reperes.json", "w"), indent=1)
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f} {s["key"]:7s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
print("end", rep["end"])
