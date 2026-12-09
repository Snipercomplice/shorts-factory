#!/usr/bin/env python3
"""Numérise la courbe de rétention d'une capture d'écran Instagram (Statistiques du reel → « Durée de visionnage »),
et lit ses trois falaises (R21, recette V2 : « Lire la courbe »).

Usage :
  python3 tools/courbe_retention.py capture.png 30.9                 # durée de la vidéo en s → % restant à chaque seconde, et les trois falaises
  python3 tools/courbe_retention.py capture.png 30.9 --reperes essais/pedale_dure/voix/reperes.json
                                                                     # + perte par phrase de la voix (repères du film)
  python3 tools/courbe_retention.py capture.png 30.9 --json sortie.json
  python3 tools/courbe_retention.py capture.png 30.9 --episode en_ep145_hatchopen   # + écrit la lecture dans le journal du lot (tools/lot.py)
  python3 tools/courbe_retention.py --reference                      # les trois falaises des courbes du 16/11 (mesures/retention/courbes_2026-11-16.json)
  python3 tools/courbe_retention.py --essai                          # une courbe du 16/11 redessinée en capture se relit à ± 2 points

Méthode : repère les trois lignes grises de la grille (100 %, 50 %, 0) et les pixels magenta de la courbe ; l'axe des
temps va du premier au dernier pixel de la courbe (0 → durée). Précision ≈ ±2 points (épaisseur du trait). Capture en
thème sombre de l'appli iPhone (1179 px de large) ; un autre thème demande d'ajuster les seuils de couleur.
Pourquoi : l'API Instagram ne donne pas la courbe (seulement le balayage à 3 s), cf. recherche/algorithme_instagram_2026-11-16.md.

Les trois falaises (refonte V2, bloc D, 9/12/2026) : points perdus de 0 à 3 s (le hook), de 10 à 15 s (l'explication
trop dense ou trop rapide), sur les 3 dernières secondes (une fin qui annonce la fin). Aucun seuil ne dit « falaise » :
chaque perte est située parmi celles des courbes de référence du 16/11 (« plus forte que N sur 8 »), et le segment le
plus haut placé est nommé en premier. Ces courbes sont celles de Reels moyens ou forts d'avant la V2 : la comparaison
situe, elle ne juge pas. Les captures du 16/11 ne sont pas dans le dépôt (images hors dépôt) : l'essai redessine une
capture à partir des points gardés, il ne relit pas la capture d'origine.
Sans capture de h à H+48, la case du journal porte « non relevée ».
"""
import argparse
import json
import os
import statistics
import sys
import tempfile

from PIL import Image, ImageDraw

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REFERENCE = os.path.join(RACINE, "mesures", "retention", "courbes_2026-11-16.json")
SEGMENTS = (("hook", "0 à 3 s, le hook", lambda d: (0.0, 3.0)),
            ("explication", "10 à 15 s, l'explication", lambda d: (10.0, 15.0)),
            ("fin", "3 dernières secondes, la fin", lambda d: (d - 3.0, d)))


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


def falaises(parsec, duree):
    """{segment: (début, fin, points perdus)} sur les trois segments que lit la recette ; un segment hors du film est omis."""
    at = lambda t: parsec[max(0, min(int(round(t)), len(parsec) - 1))]
    out = {}
    for cle, _, bornes in SEGMENTS:
        a, b = bornes(duree)
        if a >= 0 and b <= duree + 0.5 and b > a:
            out[cle] = (a, b, at(a) - at(b))
    return out


def _duree(c):
    return c.get("dur") or c.get("duree")      # le fichier du 16/11 écrit la durée sous l'un ou l'autre nom


def reference():
    """{nom: {segment: perte}} pour les courbes gardées du 16/11."""
    d = json.load(open(REFERENCE, encoding="utf-8"))
    return {nom: {k: v[2] for k, v in falaises(c["parsec"], _duree(c)).items()} for nom, c in d.items()}


def lire_falaises(parsec, duree, ref=None):
    """→ (lignes à imprimer, phrase courte pour le journal)."""
    ref = reference() if ref is None else ref
    f, lignes, rangs = falaises(parsec, duree), [], {}
    for cle, nom, _ in SEGMENTS:
        if cle not in f:
            lignes.append(f"  {nom} : hors du film ({duree:g} s)")
            continue
        a, b, perte = f[cle]
        autres = [r[cle] for r in ref.values() if cle in r]
        rangs[cle] = sum(perte > x for x in autres)
        lignes.append(f"  {nom} : {perte} points perdus ({a:g}-{b:g} s) ; plus forte que {rangs[cle]} des {len(autres)} courbes du 16/11"
                      + (f" (médiane {statistics.median(autres):g})" if autres else ""))
    if not rangs:
        return lignes, "aucun segment lisible"
    pire = max(rangs, key=lambda k: (rangs[k], f[k][2]))
    nom = next(n for c, n, _ in SEGMENTS if c == pire)
    lignes.append(f"  plus forte chute, située parmi les courbes de référence : {nom}")
    court = " ; ".join(f"{c} {f[c][2]}" for c, _, _ in SEGMENTS if c in f) + f" ; plus forte chute relative : {pire}"
    return lignes, court


