#!/usr/bin/env python3
"""Codage des traits de fabrication AVANT la sortie (méta-audit du 6/12, action 6 ; R27).

Le codage fait après coup, en connaissant les vues, a fabriqué des règles (« hiver 7 sur 14 », gros plan) qui fondent à
période égale. Seul un codage écrit avant la sortie peut dire si un trait compte. Le pitch code les traits ;
tools/verrou_regles.py refuse l'export d'un film sans sa ligne ici. Au 20e Reel codé : `bilan` (test exact de Fisher).

Usage :
  python3 tools/codage_prealable.py ajouter <episode> <dossier_film> --gros-plan o --lumiere n --geste o --mouvement o [--hiver o]
          --pause-prediction o --type-hook prediction [--type-fin boucle] [--promesse-serie <episode>] [--source-promesse <lien>]
      gros-plan : l'objet en cause en gros plan à 0 s ; lumiere : scène éclairée par l'objet ou sa source ;
      geste : geste ordinaire de tous les jours (et non accident rare) ; mouvement : quelque chose bouge dans 0-3 s ;
      hiver : sujet lié au froid (facultatif, pour retester la saison sans biais).
      Colonnes de la V2 (refonte du 8/12/2026, cahier de h §7 R27 et §8 ; en vigueur depuis le 9/12/2026) :
      pause-prediction : une pause de prédiction de 0,5 à 1 s suit la question (o / n) ;
      type-hook : connaissance, sequence, prediction, affirmation ou savoir_interdit (l'écart que l'ouverture ouvre) ;
      type-fin : serie (« Tomorrow: » ou « Next: »), boucle ou save ; promesse-serie : l'épisode promis ;
      source-promesse : le lien de la source du sujet promis. Ces trois-là se lisent dans
      episodes/<episode>/publication.json → serie.suite quand il existe (seul endroit où la fin s'écrit) ; donnés à la
      main, ils doivent dire la même chose, sinon refus. Sans promesse : « - ».
      Refusé si le Reel a déjà un relevé dans mesures/stats_reels.csv (codage après sortie).
  python3 tools/codage_prealable.py bilan       # par trait : percées avec / sans, p de Fisher ; par type de hook et de fin : le compte
  python3 tools/codage_prealable.py --essai     # prouve chaque refus sur un dépôt de bac à sable
Écrit mesures/codage_prealable.csv (à committer avec le pitch). Le fichier ne se réécrit pas : `ajouter` écrit une ligne
de plus, la dernière ligne d'un épisode est celle qui compte. Les lignes d'avant la V2 n'ont pas les colonnes neuves :
elles se lisent vides, « non codé », et ne sont pas complétées après coup.
Percée du bilan : 10 000 vues à H+24, sur Instagram ou sur Facebook (verdict officiel, tools/double_lecture.py).
"""
import argparse, csv, datetime as dt, json, math, os, re, shutil, sys, tempfile

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRAITS = ["gros_plan", "lumiere", "geste", "mouvement", "hiver"]
TRAITS_V2 = ["pause_prediction"]
HOOKS = ["connaissance", "sequence", "prediction", "affirmation", "savoir_interdit"]
FINS = ["serie", "boucle", "save"]
V2 = ["pause_prediction", "type_hook", "type_fin", "promesse_serie", "source_promesse"]
CHAMPS = ["date_codage", "episode", "dossier"] + TRAITS + V2
fichier = lambda racine=RACINE: os.path.join(racine, "mesures", "codage_prealable.csv")


def tout(racine=RACINE):
    f = fichier(racine)
    return list(csv.DictReader(open(f, encoding="utf-8"))) if os.path.exists(f) else []


def lignes(racine=RACINE):
    """Une ligne par épisode : la dernière écrite."""
    return list({l["episode"]: l for l in tout(racine)}.values())


def deja_sorti(ep, racine=RACINE):
    st = os.path.join(racine, "mesures", "stats_reels.csv")
    return os.path.exists(st) and any(r["episode"] == ep and r["vues"] for r in csv.DictReader(open(st, encoding="utf-8")))


