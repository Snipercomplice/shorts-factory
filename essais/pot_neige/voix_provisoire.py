#!/usr/bin/env python3
"""Minutage provisoire des mots du script (avant la vraie voix) : écrit essais/pot_neige/voix.js (const VOIX).
  python3 essais/pot_neige/voix_provisoire.py
Même calcul que essais/cables_minutes/voix_provisoire.py (3,6 mots par seconde environ, silences voulus après certains mots).
Si aucune prise n'arrive (le projet n'a pas la clé de voix), le film sort avec ces sous-titres et sans narratrice."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H))
s = json.load(open(f"{R}/episodes/en_ep108_tailpipe/script.json"))
GAPS = {'shoveled.': 0.35, 'fine.': 0.30, 'problem.': 0.50, 'roof.': 0.45, 'doors.': 0.45, 'wheels.': 0.70, 'waving.': 1.10,
        'tailpipe.': 0.30, 'car.': 0.70, 'first.': 0.45}
FIN = 1.4                      # image tenue après le dernier mot (la portière ouverte, le coucou)
t, mots = 0.10, []
for l in s["lines"]:
    for w in l["text"].split():
        d = 0.09 + 0.042 * len(re.sub(r"[^A-Za-z]", "", w)); mots.append([round(t, 2), round(t + d, 2), w]); t += d + 0.03
        k = w.lower()
        if k in GAPS: t += GAPS[k]
        elif w[-1] in ".?!": t += 0.30
        elif w[-1] in ",:": t += 0.15
dur = round(mots[-1][1] + FIN, 2)
open(f"{H}/voix.js", "w").write("// provisoire (voix_provisoire.py) ; remplacé par voix/montage.py dès qu'une prise existe\nconst VOIX = " + json.dumps({"prise": "provisoire", "dur": dur, "mots": mots}, ensure_ascii=False) + ";\n")
print(len(mots), "mots", dur, "s"); print(" ".join(f"{m[2]}@{m[0]}" for m in mots))