def dessiner(parsec, duree, chemin, w=1179, h=2556, lignes=(1814, 1957, 2101)):
    """Une capture de synthèse au format que lit courbe() : grille grise 100 / 50 / 0 et courbe magenta."""
    im = Image.new("RGB", (w, h), (0, 0, 0))
    d = ImageDraw.Draw(im)
    for y in lignes:
        d.line([(w // 8, y), (int(w * 0.95), y)], fill=(45, 45, 48), width=2)
    y100, y0, x0, x1 = lignes[0], lignes[2], 130, w - 80
    pts = []
    for x in range(x0, x1 + 1):
        t = (x - x0) / (x1 - x0) * duree
        i = min(int(t), len(parsec) - 2)
        v = parsec[i] + (parsec[i + 1] - parsec[i]) * min(t - i, 1.0)
        pts.append((x, y0 - v / 100 * (y0 - y100)))
    d.line(pts, fill=(230, 60, 200), width=5)
    im.save(chemin)


def essai():
    ref = json.load(open(REFERENCE, encoding="utf-8"))
    rates, n = 0, 0
    def dire(ok, nom):
        nonlocal rates, n
        n += 1; rates += not ok
        print(f"  {'ok   ' if ok else 'ÉCHEC'} {nom}")
    with tempfile.TemporaryDirectory() as tmp:
        for nom in ("file", "pince"):
            c = ref[nom]
            duree = float(len(c["parsec"]) - 1)        # une valeur par seconde entière : la capture de synthèse couvre 0 à N s
            png = os.path.join(tmp, nom + ".png")
            dessiner(c["parsec"], duree, png)
            relu = courbe(png, duree)
            ecart = max(abs(a - b) for a, b in zip(relu, c["parsec"]))
            dire(len(relu) == len(c["parsec"]) and ecart <= 2, f"courbe « {nom} » du 16/11 redessinée puis relue : écart maximal {ecart} point(s) (toléré : 2)")
            dire(falaises(relu, duree).keys() == falaises(c["parsec"], duree).keys()
                 and all(abs(falaises(relu, duree)[k][2] - falaises(c["parsec"], duree)[k][2]) <= 4 for k in falaises(relu, duree)),
                 f"mêmes trois falaises sur la courbe relue et sur les points gardés (« {nom} », à 4 points près)")
    f = falaises([100, 90, 80, 70] + [70] * 27, 30.0)
    dire(f["hook"][2] == 30 and f["explication"][2] == 0 and f["fin"][2] == 0, "courbe qui perd 30 points de 0 à 3 s puis tient : hook 30, explication 0, fin 0")
    f = falaises([100] * 28 + [90, 75, 60], 30.0)
    dire(f["hook"][2] == 0 and f["fin"][2] == 40, "courbe plate qui chute sur les 3 dernières secondes : fin 40")
    dire("explication" not in falaises([100, 90, 80, 75, 70, 68, 66, 64, 62, 60, 58, 56, 54], 12.0), "film de 12 s : le segment 10-15 s est omis, pas inventé")
    lignes, court = lire_falaises([100] * 28 + [90, 75, 60], 30.0)
    dire("la fin" in lignes[-1] and "fin 40" in court, "la plus forte chute relative est nommée : la fin")
    r = reference()
    dire(len(r) == len(ref) and all(set(v) <= {"hook", "explication", "fin"} and "hook" in v for v in r.values()), f"les {len(ref)} courbes du 16/11 se relisent, trois segments chacune au plus")
    print(f"courbe de rétention : {n - rates} sur {n} comme attendu")
    return 1 if rates else 0


def main():
    if "--essai" in sys.argv:
        sys.exit(essai())
    if "--reference" in sys.argv:
        d = json.load(open(REFERENCE, encoding="utf-8"))
        for nom, c in d.items():
            print(f"{nom} ({_duree(c):g} s)")
            print("\n".join(lire_falaises(c["parsec"], _duree(c))[0]))
        return
    ap = argparse.ArgumentParser()
    ap.add_argument("capture")
    ap.add_argument("duree", type=float, help="durée de la vidéo en secondes")
    ap.add_argument("--reperes", help="reperes.json du film (clé → seconde de début de chaque phrase)")
    ap.add_argument("--json", help="écrit le résultat dans ce fichier")
    ap.add_argument("--episode", help="écrit la lecture des trois falaises dans mesures/journal_lot.csv (champ « courbe »)")
    a = ap.parse_args()
    parsec = courbe(a.capture, a.duree)
    print("% restant par seconde :", parsec)
    lignes, court = lire_falaises(parsec, a.duree)
    print("trois falaises (points perdus) :")
    print("\n".join(lignes))
    res = {"duree": a.duree, "parsec": parsec, "falaises": {k: {"de": v[0], "a": v[1], "perte": v[2]} for k, v in falaises(parsec, a.duree).items()}}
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
    if a.episode:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import lot
        try:
            lot.noter(a.episode, {"courbe": court})
        except ValueError as ex:
            sys.exit(f"journal du lot : refusé ({ex})")
        print(f"lecture écrite dans mesures/journal_lot.csv ({a.episode})")


if __name__ == "__main__":
    main()
