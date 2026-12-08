#!/usr/bin/env python3
"""Verrou des règles d'un film (h 22/11 11:07-11:12 : « pourquoi tu sautes les choses ? … les règles établies qu'on garde
doivent pas être skip sinon ça sert à rien »). Une règle non rattachée à un contrôle n'est pas appliquée (lecons B) :
ce script est ce contrôle, appelé par tools/export.sh avant tout encodage.

Usage :
  python3 tools/verrou_regles.py essais/<nom>        # 0 = toutes les règles tenues ; 1 = liste de ce qui manque
Exige dans essais/<nom>/ :
  - CONTROLE.md : pour chaque id de editorial/regles_film.json, une ligne de tableau « | Rxx | … | fait : … | » ou
    « sans objet : … », avec au moins 12 caractères d'observation après les deux-points ;
  - R27 (méta-audit 6/12, action 6) : une ligne pour ce dossier dans mesures/codage_prealable.csv
    (tools/codage_prealable.py ajouter), écrite avant la sortie.
Avertissements, non bloquants depuis le méta-audit du 6/12 (action 2 : « ne plus bloquer une sortie sur un avis de
forme » ; la bouteille, jugée sous le niveau, a fait 65 294 vues FB) : comparaison_gagnants.jpg absente ou plus ancienne
que film.html, verdict R02 ou R24 absent ou « en dessous », images_cles.jpg absente, aveugle.json absent ou ok=false.
Ces avis servent à améliorer le film suivant ; ils sont imprimés et notés, ils ne retiennent plus celui-ci.
Quelle règle bloque et laquelle n'est qu'un avis se lit dans editorial/regles_film.json, champ « verrou » (ménage du
8/12) : ce script ne porte plus la liste en dur. Un export qui passe outre (SANS_VERROU) est noté par
tools/passages_outre.py dans mesures/passages_outre.csv.
Restent bloquants : les lignes de CONTROLE.md (dont R06 source vérifiée, R12 licence Mixkit), le codage R27, la barre
câbles-pince R29 (seul avis de forme maintenu bloquant, h 6/12 20:20), et
dans tools/export.sh la mesure R26 (tools/attention.py, défaut technique mesurable, lecons A2).
Avertissement, non bloquant (22/11, base de procédés) : CONTROLE.md sans ligne « Procédés : id1, id2 » (fiches de
editorial/procedes/ retenues pour ce film, ou « Procédés : aucun ») ; sans elle, tools/procedes.py bilan ne peut pas
relier le Reel à ses procédés. Devient bloquant seulement si h le décide (entrée dans regles_film.json).
"""
import csv, json, os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def verifier(dossier):
    regles = json.load(open(os.path.join(RACINE, "editorial/regles_film.json")))["regles"]
    # règles dont le verdict de forme est un avis : champ « verrou » de regles_film.json (« ligne, verdict en avis »).
    # Rendre un verdict bloquant = changer ce champ, sur décision datée de h ; rien à retoucher ici.
    en_avis = {r["id"] for r in regles if "avis" in r.get("verrou", "")}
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
    avis = []
    def noter(rid, message, suite=""):
        """Verdict de forme : avis imprimé si la règle est « en avis », sinon manque qui bloque l'export."""
        if rid in en_avis:
            avis.append(f"{rid} : {message}{suite}")
        else:
            manque.append(f"{rid} : {message}")
    r02 = ligne("R02").lower()
    if r02 and "accord de h" not in r02:
        if "en dessous" in r02 or "below" in r02:
            noter("R02", "Claude juge le dessin en dessous des gagnants", " (à améliorer au film suivant)")
        elif not re.search(r"verdict\s*:\s*au niveau", r02):
            noter("R02", "verdict de Claude absent (« verdict : au niveau » ou « en dessous »)")
    r24 = ligne("R24").lower()
    if re.search(r"fait\s*:", r24) and "sans objet" not in r24:
        if not os.path.exists(os.path.join(dossier, "images_cles.jpg")):
            noter("R24", "images_cles.jpg absente")
        if not re.search(r"verdict\s*:\s*au niveau", r24):
            noter("R24", "verdict de Claude sur les images clés absent ou en dessous")
    if "accord de h" not in ligne("R25").lower():
        av = os.path.join(dossier, "aveugle.json")
        if not os.path.exists(av):
            noter("R25", "aveugle.json absent (tools/lisibilite_aveugle.py)")
        elif not json.load(open(av)).get("ok"):
            noter("R25", "une image clé n'est pas comprise à l'aveugle (aveugle.json ok=false)")
    film, cmp_ = os.path.join(dossier, "film.html"), os.path.join(dossier, "comparaison_gagnants.jpg")
    if not os.path.exists(cmp_):
        noter("R02", "comparaison_gagnants.jpg absente")
    elif os.path.exists(film) and os.path.getmtime(cmp_) < os.path.getmtime(film):
        noter("R02", "comparaison_gagnants.jpg plus ancienne que film.html")
    for a in avis:
        print("avis de forme (non bloquant) : " + a)
    barre = " ".join(l for l in texte.splitlines() if re.search(r"barre\s+c[âa]bles", l, re.I)).lower()
    if "en dessous" in barre:
        manque.append("R29 : barre câbles-pince « en dessous » : le film ne sort pas (h 3/12, maintenu 6/12)")
    elif not re.search(r"au niveau", barre):
        manque.append("R29 : ligne « Barre câbles-pince : au niveau » absente de CONTROLE.md (comparaison aux câbles et à la pince)")
    codes = os.path.join(RACINE, "mesures/codage_prealable.csv")
    nom = os.path.basename(dossier)
    if not (os.path.exists(codes) and any(l.get("dossier") == nom for l in csv.DictReader(open(codes)))):
        manque.append(f"R27 : traits non codés avant sortie (python3 tools/codage_prealable.py ajouter <episode> {dossier} …)")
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
