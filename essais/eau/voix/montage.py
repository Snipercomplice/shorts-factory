#!/usr/bin/env python3
"""Reel « jusqu'ici » (en_ep72_sinking, Reel 5 du test d'ouverture, bras N, forme T1-T7).
Monte voix.mp3 (prise 1, Kore, profil « confidence_nuit » de tools/voix_gemini.py, 22,5 s brut, 61 mots, F0 médian 172 Hz).
Coupes aux silences mesurés (silencedetect −32 dB, 0,1 s) ; les blancs de 1,1-1,5 s de la prise sont ramenés à 0,8-0,9 s,
sauf avant « What actually » (1,7 s : retour en arrière puis creux, v3) et avant le geste (1,3 s) ; 0,9 s d'impact seul en tête. La pause interne « gets you out…
is the switch » est gardée (elle fait la révélation). Mots : openai-whisper small.en (mots_bruts.json, « drive -thru »
en deux jetons), recalés par segment. Sortie : voix_montee.wav + reperes.json. Usage : python3 montage.py"""
import subprocess, json
# (clé, début, fin dans voix.mp3, silence avant (s), nombre de jetons whisper)
SEG = [("hook", 0.24, 1.53, 0.90, 5), ("here", 2.54, 4.18, 0.80, 8), ("belief", 5.80, 7.97, 0.90, 10),
       ("but", 9.40, 13.55, 0.90, 14), ("reveal", 14.52, 18.02, 1.70, 14), ("geste", 19.55, 22.16, 1.30, 12)]
WORDS = json.load(open("mots_bruts.json")); assert len(WORDS) == sum(s[4] for s in SEG), len(WORDS)
rep = {"segments": []}; t = 0.0; filt = []; ins = []; n0 = 0
for i, (k, a, b, gap, n) in enumerate(SEG):
    t += gap; d = b - a; rep[k] = round(t, 3)
    ws = WORDS[n0:n0 + n]; n0 += n
    mots = [{"w": w["w"], "t": round(t + max(0, w["s"] - a), 3), "f": round(t + min(d, w["e"] - a), 3)} for w in ws]
    rep["segments"].append({"key": k, "a": round(t, 3), "b": round(t + d, 3), "mots": mots})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    filt.append(f"aevalsrc=0:d={gap}:s=24000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d; rep[k + "_fin"] = round(t, 3)
rep["end"] = round(t, 3)
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump(rep, open("reperes.json", "w"), indent=1)
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f} {s["key"]:7s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
print("end", rep["end"])
