#!/usr/bin/env python3
"""Codage des traits de fabrication AVANT la sortie (méta-audit du 6/12, action 6).

Le codage fait après coup, en connaissant les vues, a fabriqué des règles (« hiver 7 sur 14 », gros plan) qui fondent à
période égale. Seul un codage écrit avant la sortie peut dire si un trait compte. Le pitch code quatre traits ;
tools/verrou_regles.py refuse l'export d'un film sans sa ligne ici. Au 20e Reel codé : `bilan` (test exact de Fisher).

Usage :
  python3 tools/codage_prealable.py ajouter <episode> <dossier_film> --gros-plan o --lumiere n --geste o --mouvement o [--hiver o]
      gros-plan : l'objet en cause en gros plan à 0 s ; lumiere : scène éclairée par l'objet ou sa source ;
      geste : geste ordinaire de tous les jours (et non accident rare) ; mouvement : quelque chose bouge dans 0-3 s ;
      hiver : sujet lié au froid (facultatif, pour retester la saison sans biais).
      Refusé si le Reel a déjà un relevé dans mesures/stats_reels.csv (codage après sortie).
  python3 tools/codage_prealable.py bilan       # par trait : percées avec / sans, p de Fisher (percée = IG ≥ 10 k à H+24 ou FB ≥ 10 k)
Écrit mesures/codage_prealable.csv (à committer avec le pitch).
"""
import argparse, csv, datetime as dt, math, os, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHIER = os.path.join(RACINE, "mesures/codage_prealable.csv")
TRAITS = ["gros_plan", "lumiere", "geste", "mouvement", "hiver"]
CHAMPS = ["date_codage", "episode", "dossier"] + TRAITS


def lignes():
    return list(csv.DictReader(open(FICHIER))) if os.path.exists(FICHIER) else []


def deja_sorti(ep):
    st = os.path.join(RACINE, "mesures/stats_reels.csv")
    return any(r["episode"] == ep and r["vues"] for r in csv.DictReader(open(st)))


def fisher(a, b, c, d):
    """p bilatéral du test exact de Fisher pour [[a, b], [c, d]]."""
    n, r1, c1 = a + b + c + d, a + b, a + c
    def p(x):
        return math.comb(r1, x) * math.comb(n - r1, c1 - x) / math.comb(n, c1)
    p0 = p(a)
    return min(1.0, sum(p(x) for x in range(max(0, c1 - (n - r1)), min(r1, c1) + 1) if p(x) <= p0 + 1e-12))


def bilan():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import double_lecture as dl
    ser, _ = dl.charger()
    codes = [l for l in lignes() if dl.lecture(ser, l["episode"])["verdict"] is not None]
    print(f"{len(codes)} Reels codés avant sortie avec un verdict (bilan prévu au 20e)")
    for t in TRAITS:
        tab = [[0, 0], [0, 0]]
        for l in codes:
            if l.get(t) in ("o", "n"):
                tab[l[t] == "n"][0 if dl.lecture(ser, l["episode"])["verdict"] else 1] += 1
        (a, b), (c, d) = tab
        if a + b + c + d:
            print(f"  {t:<10} avec : {a}/{a+b} percées ; sans : {c}/{c+d} ; p = {fisher(a, b, c, d):.3f}")
    print("  (5 traits testés : un p < 0,01 seulement compte, correction de Bonferroni)")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "bilan":
        return bilan()
    ap = argparse.ArgumentParser(usage=__doc__)
    ap.add_argument("action", choices=["ajouter"]); ap.add_argument("episode"); ap.add_argument("dossier")
    for t in TRAITS:
        ap.add_argument("--" + t.replace("_", "-"), choices=["o", "n"], required=(t != "hiver"))
    a = ap.parse_args()
    if deja_sorti(a.episode):
        sys.exit(f"refusé : {a.episode} a déjà des relevés ; le codage se fait avant la sortie")
    dossier = os.path.basename(a.dossier.rstrip("/"))
    rest = [l for l in lignes() if l["episode"] != a.episode]
    rest.append(dict(date_codage=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), episode=a.episode,
                     dossier=dossier, **{t: getattr(a, t) or "" for t in TRAITS}))
    with open(FICHIER, "w", newline="") as f:
        w = csv.DictWriter(f, CHAMPS); w.writeheader(); w.writerows(rest)
    print(f"codé : {a.episode} ({dossier})")


if __name__ == "__main__":
    main()
