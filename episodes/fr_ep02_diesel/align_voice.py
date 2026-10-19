#!/usr/bin/env python3
"""Horodate une voix off déjà montée (aucune coupe) et écrit words.json + timeline.json."""

import sys, json, re, difflib, subprocess
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel

SRC = sys.argv[1]
LINES = [
    ("hook",  "Un moteur diesel n'a pas d'étincelle. Et pourtant, il explose. Comment ? Et pourquoi il consomme moins ? Réponse à la fin."),
    ("intro", "On rentre dans le cylindre."),
    ("adm",   "Le piston descend et aspire de l'air. Que de l'air. Pas de carburant."),
    ("comp",  "Tout se ferme. Il remonte, et écrase cet air près de vingt fois."),
    ("spark", "Résultat : l'air chauffe à plus de cinq cents degrés."),
    ("power", "Et là, l'injecteur pulvérise le gazole, qui s'enflamme TOUT SEUL. BOUM ! Le piston est repoussé vers le bas."),
    ("exh",   "Il remonte, et chasse les gaz brûlés."),
    ("crank", "Et les bougies de préchauffage ? Elles servent juste à aider le démarrage, quand le moteur est froid."),
    ("math",  "Alors, pourquoi un diesel consomme moins ? Parce qu'en écrasant l'air beaucoup plus fort, il tire plus d'énergie de chaque goutte. Et un litre de gazole contient plus de dix pour cent d'énergie en plus qu'un litre d'essence."),
    ("next",  "Abonne-toi. La prochaine fois : pourquoi ta voiture consomme plus à cent trente qu'à cent dix."),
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
