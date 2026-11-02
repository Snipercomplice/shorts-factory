#!/usr/bin/env python3
"""Voix de remplacement pour essayer le moteur long de bout en bout SANS appel payant (banc d'essai seulement).
  python3 tools/voix_factice.py episodes_fr/_demo_moteur     # après chapitres_long.py estimer

Recolle des tranches de la voix anglaise de l'ép. 10 sur le minutage estimé (timeline.json) et écrit voix.mp3 et
voix_morceaux.json dans l'épisode, pour enchaîner preparer → rendre → assembler → mix --long → exporter → srt_long →
qa_video --16x9. Refuse tout identifiant qui ne commence pas par « _ » : cette voix ne doit jamais partir en ligne,
et les deux fichiers sont ignorés par git (.gitignore)."""
import json
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio_lib as A
import long_lib as L

SR = 24000


def main(ep_dir):
    s = L.load(ep_dir)
    if not s["id"].startswith("_"):
        raise SystemExit(f"{s['id']} : voix factice réservée aux bancs d'essai (identifiant en « _ »)")
    tl = json.load(open(os.path.join(ep_dir, "timeline.json"), encoding="utf-8"))
    v = A.trim(A.read(os.path.join(L.ROOT, "episodes", "en_ep10_abs", "voix.mp3"), SR), SR)
    out, pos = np.zeros(int(tl["total"] * SR), np.float32), 0
    for line in tl["lines"]:
        a, b = int(line["start"] * SR), int(line["end"] * SR)
        seg = v[pos:pos + (b - a)]
        pos = (pos + (b - a)) % (len(v) - SR * 5)
        out[a:a + len(seg)] = seg
    os.makedirs(os.path.join(L.ROOT, "build"), exist_ok=True)
    wav = os.path.join(L.ROOT, "build", f"{s['id']}_voix_factice.wav")
    sf.write(wav, out, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, os.path.join(ep_dir, "voix.mp3")], check=True)
    mor = []
    for c in s["chapitres"]:
        for p in c["paragraphes"]:
            keys = {x["key"] for x in p["phrases"]}
            ls = [line for line in tl["lines"] if line["key"] in keys]
            mor.append({"paragraphe": p["id"], "chapitre": c["id"], "profil": p.get("profil", "explication"),
                        "debut": ls[0]["start"], "fin": ls[-1]["end"], "f0": 120})
    json.dump({"morceaux": mor, "factice": True}, open(os.path.join(ep_dir, "voix_morceaux.json"), "w", encoding="utf-8"), indent=1)
    print(f"voix factice : {tl['total']:.1f} s, {len(mor)} morceaux → {ep_dir}/voix.mp3 (ignorée par git)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1])
