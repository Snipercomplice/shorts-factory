#!/usr/bin/env python3
"""Un chiffre, un endroit : contrôle que le dépôt ne dit pas deux choses sur la même règle.

  python3 tools/coherence.py            # 0 = aucune contradiction ; 1 = la liste, avec le fichier fautif
  python3 tools/coherence.py --essai    # prouve que chaque contrôle sait échouer (contradictions injectées en mémoire)

À lancer avant toute fusion qui touche une règle, la recette, le rythme, le créneau, le verrou ou la file des sujets
(CLAUDE.md). Né du ménage du 8/12/2026 : la durée d'un Reel s'écrivait en quatre versions, le rythme en quatre, le
calendrier proposait deux créneaux sur trois hors du créneau en vigueur, et sept sorties sur neuf étaient parties
verrou levé sans être comptées.

Où chaque chose s'écrit, une seule fois :
  - repère de mots et de durée d'un Reel : editorial/en_vigueur.json → reperes.film (la recette le cite, les outils le lisent) ;
  - rythme de sortie                      : config/publication.json → rythme ;
  - créneau par défaut et raison hors créneau : config/publication.json → creneau_defaut (R28) ;
  - ce qui bloque l'export ou reste un avis : editorial/regles_film.json → champ « verrou » de chaque règle ;
  - passages outre                        : mesures/passages_outre.csv (tools/passages_outre.py, écrit par tools/export.sh) ;
  - sujets déjà en épisode                : dossiers episodes/ et « deja_episodes » de sujets/file_sujets.json.

Contrôles :
  repère   en_vigueur.json, recette.md (étape 6) et moteur_scripts.py disent le même nombre de mots et la même durée ;
  rythme   aucun autre fichier n'écrit un nombre de Reels par jour différent de la config ;
  créneau  R28, la recette et en_vigueur.json citent le créneau de la config ; le calendrier ne propose rien en dehors ;
  sorties  aucune sortie hors créneau sans raison écrite depuis l'entrée en vigueur (tools/creneau.py) ;
  règles   chaque règle dit ce que le verrou exige ; « AVIS NON BLOQUANT » dans le texte = « avis » dans le champ ;
  sujets   aucun sujet libre de la file n'a déjà son épisode sans être marqué ;
  journal  tout statut.json qui dit « SANS_VERROU » a sa ligne dans mesures/passages_outre.csv.
Ce script ne juge pas si une règle est bonne : il vérifie qu'elle n'est écrite qu'une fois, ou partout pareil.
"""
import copy, glob, json, os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, "tools"))
P = lambda *a: os.path.join(RACINE, *a)
lire = lambda *a: open(P(*a), encoding="utf-8").read()
VERROUS = ("ligne", "ligne, verdict en avis", "ligne et verdict", "ligne et barre", "ligne et codage", "ligne et mesure")


def c_repere(env, recette, moteur):
    out = []
    rep = (env.get("reperes") or {}).get("film")
    if not rep:
        return ["editorial/en_vigueur.json : « reperes.film » absent (mots, duree_s)"]
    mots, duree = tuple(rep["mots"]), tuple(rep["duree_s"])
    m = re.search(r"repère (\d+)-(\d+) mots, (\d+)-(\d+) s", recette)
    if not m:
        out.append("editorial/recette.md : étape 6 sans « repère N-M mots, N-M s »")
    else:
        if (int(m[1]), int(m[2])) != mots:
            out.append(f"editorial/recette.md dit {m[1]}-{m[2]} mots, en_vigueur.json dit {mots[0]}-{mots[1]}")
        if (int(m[3]), int(m[4])) != duree:
            out.append(f"editorial/recette.md dit {m[3]}-{m[4]} s, en_vigueur.json dit {duree[0]}-{duree[1]}")
    for r in env.get("regles", []):
        for a, b in re.findall(r"(\d+)\s*-\s*(\d+) mots", r):
            if (int(a), int(b)) != mots:
                out.append(f"editorial/en_vigueur.json → regles : « {a}-{b} mots » (repère : {mots[0]}-{mots[1]}) dans « {r[:50]}… »")
        for a in re.findall(r">\s*(\d+) mots", r):
            if int(a) != mots[1]:
                out.append(f"editorial/en_vigueur.json → regles : « > {a} mots » (repère : {mots[1]} au plus) dans « {r[:50]}… »")
    if re.search(r"^MOTS_MIN\s*,\s*MOTS_MAX[^\n]*=\s*\d", moteur, re.M) or 'reperes"]["film"]' not in moteur:
        out.append("tools/moteur_scripts.py : bornes de mots écrites en dur au lieu de lire en_vigueur.json → reperes.film")
    return out


