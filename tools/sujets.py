#!/usr/bin/env python3
"""Choisir des sujets forts (h 1/11 : « il faut que les SUJETS soient vraiment bien »).

La file `sujets/file_sujets.json` porte chaque sujet candidat ; ce script la contrôle par le CODE (portes mesurables),
la classe avec ce que nos stats disent de chaque type de sujet, et donne à la routine le prochain sujet à soumettre au
juge indépendant (`tools/juges.py sujet`). Le juge garde le jugement ; le code garde ce qui se compte.

  python3 tools/sujets.py --bilan            # par type de sujet : % regardé et partages ‰ médians (Instagram, ≥ 20 h)
  python3 tools/sujets.py                    # file classée, portes passées ou non, et pourquoi
  python3 tools/sujets.py --prochain         # 1er sujet éligible + la proposition à donner au juge (code 1 = aucun)
  python3 tools/sujets.py --table            # réécrit la table classée dans episodes/CATALOGUE.md (entre les balises)
  python3 tools/sujets.py --rejeter <id> "raison"     # le juge ou h a dit non : sort de la file (statut rejeté)
  python3 tools/sujets.py --accepter <id> "9/12 10:15 « oui »"   # h a dit oui à un sujet proposé : date, heure, ses mots
  python3 tools/sujets.py --fait <id> <episode_id>    # publié : sort de la file, type ajouté aux faits
  python3 tools/sujets.py --essai            # essais sur une copie de la file (0 = tout rend comme attendu)
  FILE_SUJETS=/chemin/copie.json python3 tools/sujets.py …     # travailler sur une copie de la file

Portes (toutes obligatoires, brief §0) :
  P1 champs remplis : fausse intuition, preuve que la croyance est répandue, perte chiffrée, destinataire, erreur du
     raton laveur, au moins une source ;
  P2 grille S+E+D+I ≥ 10 sur 12, E ≥ 2, D ≥ 2 ; H (le raton peut FAIRE l'erreur et la SUBIR) ≥ 2 ;
  P3 perte visible : nature corps / voiture / argent ET montrée à 0 s (`a_0s`) ;
  P4 action comique connue de flat2d (pride, slip, splash, smoke, thrown, sweat) ;
  P5 scènes présentes dans studio/flat2d/SCENES.md §1 ; une scène manquante = « attend scène » (ligne à mettre dans
     episodes/scenes_a_faire.md) ;
  P6 espacement : aucun des 3 derniers épisodes publiés dans `proche_de` (numéros d'épisode ou id de candidats faits) ;
     seule P6 en défaut = « à espacer », le sujet revient de lui-même ;
  P7 doublon (ménage du 8/12) : un sujet libre qui a déjà son dossier d'épisode (episodes/<langue>_epNN_<id>, quel que
     soit son état : publié, en attente de h, planche bloquée, refusé) ou que sa ligne déclare fait sous un autre nom
     (« deja_episodes » : ["en_ep49_hotwater"]) n'est jamais proposé : état « DÉJÀ EN ÉPISODE ». Le rouvrir = une
     décision de h, puis un nouvel id.
Films Canvas de la série (V2, 9/12) : un candidat `"chaine": "canvas"` se dessine à la main, il ne passe donc ni P4 ni
  P5 (action et scènes de flat2d : sans objet) et ne reçoit pas le bonus par type (mesuré sur les shorts flat2d
  d'octobre). Sa perte peut être une panne sur place (`"nature": "panne"`, recette V2, étape 1). Il entre avec le statut
  « proposé » et le nom de sa fiche (`lot`, `fiche` dans editorial/selection/) : état « ATTEND H », jamais rendu par
  `--prochain` tant que h n'a pas dit oui. `--accepter` recopie la date, l'heure et les mots de h dans `oui_h` et passe
  le sujet à « libre ». La note S/E/D/I/H est celle de l'auteur : le juge sujet (fil séparé) ne la voit pas. Son
  verdict se rend avant le oui de h : `python3 tools/juges.py sujet sujets/lots/<lot>/<id> "$(python3 tools/sujets.py
  --proposition <id>)"` ; la table et `--prochain` l'affichent. Il informe h, il ne remplace pas son oui.
P6 lit les trois derniers épisodes sortis dans les `statut.json` (`publish_at`), plus dans « faits » (arrêté à l'ép. 32).
Score = S+E+D+I + H + bonus mesuré du type (+1 meilleur % regardé, +1 meilleurs partages, −1 pire % regardé ; n ≥ 2).
Confiance du bonus : faible (1 Reel par sujet, partages comptés à l'unité) ; il se recalcule seul à chaque relevé."""
import csv, json, os, re, shutil, statistics, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verrou_regles   # accord_ecrit (date, heure, mots de h), statuts des épisodes sortis

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.environ.get("FILE_SUJETS") or os.path.join(ROOT, "sujets/file_sujets.json")
STATS = os.path.join(ROOT, "mesures/stats_reels.csv")
SCENES = os.path.join(ROOT, "studio/flat2d/SCENES.md")
CATALOGUE = os.path.join(ROOT, "episodes/CATALOGUE.md")
ACTIONS = {"pride", "slip", "splash", "smoke", "thrown", "sweat"}
PERTES = {"corps", "voiture", "argent"}          # flat2d (brief §0) ; un film Canvas admet aussi « panne » (recette V2)


