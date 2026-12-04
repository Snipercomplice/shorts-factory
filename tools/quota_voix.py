#!/usr/bin/env python3
"""Prises de voix Gemini du jour, par modèle, et part laissée à l'usine (h, 4/12/2026 : pas de voix payante).

Usage :
  python3 tools/quota_voix.py                 # tableau du jour (jour du quota = minuit à Los Angeles)
  python3 tools/quota_voix.py --usine         # prises que l'usine peut encore prendre aujourd'hui, par modèle

Source : le registre /mnt/project-files/voix_quota.jsonl (build/voix_quota.jsonl hors projet), écrit par
tools/voix_gemini.py à chaque requête TTS, quel que soit le fil. Un 429 du jour marque le modèle épuisé.

Règle de partage (modifiable par USINE_PART="modele=n,modele=n") : le quota gratuit est d'environ 10 prises par jour
et par modèle. gemini-3.8-flash-tts (voix Kore avec consigne de jeu) reste aux fils de production faits main ;
l'usine prend au plus 7 prises sur 3.1 et 7 sur 2.5, en laissant 3 de chaque aux replis des autres fils.
"""
import datetime, json, os, sys

BUDGET = int(os.environ.get("VOIX_BUDGET_JOUR", "10"))
PART_USINE = {"gemini-3.8-flash-tts": 0, "gemini-3.1-flash-tts-preview": 7, "gemini-2.5-flash-preview-tts": 7}
if os.environ.get("USINE_PART"):
    PART_USINE.update({k: int(v) for k, v in (p.split("=") for p in os.environ["USINE_PART"].split(","))})


def registre():
    d = "/mnt/project-files" if os.path.isdir("/mnt/project-files") else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")
    return os.path.join(d, "voix_quota.jsonl")


def jour():
    from zoneinfo import ZoneInfo
    return datetime.datetime.now(ZoneInfo("America/Los_Angeles")).date().isoformat()


def du_jour():
    """{modele: {"ok": n, "usine": n, "epuise": bool}} pour le jour du quota en cours."""
    out, j = {}, jour()
    try:
        lignes = [json.loads(l) for l in open(registre()) if l.strip()]
    except FileNotFoundError:
        lignes = []
    for e in lignes:
        if e.get("jour") != j:
            continue
        m = out.setdefault(e["modele"], {"ok": 0, "usine": 0, "epuise": False})
        if e["issue"] == "ok":
            m["ok"] += 1
            m["usine"] += "/en_u" in e.get("dossier", "") or "usine_voix_" in e.get("dossier", "")
        elif e["issue"] == "429":
            m["epuise"] = True
    return out


def restant_usine(modele):
    m = du_jour().get(modele, {"ok": 0, "usine": 0, "epuise": False})
    if m["epuise"]:
        return 0
    return max(0, min(PART_USINE.get(modele, 0) - m["usine"], BUDGET - m["ok"]))


def main(a):
    if a and a[0] in ("-h", "--help"):
        print(__doc__); return 0
    d = du_jour()
    print(f"jour du quota {jour()} (Los Angeles) · registre {registre()}")
    for m in sorted(set(d) | set(PART_USINE)):
        e = d.get(m, {"ok": 0, "usine": 0, "epuise": False})
        print(f"  {m:32s} prises {e['ok']:2d}/{BUDGET} (usine {e['usine']}) · {'ÉPUISÉ' if e['epuise'] else 'ouvert'} · reste usine {restant_usine(m)}")
    if "--usine" in a:
        print("total usine possible aujourd'hui :", sum(restant_usine(m) for m in PART_USINE))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