def fin_ecrite(ep, racine=RACINE):
    """→ (type_fin, promesse_serie, source_promesse) lus dans publication.json → serie.suite, ou None s'il n'y est pas."""
    try:
        suite = json.load(open(os.path.join(racine, "episodes", ep, "publication.json"), encoding="utf-8"))["serie"]["suite"]
    except (OSError, ValueError, KeyError, TypeError):
        return None
    if not isinstance(suite, dict):
        return None
    if suite.get("fin") in ("boucle", "save"):
        return suite["fin"], "-", "-"
    if suite.get("episode"):
        return "serie", str(suite["episode"]), str(suite.get("source") or "")
    return None


def fisher(a, b, c, d):
    """p bilatéral du test exact de Fisher pour [[a, b], [c, d]]."""
    n, r1, c1 = a + b + c + d, a + b, a + c
    def p(x):
        return math.comb(r1, x) * math.comb(n - r1, c1 - x) / math.comb(n, c1)
    p0 = p(a)
    return min(1.0, sum(p(x) for x in range(max(0, c1 - (n - r1)), min(r1, c1) + 1) if p(x) <= p0 + 1e-12))


def bilan():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import double_lecture as dl
    ser, _ = dl.charger()
    perce = {l["episode"]: dl.lecture(ser, l["episode"])["percee_h24"] for l in lignes()}
    codes = [l for l in lignes() if perce[l["episode"]] is not None]
    print(f"{len(codes)} Reels codés avant sortie avec un verdict à H+24 (bilan prévu au 20e)")
    testes = 0
    for t in TRAITS + TRAITS_V2:
        tab = [[0, 0], [0, 0]]
        for l in codes:
            if l.get(t) in ("o", "n"):
                tab[l[t] == "n"][0 if perce[l["episode"]] else 1] += 1
        (a, b), (c, d) = tab
        if a + b + c + d:
            testes += 1
            print(f"  {t:<16} avec : {a}/{a+b} percées ; sans : {c}/{c+d} ; p = {fisher(a, b, c, d):.3f}")
    if testes:
        print(f"  ({testes} traits testés : seul un p sous {0.05 / testes:.3f} compte, correction de Bonferroni)")
    for t in ("type_hook", "type_fin"):
        par = {}
        for l in codes:
            if l.get(t):
                par.setdefault(l[t], [0, 0])
                par[l[t]][0] += bool(perce[l["episode"]]); par[l[t]][1] += 1
        if par:
            print(f"  {t} (lecture d'observation, sans test) : " + " ; ".join(f"{k} {a}/{n}" for k, (a, n) in sorted(par.items())))
    anciens = sum(1 for l in lignes() if not l.get("type_fin"))
    if anciens:
        print(f"  {anciens} ligne(s) d'avant la V2, sans les colonnes neuves : non codées, laissées telles quelles")