def canvas(c):
    return c.get("chaine") == "canvas"
DEBUT, FIN = "<!-- sujets.py:debut -->", "<!-- sujets.py:fin -->"


def charger():
    return json.load(open(FILE, encoding="utf-8"))


def sauver(d):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")


def duree_voix(ep):
    p = os.path.join(ROOT, "episodes", ep, "voix.mp3")
    if not os.path.exists(p):
        return None
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                             capture_output=True, text=True, timeout=20).stdout.strip()
        return float(out) if out else None
    except Exception:
        return None


def mesures_par_episode(min_heures=20):
    """Dernier relevé Instagram de chaque épisode ayant au moins min_heures : % regardé et partages ‰."""
    if not os.path.exists(STATS):
        return {}
    last = {}
    for r in csv.DictReader(open(STATS, encoding="utf-8")):
        if r.get("plateforme") != "instagram" or r.get("erreur") or not r.get("vues"):
            continue
        try:
            h, vues = float(r["heures"]), int(r["vues"])
        except ValueError:
            continue
        if h >= min_heures and vues > 0:
            last[r["episode"]] = r
    res = {}
    for ep, r in last.items():
        d = duree_voix(ep)
        pct = 100 * float(r["duree_moy_s"]) / d if d and r.get("duree_moy_s") else None
        res[ep] = {"pct": pct, "pm": 1000 * int(r["partages"] or 0) / int(r["vues"]), "vues": int(r["vues"])}
    return res


def bilan(d):
    par = {}
    m = mesures_par_episode()
    for ep, t in d["faits"].items():
        if ep in m:
            par.setdefault(t, []).append(m[ep])
    out = {}
    for t, xs in par.items():
        pcts = [x["pct"] for x in xs if x["pct"] is not None]
        out[t] = {"n": len(xs), "pct": statistics.median(pcts) if pcts else None,
                  "pm": statistics.median(x["pm"] for x in xs)}
    return out


def bonus(b):
    ok = {t: v for t, v in b.items() if v["n"] >= 2 and v["pct"] is not None}
    bon = {t: 0 for t in b}
    if len(ok) >= 2:
        bon[max(ok, key=lambda t: ok[t]["pct"])] += 1
        bon[min(ok, key=lambda t: ok[t]["pct"])] -= 1
        bon[max(ok, key=lambda t: ok[t]["pm"])] += 1
    return bon


def texte_bilan(d, b=None):
    b = b or bilan(d)
    bon = bonus(b)
    lignes = ["| Type | n | % regardé médian | partages ‰ médian | bonus |", "|---|---|---|---|---|"]
    for t, v in sorted(b.items(), key=lambda kv: -(kv[1]["pct"] or 0)):
        pct = f"{v['pct']:.0f} %" if v["pct"] is not None else "?"
        lignes.append(f"| {t} | {v['n']} | {pct} | {v['pm']:.1f} | {bon.get(t, 0):+d} |")
    lignes.append("Instagram, dernier relevé ≥ 20 h, % = durée moyenne ÷ durée de la voix. Confiance faible (n petit, "
                  "partages à l'unité) : sert à départager, jamais à imposer un sujet.")
    return "\n".join(lignes)


