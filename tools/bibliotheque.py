#!/usr/bin/env python3
"""Bibliothèque de la documentation : contrôle et copie lisible dans le dossier du projet.

Usage :
  python3 tools/bibliotheque.py             # liste les documents non classés et les liens morts (code 1 s'il y en a)
  python3 tools/bibliotheque.py --publier   # contrôle, puis copie bibliotheque/*.md vers /mnt/project-files/bibliotheque/
                                            # (liens ../x du dépôt réécrits vers GitHub, branche main)

La bibliothèque (bibliotheque/INDEX.md + une page par catégorie) RÉFÉRENCE les documents sans les déplacer :
la routine, le journal et la mémoire citent les chemins actuels. Un document neuf = une ligne dans sa catégorie.
Documents attendus : les .md du dépôt (hors épisodes, skills d'exemple, node_modules) et ceux du dossier projet
(hors preuves de licence, sources, exports, uploads). Variable PROJET pour un autre dossier projet.
"""
import os
import re
import shutil
import sys
from pathlib import Path

DEPOT = Path(__file__).resolve().parent.parent
BIB = DEPOT / "bibliotheque"
PROJET = Path(os.environ.get("PROJET", "/mnt/project-files"))
GITHUB = "https://github.com/Snipercomplice/shorts-factory/blob/main/"

# Dossiers du projet à ne pas exiger (preuves de licence, sources brutes, copies de la bibliothèque, envois de h).
IGNORE_PROJET = ("bibliotheque/", "uploads/", "son/pack_v1/preuves/", "son/pack_v1/src/", "son/pack_v2/preuves/", "recherche/compte_robertmckeaveney/fiches/")
# Dossiers du dépôt à ne pas exiger : la bibliothèque elle-même, épisodes (un dossier par épisode), fiches d'expérience
# (une par Reel, listées dans editorial/experiences/INDEX.md), dépendances.
IGNORE_DEPOT = ("bibliotheque/", "episodes/en_", "essais/usine/", "editorial/experiences/en_", "editorial/experiences/fr_", "episodes_fr/", "node_modules/", ".git/", "third_party/", "production/commentaires/")

LIEN = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def liens():
    """Toutes les cibles citées dans la bibliothèque : (page, cible)."""
    for page in sorted(BIB.glob("*.md")):
        for cible in LIEN.findall(page.read_text(encoding="utf-8")):
            if cible.startswith("http"):
                continue
            yield page, cible


def resoudre(page, cible):
    return Path(cible) if cible.startswith("/") else (page.parent / cible).resolve()


def attendus():
    docs = []
    for f in DEPOT.rglob("*.md"):
        rel = f.relative_to(DEPOT).as_posix()
        if not rel.startswith(IGNORE_DEPOT) and "/node_modules/" not in rel and "/" in rel:
            docs.append(f.resolve())
    for nom in ("README.md", "CHANGELOG.md", "CLAUDE.md"):
        docs.append((DEPOT / nom).resolve())
    if PROJET.is_dir():
        for f in PROJET.rglob("*.md"):
            rel = f.relative_to(PROJET).as_posix()
            if not rel.startswith(IGNORE_PROJET):
                docs.append(f)
    return docs


def verifier():
    cites = set()
    morts = []
    for page, cible in liens():
        chemin = resoudre(page, cible)
        if cible.startswith(str(PROJET)) and not PROJET.is_dir():
            cites.add(chemin)
            continue
        if chemin.exists():
            cites.add(chemin if not cible.startswith("/") else Path(cible))
        else:
            morts.append(f"{page.name} → {cible}")
    oublies = sorted(str(d) for d in attendus() if d not in cites)
    for m in morts:
        print(f"LIEN MORT  {m}")
    for o in oublies:
        rel = o.replace(str(DEPOT) + "/", "").replace(str(PROJET) + "/", "projet:")
        print(f"NON CLASSÉ {rel}")
    if not PROJET.is_dir():
        print(f"(dossier projet {PROJET} absent : seuls les documents du dépôt sont contrôlés)")
    print(f"{len(morts)} lien(s) mort(s), {len(oublies)} document(s) non classé(s)")
    return not morts and not oublies


def publier():
    dest = PROJET / "bibliotheque"
    dest.mkdir(parents=True, exist_ok=True)
    for page in sorted(BIB.glob("*.md")):
        texte = page.read_text(encoding="utf-8")
        texte = re.sub(r"\]\(\.\./([^)]+)\)", lambda m: f"]({GITHUB}{m.group(1)})", texte)
        (dest / page.name).write_text(texte, encoding="utf-8")
    print(f"copié vers {dest}")


if __name__ == "__main__":
    ok = verifier()
    if "--publier" in sys.argv:
        if not PROJET.is_dir():
            sys.exit(f"dossier projet {PROJET} absent")
        publier()
    sys.exit(0 if ok else 1)
