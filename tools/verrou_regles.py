#!/usr/bin/env python3
"""Verrou des règles d'un film (h 22/11 11:07-11:12 : « pourquoi tu sautes les choses ? … les règles établies qu'on garde
doivent pas être skip sinon ça sert à rien »). Une règle non rattachée à un contrôle n'est pas appliquée (lecons B) :
ce script est ce contrôle, appelé par tools/export.sh avant tout encodage.

Usage :
  python3 tools/verrou_regles.py essais/<nom>        # 0 = toutes les règles tenues ; 1 = liste de ce qui manque
Exige dans essais/<nom>/ :
  - CONTROLE.md : pour chaque id de editorial/regles_film.json, une ligne de tableau « | Rxx | … | fait : … | » ou
    « sans objet : … », avec au moins 12 caractères d'observation après les deux-points ;
  - comparaison_gagnants.jpg plus récente que film.html (règle R02) ;
  - R02 jugé par Claude lui-même (h 22/11 18:32) : la ligne R02 contient « verdict : au niveau » et pas « en dessous »,
    sauf « accord de h » écrit sur la ligne ;
  - R24 (décor neuf) : si la ligne dit « fait », images_cles.jpg existe et la ligne contient « verdict : au niveau ».
  - R25 (h 22/11 soir) : aveugle.json (tools/lisibilite_aveugle.py) avec "ok": true, sauf « accord de h » sur la ligne R25.
Avertissement, non bloquant (22/11, base de procédés) : CONTROLE.md sans ligne « Procédés : id1, id2 » (fiches de
editorial/procedes/ retenues pour ce film, ou « Procédés : aucun ») ; sans elle, tools/procedes.py bilan ne peut pas
relier le Reel à ses procédés. Devient bloquant seulement si h le décide (entrée dans regles_film.json).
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
    def ligne(i):
        return " ".join(l for l in texte.splitlines() if re.match(rf"\|\s*{i}\s*\|", l))
    r02 = ligne("R02").lower()
    if r02 and "accord de h" not in r02:
        if "en dessous" in r02 or "below" in r02:
            manque.append("R02 : Claude juge le dessin en dessous des gagnants ; refaire les images (ou « accord de h » écrit)")
        elif not re.search(r"verdict\s*:\s*au niveau", r02):
            manque.append("R02 : verdict de Claude absent (« verdict : au niveau » après comparaison)")
    r24 = ligne("R24").lower()
    if re.search(r"\|\s*fait\s*:", r24) or re.search(r"fait\s*:", r24) and "sans objet" not in r24:
        if not os.path.exists(os.path.join(dossier, "images_cles.jpg")):
            manque.append("R24 : images_cles.jpg absente (3 images au niveau final à côté de 2 gagnants, avant d'animer)")
        if not re.search(r"verdict\s*:\s*au niveau", r24):
            manque.append("R24 : verdict de Claude sur les images clés absent (« verdict : au niveau »)")
    if "accord de h" not in ligne("R25").lower():
        av = os.path.join(dossier, "aveugle.json")
        if not os.path.exists(av):
            manque.append("R25 : aveugle.json absent (tools/lisibilite_aveugle.py sur les 3 images clés)")
        elif not json.load(open(av)).get("ok"):
            manque.append("R25 : une image clé n'est pas comprise à l'aveugle (aveugle.json ok=false) : refaire l'image ou changer de sujet")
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
    ctl = os.path.join(sys.argv[1].rstrip("/"), "CONTROLE.md")
    if os.path.exists(ctl) and not re.search(r"^\s*[-*|]?\s*Procédés\s*:", open(ctl).read(), re.M | re.I):
        print("avertissement (non bloquant) : CONTROLE.md sans ligne « Procédés : … » (tools/procedes.py brief)")
    if m:
        print("VERROU : export refusé, règles non tenues :\n  - " + "\n  - ".join(m))
        sys.exit(1)
    print("verrou : toutes les règles tenues")