def scenes_dispo():
    txt = open(SCENES, encoding="utf-8").read()
    m = re.search(r"^## 1\..*?(?=^## 2\.)", txt, re.S | re.M)
    return set(re.findall(r"^\|[^|\n]*\|\s*`(\w+)`", m.group(0) if m else txt, re.M))


def derniers_publies(d, n=3):
    """Numéros des n derniers épisodes sortis : lus dans les statut.json (publish_at) ; à défaut, dans « faits »."""
    sortis = []
    for eid, st in verrou_regles._statuts(ROOT):
        m, t = re.search(r"ep(\d+)", eid), verrou_regles._instant(st.get("publish_at"))
        if m and t and verrou_regles._sorti(st):
            sortis.append((t, int(m.group(1))))
    if sortis:
        return {num for _, num in sorted(sortis, reverse=True)[:n]}
    nums = sorted((int(re.search(r"ep(\d+)", e).group(1)) for e in d["faits"] if re.search(r"ep(\d+)", e)), reverse=True)
    return set(nums[:n])


def episodes_existants():
    d = os.path.join(ROOT, "episodes")
    return sorted(e for e in os.listdir(d) if os.path.isdir(os.path.join(d, e)))


def deja_en_episode(c, eps):
    """Dossiers d'épisode qui portent déjà ce sujet : même id en fin de nom, ou cités dans « deja_episodes »."""
    fin = lambda e: re.sub(r"^[a-z]{2}_(ep|hn)\d+_", "", e)
    return sorted({e for e in eps if fin(e) == c["id"]} | {e for e in c.get("deja_episodes", []) if e in eps})


def portes(c, scenes, recents, ids_recents=frozenset(), eps=()):
    """Liste des portes échouées (vide = éligible) et une marque « attend scène » à part."""
    rate = []
    deja = deja_en_episode(c, eps)
    if deja:
        rate.append(f"P7 déjà en épisode : {', '.join(deja)}")
    for champ in ("fausse_intuition", "preuve_croyance", "destinataire", "erreur_raton"):
        if not str(c.get(champ, "")).strip():
            rate.append(f"P1 {champ} vide")
    perte = c.get("perte") or {}
    if not str(perte.get("chiffre", "")).strip():
        rate.append("P1 perte sans chiffre")
    if not c.get("sources"):
        rate.append("P1 aucune source")
    g = sum(int(c.get(k, 0)) for k in "SEDI")
    if g < 10:
        rate.append(f"P2 grille {g}/12 < 10")
    for k in ("E", "D", "H"):
        if int(c.get(k, 0)) < 2:
            rate.append(f"P2 {k} = {c.get(k, 0)} < 2")
    if perte.get("nature") not in (PERTES | {"panne"} if canvas(c) else PERTES) or not perte.get("a_0s"):
        rate.append("P3 perte pas visible à 0 s")
    if not canvas(c):   # P4 et P5 : action et scènes de flat2d, sans objet pour un film dessiné en Canvas
        if c.get("action") not in ACTIONS:
            rate.append(f"P4 action « {c.get('action')} » inconnue")
        manque = [s for s in c.get("scenes", []) if s not in scenes]
        if manque:
            rate.append(f"P5 scène(s) absente(s) : {', '.join(manque)}")
    prox = c.get("proche_de") or []
    proche = (recents & {x for x in prox if isinstance(x, int)}) | (ids_recents & {x for x in prox if isinstance(x, str)})
    if proche:
        rate.append(f"P6 trop proche des ép. {sorted(proche)}")
    attend = c.get("scene_manquante")
    return rate, attend