def c_rythme(env, cfg, vue):
    out = []
    ry = cfg.get("rythme") or {}
    if "max_par_jour" not in ry:
        return ["config/publication.json : « rythme.max_par_jour » absent"]
    mx = ry["max_par_jour"]
    if "rythme_max_jour" in env:
        out.append("editorial/en_vigueur.json : « rythme_max_jour » réécrit le rythme (il s'écrit dans config/publication.json → rythme)")
    textes = list(env.get("regles", [])) + [env.get("rythme_note", "")]
    for t in textes:
        for n in re.findall(r"(\d+)\s*(?:Reels?|reels?|sorties?|films?)?\s*(?:par jour|/\s*jour)", t):
            if int(n) != mx:
                out.append(f"editorial/en_vigueur.json : « {n} par jour » (config : {mx}) dans « {t[:50]}… »")
    if "rythme_max_jour" in vue:
        out.append("tools/vue_reels.py lit encore « rythme_max_jour » dans en_vigueur.json")
    return out


def c_creneau(cfg, regles, textes, planning):
    out = []
    c = cfg.get("creneau_defaut")
    if not c:
        return ["config/publication.json : « creneau_defaut » absent"]
    de, a = int(c["de"][:2]), int(c["a"][:2])
    r28 = next((r["regle"] for r in regles if r["id"] == "R28"), "")
    m = re.search(r"entre (\d+) h et (\d+) h", r28)
    if not m or (int(m[1]), int(m[2])) != (de, a):
        out.append(f"editorial/regles_film.json R28 ne cite pas le créneau de la config ({de} h à {a} h)")
    for nom, t in textes.items():
        for x, y in re.findall(r"(\d{1,2})\s*-\s*(\d{1,2}) h Bruxelles", t):
            if (int(x), int(y)) != (de, a):
                out.append(f"{nom} : « {x}-{y} h Bruxelles » (config : {de}-{a} h)")
    if "dans_creneau(" not in planning:
        from creneau import dans_creneau
        from datetime import datetime
        from zoneinfo import ZoneInfo
        aud = ZoneInfo(cfg["fuseau_audience"])
        hors = [s["id"] for s in cfg["creneaux"][: cfg["shorts_par_jour"]]
                if not dans_creneau(datetime.now(aud).replace(hour=int(s["heure"][:2]), minute=int(s["heure"][3:])), c)]
        if hors:
            out.append(f"tools/planning.py propose les créneaux {', '.join(hors)}, hors du créneau par défaut {c['de']}-{c['a']} {c['fuseau']}")
    return out


def c_sorties(lignes):
    return [f"episodes/{ep}/statut.json : sortie hors créneau ({d}) sans « heure_hors_creneau »"
            for ep, v, d in lignes if v == "hors créneau, sans raison"]


def c_regles(regles, verrou):
    out = []
    ids = [r["id"] for r in regles]
    attendu = [f"R{i:02d}" for i in range(1, len(ids) + 1)]
    if ids != attendu:
        out.append(f"editorial/regles_film.json : ids {ids} (attendu R01 à R{len(ids):02d}, une fois chacun, dans l'ordre)")
    for r in regles:
        v = r.get("verrou")
        if v not in VERROUS:
            out.append(f"editorial/regles_film.json {r['id']} : champ « verrou » absent ou inconnu ({v!r})")
            continue
        texte_avis = "AVIS NON BLOQUANT" in r["regle"]
        if texte_avis != ("avis" in v):
            out.append(f"editorial/regles_film.json {r['id']} : le texte dit {'« avis non bloquant »' if texte_avis else 'bloquant'}, le champ « verrou » dit « {v} »")
    if re.search(r'avis\.append\(\s*"R\d\d', verrou) or "en_avis" not in verrou:
        out.append("tools/verrou_regles.py : liste des avis écrite en dur au lieu de lire le champ « verrou »")
    return out


def c_sujets(file, eps):
    import sujets
    out = []
    for c in file["candidats"]:
        if c.get("statut", "libre") != "libre":
            continue
        deja = sujets.deja_en_episode(c, eps)
        rate, _ = sujets.portes(c, set(c.get("scenes", [])), set(), frozenset(), eps)
        if deja and not any(x.startswith("P7") for x in rate):
            out.append(f"sujets/file_sujets.json : « {c['id']} » est libre alors que {', '.join(deja)} existe, et tools/sujets.py ne l'écarte pas")
        for e in c.get("deja_episodes", []):
            if e not in eps:
                out.append(f"sujets/file_sujets.json : « {c['id']} » cite l'épisode {e}, qui n'existe pas")
    return out