def ajouter(a, racine=RACINE):
    """Ajoute la ligne ; lève ValueError avec le motif du refus."""
    if deja_sorti(a["episode"], racine):
        raise ValueError(f"{a['episode']} a déjà des relevés ; le codage se fait avant la sortie")
    for t in TRAITS[:4] + TRAITS_V2:
        if a.get(t) not in ("o", "n"):
            raise ValueError(f"--{t.replace('_', '-')} : o ou n")
    if a.get("hiver") not in ("o", "n", None, ""):
        raise ValueError("--hiver : o ou n")
    if a.get("type_hook") not in HOOKS:
        raise ValueError(f"--type-hook : {', '.join(HOOKS)}")
    ecrit, main_ = fin_ecrite(a["episode"], racine), (a.get("type_fin"), a.get("promesse_serie"), a.get("source_promesse"))
    if ecrit:
        for nom, e, m in zip(("type-fin", "promesse-serie", "source-promesse"), ecrit, main_):
            if m not in (None, "", e):
                raise ValueError(f"--{nom} « {m} » contredit episodes/{a['episode']}/publication.json → serie.suite (« {e} ») : la fin s'écrit là")
        fin, promis, source = ecrit
    else:
        fin, promis, source = main_[0], main_[1] or "-", main_[2] or "-"
    if fin not in FINS:
        raise ValueError(f"type de fin absent : --type-fin {', '.join(FINS)}, ou publication.json → serie.suite")
    if fin == "serie":
        if not re.fullmatch(r"[a-z]{2}_[a-z0-9]+_[a-z0-9_]+", promis or ""):
            raise ValueError("fin « serie » : --promesse-serie <episode promis> (ex. en_ep145_hatchopen)")
        if not re.match(r"https?://\S+", source or ""):
            raise ValueError("fin « serie » : --source-promesse <lien de la source du sujet promis>")
    elif (promis, source) != ("-", "-"):
        raise ValueError(f"fin « {fin} » : pas de promesse ni de source (« - »)")
    ligne = dict(date_codage=a.get("date") or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), episode=a["episode"],
                 dossier=os.path.basename(a["dossier"].rstrip("/")), **{t: a.get(t) or "" for t in TRAITS},
                 pause_prediction=a["pause_prediction"], type_hook=a["type_hook"], type_fin=fin, promesse_serie=promis, source_promesse=source)
    f = fichier(racine)
    nl = "\n"
    if not os.path.exists(f):
        os.makedirs(os.path.dirname(f), exist_ok=True)
        open(f, "w", encoding="utf-8", newline="").write(",".join(CHAMPS) + nl)
    else:
        texte = open(f, encoding="utf-8", newline="").read()
        nl = "\r\n" if "\r\n" in texte else "\n"       # le fichier garde ses fins de ligne : les lignes d'avant ne changent pas d'un octet
        tete, _, reste = texte.partition(nl)
        if tete.split(",") != CHAMPS:               # en-tête d'avant la V2 : seule la première ligne change
            if tete.split(",") != CHAMPS[:len(tete.split(","))]:
                raise ValueError(f"en-tête de {os.path.relpath(f, racine)} inattendu : {tete}")
            open(f, "w", encoding="utf-8", newline="").write(",".join(CHAMPS) + nl + reste)
        if texte and not texte.endswith(nl):
            open(f, "a", encoding="utf-8", newline="").write(nl)
    with open(f, "a", encoding="utf-8", newline="") as h:
        csv.DictWriter(h, CHAMPS, lineterminator=nl).writerow(ligne)
    return ligne


