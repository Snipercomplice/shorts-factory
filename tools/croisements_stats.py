#!/usr/bin/env python3
"""Croisements des relevés jamais faits ailleurs (fil « Trouver les données qu'on n'exploite pas encore », 18/11).

Usage :
  python3 tools/croisements_stats.py            # les trois tableaux
  python3 tools/croisements_stats.py audition   # 1re mesure Instagram à ≤ 2 h : vues, portée, partages, balayage 3 s
  python3 tools/croisements_stats.py abonnes    # abonnés Instagram gagnés par tranche de 4 h et pour 1 000 vues
  python3 tools/croisements_stats.py froid      # Reels Canvas du 14 au 16/11 (premier gel aux États-Unis) : froid contre autres

Lit seulement mesures/stats_reels.csv, mesures/accroche_ig.csv, mesures/abonnes.csv et episodes/*/statut.json.
Aucun appel réseau, aucun jeton. Le classement « froid » est fait à la main (liste FROID ci-dessous), après coup,
non aveugle : c'est une piste à tester, pas une preuve. Doc : recherche/2026-11-18_donnees_inexploitees.md.
"""
import csv
import datetime as dt
import glob
import json
import re
import sys
from collections import defaultdict
from math import comb
from pathlib import Path

D = Path(__file__).resolve().parent.parent
M = D / "mesures"

# Sujets qui n'existent que par temps froid (batterie, givre, chauffer, sel, électricité statique de l'air sec).
FROID = {"en_ep41_deadfob", "en_ep44_jumpstart", "en_ep45_frozendoor", "en_ep46_garagewarmup", "en_ep49_hotwater",
         "en_ep52_stucksnow", "en_ep54_frozenwipers", "en_ep55_pumpstatic", "en_ep57_winterwash", "en_ep58_roofsnow"}
FENETRE = (dt.datetime(2026, 11, 14, tzinfo=dt.timezone.utc), dt.datetime(2026, 11, 17, 6, tzinfo=dt.timezone.utc))
SEUIL = 7000


def iso(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def ig_rows():
    return [r for r in csv.DictReader(open(M / "stats_reels.csv"))
            if r["plateforme"] == "instagram" and not r["erreur"] and r["vues"]]


def par_episode(rows):
    by = defaultdict(list)
    for r in rows:
        by[r["episode"]].append(r)
    for L in by.values():
        L.sort(key=lambda r: float(r["heures"]))
    return by


def publies():
    out = {}
    for f in glob.glob(str(D / "episodes/*/statut.json")):
        try:
            s = json.load(open(f))
        except Exception:
            continue
        m = re.search(r"publié (\S+)", str((s.get("plateformes") or {}).get("instagram", "")))
        if m:
            out[Path(f).parent.name] = iso(m.group(1))
    return out


def fisher(a, b, c, d):
    n, r1, c1 = a + b + c + d, a + b, a + c
    P = lambda k: comb(r1, k) * comb(n - r1, c1 - k) / comb(n, c1)
    p0 = P(a)
    return sum(P(k) for k in range(0, min(r1, c1) + 1) if P(k) <= p0 + 1e-12)


def audition():
    by = par_episode(ig_rows())
    sk = defaultdict(list)
    for r in csv.DictReader(open(M / "accroche_ig.csv")):
        sk[r["episode"]].append((float(r["heures"]), float(r["valeur"])))
    lignes = []
    for e, L in by.items():
        f = [r for r in L if float(r["heures"]) <= 2.0 and r["portee"] and float(r["portee"]) >= 300]
        if not f:
            continue
        r = f[0]
        s = sorted(x for x in sk.get(e, []) if x[0] <= 2.0)
        lignes.append((float(L[-1]["vues"]), e, float(r["heures"]), int(float(r["vues"])), int(float(r["portee"])),
                       int(float(r["partages"] or 0)), s[0][1] if s else None))
    lignes.sort(reverse=True)
    print("Épisode               vues finales | 1re mesure ≤ 2 h : âge, vues, portée, partages, balayage 3 s")
    for v, e, h, vu, p, pa, b in lignes:
        print(f"{e[:21]:21} {int(v):>8} | {h:4.1f} h {vu:>6} {p:>6} {pa:>4}  {b if b is not None else '—'}")
    avec = [x for x in lignes if x[6] is not None]
    bas = [x for x in avec if x[6] < 27]
    haut = [x for x in avec if x[6] >= 27]
    print(f"\nBalayage précoce < 27 % : {sum(x[0] > 10000 for x in bas)}/{len(bas)} > 10 k ; "
          f"≥ 27 % : {sum(x[0] > 10000 for x in haut)}/{len(haut)} > 10 k")


def abonnes():
    ab = sorted((iso(r["releve"]), int(r["abonnes"])) for r in csv.DictReader(open(M / "abonnes.csv"))
                if r["plateforme"] == "instagram" and r["abonnes"])
    rows = ig_rows()
    byt = defaultdict(dict)
    for r in rows:
        byt[r["releve"]][r["episode"]] = float(r["vues"])
    cur, serie = {}, []
    for t in sorted(byt):
        cur.update(byt[t])
        serie.append((iso(t), dict(cur)))

    def etat(t):
        s = [x for x in serie if x[0] <= t]
        return s[-1][1] if s else {}

    print("Fin de tranche   abonnés  +    vues gagnées  Reel dominant          abonnés / 1 000 vues")
    dernier = None
    for t, n in ab:
        if t < dt.datetime(2026, 11, 14, tzinfo=dt.timezone.utc):
            continue
        if dernier and (t - dernier[0]).total_seconds() < 4 * 3600:
            continue
        if dernier:
            s0, s1 = etat(dernier[0]), etat(t)
            d = {e: s1[e] - s0.get(e, 0) for e in s1}
            tot = sum(d.values())
            top = max(d, key=d.get) if d else "—"
            ratio = 1000 * (n - dernier[1]) / tot if tot else 0
            print(f"{t:%d/%m %H:%M}Z  {n:>7} {n - dernier[1]:>3} {int(tot):>12}  {top[:22]:22} {ratio:.2f}")
        dernier = (t, n)


def froid():
    by = par_episode(ig_rows())
    pub = publies()
    g = {"froid": [], "autre": []}
    for e, t in sorted(pub.items(), key=lambda x: x[1]):
        if not (FENETRE[0] <= t < FENETRE[1]) or e not in by or float(by[e][-1]["heures"]) < 20:
            continue
        g["froid" if e in FROID else "autre"].append((e, int(float(by[e][-1]["vues"]))))
    for k, L in g.items():
        print(f"{k} : {sum(v > SEUIL for _, v in L)}/{len(L)} > {SEUIL}")
        for e, v in L:
            print(f"   {e:24} {v:>8}")
    a = sum(v > SEUIL for _, v in g["froid"])
    c = sum(v > SEUIL for _, v in g["autre"])
    print(f"Fisher bilatéral : p = {fisher(a, len(g['froid']) - a, c, len(g['autre']) - c):.3f} "
          "(classement fait après coup, non aveugle)")


if __name__ == "__main__":
    quoi = sys.argv[1:] or ["audition", "abonnes", "froid"]
    for q in quoi:
        print(f"\n=== {q} ===")
        {"audition": audition, "abonnes": abonnes, "froid": froid}[q]()
