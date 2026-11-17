#!/usr/bin/env python3
"""Reel frein de secours (en_ep67_epbbrake). Monte voix.mp3 (prise 1, Kore conteur, gemini-3.8-flash-tts, 23,1 s brut, 74 mots) : coupe aux silences mesurés (silencedetect −32 dB,
0,12 s), pose les pauses (0,65-0,8 s entre deux phrases, 0,22-0,55 s dans une phrase), tempo 0,92 (hauteur gardée : débit d'adulte posé, et 27 s au total).
Mots : faster-whisper small.en (mots_bruts.json, tableau numpy 16 kHz), recalés segment par segment sur les bornes mesurées ;
les temps forts du film se calent sur ces bornes (enveloppe), pas sur les mots (leçon du 17/11).
Phrase d'envoi : prise séparée voix_envoi.mp3 (« …someone who just started driving. », 17/11, même profil), tempo 1,0.
Sortie : voix_montee.wav + reperes.json (<clé> = début, <clé>_fin = fin, mots horodatés). Usage : python3 montage.py"""
import subprocess, json
TEMPO = 0.92
# (clé, début, fin dans voix.mp3, silence avant (s, temps final), nombre de mots Whisper)
SEG = [("hook", 0.12, 2.25, 0.0, 8), ("second", 2.77, 3.64, 0.65, 4), ("every", 3.86, 4.98, 0.30, 5),
       ("belief", 5.59, 8.77, 0.70, 14), ("but", 9.24, 11.05, 0.65, 7), ("but2", 11.32, 12.92, 0.25, 5),
       ("manual", 13.31, 14.18, 0.70, 3), ("manual2", 14.50, 16.95, 0.22, 8),
       ("pull", 17.44, 17.90, 0.70, 3), ("hold", 18.18, 19.45, 0.45, 5), ("emerg", 19.75, 20.57, 0.55, 2),
       ("send", 0.26, 2.63, 0.80, 9, "voix_envoi.mp3", 1.0)]   # phrase d'envoi reprise (6e question de film-canvas : destinataire qu'on se représente)
WORDS = json.load(open("mots_bruts.json"))[:-10] + json.load(open("mots_envoi.json")); assert len(WORDS) == sum(s[4] for s in SEG), len(WORDS)
SRC = ["voix.mp3", "voix_envoi.mp3"]
rep = {"segments": [], "tempo": TEMPO}; t = 0.0; filt = []; ins = []; n0 = 0
for i, (k, a, b, gap, n, *opt) in enumerate(SEG):
    src = SRC.index(opt[0]) if opt else 0; tp = opt[1] if len(opt) > 1 else TEMPO
    t += gap; d = (b - a) / tp; rep[k] = round(t, 3)
    ws = WORDS[n0:n0 + n]; n0 += n
    s0, e0 = ws[0]["s"], ws[-1]["e"]; f = (d - 0.06) / max(0.1, e0 - s0)
    mots = [{"w": w["w"], "t": round(t + 0.03 + (w["s"] - s0) * f, 3), "f": round(t + 0.03 + (w["e"] - s0) * f, 3)} for w in ws]
    rep["segments"].append({"key": k, "a": round(t, 3), "b": round(t + d, 3), "mots": mots})
    tf = f",atempo={tp}" if tp != 1.0 else ""
    filt.append(f"[{src}:a]atrim={a}:{b},asetpts=PTS-STARTPTS{tf},afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    if gap > 0: filt.append(f"aevalsrc=0:d={gap}:s=24000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d; rep[k + "_fin"] = round(t, 3)
rep["end"] = round(t, 3)
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC[0], "-i", SRC[1], "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump(rep, open("reperes.json", "w"), indent=1)
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f} {s["key"]:8s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
print("end", rep["end"])