def essai():
    d = tempfile.mkdtemp(prefix="codage_essai_")
    os.makedirs(os.path.join(d, "mesures")); os.makedirs(os.path.join(d, "episodes", "en_ep901_promis"))
    anciennes = ("date_codage,episode,dossier,gros_plan,lumiere,geste,mouvement,hiver\r\n"      # fins de ligne du vrai fichier (CRLF)
                 "2026-12-07T07:52Z,en_ep124_coatharness,manteau_harnais,o,o,o,o,o\r\n2026-12-07T07:52Z,en_ep125_wheeldistance,siege_volant,n,n,o,o,n\r\n")
    open(fichier(d), "w", encoding="utf-8", newline="").write(anciennes)
    open(os.path.join(d, "mesures", "stats_reels.csv"), "w").write("releve,episode,plateforme,heures,vues\n2026-12-07T15:00+00:00,en_ep124_coatharness,instagram,1.5,1775\n")
    base = dict(episode="en_ep900_ref", dossier="essais/ref/", gros_plan="o", lumiere="n", geste="o", mouvement="o",
                pause_prediction="o", type_hook="prediction", type_fin="boucle", date="2026-12-09T09:00Z")
    def refuse(nom, mots, **chg):
        try:
            ajouter({**base, **chg}, d)
            return nom, False
        except ValueError as ex:
            return nom, mots in str(ex)
    cas = [refuse("Reel déjà sorti : refusé", "avant la sortie", episode="en_ep124_coatharness"),
           refuse("pause de prédiction non codée : refusé", "pause-prediction", pause_prediction=None),
           refuse("type de hook absent : refusé", "type-hook", type_hook=None),
           refuse("type de hook inconnu : refusé", "type-hook", type_hook="choc"),
           refuse("type de fin absent, pas de publication.json : refusé", "type de fin", type_fin=None),
           refuse("fin « serie » sans épisode promis : refusé", "promesse-serie", type_fin="serie"),
           refuse("fin « serie » sans source : refusé", "source-promesse", type_fin="serie", promesse_serie="en_ep901_promis"),
           refuse("fin « boucle » avec une promesse : refusé", "pas de promesse", promesse_serie="en_ep901_promis")]
    l = ajouter(base, d)
    lus = tout(d)
    cas += [("film V2 codé : fin boucle, promesse « - »", (l["type_fin"], l["promesse_serie"], l["source_promesse"]) == ("boucle", "-", "-")),
            ("les lignes d'avant la V2 restent telles quelles, octet pour octet", open(fichier(d), encoding="utf-8", newline="").read().split("\r\n", 1)[1].startswith(anciennes.split("\r\n", 1)[1])),
            ("elles se relisent, colonnes neuves vides", [x["episode"] for x in lus[:2]] == ["en_ep124_coatharness", "en_ep125_wheeldistance"]
             and lus[1]["gros_plan"] == "n" and not lus[0].get("type_fin")),
            ("l'en-tête porte les colonnes de la V2", open(fichier(d), encoding="utf-8").readline().strip().split(",") == CHAMPS)]
    os.makedirs(os.path.join(d, "episodes", "en_ep902_serie"))
    json.dump({"serie": {"nom": "WHAT YOUR CAR HIDES", "n": 2, "suite": {"episode": "en_ep901_promis", "mot": "Next", "source": "https://exemple.org/notice"}}},
              open(os.path.join(d, "episodes", "en_ep902_serie", "publication.json"), "w"))
    l2 = ajouter({**base, "episode": "en_ep902_serie", "type_fin": None}, d)
    cas += [("la fin se lit dans publication.json → serie.suite", (l2["type_fin"], l2["promesse_serie"], l2["source_promesse"]) == ("serie", "en_ep901_promis", "https://exemple.org/notice")),
            refuse("fin donnée à la main qui contredit publication.json : refusé", "contredit", episode="en_ep902_serie", type_fin="boucle")]
    ajouter({**base, "type_hook": "affirmation", "date": "2026-12-09T10:00Z"}, d)
    cas += [("recodage avant la sortie : une ligne de plus, la dernière compte", len(tout(d)) == 5 and len(lignes(d)) == 4
             and next(x for x in lignes(d) if x["episode"] == "en_ep900_ref")["type_hook"] == "affirmation")]
    shutil.rmtree(d, ignore_errors=True)
    rates = sum(not ok for _, ok in cas)
    for nom, ok in cas:
        print(f"  {'ok   ' if ok else 'ÉCHEC'} {nom}")
    print(f"codage préalable : {len(cas) - rates} sur {len(cas)} comme attendu")
    return 1 if rates else 0


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "bilan":
        return bilan()
    if len(sys.argv) > 1 and sys.argv[1] == "--essai":
        sys.exit(essai())
    ap = argparse.ArgumentParser(usage=__doc__)
    ap.add_argument("action", choices=["ajouter"]); ap.add_argument("episode"); ap.add_argument("dossier")
    for t in TRAITS + TRAITS_V2:
        ap.add_argument("--" + t.replace("_", "-"), choices=["o", "n"], required=(t != "hiver"))
    ap.add_argument("--type-hook", choices=HOOKS, required=True)
    ap.add_argument("--type-fin", choices=FINS)
    ap.add_argument("--promesse-serie")
    ap.add_argument("--source-promesse")
    a = vars(ap.parse_args())
    try:
        l = ajouter(a)
    except ValueError as ex:
        sys.exit(f"refusé : {ex}")
    print(f"codé : {l['episode']} ({l['dossier']}) · hook {l['type_hook']} · fin {l['type_fin']}"
          + (f" · promet {l['promesse_serie']}" if l["type_fin"] == "serie" else "") + f" · pause de prédiction {l['pause_prediction']}")


if __name__ == "__main__":
    main()
