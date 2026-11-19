#!/usr/bin/env python3
"""Reel « volant bloqué v2 » (en_ep78_wheellock2). Monte episodes/en_ep78_wheellock2/voix.mp3 (= la prise 1) (1 requête Gemini TTS, Kore, direction par phrase).
La prise dure 80,8 s : Kore a d'abord improvisé et lu des consignes (0-54 s), puis a lu le script mot pour mot (55,1-80,3 s,
vérifié par faster-whisper small.en, mots_bruts.json). On garde cette lecture finale, sans relancer (quota 10/jour).
Coupes aux silences mesurés (silencedetect −32 dB, 0,1 s) ; pauses internes du hook resserrées (règle 2 s) ; souffles
écrits dans script.json (0,3-0,5 s) avant chaque phrase. Sortie : voix_montee.wav + reperes.json + ../reperes.js.
Usage : python3 montage.py"""
import subprocess, json
# (clé, début, fin, silence avant) en secondes dans voix.mp3
SEG = [("hook1", 55.20, 56.36, 0.06), ("hook2", 56.98, 58.30, 0.22), ("hook3", 58.80, 60.80, 0.10),
       ("pin", 61.95, 64.90, 0.35), ("jam1", 65.75, 67.24, 0.30), ("jam2", 67.93, 68.88, 0.30),
       ("force1", 69.62, 70.83, 0.30), ("force2", 71.20, 73.02, 0.25), ("geste", 73.88, 77.24, 0.50),
       ("res1", 77.90, 78.32, 0.40), ("res2", 78.84, 79.47, 0.30), ("res3", 79.72, 80.32, 0.30)]
WORDS = json.load(open("mots_bruts.json"))
rep = {"segments": []}; t = 0.0; filt = []; ins = []; mots_all = []
for i, (k, a, b, gap) in enumerate(SEG):
    t += gap; d = b - a; rep[k] = round(t, 3)
    ws = [w for w in WORDS if a - 0.15 <= w["s"] < b]
    mots = [{"w": w["w"], "t": round(t + max(0, w["s"] - a), 3), "f": round(t + min(d, w["e"] - a), 3)} for w in ws]
    mots_all += mots
    rep["segments"].append({"key": k, "a": round(t, 3), "b": round(t + d, 3), "mots": mots})
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.02:.3f}:d=0.02[s{i}]")
    filt.append(f"aevalsrc=0:d={gap}:s=24000:c=mono[g{i}]"); ins.append(f"[g{i}]")
    ins.append(f"[s{i}]"); t += d; rep[k + "_fin"] = round(t, 3)
rep["end"] = round(t, 3)
filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "../../../episodes/en_ep78_wheellock2/voix.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump(rep, open("reperes.json", "w"), indent=1)

# ---- repères du film (window.VOIX) : instant de début des mots, dans l'ordre du script
TXT = [m["w"].strip(".,:?!").lower() for m in mots_all]
def at(word, after=0.0, fin=False):
    for m, w in zip(mots_all, TXT):
        if w == word and m["t"] >= after - 1e-6: return m["f"] if fin else m["t"]
    raise SystemExit(f"mot introuvable : {word} après {after}")
S = {s["key"]: s for s in rep["segments"]}
V = {}
V["turn"] = at("turn"); V["wheel"] = at("wheel"); V["budge"] = at("budge"); V["car"] = at("car")
V["steal"] = at("stealing"); V["hookEnd"] = S["hook3"]["b"]
V["pinA"] = S["pin"]["a"]; V["steel"] = at("steel"); V["pulled"] = at("pulled"); V["out"] = at("out", V["pulled"])
V["pinEnd"] = S["pin"]["b"]
V["jamA"] = S["jam1"]["a"]; V["shifted"] = at("shifted"); V["hair"] = at("hair"); V["jammed"] = at("jammed")
V["jamEnd"] = S["jam2"]["b"]
V["forceA"] = S["force1"]["a"]; V["cant"] = at("can't"); V["back"] = at("back"); V["forcing"] = at("forcing")
V["harder"] = at("harder"); V["forceEnd"] = S["force2"]["b"]
V["gesteA"] = S["geste"]["a"]; V["pressure"] = at("pressure"); V["wiggle"] = at("wiggle")
V["turnKey"] = at("turn", V["wiggle"]); V["gesteEnd"] = S["geste"]["b"]
V["pinout"] = S["res1"]["a"]; V["keyturns"] = S["res2"]["a"]; V["engine"] = S["res3"]["a"]; V["fin"] = S["res3"]["b"]
V = {k: round(v, 3) for k, v in V.items()}

# ---- sous-titres (window.SEGS) : mêmes découpes que les temps provisoires du film
def seg(k, cuts):
    """cuts = [(texte, mot de départ, après)] ; le 1er morceau part au début du segment."""
    s = S[k]; parts = []
    for j, (txt, w, after) in enumerate(cuts):
        if j: parts.append(round(at(w, after), 3))
        parts.append(txt)
    return [s["a"], s["b"], parts]
SEGS = [seg("hook1", [("Your key *won't turn.*", None, 0)]),
        seg("hook2", [("Your wheel", None, 0), ("*won't budge.*", "won't", V["wheel"])]),
        seg("hook3", [("Your car thinks", None, 0), ("you're *stealing* it.", "you're", V["car"])]),
        seg("pin", [("A *steel pin*", None, 0), ("locked the steering", "locked", V["steel"]), ("when you pulled the key out.", "when", V["steel"])]),
        seg("jam1", [("Then the wheel", None, 0), ("shifted a hair.", "shifted", 0)]),
        seg("jam2", [("Now the pin", None, 0), ("is *jammed.*", "is", V["jamA"])]),
        seg("force1", [("The key can't", None, 0), ("pull it back.", "pull", V["forceA"])]),
        seg("force2", [("Forcing it", None, 0), ("jams it *harder.*", "jams", V["forcing"])]),
        [S["geste"]["a"], round(at("wiggle") - 0.2, 3), ["Take the", round(at("pressure"), 3), "pressure off:"]],
        [round(at("wiggle"), 3), S["geste"]["b"], ["*wiggle* the wheel", round(at("while"), 3), "while you turn the key."]],
        seg("res1", [("*Pin out.*", None, 0)]), seg("res2", [("Key turns.", None, 0)]), seg("res3", [("*Engine on.*", None, 0)])]
open("../reperes.js", "w").write("// écrit par voix/montage.py (voix montée, prise1.mp3 55,2-80,3 s)\nwindow.VOIX = "
    + json.dumps(V) + ";\nwindow.SEGS = " + json.dumps(SEGS, ensure_ascii=False) + ";\n")
for s in rep["segments"]: print(f'{s["a"]:6.2f} {s["b"]:6.2f} {s["key"]:7s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
dur = V["fin"] + 1.25
print("end", rep["end"], "| durée film", round(dur, 2), "| Pin out", round(100 * V["pinout"] / dur, 1), "% | fin après Engine on", round(dur - V["fin"], 2), "s")
