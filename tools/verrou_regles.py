#!/usr/bin/env python3
"""Verrou des règles d'un film (h 22/11 11:07-11:12 : « pourquoi tu sautes les choses ? … les règles établies qu'on garde
doivent pas être skip sinon ça sert à rien »). Une règle non rattachée à un contrôle n'est pas appliquée (lecons B) :
ce script est ce contrôle, appelé par tools/export.sh avant tout encodage.

Usage :
  python3 tools/verrou_regles.py essais/<nom>        # 0 = toutes les règles tenues ; 1 = liste de ce qui manque
Exige dans essais/<nom>/ :
  - CONTROLE.md : pour chaque id de editorial/regles_film.json, une ligne de tableau « | Rxx | … | fait : … | » ou
    « sans objet : … », avec au moins 12 caractères d'observation après les deux-points ;
  - comparaison_gagnants.jpg plus récente que film.html (règle R02).
"""
import json, os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def verifier(dossier):
    regles = json.load(open(os.path.join(RACINE, "editorial/regles_film.json")))["regles"]
    manque = []
    ctl = os.path.join(dossier, "CONTROLE.md")
    texte = open(ctl).read() if os.path.exists(ctl) else ""
    if not texte:
        manque.append(f"{ctl} absent")
    for r in regles:
        lignes = [l for l in texte.splitlines() if re.match(rf"\|\s*{r['id']}\s*\|", l)]
        ok = any(re.search(r"(fait|sans objet)\s*:\s*(.{12,})", l, re.I) for l in lignes)
        if not ok:
            manque.append(f"{r['id']} : {r['regle']}")
    film, cmp_ = os.path.join(dossier, "film.html"), os.path.join(dossier, "comparaison_gagnants.jpg")
    if not os.path.exists(cmp_):
        manque.append("R02 : comparaison_gagnants.jpg absente")
    elif os.path.exists(film) and os.path.getmtime(cmp_) < os.path.getmtime(film):
        manque.append("R02 : comparaison_gagnants.jpg plus ancienne que film.html (refaire la planche sur la version actuelle)")
    return manque


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    m = verifier(sys.argv[1].rstrip("/"))
    if m:
        print("VERROU : export refusé, règles non tenues :\n  - " + "\n  - ".join(m))
        sys.exit(1)
    print("verrou : toutes les règles tenues")
