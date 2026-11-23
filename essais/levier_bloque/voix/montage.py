#!/usr/bin/env python3
"""Reel « le levier bloqué sur P » (en_ep99_shiftlock). Monte la voix de la narratrice depuis une prise Kore (narr/prise_X.mp3,
mots horodatés par faster-whisper small.en dans narr/mots_X.json). Une coupe par phrase ; silences choisis pour l'image :
un temps après « harder » (elle tire encore), après « the P » (le gant montre le cache), après « neutral » (le clac du levier).
Tempo 1,0. Sortie : voix_montee.wav, reperes.json, ../reperes.js (window.VOIX = mots, window.SEGS = début de chaque phrase).
Usage : python3 montage.py [A|B|C]   (prise C par défaut : la seule mot pour mot en un seul passage)"""
import subprocess, json, sys
P = sys.argv[1] if len(sys.argv) > 1 else "C"
SEG = {"C": [(0.0, 4.95, 0.2), (5.12, 7.4, 0.25), (7.82, 11.3, 0.6), (11.42, 14.42, 0.5), (14.46, 16.36, 0.15), (16.5, 21.95, 0.7)]}[P]
W = json.load(open(f"narr/mots_{P}.json"))
t, filt, mots, starts = 0.0, [], [], []
for i, (a, b, gap) in enumerate(SEG):
    t += gap; starts.append(round(t, 3))
    for w in W:
        m = (w["s"] + w["e"]) / 2
        if a <= m <= b:
            mots.append({"w": w["w"].strip(), "t": round(t + w["s"] - a, 3), "f": round(t + min(w["e"], b) - a, 3), "seg": i})
    d = b - a
    filt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.012,afade=t=out:st={d-0.03:.3f}:d=0.03,adelay={int(t*1000)}|{int(t*1000)}[s{i}]")
    t += d
fin = round(t, 3)
filt.append("".join(f"[s{i}]" for i in range(len(SEG))) + f"amix=inputs={len(SEG)}:normalize=0,apad=whole_dur={fin + 0.1}[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"narr/prise_{P}.mp3", "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "voix_montee.wav"], check=True)
json.dump({"prise": P, "end": fin, "segs": starts, "mots": mots}, open("reperes.json", "w"), ensure_ascii=False, indent=1)
open("../reperes.js", "w").write(f"window.VOIX = {json.dumps(mots, ensure_ascii=False)};\nwindow.SEGS = {json.dumps(starts)};\nwindow.VEND = {fin};\n")
print("fin", fin, "segs", starts)
