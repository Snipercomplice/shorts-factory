#!/usr/bin/env python3
"""Minutage provisoire des mots du script (avant la vraie voix) : écrit essais/vitre_gel/voix.js (const VOIX).
  python3 essais/vitre_gel/voix_provisoire.py
Remplacé par voix/montage.py dès qu'une prise existe."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H))
s = json.load(open(f"{R}/episodes/en_ep106_windowbounce/script.json"))
t, mots = 0.15, []
for l in s["lines"]:
    for w in l["text"].split():
        d = 0.10 + 0.052 * len(re.sub(r"[^A-Za-z]", "", w)); mots.append([round(t, 2), round(t + d, 2), w.replace("...", "…")]); t += d + 0.03
        if w.endswith("..."): t += 0.45
        elif w[-1] in ".?!": t += 0.40
        elif w[-1] == ",": t += 0.17
    t += 0.15
open(f"{H}/voix.js", "w").write("const VOIX = " + json.dumps({"prise": "provisoire", "dur": round(t + 0.9, 2), "mots": mots}, ensure_ascii=False) + ";\n")
print(len(mots), "mots", round(t + 0.9, 2), "s")
