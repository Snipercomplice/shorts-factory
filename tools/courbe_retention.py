#!/usr/bin/env python3
"""Numérise la courbe de rétention d'une capture d'écran Instagram (Statistiques du reel → « Durée de visionnage »).

Usage :
  python3 tools/courbe_retention.py capture.png 30.9                 # durée de la vidéo en s → % restant à chaque seconde
  python3 tools/courbe_retention.py capture.png 30.9 --reperes essais/pedale_dure/voix/reperes.json
                                                                     # + perte par phrase de la voix (repères du film)
  python3 tools/courbe_retention.py capture.png 30.9 --json sortie.json

Méthode : repère les trois lignes grises de la grille (100 %, 50 %, 0) et les pixels magenta de la courbe ; l'axe des
temps va du premier au dernier pixel de la courbe (0 → durée). Précision ≈ ±2 points (épaisseur du trait). Capture en
thème sombre de l'appli iPhone (1179 px de large) ; un autre thème demande d'ajuster les seuils de couleur.
Pourquoi : l'API Instagram ne donne pas la courbe (seulement le balayage à 3 s), cf. recherche/algorithme_instagram_2026-11-16.md.
"""
import argparse
import json
import sys

from PIL import Image


def courbe(chemin, duree):
    im = Image.open(chemin).convert("RGB")
    w, h = im.size
    px = im.load()
    gris = lambda p: 30 < p[0] < 60 and abs(p[0] - p[1]) < 10 and abs(p[1] - p[2]) < 12
    lignes = []
    for y in range(h // 2, h):
        if sum(1 for x in range(w // 6, int(w * 0.9), 5) if gris(px[x, y])) > 120:
            if lignes and y - lignes[-1][-1] <= 2:
                lignes[-1].append(y)
            else:
                lignes.append([y])
    ys = [sum(g) / len(g) for g in lignes]
    trio = next(((a, b, c) for a, b, c in zip(ys, ys[1:], ys[2:]) if abs((b - a) - (c - b)) < 6 and 100 < b - a < 200), None)
    if not trio:
        sys.exit("grille 100/50/0 introuvable : la courbe doit être entière sur la capture")
    y100, _, y0 = trio
    pts = {}
    for y in range(int(y100) - 15, int(y0) + 5):
        for x in range(w // 12, w - 40):
            p = px[x, y]
            if p[0] > 170 and p[1] < 110 and p[2] > 150:
                pts.setdefault(x, []).append(y)
    if not pts:
        sys.exit("courbe magenta introuvable")
    xs = sorted(pts)
    x0, x1 = xs[0], xs[-1]
    c = [((x - x0) / (x1 - x0) * duree, 100 * (y0 - sum(pts[x]) / len(pts[x])) / (y0 - y100)) for x in xs]
    return [round(min(c, key=lambda v: abs(v[0] - t))[1]) for t in range(int(duree) + 1)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("capture")
    ap.add_argument("duree", type=float, help="durée de la vidéo en secondes")
    ap.add_argument("--reperes", help="reperes.json du film (clé → seconde de début de chaque phrase)")
    ap.add_argument("--json", help="écrit le résultat dans ce fichier")
    a = ap.parse_args()
    parsec = courbe(a.capture, a.duree)
    print("% restant par seconde :", parsec)
    res = {"duree": a.duree, "parsec": parsec}
    if a.reperes:
        r = json.load(open(a.reperes, encoding="utf-8"))
        debuts = sorted((v, k) for k, v in r.items() if isinstance(v, (int, float)) and not k.endswith("_fin") and k != "atempo")
        at = lambda t: parsec[min(int(round(t)), len(parsec) - 1)]
        res["phrases"] = []
        for (t, k), (t2, _) in zip(debuts, debuts[1:] + [(a.duree, "fin")]):
            perte = at(t) - at(t2)
            res["phrases"].append({"cle": k, "debut": t, "fin": t2, "perte": perte})
            print(f"{k:>12} {t:5.1f}-{t2:5.1f} s : {at(t):3d} → {at(t2):3d} % ({perte:+d} perdus, {perte / max(t2 - t, 0.1):.1f}/s)")
    if a.json:
        json.dump(res, open(a.json, "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
