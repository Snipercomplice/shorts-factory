#!/usr/bin/env python3
"""Horodate une voix off déjà montée (aucune coupe) et écrit words.json + timeline.json."""

import sys, json, re, difflib, subprocess
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel

SRC = sys.argv[1]
LINES = [
    ("hook",  "Ton moteur explose. Cent fois par seconde. Et toi, tu ne sens rien. Pourquoi ? La réponse est à la fin."),
    ("intro", "On rentre dans un cylindre."),
    ("adm",   "Le piston descend et aspire un mélange d'air et d'essence. Comme une seringue."),
    ("comp",  "Tout se ferme. Il remonte, et écrase ce mélange environ dix fois."),
    ("spark", "Et là, la bougie fait une étincelle."),
    ("power", "BOUM ! Le mélange s'enflamme d'un coup et repousse le piston vers le bas. C'est le SEUL moment où ton moteur produit de la force."),
    ("exh",   "Il remonte, et chasse les gaz brûlés. Direction ton pot d'échappement."),
    ("crank", "En dessous, le vilebrequin transforme ce va-et-vient en rotation. Et c'est ça qui fait tourner tes roues."),
    ("math",  "Alors, pourquoi tu ne sens rien ? Parce que tes quatre cylindres explosent chacun leur tour, et qu'un lourd volant moteur lisse tout ça. Cent explosions par seconde, et une conduite toute douce."),
    ("next",  "Abonne-toi. La prochaine fois : le diesel. Lui, il n'a même pas besoin d'étincelle."),
]
SR = 44100
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-ar", str(SR), "-ac", "1", "_src.wav"], check=True)
audio, _ = sf.read("_src.wav", dtype="float32")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-ar", "16000", "-ac", "1", "_s16.wav"], check=True)
a16, _ = sf.read("_s16.wav", dtype="float32")
hw = [w for s in WhisperModel("small", device="cpu", compute_type="int8").transcribe(a16, language="fr", word_timestamps=True)[0] for w in s.words]

def norm(x): return re.sub(r"[^a-zàâäéèêëîïôöùûüç0-9']", "", x.lower())
ref = [(w, k) for k, txt in LINES for w in txt.split()]
A = [norm(w) for w, _ in ref]; B = [norm(w.word) for w in hw]
times = [None] * len(ref)
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(a=A, b=B, autojunk=False).get_opcodes():
    if j2 <= j1: continue
    if tag == "equal" or (i2 - i1) == (j2 - j1):
        for k in range(i2 - i1): times[i1 + k] = (hw[j1 + k].start, hw[j1 + k].end)
    else:
        s0, e0 = hw[j1].start, hw[j2 - 1].end; n = i2 - i1
        for k in range(n): times[i1 + k] = (s0 + (e0 - s0) * k / n, s0 + (e0 - s0) * (k + 1) / n)
for i in range(len(ref)):
    if times[i] is None:
        p = times[i - 1][1] if i and times[i - 1] else 0.0
        nx = next((times[j][0] for j in range(i + 1, len(ref)) if times[j]), p + 0.3)
        times[i] = (p, max(p + 0.08, (p + nx) / 2))

words = [{"w": w, "key": k, "start": round(s, 3), "end": round(e, 3)} for (w, k), (s, e) in zip(ref, times)]
lines = []
for k, txt in LINES:
    ws = [x for x in words if x["key"] == k]
    lines.append({"key": k, "text": txt, "start": ws[0]["start"], "end": ws[-1]["end"]})
total = round(len(audio) / SR + 0.9, 2)
json.dump(words, open("words.json", "w"), ensure_ascii=False, indent=0)
json.dump({"total": total, "lines": lines}, open("timeline.json", "w"), ensure_ascii=False, indent=1)
for l in lines: print(l["key"], l["start"], l["end"])
print("total", total)
