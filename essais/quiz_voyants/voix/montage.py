#!/usr/bin/env python3
"""Monte voix.mp3 (prise 1, Kore conteur, 31,0 s brut) : coupe aux silences mesurés (silencedetect −32 dB, 0,12 s), resserre
les pauses, ouvre un trou de QUIZ (compte à rebours muet) après « stop the car now », accélère de 6 % (atempo, hauteur gardée).
Mots : faster-whisper small.en (mots_bruts.json), recalés segment par segment sur les bornes mesurées (Whisper avance de ~0,4 s).
Sortie : voix_montee.wav + reperes.json (<clé> = début, <clé>_fin = fin, mots horodatés pour les sous-titres).
Usage : python3 montage.py"""
import subprocess, json
TEMPO = 1.06
# (clé, début, fin dans voix.mp3, silence avant (s, temps final), nombre de mots Whisper)
SEG = [("hook", 0.15, 2.34, 0.0, 8), ("hook2", 2.62, 5.03, 0.22, 7), ("belief", 5.63, 7.78, 1.95, 8),
       ("but", 8.37, 11.49, 0.35, 8), ("but2", 11.75, 12.89, 0.25, 5), ("but3", 13.25, 15.48, 0.28, 5),
       ("reveal", 15.61, 17.13, 0.40, 5), ("manual", 17.57, 23.14, 0.30, 13),
       ("trick", 23.65, 24.10, 0.40, 2), ("trick2", 24.52, 24.92, 0.22, 2), ("trick3", 25.30, 27.65, 0.20, 8),
       ("send", 28.19, 30.75, 0.40, 9)]
WORDS = json.load(open("mots_bruts.json")); assert len(WORDS) == sum(s[4] for s in SEG), len(WORDS)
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
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f} {s["key"]:7s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
print("end", rep["end"])
