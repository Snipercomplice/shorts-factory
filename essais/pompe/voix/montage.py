#!/usr/bin/env python3
"""Reel 6 « lecteur de carte de la pompe » (en_ep73_skimmer, bras É, forme T1-T7).
Monte voix.mp3 (= prise2.mp3 : Kore, profil « secret_pompe » de tools/voix_gemini.py, 21,0 s brut, 69 mots).
Pourquoi la prise 2 : plus grand écart de hauteur entre l'accroche (F0 médian 160 Hz, le « secret ») et le « je »
(229 Hz, p10-p90 157-281 : le regret le plus vivant) ; « never the thing » étiré (8,86 → 9,56 s) ; prise 3 avale
« It clips » (lu « Eclipse ») et coupe « pay / Grab » à contre-sens. Prise 1 : sa dernière phrase remplace celle de la prise 2 (fin descendante, voir SEG).
Coupes aux silences mesurés (silencedetect −32 dB, 0,12 s). Blancs allongés : avant le « je » 0,75 s, avant la coupe 0,7 s,
avant « So » 1,5 s (retour en arrière + creux), après « pull. » 0,9 s (le pic). Mots : openai-whisper small.en
(mots_bruts.json), recalés par segment. Sortie : voix_montee.wav + reperes.json. Usage : python3 montage.py"""
import subprocess, json
# (clé, début, fin dans voix.mp3, silence avant (s))
# Dernière phrase prise dans la prise 1 (spectateur.py, 18/11) : « If it moves, go pay inside. » y finit descendante (−4,3 dt),
# comme le demandait h (« fin posée comme un mécanicien ») ; dans la prise 2 elle finissait montante (+4,2 dt).
P1 = "/mnt/project-files/videos/pompe/v1/voix_prise1.mp3"   # hors dépôt (fichiers du projet)
SEG = [("hook", 0.24, 4.44, 0.15, 0), ("belief", 4.96, 11.03, 0.75, 0), ("mechanism", 11.42, 15.69, 0.70, 0),
       ("geste", 16.12, 18.51, 1.50, 0), ("inside", 18.84, 20.46, 0.90, 1)]
SRC = ["voix.mp3", P1]
WORDS1 = json.load(open("mots_prise1.json"))
TAIL = 1.40
WORDS = json.load(open("mots_bruts.json"))
rep = {"segments": []}; t = 0.0; filt = []; ins = []
for i, (k, a, b, gap, src) in enumerate(SEG):
    t += gap; d = b - a; rep[k] = round(t, 3)
    ws = [w for w in (WORDS1 if src else WORDS) if a - 0.3 <= w["s"] < b - 0.1]
    mots = [{"w": w["w"], "t": round(t + max(0, w["s"] - a), 3), "f": round(t + min(d, w["e"] - a), 3)} for w in ws]
    rep["segments"].append({"key": k, "a": round(t, 3), "b": round(t + d, 3), "mots": mots})
    filt.append(f"[{src}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    filt.append(f"aevalsrc=0:d={gap}:s=24000:c=mono[g{i}]"); ins += [f"[g{i}]", f"[s{i}]"]; t += d; rep[k + "_fin"] = round(t, 3)
filt.append(f"aevalsrc=0:d={TAIL}:s=24000:c=mono[tail]"); ins.append("[tail]")
rep["end"] = round(t + TAIL, 3)
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC[0], "-i", SRC[1], "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump(rep, open("reperes.json", "w"), indent=1)
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f} {s["key"]:9s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
print("end", rep["end"])
