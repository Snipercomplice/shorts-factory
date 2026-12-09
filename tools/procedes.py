#!/usr/bin/env python3
"""Base des procédés : où le moteur (un fil Claude ou un script) pioche, à chaque étape de la recette, ce qui a servi.

Vision de h (22/11 22:40 Bruxelles) : « tout ça doit être dans une giga base de données, avec le moteur qui peut piocher
ce qu'il faut pour chaque reel ». Mode d'emploi complet et schéma d'une fiche : editorial/procedes/README.md.

  python3 tools/procedes.py etape 4 --sujet geste_quotidien,enjeu_corps   # obligations + pièges + 3 procédés au plus
  python3 tools/procedes.py brief --sujet geste_quotidien [--sortie essais/<film>/PROCEDES.md]   # les 7 étapes
  python3 tools/procedes.py fiche coupe-objet                              # une fiche entière, avec ses chiffres
  python3 tools/procedes.py chercher jauge                                 # recherche plein texte
  python3 tools/procedes.py bilan                                          # chaque fiche contre les stats IG H+24
  python3 tools/procedes.py valider                                        # schéma, vocabulaire, liens (code 1 si erreur)
  python3 tools/procedes.py --test                                         # valider + cas connus (doit sortir 0 échec)

Trois sortes d'entrées, jamais mélangées :
  - les OBLIGATIONS = editorial/regles_film.json (R01…), tenues par tools/verrou_regles.py ; la base ne fait que les
    rappeler à leur étape, avec la fiche qui les prouve quand il y en a une (champ "regle") ;
  - les PROCÉDÉS = choix possibles ; le moteur en propose 3 au plus par étape (règle « fonctions, pas formules »,
    leçon « bouillie » du 20/11) : on en garde 0, 1 ou 2, jamais tous ;
  - les PIÈGES = ce qui a raté chez nous ou qu'on sait faux ; toujours affichés à leur étape.
Classement des procédés : niveau de preuve (nous > ailleurs > idée) × confiance, + 0,5 par type de sujet en commun ;
une fiche dont les sujets_contre touchent le sujet est écartée ; effet « neutre » = listé à part, jamais proposé.
Chiffres : calculés à chaque appel depuis mesures/stats_reels.csv (vues Instagram au premier relevé ≥ 24 h, partages
pour 1 000 comptes touchés au dernier relevé) ; rien n'est recopié à la main dans les fiches.
Usage réel : une ligne « Procédés : id1, id2 » dans essais/<film>/CONTROLE.md ; `bilan` les relie au Reel (id en_epNN
lu dans le CONTROLE.md) et compare ses chiffres à la médiane du compte.
Aucun appel réseau, aucun jeton.
"""
import argparse, csv, glob, json, os, re, statistics, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOSSIER = os.path.join(RACINE, "editorial", "procedes")
REGLES = os.path.join(RACINE, "editorial", "regles_film.json")
STATS = os.path.join(RACINE, "mesures", "stats_reels.csv")

ETAPES = {1: "Sujet", 2: "Moment (ouverture)", 3: "Croyance", 4: "Preuve", 5: "Geste, résultat, coupe",
          6: "Peau (voix, dessin, son, texte)", 7: "Publication (couverture, série, légende)"}
# Étapes de chaque règle du verrou (une règle neuve sans étape est signalée par `valider` et affichée partout).
REGLES_ETAPES = {"R01": [2, 6], "R02": [6], "R03": [2], "R04": [6], "R05": [6], "R06": [1], "R07": [5, 7], "R08": [3, 6],
                 "R09": [6], "R10": [6], "R11": [6], "R12": [6], "R13": [5], "R14": [1, 2, 3, 4, 5, 6], "R15": [7],
                 "R16": [1, 2], "R17": [5], "R18": [4], "R19": [4], "R20": [4], "R21": [5], "R22": [7], "R23": [6],
                 "R24": [6], "R25": [1, 2], "R26": [4, 6],
                 "R27": [1, 2], "R28": [7], "R29": [6], "R30": [5, 7], "R31": [3, 6]}
