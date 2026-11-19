#!/usr/bin/env python3
"""Reel « rétroviseur jour/nuit v2 » (en_ep81_mirrortab2). Monte episodes/en_ep81_mirrortab2/voix.mp3 (= prise1.mp3, 1 requête
Gemini TTS, Kore, direction par phrase). La prise dure 87,5 s : Kore a d'abord lu des consignes (0-61 s, même défaut que le volant
v2), puis le script mot pour mot de 62,2 à 87,1 s (faster-whisper small.en, mots_bruts.json). On garde cette lecture finale.
Coupes aux silences mesurés (silencedetect −32 dB, 0,1 s) ; souffles de script.json avant chaque phrase ; pauses du hook resserrées.
Sortie : voix_montee.wav + reperes.json + ../reperes.js.   Usage : python3 montage.py"""
import subprocess, json
SEG = [("hook1", 62.17, 63.28, 0.06), ("hook2", 63.86, 65.28, 0.22), ("hook3", 65.80, 66.92, 0.12),
       ("wedge", 67.88, 70.70, 0.35), ("silver1", 71.35, 73.99, 0.30), ("silver2", 74.32, 75.62, 0.25),
       ("shove", 76.24, 79.11, 0.30), ("geste1", 80.13, 80.64, 0.50), ("geste2", 81.11, 83.27, 0.30),
       ("res1", 83.89, 84.74, 0.40), ("res2", 85.22, 85.86, 0.30), ("res3", 86.34, 87.12, 0.30)]
WORDS = json.load(open("mots_bruts.json"))
for w in WORDS:                       # whisper place « flip » dans le silence qui le précède (81,46-81,72 s)
    if w["w"] == "flip" and w["s"] > 81: w["s"] = 81.72
rep = {"segments": []}; t = 0.0; filt = []; ins = []; mots_all = []
for i, (k, a, b, gap) in enumerate(SEG):
    t += gap; d = b - a; rep[k] = round(t, 3)
    ws = [w for w in WORDS if a - 0.15 <= w["s"] < b]
    mots = [{"w": w["w"], "t": round(t + max(0, w["s"] - a), 3), "f": round(t + min(d, w["e"] - a), 3)} for w in ws]
    mots_all += mots
    rep["segments"].append({"key": k, "a": round(t, 3), "b": round(t + d, 3), "mots": mots})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    filt.append(f"aevalsrc=0:d={gap}:s=24000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d
rep["end"] = round(t, 3)
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "../../../episodes/en_ep81_mirrortab2/voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump(rep, open("reperes.json", "w"), indent=1)
TXT = [m["w"].strip(".,:?!").lower() for m in mots_all]
def at(word, after=0.0):
    for m, w in zip(mots_all, TXT):
        if w == word and m["t"] >= after - 1e-6: return m["t"]
    raise SystemExit(f"mot introuvable : {word} après {after}")
S = {s["key"]: s for s in rep["segments"]}
V = {"head": S["hook1"]["a"], "mirror": at("mirror"), "white": at("white."[:-1]), "side": at("their"), "hookEnd": S["hook3"]["b"],
     "wedgeA": S["wedge"]["a"], "wedge": at("wedge"), "silverBack": at("silver"), "wedgeEnd": S["wedge"]["b"],
     "silverA": S["silver1"]["a"], "throws": at("throws"), "atYou": at("at", S["silver1"]["a"]), "glassA": S["silver2"]["a"],
     "barely": at("barely"), "silverEnd": S["silver2"]["b"], "shoveA": S["shove"]["a"], "mirrorAway": at("mirror", S["shove"]["a"]),
     "carBehind": at("car", S["shove"]["a"]), "vanishes": at("vanishes"), "shoveEnd": S["shove"]["b"],
     "gesteA": S["geste1"]["a"], "flip": at("flip"), "tab": at("tab"), "gesteEnd": S["geste2"]["b"],
     "tilts": S["res1"]["a"], "gone": S["res2"]["a"], "still": S["res3"]["a"], "fin": S["res3"]["b"]}
V = {k: round(v, 3) for k, v in V.items()}
def seg(k, cuts):
    s = S[k]; parts = []
    for j, (txt, w, after) in enumerate(cuts):
        if j: parts.append(round(at(w, after), 3))
        parts.append(txt)
    return [s["a"], s["b"], parts]
SEGS = [seg("hook1", [("*Headlights* behind you.", None, 0)]),
        seg("hook2", [("Your mirror", None, 0), ("turns *white.*", "turns", 0)]),
        seg("hook3", [("It's on *their side.*", None, 0)]),
        seg("wedge", [("That mirror is", None, 0), ("a *wedge* of glass", "a", V["wedgeA"]), ("with a silver back.", "with", V["wedgeA"])]),
        seg("silver1", [("The silver throws", None, 0), ("*almost all* that light", "almost", 0), ("at you.", "at", V["silverA"])]),
        seg("silver2", [("The glass,", None, 0), ("*barely any.*", "barely", 0)]),
        seg("shove", [("Shove the", None, 0), ("mirror away,", "mirror", V["shoveA"]), ("and the car behind you", "and", V["shoveA"]), ("*vanishes* too.", "vanishes", 0)]),
        seg("geste1", [("Leave it there.", None, 0)]),
        seg("geste2", [("Just *flip*", None, 0), ("the little tab underneath.", "the", V["flip"])]),
        seg("res1", [("Glass tilts.", None, 0)]), seg("res2", [("*Glare's gone.*", None, 0)]), seg("res3", [("Car's *still there.*", None, 0)])]
open("../reperes.js", "w").write("// écrit par voix/montage.py (voix montée, prise1.mp3 62,2-87,1 s)\nwindow.VOIX = "
    + json.dumps(V) + ";\nwindow.SEGS = " + json.dumps(SEGS, ensure_ascii=False) + ";\n")
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f} {s["key"]:7s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
dur = V["fin"] + 1.25
print("end", rep["end"], "| durée film", round(dur, 2), "| Glare's gone", round(100 * V["gone"] / dur, 1), "% | fin après le dernier mot", round(dur - V["fin"], 2), "s")
