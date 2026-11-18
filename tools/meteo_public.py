#!/usr/bin/env python3
"""Météo du public : pour un sujet qui dépend d'une condition, quels jours elle est vraie chez nos spectateurs.

Usage :
  python3 tools/meteo_public.py                      # tableau des 7 prochains jours, toutes conditions
  python3 tools/meteo_public.py --condition froid    # jours où le froid touche assez du public (code 0 si aujourd'hui l'est)
  python3 tools/meteo_public.py --villes autre.txt   # autre liste de villes (défaut config/villes_public.txt)

Conditions (seuils sur la prévision officielle, par ville) :
  froid   minimale ≤ 0 °C (32 °F)          neige   « Snow » prévu, probabilité ≥ 40 %
  pluie   pluie ou averses, probabilité ≥ 50 %   chaleur  maximale ≥ 32 °C (90 °F)
Un jour est « favorable » quand la condition touche au moins 40 % du public américain (somme des poids des villes
concernées) ; les États-Unis = un tiers de nos spectateurs (sonde Meta du 18/11).

Règle (h 18/11 02:31, « pas que se baser sur la météo, quand cela s'y prête ») : la météo ne choisit jamais un sujet.
Elle dit seulement QUAND sortir un sujet déjà accepté dont le pitch porte une condition (gabarit, editorial/recette.md
§ 5). Un sujet sans condition sort quand il est prêt.

Source : api.weather.gov (NOAA / National Weather Service), domaine public, gratuit, usage commercial permis, sans clé ;
États-Unis seulement. Open-Meteo écarté : API gratuite réservée à l'usage non commercial.
Doc : recherche/2026-11-18_donnees_inexploitees.md (piste 1).
"""
import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path

D = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "weather-check (generic client)", "Accept": "application/geo+json"}
SEUIL_PUBLIC = 40.0
CONDITIONS = ("froid", "neige", "pluie", "chaleur")


def get(url):
    for essai in range(3):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except (urllib.error.URLError, TimeoutError):
            time.sleep(2 * (essai + 1))
    return None


def villes(chemin):
    out = []
    for l in open(chemin, encoding="utf-8"):
        l = l.strip()
        if not l or l.startswith("#"):
            continue
        nom, lat, lon, poids = [x.strip() for x in l.split(";")]
        out.append((nom, float(lat), float(lon), float(poids)))
    return out


def prevision(lat, lon):
    """{date: {min_f, max_f, textes, pop}} sur 7 jours, à partir des demi-journées de la prévision NWS."""
    p = get(f"https://api.weather.gov/points/{lat:.4f},{lon:.4f}")
    if not p:
        return None
    f = get(p["properties"]["forecast"])
    if not f:
        return None
    jours = defaultdict(lambda: {"min_f": None, "max_f": None, "textes": [], "pop": 0})
    for per in f["properties"]["periods"]:
        # la nuit commence le soir du jour J : on la rattache au matin J+1 (le gel tombe au petit matin)
        date = per["startTime"][:10]
        if not per["isDaytime"] and int(per["startTime"][11:13]) >= 12:
            from datetime import date as d_, timedelta
            date = (d_.fromisoformat(date) + timedelta(days=1)).isoformat()
        j = jours[date]
        t = per["temperature"]
        if per["isDaytime"]:
            j["max_f"] = t if j["max_f"] is None else max(j["max_f"], t)
        else:
            j["min_f"] = t if j["min_f"] is None else min(j["min_f"], t)
        j["textes"].append(per["shortForecast"])
        j["pop"] = max(j["pop"], (per.get("probabilityOfPrecipitation") or {}).get("value") or 0)
    return dict(jours)


def conditions(j):
    txt = " ".join(j["textes"]).lower()
    return {
        "froid": j["min_f"] is not None and j["min_f"] <= 32,
        "neige": "snow" in txt and j["pop"] >= 40,
        "pluie": ("rain" in txt or "showers" in txt) and j["pop"] >= 50,
        "chaleur": j["max_f"] is not None and j["max_f"] >= 90,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--villes", default=str(D / "config" / "villes_public.txt"))
    ap.add_argument("--condition", choices=CONDITIONS)
    a = ap.parse_args()
    vs = villes(a.villes)
    total = sum(v[3] for v in vs)
    part = defaultdict(lambda: defaultdict(float))       # date → condition → % du public
    qui = defaultdict(lambda: defaultdict(list))
    manque, toutes = [], set()
    for nom, lat, lon, poids in vs:
        p = prevision(lat, lon)
        if not p:
            manque.append(nom)
            continue
        toutes |= set(p)
        for date, j in p.items():
            for c, vrai in conditions(j).items():
                if vrai:
                    part[date][c] += 100 * poids / total
                    qui[date][c].append(nom)
    if manque:
        print("sans prévision :", ", ".join(manque))
    dates = sorted(toutes)
    if not dates:
        print("aucune prévision lue")
        return 2
    cs = [a.condition] if a.condition else list(CONDITIONS)
    print("date        " + "  ".join(f"{c:>8}" for c in cs) + "   (% du public touché ; * = favorable, seuil 40 %)")
    for d in dates:
        print(f"{d}  " + "  ".join(f"{part[d][c]:>7.0f}{'*' if part[d][c] >= SEUIL_PUBLIC else ' '}" for c in cs))
    if a.condition:
        fav = [d for d in dates if part[d][a.condition] >= SEUIL_PUBLIC]
        print(f"\n{a.condition} : jours favorables = {', '.join(fav) or 'aucun dans les 7 jours'}")
        for d in fav[:3]:
            print(f"   {d} : {', '.join(qui[d][a.condition])}")
        return 0 if fav and fav[0] == dates[0] else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