SUJETS = {  # vocabulaire fermé des types de sujet ; un mot neuf s'ajoute ici avec sa définition
    "geste_quotidien": "le spectateur fait ce geste cette semaine (brancher, chauffer, dégivrer, clé)",
    "urgence_rare": "situation rare dans une vie (descente longue, pneu qui éclate, voiture dans l'eau)",
    "mecanisme_cache": "la réponse est un mécanisme qu'on ne voit pas (capteur, électronique, chimie)",
    "bouton": "une commande, un voyant ou un réglage mal compris",
    "fait_insolite": "fabrication, loi, histoire, record : croustillant plus qu'utile",
    "deux_faits": "l'objet porte deux « c'est fou » (seconde révélation)",
    "meteo": "le sujet n'existe que par froid, neige, chaleur ou pluie",
    "enjeu_corps": "blessure, intoxication, accident",
    "enjeu_panne": "panne sur place, voiture immobilisée",
    "enjeu_argent": "facture, arnaque, revente",
    "decision": "un choix à calcul caché (où, quand, lequel)",
    "a_deux": "la situation implique une seconde personne (passager, enfant, ami)",
}
NIVEAUX = {"nous": 3, "ailleurs": 2, "idee": 1}
TYPES, EFFETS, STATUTS = ("procede", "piege"), ("positif", "neutre", "negatif"), ("actif", "en_test", "retire")
REQUIS = ("id", "nom", "type", "etapes", "fonction", "quand", "eviter", "preuve", "statut", "maj")