def c_journal(statuts, journal):
    notes = {l["episode"] for l in journal if l["controle"] == "verrou"}
    return [f"episodes/{ep}/statut.json dit « SANS_VERROU » et mesures/passages_outre.csv n'a pas de ligne « verrou » pour lui"
            for ep, s in sorted(statuts.items()) if "SANS_VERROU" in json.dumps(s, ensure_ascii=False) and ep not in notes]


def donnees():
    import creneau, passages_outre
    env = json.loads(lire("editorial", "en_vigueur.json"))
    cfg = json.loads(lire("config", "publication.json"))
    regles = json.loads(lire("editorial", "regles_film.json"))["regles"]
    statuts = {os.path.basename(os.path.dirname(f)): json.load(open(f, encoding="utf-8"))
               for f in glob.glob(P("episodes", "*", "statut.json"))}
    eps = sorted(e for e in os.listdir(P("episodes")) if os.path.isdir(P("episodes", e)))
    return {"env": env, "cfg": cfg, "regles": regles, "statuts": statuts, "eps": eps,
            "recette": lire("editorial", "recette.md"), "moteur": lire("tools", "moteur_scripts.py"),
            "vue": lire("tools", "vue_reels.py"), "planning": lire("tools", "planning.py"),
            "verrou": lire("tools", "verrou_regles.py"), "file": json.loads(lire("sujets", "file_sujets.json")),
            "sorties": creneau.bilan(), "journal": passages_outre.lire()}


def controles(d):
    textes = {"editorial/recette.md": d["recette"], "editorial/en_vigueur.json": json.dumps(d["env"], ensure_ascii=False)}
    return [("repère", c_repere(d["env"], d["recette"], d["moteur"])),
            ("rythme", c_rythme(d["env"], d["cfg"], d["vue"])),
            ("créneau", c_creneau(d["cfg"], d["regles"], textes, d["planning"])),
            ("sorties", c_sorties(d["sorties"])),
            ("règles", c_regles(d["regles"], d["verrou"])),
            ("sujets", c_sujets(d["file"], d["eps"])),
            ("journal", c_journal(d["statuts"], d["journal"]))]


def essai(d):
    """Chaque contrôle doit échouer quand on lui injecte la contradiction qu'il garde : sinon il ne prouve rien."""
    def casse(nom, change):
        x = copy.deepcopy(d)
        change(x)
        return nom, dict(controles(x))[nom]
    cas = [
        casse("repère", lambda x: x["env"]["reperes"]["film"].update(mots=[55, 72])),
        casse("repère", lambda x: x["env"]["regles"].append("Film : 5 temps, 24-27 s, 55-72 mots")),
        casse("repère", lambda x: x.update(moteur="MOTS_MIN, MOTS_MAX, MOTS_PHRASE_MAX = 55, 72, 18\n")),
        casse("rythme", lambda x: x["env"].update(rythme_max_jour=24)),
        casse("rythme", lambda x: x["env"]["regles"].append("programme seul les acceptés, 4 par jour au plus")),
        casse("créneau", lambda x: x["cfg"]["creneau_defaut"].update(de="12:00")),
        casse("créneau", lambda x: x.update(planning="# calendrier sans filtre")),
        casse("sorties", lambda x: x["sorties"].append(("en_epXX", "hors créneau, sans raison", "09/12 23:00"))),
        casse("règles", lambda x: x["regles"][1].update(verrou="ligne")),
        casse("règles", lambda x: x["regles"][3].pop("verrou")),
        casse("sujets", lambda x: x["file"]["candidats"].append({"id": "zz", "statut": "libre", "deja_episodes": ["en_ep999_absent"]})),
        casse("journal", lambda x: x["statuts"].update(en_epXX={"video": "export avec SANS_VERROU"})),
    ]
    rates = [(nom, i) for i, (nom, res) in enumerate(cas, 1) if not res]
    for i, (nom, res) in enumerate(cas, 1):
        print(f"  {'ok   ' if res else 'ÉCHEC'} cas {i:>2} ({nom}) : {res[0][:110] if res else 'contradiction injectée non vue'}")
    return rates


if __name__ == "__main__":
    d = donnees()
    if "--essai" in sys.argv:
        rates = essai(d)
        print(f"{len(rates)} contrôle(s) aveugle(s) sur 12 cas" if rates else "12 contradictions injectées, 12 vues")
        sys.exit(1 if rates else 0)
    total = 0
    for nom, res in controles(d):
        print(f"{'ok        ' if not res else 'CONTREDIT '}{nom}")
        for r in res:
            print(f"    - {r}")
        total += len(res)
    print(f"{total} contradiction(s)")
    sys.exit(1 if total else 0)
