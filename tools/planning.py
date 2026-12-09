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
Seule une validation écrite par l'utilisateur fait passer à texte_valide ou video_validee.
Depuis la refonte V2 (8/12/2026), le calendrier se lit dans config/publication.json → rythme : un créneau par jour
(max_par_jour) du fuseau « jour », à « heure_defaut ». Un jour qui porte déjà une sortie n'est plus proposé. Les
créneaux A, B, C du palier du 31/10 ont quitté la config. Une sortie à une autre heure reste possible à la main
(publish_at dans statut.json) ; hors de creneau_defaut (R28), elle porte sa raison dans « heure_hors_creneau »
(tools/creneau.py). Ce calendrier propose ; c'est tools/verrou_regles.py --sortie qui refuse la deuxième sortie du jour."""
import argparse, glob, json, os, sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDRE = ["script", "texte_valide", "voix", "rendu", "video_validee", "programme", "publie"]  # hors liste (abandonne, video_refusee) : jamais programmé
cfg = json.load(open(os.path.join(ROOT, "config", "publication.json"), encoding="utf-8"))
AUD, USR = ZoneInfo(cfg["fuseau_audience"]), ZoneInfo(cfg["fuseau_utilisateur"])
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from creneau import dans_creneau  # noqa: E402  (créneau par défaut, écrit une seule fois dans la config)

def statuts():
    for f in sorted(glob.glob(os.path.join(ROOT, "episodes", "*", "statut.json"))):
        yield os.path.basename(os.path.dirname(f)), f, json.load(open(f, encoding="utf-8"))

RYT = cfg["rythme"]
JOUR = ZoneInfo(RYT["jour"])
H0, M0 = map(int, RYT["heure_defaut"].split(":"))
if not dans_creneau(datetime(2026, 1, 15, H0, M0, tzinfo=JOUR), cfg["creneau_defaut"]):
    sys.exit(f"config/publication.json : rythme.heure_defaut ({RYT['heure_defaut']}) tombe hors de creneau_defaut")

def creneaux(depuis):
    """Un créneau par jour du fuseau de la config (rythme.jour), à rythme.heure_defaut, à partir de `depuis` (UTC)."""
    jour = max(depuis.astimezone(JOUR).date(), datetime.fromisoformat(cfg["debut"]).date())
    while True:
        t = datetime(jour.year, jour.month, jour.day, H0, M0, tzinfo=JOUR).astimezone(timezone.utc)
        if t > depuis and dans_creneau(t, cfg["creneau_defaut"]):
            yield "J", t
        jour += timedelta(days=1)

def libres(n, pris, depuis):
    """Les n prochains jours libres : un jour qui porte déjà max_par_jour sortie(s) n'est pas proposé."""
    out = []
    for cid, t in creneaux(depuis):
        jour = t.astimezone(JOUR).date()
        if sum(1 for p in pris if datetime.fromisoformat(p).astimezone(JOUR).date() == jour) < RYT["max_par_jour"]:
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
    print(f"{ep:<28} {s['etape']:<14} {str(s.get('creneau') or '-'):<2} {quand}")   # « creneau » vaut null dans deux statuts : plantait depuis le 19/11

if a.libres:
    print("\nprochains créneaux libres :")
    for cid, t in libres(a.libres, pris, now):
        print(f"  {cid}  {fmt(t)}")
