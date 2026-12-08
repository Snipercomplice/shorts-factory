#!/usr/bin/env python3
"""Choisir des sujets forts (h 1/11 : « il faut que les SUJETS soient vraiment bien »).

La file `sujets/file_sujets.json` porte chaque sujet candidat ; ce script la contrôle par le CODE (portes mesurables),
la classe avec ce que nos stats disent de chaque type de sujet, et donne à la routine le prochain sujet à soumettre au
juge indépendant (`tools/juges.py sujet`). Le juge garde le jugement ; le code garde ce qui se compte.

  python3 tools/sujets.py --bilan            # par type de sujet : % regardé et partages ‰ médians (Instagram, ≥ 20 h)
  python3 tools/sujets.py                    # file classée, portes passées ou non, et pourquoi
  python3 tools/sujets.py --prochain         # 1er sujet éligible + la proposition à donner au juge (code 1 = aucun)
  python3 tools/sujets.py --table            # réécrit la table classée dans episodes/CATALOGUE.md (entre les balises)
  python3 tools/sujets.py --rejeter <id> "raison"     # le juge a dit non : sort de la file (statut rejeté)
  python3 tools/sujets.py --fait <id> <episode_id>    # publié : sort de la file, type ajouté aux faits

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
Score = S+E+D+I + H + bonus mesuré du type (+1 meilleur % regardé, +1 meilleurs partages, −1 pire % regardé ; n ≥ 2).
Confiance du bonus : faible (1 Reel par sujet, partages comptés à l'unité) ; il se recalcule seul à chaque relevé."""
import csv, json, os, re, statistics, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.path.join(ROOT, "sujets/file_sujets.json")
STATS = os.path.join(ROOT, "mesures/stats_reels.csv")
SCENES = os.path.join(ROOT, "studio/flat2d/SCENES.md")
CATALOGUE = os.path.join(ROOT, "episodes/CATALOGUE.md")
ACTIONS = {"pride", "slip", "splash", "smoke", "thrown", "sweat"}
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
    if perte.get("nature") not in ("corps", "voiture", "argent") or not perte.get("a_0s"):
        rate.append("P3 perte pas visible à 0 s")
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
        if c.get("statut", "libre") != "libre":
            continue
        rate, attend = portes(c, scenes, recents, ids_recents, eps)
        score = sum(int(c.get(k, 0)) for k in "SEDIH") + bon.get(c.get("type"), 0)
        if not rate:
            etat = "ATTEND SCÈNE" if attend else "ÉLIGIBLE"
        else:
            etat = ("DÉJÀ EN ÉPISODE" if any(x.startswith("P7") for x in rate)
                    else "À ESPACER" if all(x.startswith("P6") for x in rate) else "REFUSÉ")
        rangs.append({"c": c, "score": score, "rate": rate, "attend": attend, "etat": etat})
    ordre = {"ÉLIGIBLE": 0, "À ESPACER": 1, "ATTEND SCÈNE": 2, "REFUSÉ": 3, "DÉJÀ EN ÉPISODE": 4}
    rangs.sort(key=lambda r: (ordre[r["etat"]], -r["score"]))
    return rangs, b


def proposition(c):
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
                print(f"\n→ python3 tools/juges.py sujet episodes/<id> \"$(python3 tools/sujets.py --proposition {c['id']})\"")
                return 0
        print("AUCUN sujet éligible : ajouter des candidats à sujets/file_sujets.json (ou dessiner une scène en attente)")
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


if __name__ == "__main__":
    sys.exit(main())
