#!/usr/bin/env python3
"""Chaque nombre dit ou montré a sa source primaire (vidéo longue, chaîne FR ; checkpoints 1.2, 1.3, 5.6).
  python3 tools/lint_sources.py episodes_fr/<id>            # code 1 s'il y a une ALERTE

Lit `script.json` (format long), `sources.md` et, s'il existe, `decoupage/*.json` (ce qui s'affiche à l'écran).
Format de `sources.md` (gabarit : episodes_fr/_gabarit/sources.md), un tableau Markdown :
  | id | chapitre | chiffre | type | nature | source | lien | consulté | citation exacte |
  | S1 | c1 | 4000 | exact | officiel | Santé publique France, « Monoxyde de carbone » | https://… | 2026-11-01 | « … » |
- `chiffre` : la valeur telle qu'elle est dite (4000, 75 %, 2,5) ; `-` pour une source sans chiffre (mécanisme) ;
- `type` : `exact` (il faut deux sources primaires concordantes : deux lignes, même chiffre, deux sites différents)
  ou `ordre` (ordre de grandeur : une seule source suffit, mais le texte doit le dire en approximation :
  « environ », « près de », « plus de », « une centaine »…) ;
- `nature` : officiel | fabricant | norme | etude (la presse et les blogs ne sont pas des sources primaires) ;
- `consulté` : date AAAA-MM-JJ ; `citation exacte` : le passage de la source, entre guillemets.
Contrôles :
  1.2 chaque chapitre a au moins une source ; chaque ligne a lien https, date, citation et nature primaire ;
  1.3 chaque nombre dit (hors `nombres_libres` du script) est dans sources.md ; `exact` = 2 sources sur 2 sites ;
      `ordre` = approximation dite dans la phrase ;
  5.6 chaque nombre affiché dans decoupage/*.json est un nombre sourcé (et dit : sinon ATTENTION)."""
import glob
import json
import os
import re
import sys
from urllib.parse import urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import long_lib as L
import nombres_fr as N

NATURES = {"officiel", "fabricant", "norme", "etude", "étude"}
APPROX_RE = re.compile(r"\b(environ|près de|pres de|plus de|moins de|autour de|quelque|presque|à peu près|"
                       r"au moins|jusqu'à|jusqu’à|une? (?:dizaine|centaine|vingtaine|trentaine|cinquantaine|"
                       r"millier)|des (?:dizaines|centaines|milliers)|plusieurs)\b", re.I)


def parse_sources(path):
    rows, head = [], None
    for line in open(path, encoding="utf-8"):
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        if head is None:
            head = [c.lower() for c in cells]
            continue
        rows.append(dict(zip(head, cells)))
    return rows


def valeur(cell):
    """« 4000 », « 4 000 », « 75 % », « 2,5 » → (valeur, pourcent) ; None si « - »."""
    c = cell.replace(" ", " ").replace("\xa0", " ").strip()
    if c in ("", "-", "—"):
        return None
    pc = c.endswith("%")
    c = c.rstrip("%").strip().replace(" ", "")
    try:
        v = float(c.replace(",", "."))
    except ValueError:
        return "?"
    return (int(v) if v.is_integer() else v, pc)


