#!/usr/bin/env python3
"""Abonnés Instagram gagnés pour 1 000 vues : mesure de l'essai série (h 22/11 01:22 Bruxelles « Vas-y on peut ! »).
  python3 tools/conversion_abonnes.py            # tableau par Reel + comparaison série / 8 Reels d'avant
  python3 tools/conversion_abonnes.py --jours    # aussi le taux du compte entier, jour par jour (heure de Bruxelles)

Sources : mesures/abonnes.csv (abonnés du compte, chaque heure) et mesures/stats_reels.csv (vues de chaque Reel).
Attribution (estimation) : les abonnés gagnés un jour sont répartis entre les Reels au prorata des vues que chacun a
gagnées ce jour-là. C'est une estimation : un abonné peut venir d'un ancien Reel ou du profil. Si l'API donne les
abonnés par Reel (mesures/abonnements_ig.csv, colonne follows, relevé par tools/stats_reels.py), la colonne « réels »
les affiche et c'est elle qui compte.
Reels de la série : ceux dont episodes/<id>/publication.json a un bloc "serie" (posé par tools/repere_serie.mjs).
Verdict de l'essai (editorial/recette.md) : 8 Reels de la série contre les 8 Reels publiés juste avant ; confirmé si
le taux est au moins doublé à vues comparables, réfuté s'il ne monte pas."""
import csv, json, os, sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BXL = timezone(timedelta(hours=1))   # heure d'hiver ; l'écart d'une heure en été ne change pas la journée de façon utile

def t(s):
    return datetime.fromisoformat(s).astimezone(BXL)

def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

def main():
    ab = {}
    for r in csv.DictReader(open(os.path.join(ROOT, "mesures", "abonnes.csv"), encoding="utf-8")):
        if r["plateforme"] == "instagram" and num(r["abonnes"]):
            ab[t(r["releve"]).date()] = num(r["abonnes"])       # dernier relevé du jour
    vues = defaultdict(dict)   # épisode -> jour -> vues cumulées (dernier relevé du jour)
    for r in csv.DictReader(open(os.path.join(ROOT, "mesures", "stats_reels.csv"), encoding="utf-8")):
        if r["plateforme"] == "instagram" and not r["erreur"] and num(r["vues"]) is not None:
            vues[r["episode"]][t(r["releve"]).date()] = num(r["vues"])
    jours = sorted(ab)
    gain_ep = defaultdict(dict)   # épisode -> jour -> vues gagnées ce jour
    for ep, d in vues.items():
        prec = 0
        for j in sorted(d):
            gain_ep[ep][j] = max(d[j] - prec, 0)
            prec = d[j]
    est = defaultdict(float)
    lignes_j = []
    for a, b in zip(jours, jours[1:]):
        dab = ab[b] - ab[a]
        tot = sum(g.get(b, 0) for g in gain_ep.values())
        lignes_j.append((b, dab, tot))
        if tot > 0:
            for ep, g in gain_ep.items():
                est[ep] += dab * g.get(b, 0) / tot
    reels = {}
    p = os.path.join(ROOT, "mesures", "abonnements_ig.csv")
    if os.path.exists(p):
        for r in csv.DictReader(open(p, encoding="utf-8")):
            if num(r.get("follows")) is not None:
                reels[r["episode"]] = num(r["follows"])
    def serie(ep):
        f = os.path.join(ROOT, "episodes", ep, "publication.json")
        try:
            return json.load(open(f, encoding="utf-8")).get("serie")
        except (OSError, ValueError):
            return None
    def sortie(ep):
        return min(vues[ep])
    eps = sorted(vues, key=lambda e: (sortie(e), e))
    print(f"{'épisode':28} {'sortie':10} {'vues':>8} {'abo. estimés':>12} {'‰ ×1000':>8} {'réels':>6}  série")
    for ep in eps[-24:]:
        v = max(vues[ep].values())
        s = serie(ep)
        taux = 1000 * est[ep] / v if v else 0
        print(f"{ep:28} {sortie(ep).isoformat():10} {v:8.0f} {est[ep]:12.1f} {taux:8.2f} {reels.get(ep, ''):>6}  "
              f"{'#' + str(s.get('n')) if s else ''}")
    def taux_groupe(g):
        v = sum(max(vues[e].values()) for e in g)
        a = sum(reels.get(e, est[e]) for e in g)
        return (1000 * a / v if v else 0), v, a
    ser = [e for e in eps if serie(e)]
    if ser:
        avant = [e for e in eps if not serie(e) and sortie(e) < sortie(ser[0])][-8:]
        ts, vs, as_ = taux_groupe(ser[:8]); ta, va, aa = taux_groupe(avant)
        print(f"\nsérie ({len(ser[:8])}/8 Reels) : {ts:.2f} abonnés / 1 000 vues ({as_:.0f} pour {vs:.0f} vues)")
        print(f"8 Reels d'avant : {ta:.2f} abonnés / 1 000 vues ({aa:.0f} pour {va:.0f} vues)")
        if len(ser) >= 8:
            print("verdict :", "CONFIRMÉ (au moins doublé)" if ts >= 2 * ta else "RÉFUTÉ (pas de hausse)" if ts <= ta
                  else "entre les deux (hausse < ×2)")
    else:
        avant = eps[-8:]
        ta, va, aa = taux_groupe(avant)
        print(f"\npoint de départ, 8 derniers Reels : {ta:.2f} abonnés / 1 000 vues ({aa:.0f} pour {va:.0f} vues) ; "
              "aucun Reel de la série encore")
    if "--jours" in sys.argv:
        print("\njour        abonnés  vues gagnées  ‰ ×1000")
        for j, d, v in lignes_j[-21:]:
            print(f"{j}  {d:+7.0f}  {v:12.0f}  {1000 * d / v if v else 0:7.2f}")

if __name__ == "__main__":
    main()