def classer(d):
    b = bilan(d)
    bon = bonus(b)
    scenes, recents, eps = scenes_dispo(), derniers_publies(d), episodes_existants()
    ids_recents = {c["id"] for c in d["candidats"] if c.get("statut") == "fait"
                   and int((re.search(r"ep(\d+)", c.get("episode", "")) or [0, 0])[1]) in recents}
    rangs = []
    for c in d["candidats"]:
        if c.get("statut", "libre") not in ("libre", "proposé"):
            continue
        rate, attend = portes(c, scenes, recents, ids_recents, eps)
        score = sum(int(c.get(k, 0)) for k in "SEDIH") + (0 if canvas(c) else bon.get(c.get("type"), 0))
        if c.get("statut") == "proposé" and not any(x.startswith("P7") for x in rate):
            etat = "ATTEND H"      # lot soumis à h : ni oui ni non pour l'instant
        elif canvas(c) and not verrou_regles.accord_ecrit(c.get("oui_h")):
            etat, rate = "REFUSÉ", rate + ["oui de h absent ou sans date, heure et mots entre « » (--accepter)"]
        elif not rate:
            etat = "ATTEND SCÈNE" if attend else "ÉLIGIBLE"
        else:
            etat = ("DÉJÀ EN ÉPISODE" if any(x.startswith("P7") for x in rate)
                    else "À ESPACER" if all(x.startswith("P6") for x in rate) else "REFUSÉ")
        rangs.append({"c": c, "score": score, "rate": rate, "attend": attend, "etat": etat})
    ordre = {"ÉLIGIBLE": 0, "ATTEND H": 1, "À ESPACER": 2, "ATTEND SCÈNE": 3, "REFUSÉ": 4, "DÉJÀ EN ÉPISODE": 5}
    rangs.sort(key=lambda r: (ordre[r["etat"]], -r["score"]))
    return rangs, b


def verdict_juge(c):
    """Verdict du juge sujet rendu sur un sujet de lot (sujets/lots/<lot>/<id>/critique_sujet.json), en une phrase."""
    f = os.path.join(ROOT, "sujets", "lots", str(c.get("lot", "")), c["id"], "critique_sujet.json")
    if not c.get("lot") or not os.path.exists(f):
        return "juge sujet : pas rendu"
    v = json.load(open(f, encoding="utf-8"))
    g = v.get("grille") or {}
    return f"juge sujet ({(v.get('_meta') or {}).get('modele', '?')}) : {'passe' if v.get('ok') else 'recalé'}, {g.get('total', '?')}/12"


def proposition(c):
    if canvas(c):
        return (f"Title: {c['titre']}\nMechanism: {c['mecanisme']}\nWhat most people believe: {c['fausse_intuition']}\n"
                f"Evidence the belief is widespread: {c['preuve_croyance']}\nWho lives this, this week: {c.get('qui', '')}\n"
                f"Loss for the viewer: {c['perte']['nature']}, {c['perte']['chiffre']}\n"
                f"Who the viewer sends it to: {c['destinataire']}\n"
                f"The raccoon (he talks, says \"I\", made the mistake himself and pays for it on screen): {c['erreur_raton']}\n"
                f"Opening image at 0 s: {c.get('ouverture_0s', '')}\nThe one gesture that fixes it: {c.get('geste', '')}\n"
                f"Known limit, stated by the author: {c.get('limite', '')}\nSources: {'; '.join(c['sources'])}")
    return (f"Title: {c['titre']}\nMechanism: {c['mecanisme']}\nWhat most people believe: {c['fausse_intuition']}\n"
            f"Evidence the belief is widespread: {c['preuve_croyance']}\nLoss for the viewer: {c['perte']['nature']}, "
            f"{c['perte']['chiffre']}\nWho the viewer sends it to: {c['destinataire']}\n"
            f"Raccoon hero (does the mistake, then suffers it): {c['erreur_raton']} (action {c['action']})\n"
            f"Scenes: {', '.join(c['scenes'])}\nSources: {'; '.join(c['sources'])}")


