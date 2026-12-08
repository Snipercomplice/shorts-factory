#!/usr/bin/env python3
"""Heure de sortie contre le créneau par défaut (R28) : compte, et dit quelle sortie hors créneau n'a pas sa raison écrite.

  python3 tools/creneau.py                  # bilan de toutes les sorties depuis l'entrée en vigueur du créneau
  python3 tools/creneau.py episodes/<id>    # un épisode, à lancer AVANT de pousser son statut.json
Code de sortie 1 si une sortie hors créneau n'a pas de raison écrite.

Le créneau s'écrit à un seul endroit : config/publication.json → creneau_defaut (fuseau, de, a, depuis, et le nom de
la clé de statut.json qui porte la raison d'une sortie hors créneau : « heure_hors_creneau »). Une sortie plus ancienne
que « depuis » n'est pas jugée. Ce contrôle compte et signale ; il ne retient pas la tournée de publication
(tools/publier_cloud.sh, tools/publier_au_creneau.sh), qui reste inchangée.
"""
import glob, json, os, sys
from datetime import datetime, time
from zoneinfo import ZoneInfo

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def config():
    return json.load(open(os.path.join(RACINE, "config", "publication.json"), encoding="utf-8"))["creneau_defaut"]


def instant(z):
    return datetime.fromisoformat(z.replace("Z", "+00:00"))


def dans_creneau(t, c=None):
    """t : datetime avec fuseau. Vrai si l'heure locale du créneau tombe entre « de » et « a », bornes comprises."""
    c = c or config()
    h = t.astimezone(ZoneInfo(c["fuseau"])).time().replace(second=0, microsecond=0)
    return time.fromisoformat(c["de"]) <= h <= time.fromisoformat(c["a"])


def juger(statut, c=None):
    """→ (verdict, détail). Verdicts : « sans heure », « avant la règle », « dans le créneau »,
    « hors créneau, raison écrite », « hors créneau, sans raison »."""
    c = c or config()
    if not statut.get("publish_at"):
        return "sans heure", ""
    t = instant(statut["publish_at"])
    local = f"{t.astimezone(ZoneInfo(c['fuseau'])):%d/%m %H:%M}"
    if t < instant(c["depuis"]):
        return "avant la règle", local
    if dans_creneau(t, c):
        return "dans le créneau", local
    raison = str(statut.get(c["raison_hors_creneau"], "")).strip()
    return ("hors créneau, raison écrite", f"{local} : {raison}") if raison else ("hors créneau, sans raison", local)


def bilan(dossiers=None):
    c = config()
    lignes = []
    for f in sorted(glob.glob(os.path.join(RACINE, "episodes", "*", "statut.json"))):
        ep = os.path.basename(os.path.dirname(f))
        if dossiers and ep not in dossiers:
            continue
        v, d = juger(json.load(open(f, encoding="utf-8")), c)
        if dossiers or v not in ("sans heure", "avant la règle"):
            lignes.append((ep, v, d))
    return lignes


if __name__ == "__main__":
    c = config()
    dossiers = {os.path.basename(a.rstrip("/")) for a in sys.argv[1:]} or None
    lignes = bilan(dossiers)
    print(f"Créneau par défaut : {c['de']}-{c['a']} {c['fuseau']}, jugé depuis {c['depuis']} (config/publication.json)")
    for ep, v, d in lignes:
        print(f"  {ep:<28} {v:<28} {d}")
    compte = {}
    for _, v, _ in lignes:
        compte[v] = compte.get(v, 0) + 1
    print(" ; ".join(f"{n} {v}" for v, n in sorted(compte.items())) or "aucune sortie à juger")
    fautes = [ep for ep, v, _ in lignes if v == "hors créneau, sans raison"]
    if fautes:
        print(f"MANQUE : écrire « {c['raison_hors_creneau']} » (la raison) dans statut.json de : {', '.join(fautes)}")
        sys.exit(1)