def shown_numbers(obj, path=""):
    """Nombres écrits en chiffres dans les textes du découpage (ce qui s'affiche)."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ("at", "out", "from", "to_at", "x", "y", "s", "r", "dur", "gain", "size", "id", "scene", "phrase", "fil", "note", "verbe"):
                continue
            yield from shown_numbers(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from shown_numbers(v, f"{path}[{i}]")
    elif isinstance(obj, str) and re.search(r"\d", obj) and not re.fullmatch(r"[\w-]+:[\w'-]*[+-]?[\d.]*", obj):
        for n in N.trouver(obj):
            if n["chiffres"]:
                yield n["valeur"], obj, path


def main(ep_dir):
    s = L.load(ep_dir)
    ph = L.phrases(s)
    alerts, warns = [], []

    def say(level, num, msg):
        print(f"  {level:<9} {num:<4} {msg}")
        (alerts if level == "ALERTE" else warns).append(msg)

    sp = os.path.join(ep_dir, "sources.md")
    if not os.path.exists(sp):
        say("ALERTE", "1.2", "sources.md absent (gabarit : episodes_fr/_gabarit/sources.md)")
        print(f"{len(alerts)} ALERTE")
        return 1
    rows = parse_sources(sp)
    need = ["id", "chapitre", "chiffre", "type", "nature", "source", "lien", "consulté", "citation exacte"]
    if rows and any(k not in rows[0] for k in need):
        say("ALERTE", "1.2", f"colonnes de sources.md : il faut {', '.join(need)}")
        print(f"{len(alerts)} ALERTE")
        return 1
    print(f"\n{s.get('id', '')} : {len(rows)} source(s)")
    # ---- 1.2 forme de chaque ligne
    for r in rows:
        rid = r.get("id", "?")
        if not r["lien"].startswith("https://"):
            say("ALERTE", "1.2", f"{rid} : lien absent ou non https")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", r["consulté"]):
            say("ALERTE", "1.2", f"{rid} : date de consultation « {r['consulté']} » (AAAA-MM-JJ)")
        if len(r["citation exacte"].strip("«» \"")) < 10:
            say("ALERTE", "1.2", f"{rid} : citation exacte absente (le passage de la source qui donne le chiffre)")
        if r["nature"].lower() not in NATURES:
            say("ALERTE", "1.2", f"{rid} : nature « {r['nature']} » (officiel, fabricant, norme ou etude : pas de presse ni de blog)")
        if r["type"] not in ("exact", "ordre") and valeur(r["chiffre"]) is not None:
            say("ALERTE", "1.3", f"{rid} : type « {r['type']} » (exact ou ordre)")
        if valeur(r["chiffre"]) == "?":
            say("ALERTE", "1.3", f"{rid} : chiffre illisible « {r['chiffre']} »")
    for ch in s["chapitres"]:
        if not any(r["chapitre"] == ch["id"] for r in rows):
            say("ALERTE", "1.2", f"{ch['id']} : aucune source primaire pour ce chapitre")
    # ---- 1.3 nombres dits
    by_val = {}
    for r in rows:
        v = valeur(r["chiffre"])
        if v and v != "?":
            by_val.setdefault(v[0], []).append(r)
    libres = {k.lower() for k in s.get("nombres_libres", {})}
    said = set()
    for p in ph:
        for nb in N.trouver(p["dit"]):
            if nb["texte"].lower() in libres:
                continue
            v = nb["valeur"]
            said.add(v)
            rs = by_val.get(v, [])
            if not rs:
                say("ALERTE", "1.3", f"{p['key']} : « {nb['texte']} » ({v}) n'est pas dans sources.md")
                continue
            approx_said = nb["approx"] or bool(APPROX_RE.search(p["dit"][max(0, nb["debut"] - 25):nb["fin"] + 12]))
            exact = [r for r in rs if r["type"] == "exact"]
            sites = {urlparse(r["lien"]).netloc.removeprefix("www.") for r in exact}
            if len(sites) >= 2:
                continue
            if any(r["type"] == "ordre" for r in rs) or exact:
                if approx_said:
                    continue
                say("ALERTE", "1.3", f"{p['key']} : « {nb['texte']} » n'a qu'{len(sites) or 1} source : deux sources primaires concordantes "
                    "(deux sites), ou le dire en ordre de grandeur (« environ », « près de », « une centaine »)")
    # ---- 5.6 nombres montrés
    for f in sorted(glob.glob(os.path.join(ep_dir, "decoupage", "*.json"))) + glob.glob(os.path.join(ep_dir, "decoupage.json")):
        for v, txt, path in shown_numbers(json.load(open(f, encoding="utf-8"))):
            if v not in by_val:
                say("ALERTE", "5.6", f"{os.path.basename(f)}{path} : « {txt} » affiche {v}, absent de sources.md")
            elif v not in said:
                say("ATTENTION", "5.6", f"{os.path.basename(f)}{path} : « {txt} » affiche {v}, que la voix ne dit pas")
    n = len(alerts)
    print(f"{n} ALERTE, {len(warns)} ATTENTION" + (" : chaque chiffre a sa source" if not n else ""))
    return 1 if n else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