def table(rangs):
    l = ["| Rang | Sujet (id) | Type | S | E | D | I | H | Score | État | Raton laveur / remarque |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rangs, 1):
        c = r["c"]
        if r["etat"] == "ATTEND H":
            rem = (f"lot {c.get('lot', '?')} soumis à h ; {verdict_juge(c)}"
                   + (" ; sous les portes : " + "; ".join(r["rate"]) if r["rate"] else ""))
        else:
            rem = c["erreur_raton"] if r["etat"] == "ÉLIGIBLE" else ("; ".join(r["rate"]) or f"scène : {r['attend']}")
        l.append(f"| {i} | {c['titre']} (`{c['id']}`) | {c['type']} | {c['S']} | {c['E']} | {c['D']} | {c['I']} | "
                 f"{c['H']} | {r['score']} | {r['etat']} | {rem} |")
    return "\n".join(l)


def main():
    a = sys.argv[1:]
    d = charger()
    if a[:1] == ["--bilan"]:
        print(texte_bilan(d)); return 0
    if a[:1] == ["--rejeter"] and len(a) >= 3:
        for c in d["candidats"]:
            if c["id"] == a[1]:
                c["statut"], c["rejet"] = "rejeté", a[2]
        sauver(d); print(f"{a[1]} : rejeté ({a[2]})"); return 0
    if a[:1] == ["--essai"]:
        return essai()
    if a[:1] == ["--accepter"] and len(a) >= 3:
        if not verrou_regles.accord_ecrit(a[2]):
            print("refusé : il faut la date, l'heure et les mots de h entre « », par exemple \"9/12 10:15 « oui »\""); return 2
        trouve = [c for c in d["candidats"] if c["id"] == a[1] and c.get("statut") == "proposé"]
        if not trouve:
            print(f"refusé : aucun sujet « {a[1]} » au statut proposé"); return 2
        trouve[0]["statut"], trouve[0]["oui_h"] = "libre", a[2]
        sauver(d); print(f"{a[1]} : accepté par h ({a[2]})"); return 0
    if a[:1] == ["--fait"] and len(a) >= 3:
        for c in d["candidats"]:
            if c["id"] == a[1]:
                c["statut"], c["episode"] = "fait", a[2]
                d["faits"][a[2]] = c["type"]
        sauver(d); print(f"{a[1]} : fait ({a[2]})"); return 0
    rangs, b = classer(d)
    if a[:1] == ["--prochain"]:
        for r in rangs:
            if r["etat"] == "ÉLIGIBLE":
                c = r["c"]
                print(f"PROCHAIN : {c['id']} — {c['titre']} (score {r['score']})\n")
                print(proposition(c))
                if canvas(c):
                    print(f"\n{verdict_juge(c)} ; oui de h : {c.get('oui_h')}")
                else:
                    print(f"\n→ python3 tools/juges.py sujet episodes/<id> \"$(python3 tools/sujets.py --proposition {c['id']})\"")
                return 0
        n = sum(r["etat"] == "ATTEND H" for r in rangs)
        print("AUCUN sujet éligible : " + (f"{n} sujet(s) attendent le oui de h (--accepter <id> \"date heure « mots »\")"
              if n else "ajouter des candidats à sujets/file_sujets.json (ou dessiner une scène en attente)"))
        return 1
    if a[:1] == ["--proposition"] and len(a) >= 2:
        for c in d["candidats"]:
            if c["id"] == a[1]:
                print(proposition(c)); return 0
        return 1
    if a[:1] == ["--table"]:
        txt = open(CATALOGUE, encoding="utf-8").read()
        bloc = (f"{DEBUT}\n_Généré par `python3 tools/sujets.py --table` depuis `sujets/file_sujets.json` ; ne pas "
                f"modifier à la main._\n\n{table(rangs)}\n\nCe que nos stats disent des types de sujets :\n\n"
                f"{texte_bilan(d, b)}\n{FIN}")
        if DEBUT in txt:
            txt = re.sub(re.escape(DEBUT) + ".*?" + re.escape(FIN), lambda _: bloc, txt, flags=re.S)
        else:
            txt = txt.rstrip() + "\n\n" + bloc + "\n"
        open(CATALOGUE, "w", encoding="utf-8").write(txt)
        print("CATALOGUE.md : table des sujets mise à jour"); return 0
    print(texte_bilan(d, b) + "\n")
    print(table(rangs))
    return 0


def essai():
    """Sur une copie de la file : chaque comportement neuf a son cas, et le cas qui doit refuser refuse."""
    tmp = tempfile.mkdtemp(prefix="sujets_essai_")
    copie = os.path.join(tmp, "file.json")
    base = {"id": "zz_essai_canvas", "statut": "proposé", "chaine": "canvas", "lot": "essai", "type": "danger_corps",
            "titre": "Essai", "mecanisme": "m", "fausse_intuition": "f", "preuve_croyance": "p",
            "perte": {"nature": "panne", "chiffre": "bloqué sur place", "a_0s": True}, "destinataire": "d",
            "erreur_raton": "e", "action": None, "scenes": [], "scene_manquante": None, "sources": ["https://exemple.test"],
            "S": 3, "E": 3, "D": 3, "I": 3, "H": 3, "proche_de": [], "saison": "toute l'année"}
    deja = dict(base, id=re.sub(r"^[a-z]{2}_(ep|hn)\d+_", "", episodes_existants()[0]), statut="libre",
                oui_h="9/12 10:15 « oui »")
    flat = dict(base, id="zz_essai_flat", statut="libre", chaine="flat2d")
    sans_oui = dict(base, id="zz_essai_sans_oui", statut="libre")
    faible = dict(base, id="zz_essai_faible", E=1)

    def lancer(cands, *args):
        json.dump({"doc": "", "types": {}, "faits": {}, "candidats": cands}, open(copie, "w", encoding="utf-8"))
        r = subprocess.run([sys.executable, os.path.abspath(__file__), *args], capture_output=True, text=True,
                           env=dict(os.environ, FILE_SUJETS=copie))
        return r.returncode, r.stdout

    echecs, n = [], 0

    def dire(ok, quoi):
        nonlocal n
        n += 1
        print(("ok   " if ok else "ÉCHEC") + " " + quoi)
        if not ok:
            echecs.append(quoi)

    code, out = lancer([base], "--prochain")
    dire(code == 1 and "attendent le oui de h" in out, "un sujet proposé n'est pas rendu par --prochain tant que h n'a pas dit oui")
    code, out = lancer([base], "--accepter", base["id"], "oui")
    dire(code == 2, "--accepter refuse un oui sans date, heure ni mots entre « »")
    code, out = lancer([base], "--accepter", base["id"], "9/12 10:15 « oui »")
    accepte = json.load(open(copie, encoding="utf-8"))["candidats"]
    dire(code == 0 and accepte[0]["statut"] == "libre" and accepte[0]["oui_h"] == "9/12 10:15 « oui »",
         "--accepter passe le sujet à « libre » et recopie les mots de h")
    code, out = lancer(accepte, "--prochain")
    dire(code == 0 and f"PROCHAIN : {base['id']}" in out and not deja_en_episode(base, episodes_existants()),
         "accepté, le sujet Canvas sans action ni scène flat2d est rendu par --prochain, et il n'est dans aucun épisode")
    code, out = lancer([deja], "--prochain")
    dire(code == 1, f"un sujet accepté qui a déjà son dossier d'épisode ({deja['id']}) n'est pas rendu (P7)")
    code, out = lancer([flat])
    dire("P4 action" in out, "un sujet flat2d sans action connue reste refusé (P4)")
    code, out = lancer([sans_oui], "--prochain")
    dire(code == 1, "un sujet Canvas « libre » sans oui daté de h n'est pas rendu")
    code, out = lancer([dict(faible, statut="libre", oui_h="9/12 10:15 « oui »")], "--prochain")
    dire(code == 1, "un sujet Canvas accepté mais sous les portes (E = 1) n'est pas rendu")
    code, out = lancer([dict(base, statut="libre", oui_h="9/12 10:15 « oui »", perte={"nature": "panne", "chiffre": "x", "a_0s": False})], "--prochain")
    dire(code == 1, "un sujet Canvas dont la perte ne se voit pas à 0 s n'est pas rendu (P3)")
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"\n{n - len(echecs)} sur {n} comme attendu")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
