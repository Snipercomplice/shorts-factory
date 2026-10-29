#!/usr/bin/env python3
"""Calendrier de publication : attribue un créneau à chaque épisode validé, sans en sauter ni en doubler.
Lit config/publication.json et episodes/*/statut.json.
  python3 tools/planning.py                 # état de chaque épisode et créneaux déjà pris
  python3 tools/planning.py --assigner      # donne le prochain créneau libre aux épisodes sans publish_at
  python3 tools/planning.py --libres 6      # les 6 prochains créneaux libres

statut.json d'un épisode :
  { "etape": "script" | "texte_valide" | "voix" | "rendu" | "video_validee" | "programme" | "publie",
    "valide_texte": "2026-10-23T08:10Z par h", "valide_video": "...",
    "publish_at": "2026-10-23T16:00:00Z", "creneau": "A", "youtube_id": "..." }
Seule une validation écrite par l'utilisateur fait passer à texte_valide ou video_validee."""
import argparse, glob, json, os, sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDRE = ["script", "texte_valide", "voix", "rendu", "video_validee", "programme", "publie"]  # hors liste (abandonne, video_refusee) : jamais programmé
cfg = json.load(open(os.path.join(ROOT, "config", "publication.json"), encoding="utf-8"))
AUD, USR = ZoneInfo(cfg["fuseau_audience"]), ZoneInfo(cfg["fuseau_utilisateur"])

def statuts():
    for f in sorted(glob.glob(os.path.join(ROOT, "episodes", "*", "statut.json"))):
        yield os.path.basename(os.path.dirname(f)), f, json.load(open(f, encoding="utf-8"))

def creneaux(depuis):
    """Tous les créneaux à partir de `depuis` (UTC), dans l'ordre, en heure de l'audience (heure d'été gérée)."""
    jour = max(depuis.astimezone(AUD).date(), datetime.fromisoformat(cfg["debut"]).date())
    while True:
        for c in cfg["creneaux"][: cfg["shorts_par_jour"]]:
            h, m = map(int, c["heure"].split(":"))
            t = datetime(jour.year, jour.month, jour.day, h, m, tzinfo=AUD).astimezone(timezone.utc)
            if t > depuis:
                yield c["id"], t
        jour += timedelta(days=1)

def libres(n, pris, depuis):
    out = []
    for cid, t in creneaux(depuis):
        if t.isoformat() not in pris:
            out.append((cid, t))
        if len(out) == n:
            return out

fmt = lambda t: f"{t.astimezone(AUD):%a %d/%m %H:%M} ET | {t.astimezone(USR):%H:%M} Paris | {t:%Y-%m-%dT%H:%M:%SZ}"

ap = argparse.ArgumentParser()
ap.add_argument("--assigner", action="store_true")
ap.add_argument("--libres", type=int, default=0)
a = ap.parse_args()

# Marge de 2 h : on ne programme jamais un short qui partirait avant que l'envoi soit fini.
now = datetime.now(timezone.utc) + timedelta(hours=2)
eps = list(statuts())
iso = lambda z: datetime.fromisoformat(z.replace("Z", "+00:00")).isoformat()
pris = {iso(s["publish_at"]) for _, _, s in eps if s.get("publish_at")}

if a.assigner:
    for ep, f, s in eps:
        if s.get("publish_at") or s["etape"] not in ORDRE or ORDRE.index(s["etape"]) < ORDRE.index("texte_valide"):
            continue
        cid, t = libres(1, pris, now)[0]
        s["publish_at"], s["creneau"] = t.strftime("%Y-%m-%dT%H:%M:%SZ"), cid
        pris.add(t.isoformat())
        json.dump(s, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{ep:<28} → créneau {cid}  {fmt(t)}")

for ep, _, s in statuts():
    t = s.get("publish_at")
    quand = fmt(datetime.fromisoformat(t.replace("Z", "+00:00"))) if t else "pas de créneau"
    print(f"{ep:<28} {s['etape']:<14} {s.get('creneau', '-'):<2} {quand}")

if a.libres:
    print("\nprochains créneaux libres :")
    for cid, t in libres(a.libres, pris, now):
        print(f"  {cid}  {fmt(t)}")
