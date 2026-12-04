#!/usr/bin/env python3
"""Porte de forme avant toute sortie : nos films mesurés comme les virales du même créneau (h 4/12/2026 : les phares
font 24 615 vues sur Facebook mais 2 050 sur Instagram, « clairement pas le level face à la concurrence »).

Usage :
  python3 tools/porte_trois_secondes.py film.mp4 [autre.mp4 ...]     # tableau mesure / repère, code 1 si une porte échoue
  python3 tools/porte_trois_secondes.py film.mp4 --json sortie.json

Mesures (définitions reprises mot pour mot de l'étude cinématique du 3/12, recherche/2026-12-03_cinematique_virales.md,
script /mnt/project-files/recherche_virales_auto_2026-11-28/cine_2026-12-03/mesure.py, et de tools/oeil.py) :
- mouvement 0-3 s : flux optique moyen sur les trois premières secondes (Farneback, 144x256, 10 i/s) ;
- changements visuels par seconde : pics de différence d'image espacés d'au moins 0,4 s ;
- luminosité : valeur HSV moyenne ;
- part d'arrêt : part des images où rien ne bouge ;
- sauts de regard par 10 s : le centre du mouvement saute de plus d'un quart d'écran en 1/15 s (tools/oeil.py).

Repères : quartile bas des 26 virales de six comptes du même créneau (howitactually, mrr_scroller, pergelexplains,
mr_engineer1109, allkindsostuff, voiture.expliquee ; mesures.json du 3/12), sauf les sauts de regard, mesurés sur nos
gagnants (câbles 7,5 / 10 s ; les virales ne sont plus sur disque). Une porte échouée = pas de sortie.
"""
import json, os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oeil

PORTES = [  # (clé, sens, seuil, d'où vient le seuil)
    ("mouvement_0_3s", ">=", 0.69, "virales p25 0,69 (médiane 1,12) ; phares publiés 0,66"),
    ("changements_par_s", ">=", 0.65, "virales p25 0,65 (médiane 0,92) ; phares publiés 0,30"),
    ("luminosite", ">=", 0.33, "virales p25 0,33 (médiane 0,39) ; phares publiés 0,23"),
    ("part_arret", "<=", 0.11, "virales p75 0,11 (médiane 0,05)"),
    ("sauts_regard_10s", "<=", 8.0, "câbles 7,5 ; phares publiés 21,4"),
]


def video(p, FPS=10):
    import cv2
    cap = cv2.VideoCapture(p)
    src = cap.get(cv2.CAP_PROP_FPS) or 30
    step = max(1, round(src / FPS))
    frames, hsv, i = [], [], 0
    while True:
        if not cap.grab():
            break
        if i % step == 0:
            ok, f = cap.retrieve()
            if not ok:
                break
            s = cv2.resize(f, (144, 256), interpolation=cv2.INTER_AREA)
            frames.append(cv2.cvtColor(s, cv2.COLOR_BGR2GRAY).astype(np.float32))
            hsv.append(cv2.cvtColor(s, cv2.COLOR_BGR2HSV))
        i += 1
    dt, n = step / src, len(frames)
    dur = n * dt
    mad = np.array([np.abs(frames[k] - frames[k - 1]).mean() for k in range(1, n)])
    hists = [cv2.normalize(x, x).flatten() for x in (cv2.calcHist([h], [0, 1], None, [16, 8], [0, 180, 0, 256]) for h in hsv)]
    hd = np.array([cv2.compareHist(hists[k - 1], hists[k], cv2.HISTCMP_BHATTACHARYYA) for k in range(1, n)])
    cut = (hd > 0.35) | (mad > 28)
    mag = []
    for k in range(1, n):
        if cut[k - 1]:
            mag.append(0); continue
        fl = cv2.calcOpticalFlowFarneback(frames[k - 1].astype(np.uint8), frames[k].astype(np.uint8), None, 0.5, 3, 15, 3, 5, 1.2, 0)
        mag.append(float(np.sqrt(fl[..., 0] ** 2 + fl[..., 1] ** 2).mean()))
    mag = np.array(mag)
    ev, last = [], -9
    sm = np.convolve(mad, np.ones(3) / 3, mode="same")
    for k in range(1, len(sm) - 1):
        if sm[k] > 3 and sm[k] >= sm[k - 1] and sm[k] >= sm[k + 1] and (k - last) * dt >= 0.4:
            ev.append(k * dt); last = k
    H = np.stack(hsv)
    return dict(duree=round(dur, 2), mouvement_0_3s=round(float(mag[:int(3 / dt)].mean()), 3),
                changements_par_s=round(len(ev) / dur, 2), luminosite=round(float(H[..., 2].mean() / 255), 3),
                part_arret=round(float((mad < 0.4).mean()), 3))


def mesurer(p):
    m = video(p)
    dur, _, sauts, _ = oeil.mesure(p)
    m["sauts_regard_10s"] = round(len(sauts) / dur * 10, 1)
    m["portes"] = []
    for k, sens, seuil, src in PORTES:
        ok = m[k] >= seuil if sens == ">=" else m[k] <= seuil
        m["portes"].append({"mesure": k, "valeur": m[k], "seuil": f"{sens} {seuil}", "ok": bool(ok), "repere": src})
    m["ok"] = all(x["ok"] for x in m["portes"])
    return m


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return 2
    out, films = {}, [x for x in a if x.endswith(".mp4")]
    for p in films:
        m = mesurer(p); out[p] = m
        print(f"== {os.path.basename(p)} ({m['duree']} s) : {'PASSE' if m['ok'] else 'ÉCHOUE'}")
        for x in m["portes"]:
            print(f"  {'ok ' if x['ok'] else 'NON'} {x['mesure']:18s} {x['valeur']:6} (porte {x['seuil']} ; {x['repere']})")
    if "--json" in a:
        json.dump(out, open(a[a.index("--json") + 1], "w"), ensure_ascii=False, indent=1)
    return 0 if all(m["ok"] for m in out.values()) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
