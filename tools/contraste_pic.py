#!/usr/bin/env python3
"""Contraste du temps fort d'un film exporté : le pic sort-il du reste du film ? (h 17/11 21:00, radiateur : « tu ne crées pas
assez de contraste, la chute comme le reste est au même niveau, et une pause juste avant ne change rien »).

Usage :
  python3 tools/contraste_pic.py export.mp4 19.6            # seconde du temps fort
  python3 tools/contraste_pic.py export.mp4 heater --timeline essais/<film>/timeline.json [--json r.json]

Mesure, au pic (maximum sur la seconde qui suit) contre la médiane du film et contre les 5 s d'avant :
  image (10 i/s, 108×192) : luminance moyenne, saturation moyenne, mouvement (écart moyen entre deux images) ;
  son : sonie courte (400 ms) et plage LRA du film (ebur128).
Calibrage du 17/11 (trois films, sur le pic de chacun) :
  pince (154 k, aimée de h) : luminance ×1,66, mouvement ×36, son +2,9 dB sur la médiane, LRA 4,1 LU ;
  frein de secours (17 k)   : luminance ×0,96, mouvement ×6,7, son +3,7 dB, LRA 3,1 LU ;
  radiateur (jugé plat)     : luminance ×1,11, mouvement ×5,3, son +4,6 dB, LRA 2,9 LU.
Ce qui sépare, c'est l'IMAGE (éclair + plan entier qui change), pas la sonie : la pince a le son le moins contrasté des trois.
Repères provisoires (n = 1 film aimé, à recaler à chaque avis de h) : luminance ≥ ×1,4 et mouvement ≥ ×15 sur la médiane.
Le son est affiché pour information, sans seuil. Code de sortie : 0 sous les repères atteints, 1 au moins un À REVOIR.
"""
import argparse, json, re, subprocess, sys
import numpy as np


def image(f):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "fps=10,scale=108:192,format=rgb24", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    fr = np.frombuffer(out, np.uint8).reshape(-1, 192, 108, 3).astype(np.float32)
    lum = fr.mean((1, 2, 3)); sat = (fr.max(3) - fr.min(3)).mean((1, 2))
    mv = np.r_[0, np.abs(np.diff(fr, axis=0)).mean((1, 2, 3))]
    return np.arange(len(lum)) / 10, {"luminance": lum, "saturation": sat, "mouvement": mv}


def son(f):
    sr = 16000
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32).astype(np.float64)
    w, hop = int(0.4 * sr), int(0.1 * sr); cs = np.r_[0.0, np.cumsum(x ** 2)]
    i = np.arange(0, len(x) - w, hop); L = 10 * np.log10((cs[i + w] - cs[i]) / w + 1e-12)
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"LRA:\s+(-?[\d.]+) LU", e)
    return (i + w / 2) / sr, L, float(m[-1]) if m else None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("media"); ap.add_argument("pic"); ap.add_argument("--timeline"); ap.add_argument("--json")
    a = ap.parse_args()
    try: tp = float(a.pic)
    except ValueError:
        if not a.timeline: sys.exit("nom d'événement sans --timeline")
        ev = {e["name"]: e["t"] for e in json.load(open(a.timeline))["events"]}
        if a.pic not in ev: sys.exit(f"événement inconnu : {a.pic}")
        tp = float(ev[a.pic])
    t, series = image(a.media); r = {"fichier": a.media, "pic_s": tp, "image": {}, "alertes": []}
    print(f"== {a.media.split('/')[-1]} · pic à {tp:.2f} s")
    for nom, v in series.items():
        pk = float(v[(t >= tp) & (t <= tp + 1.0)].max()); med = float(np.median(v)); av = (t >= tp - 5) & (t < tp - 0.2)
        avant = float(np.median(v[av])) if av.any() else med
        r["image"][nom] = {"pic": round(pk, 1), "mediane": round(med, 1), "ratio_mediane": round(pk / max(med, 1e-3), 2), "ratio_5s_avant": round(pk / max(avant, 1e-3), 2)}
        print(f"  {nom:10s} pic {pk:6.1f} · médiane {med:6.1f} · ×{pk / max(med, 1e-3):.2f} sur la médiane · ×{pk / max(avant, 1e-3):.2f} sur les 5 s d'avant")
    ts, L, lra = son(a.media); act = L > L.max() - 40; med = float(np.median(L[act]))
    pk = float(L[(ts >= tp) & (ts <= tp + 1.0)].max()); av = (ts >= tp - 5) & (ts < tp - 0.2); avant = float(np.median(L[av])) if av.any() else med
    r["son"] = {"sur_mediane_db": round(pk - med, 1), "sur_5s_avant_db": round(pk - avant, 1), "lra": lra}
    print(f"  son        {pk - med:+.1f} dB sur la médiane · {pk - avant:+.1f} dB sur les 5 s d'avant · LRA {lra} LU (information, sans seuil)")
    for nom, seuil, quoi in (("luminance", 1.4, "le pic ne s'éclaire pas (pince : éclair ×1,66)"), ("mouvement", 15, "le plan ne change pas en entier (pince ×36)")):
        if r["image"][nom]["ratio_mediane"] < seuil:
            m = f"{nom} ×{r['image'][nom]['ratio_mediane']} sur la médiane (repère ≥ ×{seuil}) : {quoi}"; r["alertes"].append(m); print("  À REVOIR  " + m)
    if a.json: json.dump(r, open(a.json, "w"), ensure_ascii=False, indent=1)
    print(f"== {len(r['alertes'])} point(s) à revoir"); sys.exit(1 if r["alertes"] else 0)


if __name__ == "__main__":
    main()
