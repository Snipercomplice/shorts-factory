#!/usr/bin/env python3
"""Monte voix.mp3 (prise 1, dialogue Kore + Algenib, gemini-2.5-flash-preview-tts, 28,9 s brut) : coupe aux silences mesurés
(silencedetect −32 dB, 0,12 s), resserre les pauses (0,32 s entre deux voix, 0,18 s dans une même voix, 0,45 s avant « Told you »),
accélère la narratrice de 7 % (atempo, hauteur gardée) et laisse papa à sa lenteur (c'est la blague).
Locuteurs vérifiés à la mesure (F0 ≈ 100 Hz papa, 160-195 Hz narratrice ; « Told you » plus proche du spectre de papa).
Mots : faster-whisper small.en (mots_bruts.json), recalés segment par segment sur les bornes mesurées.
Sortie : voix_montee.wav + reperes.json. Usage : python3 montage.py"""
import subprocess, json
TN, TD = 1.07, 1.0
# (clé, locuteur N/D, début, fin dans voix.mp3, silence avant (s, temps final), nombre de mots Whisper)
SEG = [("hook", "N", 0.22, 1.99, 0.0, 7),
       ("dad1", "D", 2.54, 3.55, 0.32, 4), ("dad1b", "D", 3.75, 5.31, 0.18, 8),
       ("fact1", "N", 5.70, 7.16, 0.32, 3), ("fact1b", "N", 7.38, 7.99, 0.12, 2), ("fact1c", "N", 8.14, 9.48, 0.12, 5),
       ("dad2", "D", 9.85, 10.40, 0.34, 1), ("dad2b", "D", 10.74, 11.82, 0.22, 3),
       ("fact2", "N", 12.14, 13.34, 0.32, 3), ("fact2b", "N", 13.61, 15.58, 0.15, 7),
       ("dad3", "D", 15.94, 16.74, 0.34, 2), ("dad3b", "D", 17.02, 17.97, 0.2, 3),
       ("fact3", "N", 18.33, 19.11, 0.32, 2), ("fact3b", "N", 19.28, 21.68, 0.12, 7), ("fact3c", "N", 21.81, 23.02, 0.1, 5),
       ("punch", "N", 23.39, 23.90, 0.42, 1), ("punch2", "N", 24.24, 24.66, 0.22, 1), ("punch3", "N", 25.04, 25.36, 0.32, 1),
       ("punch4", "N", 25.72, 26.17, 0.22, 1),
       ("told", "D", 26.58, 27.09, 0.45, 2),
       ("send", "N", 27.47, 28.58, 0.38, 6)]
WORDS = json.load(open("mots_bruts.json")); assert len(WORDS) == sum(s[5] for s in SEG), len(WORDS)
rep = {"segments": [], "tempo": {"N": TN, "D": TD}}; t = 0.0; filt = []; ins = []; n0 = 0
for i, (k, who, a, b, gap, n) in enumerate(SEG):
    tempo = TN if who == "N" else TD
    t += gap; d = (b - a) / tempo; rep[k] = round(t, 3)
    ws = WORDS[n0:n0 + n]; n0 += n
    s0, e0 = ws[0]["s"], ws[-1]["e"]; f = (d - 0.06) / max(0.1, e0 - s0)
    mots = [{"w": w["w"], "t": round(t + 0.03 + (w["s"] - s0) * f, 3), "f": round(t + 0.03 + (w["e"] - s0) * f, 3)} for w in ws]
    rep["segments"].append({"key": k, "who": who, "a": round(t, 3), "b": round(t + d, 3), "mots": mots})
    tf = f",atempo={tempo}" if tempo != 1.0 else ""
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS{tf},afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=24000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d; rep[k + "_fin"] = round(t, 3)
rep["end"] = round(t, 3)
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump(rep, open("reperes.json", "w"), indent=1)
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f} {s["who"]} {s["key"]:7s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
print("end", rep["end"])
