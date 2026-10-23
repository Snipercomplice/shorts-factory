#!/usr/bin/env python3
"""Minutage provisoire, sans voix : estime words.json et timeline.json à partir de script.json.
Sert à monter et contrôler un épisode avant de payer la génération de voix ; align_voice.py
remplace ensuite ces fichiers par le vrai minutage. Débit calé sur les épisodes 1 et 2 (Kevin) :
le début de chaque phrase tombe à 0,5-2,5 s près sur ces deux épisodes. La voix Chatterbox posée
(atempo 0.92) est bien plus lente : SLOW la recale (ép. 3 EN : 58,5 s réels pour 35,5 s estimés).
SLOW=1 pour retrouver le débit de Kevin. Variante B (sans atempo, 23/10) : 1.4 (ép. 4 et 5 : 37,5 et 35,0 s réels pour ~44,9 et 43,4 s estimés à 1.65).
Usage : python3 estimate_words.py script.json [dossier_sortie]"""
import sys, json, os

CPS = 28.0                       # caractères par seconde pendant la parole
PAUSE = {",": 0.10, ":": 0.15, ";": 0.15, ".": 0.22, "?": 0.26, "!": 0.22}
LINE_GAP = 0.14
TAIL = 0.9                       # silence ajouté en fin de voix, comme align_voice.py
SLOW = float(os.environ.get("SLOW", "1.4"))   # Chatterbox Turbo variante B / Kevin (1.65 pour la variante A)

script = json.load(open(sys.argv[1]))
out = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(sys.argv[1]))
t, words, lines = 0.0, [], []
for ln in script["lines"]:
    start = t
    for w in ln["text"].split():
        d = max(0.12, (len(w) + 1) / CPS) * SLOW
        words.append({"w": w, "key": ln["key"], "start": round(t, 3), "end": round(t + d, 3)})
        t += d + PAUSE.get(w[-1], 0.0) * SLOW
    lines.append({"key": ln["key"], "text": ln["text"], "start": round(start, 3), "end": words[-1]["end"]})
    t += LINE_GAP * SLOW
total = round(words[-1]["end"] + TAIL, 2)
json.dump(words, open(os.path.join(out, "words.json"), "w"), ensure_ascii=False, indent=0)
json.dump({"total": total, "lines": lines, "estimated": True}, open(os.path.join(out, "timeline.json"), "w"), ensure_ascii=False, indent=1)
for l in lines: print(l["key"], l["start"], l["end"])
print("total", total, "(estimé)")
