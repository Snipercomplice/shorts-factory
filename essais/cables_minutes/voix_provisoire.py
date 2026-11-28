#!/usr/bin/env python3
"""Minutage provisoire des mots du script (avant la vraie voix) : écrit essais/cables_minutes/voix.js (const VOIX).
  python3 essais/cables_minutes/voix_provisoire.py
Mêmes silences voulus que voix/montage.py, qui le remplace dès qu'une prise existe."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H))
s = json.load(open(f"{R}/episodes/en_ep107_jumpwait/script.json"))
GAPS = {'on.': 0.20, 'key.': 0.30, 'click.': 0.70, 'dead.': 0.20, "wasn't.": 0.45, 'again.': 0.45, 'got.': 0.50, 'yours.': 0.45,
        'waited.': 2.00, 'first.': 0.25, 'minutes.': 0.30}
t, mots = 0.10, []
for l in s["lines"]:
    for w in l["text"].split():
        d = 0.09 + 0.042 * len(re.sub(r"[^A-Za-z]", "", w)); mots.append([round(t, 2), round(t + d, 2), w]); t += d + 0.03
        k = w.lower()
        if k in GAPS: t += GAPS[k]
        elif w[-1] in ".?!": t += 0.30
        elif w[-1] in ",:": t += 0.15
open(f"{H}/voix.js", "w").write("// provisoire (voix_provisoire.py) ; remplacé par voix/montage.py\nconst VOIX = " + json.dumps({"prise": "provisoire", "dur": round(t + 1.4 - 0.3, 2), "mots": mots}, ensure_ascii=False) + ";\n")
print(len(mots), "mots", round(t + 1.1, 2), "s"); print(" ".join(f"{m[2]}@{m[0]}" for m in mots))
