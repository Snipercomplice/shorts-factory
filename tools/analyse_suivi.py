#!/usr/bin/env python3
"""Calculs du bilan, pour que les chiffres ne viennent jamais d'une estimation de Claude.
Lit production/suivi_shorts.csv (une ligne par short, par plateforme et par relevé J+2 ou J+7).
  python3 tools/analyse_suivi.py                       # YouTube, relevé J+7
  python3 tools/analyse_suivi.py --jour J+2 --plateforme tiktok
  python3 tools/analyse_suivi.py --episode en_ep04_brake   # diagnostic d'un short contre les autres

Sortie : médiane de chaque indicateur, multiple « vues ÷ médiane » de chaque short (outlier si >= 3, en retrait si <= 0,5),
puis la comparaison par groupe (créneau, thème, type d'accroche) quand chaque groupe a au moins 5 shorts.
Un champ vide = non relevé : il n'entre dans aucun calcul."""
import argparse, csv, os, statistics, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDICATEURS = ["vues", "choisi_regarder_pct", "pct_regarde", "abonnes_gagnes", "likes", "commentaires", "partages"]
GROUPES = ["creneau", "theme", "type_accroche"]
MIN_COMPARABLES = 5

def nombre(v):
    v = (v or "").strip().replace(",", ".").replace("%", "")
    return float(v) if v else None

def mediane(lignes, cle):
    vals = [nombre(l[cle]) for l in lignes if nombre(l[cle]) is not None]
    return (statistics.median(vals), len(vals)) if vals else (None, 0)

def f(x):
    return "—" if x is None else (f"{x:.0f}" if abs(x) >= 100 else f"{x:.2f}".rstrip("0").rstrip("."))

ap = argparse.ArgumentParser()
ap.add_argument("--csv", default=os.path.join(ROOT, "production", "suivi_shorts.csv"))
ap.add_argument("--plateforme", default="youtube")
ap.add_argument("--jour", default="J+7")
ap.add_argument("--episode")
a = ap.parse_args()

lignes = [l for l in csv.DictReader(open(a.csv, encoding="utf-8"))
          if l["plateforme"].lower() == a.plateforme and l["jour"] == a.jour]
if not lignes:
    sys.exit(f"Aucune ligne {a.plateforme} {a.jour} dans {a.csv}.")

print(f"{len(lignes)} shorts ({a.plateforme}, relevé {a.jour})")
if len(lignes) < MIN_COMPARABLES:
    print(f"ATTENTION : moins de {MIN_COMPARABLES} shorts comparables, aucune conclusion possible ; constats seulement.")

print("\nMédianes")
med = {}
for k in INDICATEURS:
    med[k], n = mediane(lignes, k)
    print(f"  {k:22} {f(med[k]):>8}  (sur {n})")

print("\nVues ÷ médiane")
for l in sorted(lignes, key=lambda l: -(nombre(l["vues"]) or 0)):
    v = nombre(l["vues"])
    x = v / med["vues"] if v is not None and med["vues"] else None
    tag = "OUTLIER" if x is not None and x >= 3 else ("en retrait" if x is not None and x <= 0.5 else "")
    print(f"  {l['episode']:24} {f(v):>8}  x{f(x):<6} {tag}")

print("\nPar groupe (médiane des vues ; comparé seulement si chaque groupe a au moins 5 shorts)")
for g in GROUPES:
    par = {}
    for l in lignes:
        par.setdefault(l[g] or "?", []).append(l)
    ok = len(par) > 1 and all(len(v) >= MIN_COMPARABLES for v in par.values())
    detail = ", ".join(f"{k}: {f(mediane(v, 'vues')[0])} (n={len(v)})" for k, v in sorted(par.items()))
    print(f"  {g:14} {detail}{'' if ok else '  -> pas assez pour comparer'}")

if a.episode:
    cible = [l for l in lignes if l["episode"] == a.episode]
    if not cible:
        sys.exit(f"\n{a.episode} absent du relevé {a.jour}.")
    autres = [l for l in lignes if l["episode"] != a.episode]
    print(f"\nDiagnostic {a.episode} contre {len(autres)} autres shorts")
    for k in INDICATEURS:
        v = nombre(cible[0][k])
        m, _ = mediane(autres, k)
        ecart = (v - m) / m * 100 if v is not None and m else None
        print(f"  {k:22} {f(v):>8}  médiane autres {f(m):>8}  écart {f(ecart)} %")