# ---------- chargement ----------
def fiches():
    out = []
    for f in sorted(glob.glob(os.path.join(DOSSIER, "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        d["_fichier"] = os.path.relpath(f, RACINE)
        out.append(d)
    return out


def regles():
    return json.load(open(REGLES, encoding="utf-8"))["regles"]


_STATS = None


def stats():
    """{episode: {"v24": vues au 1er relevé ≥ 24 h, "vues": dernières vues, "pm": partages ‰ portée}} (Instagram)."""
    global _STATS
    if _STATS is not None:
        return _STATS
    rows = {}
    if os.path.exists(STATS):
        for r in csv.DictReader(open(STATS, encoding="utf-8")):
            if r["plateforme"] != "instagram" or not r["vues"]:
                continue
            try:
                rows.setdefault(r["episode"], []).append((float(r["heures"]), int(r["vues"]), int(r["portee"] or 0),
                                                          int(r["partages"] or 0)))
            except ValueError:
                continue
    _STATS = {}
    for e, l in rows.items():
        l.sort()
        h24 = [x for x in l if x[0] >= 24]
        der = l[-1]
        _STATS[e] = {"v24": h24[0][1] if h24 else None, "vues": der[1],
                     "pm": round(1000 * der[3] / der[2], 1) if der[2] else None}
    return _STATS


def mediane_compte():
    v = [s["v24"] for s in stats().values() if s["v24"]]
    return statistics.median(v) if v else None


def nom_court(e):
    global _NOMS
    if _NOMS is None:
        try:
            _NOMS = json.load(open(os.path.join(RACINE, "editorial", "en_vigueur.json"), encoding="utf-8")).get("noms", {})
        except (OSError, ValueError):
            _NOMS = {}
    return _NOMS.get(e) or re.sub(r"^(en|fr)_(ep|hn)\d+_", "", e)


_NOMS = None


def k(x):
    return (f"{x/1000:.1f} k" if x >= 1000 else str(int(x))).replace(".", ",")


def resume_reels(ids):
    """Texte court : n, médiane H+24, combien > 10 k, partages ‰ médians."""
    S = stats()
    v = [S[i]["v24"] for i in ids if i in S and S[i]["v24"]]
    p = [S[i]["pm"] for i in ids if i in S and S[i]["pm"] is not None]
    if not v:
        return "pas encore de chiffres H+24"
    t = f"n = {len(v)}, médiane {k(statistics.median(v))} à H+24, {sum(x > 10000 for x in v)}/{len(v)} > 10 k"
    if p:
        t += f", partages {str(round(statistics.median(p), 1)).replace('.', ',')} ‰"
    return t


# ---------- usage noté dans les CONTROLE.md ----------
def usages():
    """{id de fiche: [episodes]} d'après les lignes « Procédés : … » de essais/*/CONTROLE.md."""
    out = {}
    for ctl in glob.glob(os.path.join(RACINE, "essais", "*", "CONTROLE.md")):
        t = open(ctl, encoding="utf-8").read()
        ep = re.search(r"\b((?:en|fr)_(?:ep|hn)\d+\w*)", t)
        for m in re.finditer(r"^\s*[-*|]?\s*Procédés\s*:\s*(.+)$", t, re.M | re.I):
            for pid in re.split(r"[,;\s|]+", m.group(1)):
                pid = pid.strip("`* ").lower()
                if pid:
                    out.setdefault(pid, []).append(ep.group(1) if ep else os.path.basename(os.path.dirname(ctl)))
    return out


# ---------- sélection ----------
def score(f, sujet):
    p = f["preuve"]
    s = NIVEAUX.get(p.get("niveau"), 0) * float(p.get("confiance", 0.5))
    return s + 0.5 * len(set(f.get("sujets_pour", [])) & sujet)


def convient(f, sujet):
    if f.get("statut") == "retire":
        return False
    if set(f.get("sujets_contre", [])) & sujet:
        return False
    pour = set(f.get("sujets_pour", []))
    return not pour or not sujet or bool(pour & sujet)


def selection(etape, sujet, n=3):
    F = [f for f in fiches() if etape in f["etapes"] and convient(f, sujet)]
    oblig = [f for f in F if f.get("regle")]
    pieges = [f for f in F if f["type"] == "piege" and not f.get("regle")]
    cands = [f for f in F if f["type"] == "procede" and not f.get("regle")]
    neutres = [f for f in cands if f["preuve"].get("effet") == "neutre"]
    props = sorted([f for f in cands if f["preuve"].get("effet") != "neutre"], key=lambda f: -score(f, sujet))[:n]
    R = [r for r in regles() if etape in REGLES_ETAPES.get(r["id"], list(ETAPES))]
    return R, oblig, pieges, props, neutres


def preuve_txt(f):
    """Chiffres calculés seulement pour un ensemble codé en entier (reels.complet) ou noté avant publication dans
    CONTROLE.md : une liste de gagnants choisis après coup donnerait toujours « 5/5 > 10 k » (biais du survivant)."""
    p = f["preuve"]
    t = f"{p['niveau']}, confiance {int(100*float(p.get('confiance', 0.5)))} %"
    R = f.get("reels") or {}
    if R.get("complet"):
        for cle, mot in (("avec", "avec"), ("sans", "sans")):
            if R.get(cle):
                t += f" ; {mot} : {resume_reels(R[cle])}"
    elif R.get("avec"):
        t += " ; ex. : " + ", ".join(nom_court(e) for e in R["avec"][:4]) + " (exemples choisis, pas un comptage : voir le résumé)"
    u = usages().get(f["id"])
    if u:
        t += f" ; noté dans nos CONTROLE.md : {resume_reels(u)}"
    return t


def bloc_etape(etape, sujet, n=3, court=False):
    R, oblig, pieges, props, neutres = selection(etape, sujet, n)
    L = [f"## Étape {etape} — {ETAPES[etape]}"]
    if R:
        L.append("Obligatoire (verrou) : " + " ; ".join(f"{r['id']} {r['regle'][:90]}" for r in R))
    for f in oblig:
        L.append(f"  preuve de {f['regle']} → `{f['id']}` : {preuve_txt(f)}")
    if pieges:
        L.append("Pièges (à ne pas faire) :")
        for f in pieges:
            L.append(f"  ✗ `{f['id']}` {f['nom']} — {f['fonction']} [{preuve_txt(f)}]")
    if props:
        L.append(f"Procédés proposés ({len(props)} au plus ; en garder 0 à 2, pas tous) :")
        for f in props:
            L.append(f"  • `{f['id']}` {f['nom']}{' (EN TEST)' if f['statut'] == 'en_test' else ''}")
            L.append(f"    fonction : {f['fonction']}")
            if not court:
                L.append(f"    quand : {f['quand']} | éviter : {f['eviter']}")
                if f.get("exemples"):
                    L.append(f"    déjà fait : {f['exemples'][0]}")
            L.append(f"    preuve : {preuve_txt(f)}")
    if neutres:
        L.append("Ne compte pas dessus (mesuré sans effet) : " + ", ".join(f"`{f['id']}`" for f in neutres))
    return "\n".join(L)


def bloc_prompt(etapes, sujet, n=2):
    """Texte court pour un prompt de générateur (moteur_scripts) : fonctions seulement, sans tournure à recopier."""
    L, vus = [], set()
    for e in etapes:
        _, _, pieges, props, _ = selection(e, sujet, n)
        for f in props + pieges:
            if f["id"] in vus:
                continue
            vus.add(f["id"])
            if f["type"] == "procede":
                L.append(f"- step {e} option ({f['preuve']['niveau']}): {f['fonction']}")
            else:
                L.append(f"- step {e} avoid: {f['nom']} ({f['fonction']})")
    if not L:
        return ""
    return ("\nWhat our own data says (functions for the viewer, never phrases to copy; use at most two options):\n"
            + "\n".join(L) + "\n")


# ---------- validation ----------
def valider(verbeux=True):
    err, ids = [], set()
    rids = {r["id"] for r in regles()}
    S = stats()
    eps = {os.path.basename(d) for d in glob.glob(os.path.join(RACINE, "episodes", "*"))}
    for f in fiches():
        w = lambda m: err.append(f"{f['_fichier']} : {m}")
        for k in REQUIS:
            if k not in f:
                w(f"champ « {k} » absent")
        if f.get("id") in ids:
            w("id en double")
        ids.add(f.get("id"))
        if f.get("id") and os.path.basename(f["_fichier"]) != f["id"] + ".json":
            w("le nom du fichier doit être <id>.json")
        if f.get("type") not in TYPES:
            w(f"type hors de {TYPES}")
        if f.get("statut") not in STATUTS:
            w(f"statut hors de {STATUTS}")
        if not all(e in ETAPES for e in f.get("etapes", [])) or not f.get("etapes"):
            w("etapes : entiers de 1 à 7")
        for k in ("sujets_pour", "sujets_contre"):
            for s in f.get(k, []):
                if s not in SUJETS:
                    w(f"{k} : « {s} » hors du vocabulaire (SUJETS dans tools/procedes.py)")
        p = f.get("preuve", {})
        if p.get("niveau") not in NIVEAUX:
            w(f"preuve.niveau hors de {list(NIVEAUX)}")
        if p.get("effet") not in EFFETS:
            w(f"preuve.effet hors de {EFFETS}")
        if not 0 < float(p.get("confiance", 0)) <= 1:
            w("preuve.confiance entre 0 et 1")
        if not p.get("sources"):
            w("preuve.sources vide (une fiche sans source n'entre pas)")
        for s in p.get("sources", []):
            chemin = s.split(" ")[0].split("#")[0]
            if chemin.startswith(("recherche/", "editorial/", "analyses/", "tools/", "mesures/", "essais/", "docs/", ".claude/")):
                if not os.path.exists(os.path.join(RACINE, chemin)):
                    w(f"source introuvable dans le dépôt : {chemin}")
        if p.get("niveau") == "nous" and not (f.get("reels") or {}).get("avec") and "chiffre" not in p.get("resume", "").lower():
            if not re.search(r"\d", p.get("resume", "")):
                w("niveau « nous » sans Reel ni chiffre dans le résumé")
        if f.get("reels") and not isinstance(f["reels"].get("complet"), bool):
            w("reels.complet doit valoir true (ensemble codé en entier) ou false (exemples choisis)")
        for cle in ("avec", "sans"):
            for e in (f.get("reels") or {}).get(cle, []):
                if e not in S and e not in eps:
                    w(f"reels.{cle} : épisode inconnu {e}")
        if f.get("regle") and f["regle"] not in rids:
            w(f"regle {f['regle']} absente de regles_film.json")
        if len(f.get("fonction", "")) > 260:
            w("fonction trop longue (> 260 signes) : une phrase sur ce que ça fait au spectateur")
    for r in rids - set(REGLES_ETAPES):
        err.append(f"regles_film.json : {r} sans étape dans REGLES_ETAPES (tools/procedes.py)")
    if verbeux:
        print(f"{len(ids)} fiches, {len(err)} erreur(s)")
        for e in err:
            print("  -", e)
    return err


# ---------- commandes ----------
def parse_sujet(s):
    t = {x.strip() for x in (s or "").split(",") if x.strip()}
    inconnus = t - set(SUJETS)
    if inconnus:
        sys.exit(f"types de sujet inconnus : {', '.join(sorted(inconnus))}\nconnus : " +
                 "; ".join(f"{k} = {v}" for k, v in SUJETS.items()))
    return t


def cmd_brief(a):
    sujet = parse_sujet(a.sujet)
    L = [f"# Procédés pour ce Reel (sujet : {', '.join(sorted(sujet)) or 'non précisé'})",
         "Choisir au plus 2 procédés par étape, les noter dans CONTROLE.md : « Procédés : id1, id2 ». "
         "Les obligations sont tenues par le verrou ; les pièges ne se discutent pas.", ""]
    for e in ETAPES:
        L += [bloc_etape(e, sujet, court=a.court), ""]
    t = "\n".join(L)
    if a.sortie:
        open(a.sortie, "w", encoding="utf-8").write(t)
        print(f"écrit : {a.sortie} ({len(t)} signes)")
    else:
        print(t)


def cmd_fiche(a):
    for f in fiches():
        if f["id"] == a.id:
            f = {k: v for k, v in f.items() if not k.startswith("_")}
            print(json.dumps(f, ensure_ascii=False, indent=1))
            print("chiffres :", preuve_txt(f))
            u = usages().get(a.id)
            if u:
                print("noté dans CONTROLE.md :", resume_reels(u), "←", ", ".join(u))
            return 0
    print("fiche inconnue"); return 1


def cmd_chercher(a):
    q = a.mot.lower()
    for f in fiches():
        t = json.dumps(f, ensure_ascii=False).lower()
        if q in t:
            print(f"{f['id']:32} étapes {f['etapes']} {f['type']:8} {f['preuve']['niveau']:8} {f['nom']}")


def cmd_bilan(a):
    med = mediane_compte()
    U = usages()
    print("Comptés : ensembles codés en entier + Reels où la fiche est notée dans CONTROLE.md (avant publication).")
    print(f"Médiane du compte à H+24 : {med:.0f} vues (Instagram, {len([1 for s in stats().values() if s['v24']])} Reels)")
    for f in fiches():
        R = f.get("reels") or {}
        avec = sorted(set((R.get("avec", []) if R.get("complet") else []) + U.get(f["id"], [])))
        S = stats()
        v = [S[e]["v24"] for e in avec if e in S and S[e]["v24"]]
        alerte = ""
        if len(v) >= 3:
            m = statistics.median(v)
            if f["preuve"]["effet"] == "positif" and m < med:
                alerte = "  ← À REVOIR : médiane sous celle du compte"
            if f["type"] == "piege" and m > 2 * med:
                alerte = "  ← À REVOIR : le piège fait mieux que le compte"
        print(f"{f['id']:32} {f['preuve']['niveau']:8} {resume_reels(avec) if avec else '—'}{alerte}")
    print("Une alerte ne change aucune fiche : un fil la relit et décide (n petit, loterie de l'audition).")


def test():
    err = valider(verbeux=False)
    ko = len(err)
    for e in err:
        print("ÉCHEC", e)
    for e in ETAPES:
        _, _, _, props, _ = selection(e, {"geste_quotidien"})
        if len(props) > 3:
            print(f"ÉCHEC étape {e} : {len(props)} procédés proposés (> 3)"); ko += 1
    # cas connus : un sujet d'urgence rare ne reçoit pas le procédé « geste de la semaine » ; le piège urgence s'affiche
    _, _, pieges, props, _ = selection(1, {"urgence_rare"})
    if any(f["id"] == "geste-de-la-semaine" for f in props):
        print("ÉCHEC : geste-de-la-semaine proposé à une urgence rare"); ko += 1
    if not any(f["id"] == "piege-urgence-rare" for f in pieges):
        print("ÉCHEC : piège urgence rare absent pour une urgence rare"); ko += 1
    _, oblig, _, _, _ = selection(4, set())
    if not any(f.get("regle") == "R20" for f in oblig):
        print("ÉCHEC : la coupe de l'objet (R20) n'apparaît pas en obligation à l'étape 4"); ko += 1
    if "n = 1" not in resume_reels(["en_ep44_jumpstart"]):
        print("ÉCHEC : chiffres de la pince illisibles"); ko += 1
    print(f"{ko} échec(s)")
    return 1 if ko else 0


def main():
    if "--test" in sys.argv:
        sys.exit(test())
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    e = sp.add_parser("etape"); e.add_argument("n", type=int, choices=list(ETAPES)); e.add_argument("--sujet", default="")
    b = sp.add_parser("brief"); b.add_argument("--sujet", default=""); b.add_argument("--sortie"); b.add_argument("--court", action="store_true")
    f = sp.add_parser("fiche"); f.add_argument("id")
    c = sp.add_parser("chercher"); c.add_argument("mot")
    sp.add_parser("bilan"); sp.add_parser("valider")
    a = ap.parse_args()
    if a.cmd == "etape":
        print(bloc_etape(a.n, parse_sujet(a.sujet)))
    elif a.cmd == "valider":
        sys.exit(1 if valider() else 0)
    else:
        sys.exit({"brief": cmd_brief, "fiche": cmd_fiche, "chercher": cmd_chercher, "bilan": cmd_bilan}[a.cmd](a) or 0)


if __name__ == "__main__":
    main()
