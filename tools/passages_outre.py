#!/usr/bin/env python3
"""Journal des exports partis en passant outre un contrôle : écrit, daté, nommé, compté.

  python3 tools/passages_outre.py                               # bilan : combien, par contrôle, et la liste
  python3 tools/passages_outre.py noter verrou essais/<nom> "raison" [--episode <id>] [--regles "R29"] [--accord "h 7/12 22:03 « … »"]
  python3 tools/passages_outre.py noter attention essais/<nom> "raison"

Depuis le verrou V2 (8/12/2026), personne ne lance « noter » à la main : tools/verrou_regles.py écrit la ligne tout
seul, avec les mots de h, quand un film passe grâce à « accord de h <date> <heure> « mots » » écrit sur la ligne d'une
règle de CONTROLE.md (contrôle « exception » ; « attention » pour R26), ou quand tools/export.sh part avec
SANS_VERROU="raison" ACCORD_H="…" (contrôle « verrou » ; HORS_REEL=1 pour un essai qui ne sort pas). ATTENTION_OK
n'existe plus. La ligne s'ajoute à mesures/passages_outre.csv, à committer avec le film (fusion sans conflit :
.gitattributes, merge=union).

Colonnes : date (UTC), film (dossier), episode, controle (verrou | attention | exception), regles, raison, accord_h, source.
Les lignes du 5 au 7/12/2026 sont reprises de episodes/<id>/statut.json (champs video et feu_vert_h) le 8/12 ; les
dérogations plus anciennes restent dans statut.json → derogations, elles ne sont pas recopiées ici.
Ce journal compte ; il ne bloque rien.
"""
import argparse, csv, os, sys
from datetime import datetime, timezone

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOURNAL = os.path.join(RACINE, "mesures", "passages_outre.csv")
COLONNES = ["date", "film", "episode", "controle", "regles", "raison", "accord_h", "source"]
CONTROLES = ("verrou", "attention", "exception")


def lire(chemin=JOURNAL):
    if not os.path.exists(chemin):
        return []
    return list(csv.DictReader(open(chemin, encoding="utf-8", newline="")))


def noter(controle, film, raison, episode="", regles="", accord="", source="tools/export.sh", chemin=JOURNAL, date=None):
    if controle not in CONTROLES:
        raise ValueError(f"contrôle inconnu : {controle} (attendu : {', '.join(CONTROLES)})")
    if not str(raison).strip():
        raise ValueError("raison vide : un passage outre s'écrit avec sa raison")
    jour = (date or datetime.now(timezone.utc).strftime("%Y-%m-%d"))[:10]
    for l in lire(chemin):   # un film réexporté le même jour pour la même raison ne compte qu'une fois
        if (l["date"][:10], l["film"], l["controle"], l["raison"]) == (jour, film.rstrip("/"), controle, " ".join(str(raison).split())):
            return l
    neuf = not os.path.exists(chemin)
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    ligne = {"date": date or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "film": film.rstrip("/"),
             "episode": episode, "controle": controle, "regles": regles, "raison": " ".join(str(raison).split()),
             "accord_h": accord, "source": source}
    with open(chemin, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLONNES, lineterminator="\n")
        if neuf:
            w.writeheader()
        w.writerow(ligne)
    return ligne


def bilan(lignes):
    par = {}
    for l in lignes:
        par[l["controle"]] = par.get(l["controle"], 0) + 1
    tete = f"{len(lignes)} passage(s) outre noté(s)" + (" : " + ", ".join(f"{n} {c}" for c, n in sorted(par.items())) if par else "")
    corps = [f"  {l['date'][:10]}  {l['controle']:<9} {l['film']:<26} {l['episode']:<24} {l['regles'] or '-'} | {l['accord_h'] or l['raison']}"
             for l in lignes]
    return "\n".join([tete] + corps)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "noter":
        ap = argparse.ArgumentParser(prog="passages_outre.py noter")
        ap.add_argument("controle", choices=CONTROLES)
        ap.add_argument("film")
        ap.add_argument("raison")
        ap.add_argument("--episode", default="")
        ap.add_argument("--regles", default="")
        ap.add_argument("--accord", default="")
        ap.add_argument("--source", default="tools/export.sh")
        a = ap.parse_args(sys.argv[2:])
        l = noter(a.controle, a.film, a.raison, a.episode, a.regles, a.accord, a.source)
        print(f"passage outre noté dans mesures/passages_outre.csv : {l['controle']}, {l['film']}, « {l['raison']} » (à committer)")
    elif len(sys.argv) > 1:
        sys.exit(__doc__)
    else:
        print(bilan(lire()))
