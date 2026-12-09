#!/usr/bin/env python3
"""Étiquettes de chaque épisode publié, calculées par le code (0 token, 0 appel d'API), pour lire les stats PAR
CARACTÉRISTIQUE et non par vidéo (regard extérieur 2/11 : « découvrir quelles caractéristiques rendent une vidéo
performante »).
  python3 tools/etiquettes.py            # réécrit mesures/etiquettes.csv (une ligne par épisode publié) et l'affiche
  python3 tools/etiquettes.py --test     # vérifie les étiquettes sur des cas connus (code 1 si une attente échoue)

Colonnes : episode, publish_at, creneau (A/B/C en heure de New York, ou H = hors créneau), type (sujets/file_sujets.json
ou « ? »), accroche (A = règle A du §2 quater, S = scène sans perte ; `accroche_variante` de script.json si l'essai
tirée au sort l'a posée, sinon le verdict de tools/accroche.py sur la 1re phrase), mascotte (oui/non : scène
`personnage` ou médaillon `perso` dans decoupage.json), fin (explicite/implicite, script.json), essai (script.json).
Aucune étiquette n'attribue un abonné à un Reel : les abonnés sont relevés par compte (mesures/abonnes.csv)."""
import csv, glob, json, os, sys
from datetime import datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import accroche

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(ROOT, "mesures", "etiquettes.csv")
COLS = ["episode", "publish_at", "creneau", "type", "accroche", "mascotte", "fin", "essai"]
NY = ZoneInfo("America/New_York")


def _creneaux():
    """Créneaux A, B, C du palier du 31/10 (heure de New York). Ils ont quitté config/publication.json à la refonte V2
    (8/12/2026, une sortie par jour : config → rythme) ; ils restent ici comme étiquette d'histoire, pour comparer les
    épisodes sortis sous ce calendrier. Rien ne s'en sert pour programmer."""
    return [("A", "07:00"), ("B", "12:00"), ("C", "17:00")]


def creneau(publish_at):
    """Créneau le plus proche (± 90 min) en heure de New York, sinon H."""
    t = datetime.fromisoformat(publish_at.replace("Z", "+00:00")).astimezone(NY)
    minutes = t.hour * 60 + t.minute
    best = None
    for cid, hh in _creneaux():
        h, m = map(int, hh.split(":"))
        d = abs(minutes - (h * 60 + m))
        if d <= 90 and (best is None or d < best[1]):
            best = (cid, d)
    return best[0] if best else "H"


def types_sujets():
    p = os.path.join(ROOT, "sujets", "file_sujets.json")
    try:
        d = json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    out = dict(d.get("faits") or {})          # épisodes publiés avant la file (type ajouté par sujets.py --fait)
    for c in d.get("candidats", []):
        out[c["id"]] = c.get("type", "?")
        if c.get("episode"):
            out[c["episode"]] = c.get("type", "?")
    return out


def _mascotte(ep):
    p = os.path.join(ep, "decoupage.json")
    if not os.path.exists(p):
        return "non"                          # épisodes d'avant la chaîne fixe (30/10) : aucun personnage n'existait
    try:
        d = json.load(open(p, encoding="utf-8"))
    except ValueError:
        return "?"
    for pl in d.get("plans", []):
        if pl.get("scene") == "personnage" or pl.get("perso"):
            return "oui"
    return "non"


def _fin(s, publish_at):
    """explicite (« Send this to someone… »), implicite, ou ancienne (avant le test A/B du 31/10 : question-titre suivante)."""
    if s.get("fin") in ("explicite", "implicite"):
        return s["fin"]
    if publish_at and publish_at < "2026-10-31":
        return "ancienne"
    if not s.get("lines"):
        return "?"
    last = s["lines"][-1]["text"].lower()
    return "explicite" if "send this" in last or "send it" in last else "implicite"


def etiquette(ep):
    eid = os.path.basename(ep.rstrip("/"))
    s = json.load(open(os.path.join(ep, "script.json"), encoding="utf-8"))
    st = json.load(open(os.path.join(ep, "statut.json"), encoding="utf-8"))
    types = types_sujets()
    typ = types.get(s.get("sujet_file") or "", types.get(eid, "?"))
    var = s.get("accroche_variante")
    if var not in ("A", "S") and not s.get("lines"):
        var = "?"  # Reel muet ou sans texte parlé : pas d'accroche à classer
    elif var not in ("A", "S"):
        v = accroche.verdict(accroche.premiere_phrase(s["lines"][0]["text"]))
        var = "S" if any(n == "ALERTE" for n, _ in v) else "A"
    return {"episode": eid, "publish_at": st.get("publish_at", ""), "creneau": creneau(st["publish_at"]) if st.get("publish_at") else "",
            "type": typ, "accroche": var, "mascotte": _mascotte(ep), "fin": _fin(s, st.get("publish_at", "")), "essai": s.get("essai", "")}


def tout():
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, "episodes", "*", "statut.json"))):
        ep = os.path.dirname(f)
        try:
            st = json.load(open(f, encoding="utf-8"))
        except ValueError:
            continue
        if not st.get("publish_at") or not os.path.exists(os.path.join(ep, "script.json")):
            continue
        try:
            rows.append(etiquette(ep))
        except (OSError, ValueError, KeyError) as e:
            print(f"  (étiquettes : {os.path.basename(ep)} ignoré : {e})", file=sys.stderr)
    return rows


def lire():
    """{episode: étiquettes} depuis le CSV (pour l'analyste)."""
    if not os.path.exists(CSV):
        return {}
    return {r["episode"]: r for r in csv.DictReader(open(CSV, encoding="utf-8"))}


def test():
    fails = 0
    def expect(name, ok):
        nonlocal fails
        print(f"  {'ok ' if ok else 'ÉCHEC'} {name}")
        fails += 0 if ok else 1
    expect("créneau A = 07:00 NY (12:00Z en novembre)", creneau("2026-11-02T12:00:00Z") == "A")
    expect("créneau C = 17:00 NY (22:00Z)", creneau("2026-11-02T22:00:00Z") == "C")
    expect("19:58Z = H (entre B et C, > 90 min)", creneau("2026-11-02T19:58:00Z") == "H")
    e24 = os.path.join(ROOT, "episodes", "en_ep24_oil3000")
    if os.path.exists(os.path.join(e24, "script.json")):
        e = etiquette(e24)
        expect("ép. 24 : accroche S (description sans perte)", e["accroche"] == "S")
        expect("ép. 24 : mascotte oui", e["mascotte"] == "oui")
        expect("ép. 24 : type mythe_argent", e["type"] == "mythe_argent")
    e16 = os.path.join(ROOT, "episodes", "en_ep16_morningfuel")
    if os.path.exists(os.path.join(e16, "decoupage.json")):
        expect("ép. 16 : mascotte non", _mascotte(e16) == "non")
    print(f"{fails} échec(s)" if fails else "tous les tests passent")
    return fails


def main():
    if "--test" in sys.argv:
        sys.exit(1 if test() else 0)
    rows = tout()
    os.makedirs(os.path.dirname(CSV), exist_ok=True)
    with open(CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(rows)
    for r in rows:
        print(f"{r['episode']:24} {r['creneau']} {r['type']:14} accroche {r['accroche']} mascotte {r['mascotte']:3} fin {r['fin']:9} {r['essai']}")
    print(f"→ {CSV} ({len(rows)} épisodes)")


if __name__ == "__main__":
    main()
