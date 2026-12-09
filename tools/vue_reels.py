#!/usr/bin/env python3
"""Tableau des Reels : page d'une vue (meilleurs Reels, derniers sortis, règles en vigueur), lisible au téléphone.
  python3 tools/vue_reels.py                       # écrit tmp/vue_reels.html (données intégrées dans la page)
  python3 tools/vue_reels.py --sortie /chemin.html # ailleurs
  python3 tools/vue_reels.py --json                # imprime seulement les données (contrôle)

Sources, toutes sur main : mesures/stats_reels.csv (dernier relevé Instagram et Facebook de chaque Reel, poussé par
stats.yml), mesures/accroche_ig.csv (abandon à 3 s), mesures/abonnes.csv, episodes/*/statut.json (heure IG réelle,
vidéo), editorial/en_vigueur.json (règles résumées, à tenir à jour avec editorial/recette.md ; seuils du lot dans
reperes.mesure), editorial/experiences/INDEX.md et episodes/CATALOGUE.md (noms courts).
% vu = durée moyenne regardée / durée de la vidéo (mesures/durees_reels.csv : écrite par tools/export.sh à l'export,
ou ici par ffprobe si la vidéo est sur cette machine ; « — » sinon). Abandon = part des vues quittées dans les 3
premières secondes, au dernier relevé. Partages, enregistrements, likes et commentaires ‰ = rapportés aux comptes
touchés sur Instagram. Abonnés pour 1 000 vues : estimation au prorata des vues du jour, par plateforme
(tools/conversion_abonnes.py), à lire sur un groupe de Reels. « Les plus forts » sont classés sur le plus haut des deux
compteurs, Instagram ou Facebook, puisque le verdict de la V2 compte les deux.
Lot de la V2 (refonte, bloc D, 9/12/2026) : films sortis sur 20, percées à H+24, rétention tenue, passages outre du
verrou, état du verdict et de la règle de baisse, tels que tools/lot.py les calcule.
Gel n/10 = Reels publiés sur IG après le début du gel, sauf ceux dont statut.json dit « hors gel » (aucun gel en cours).
Rythme = Reels publiés sur IG dans la journée en cours du fuseau de config/publication.json → rythme.jour (Bruxelles
depuis la V2 ; New York avant) ; le maximum se lit dans rythme.max_par_jour (seul endroit où il s'écrit, ménage du 8/12).

La page est un Artifact claude.ai épinglé (lien dans editorial/en_vigueur.json → "artifact") : une tâche planifiée
Claude relance ce script et republie la page ; Instagram n'étant relevé que par GitHub Actions, la page affiche l'heure
du dernier relevé et passe en orange s'il a plus de 26 h (page republiée une fois par jour, 8 h 44 Bruxelles).
"""
import argparse, csv, glob, json, os, re, subprocess, sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import conversion_abonnes as CA, double_lecture as DL, lot as LOT  # noqa: E402
P = lambda *a: os.path.join(ROOT, *a)


def heure_ig(s):
    t = (s.get("plateformes") or {}).get("instagram", "")
    if isinstance(t, str) and t.startswith("publié "):
        try:
            return datetime.fromisoformat(t.split()[1].replace("Z", "+00:00"))
        except (ValueError, IndexError):
            return None
    return None


def statuts():
    out = {}
    for f in glob.glob(P("episodes", "*", "statut.json")):
        try:
            out[os.path.basename(os.path.dirname(f))] = json.load(open(f, encoding="utf-8"))
        except ValueError:
            pass
    return out


def noms():
    n = {}
    try:
        for ligne in open(P("episodes", "CATALOGUE.md"), encoding="utf-8"):
            m = re.match(r"\|\s*\d+\s*\|\s*([^|`]+?)(?:\s*\([^)]*\))?\s*,\s*`(en_[a-z0-9_]+)`", ligne)
            if m:
                n[m.group(2)] = m.group(1).strip()
    except OSError:
        pass
    try:
        for ligne in open(P("editorial", "experiences", "INDEX.md"), encoding="utf-8"):
            m = re.match(r"\|\s*\[(en_[a-z0-9_]+)\]\([^)]*\)\s*·\s*([^|]+?)\s*\|", ligne)
            if m:
                n[m.group(1)] = re.sub(r"\s*\(.*", "", m.group(2)).replace("hors niche : ", "")
    except OSError:
        pass
    n = {k: (v[:1].upper() + v[1:]) for k, v in n.items()}
    n = {k: (v if len(v) <= 26 else v[:25].rstrip(" ,") + "…") for k, v in n.items()}
    n.update(json.load(open(P("editorial", "en_vigueur.json"), encoding="utf-8")).get("noms", {}))
    return n


def durees(st):
    f = P("mesures", "durees_reels.csv")
    d = {}
    if os.path.exists(f):
        d = {r["episode"]: float(r["duree_s"]) for r in csv.DictReader(open(f, encoding="utf-8")) if r.get("duree_s")}
    neuf = False
    for ep, s in st.items():
        v = s.get("video")
        if ep in d or not heure_ig(s) or not isinstance(v, str) or not os.path.exists(v):
            continue
        try:
            r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v],
                               capture_output=True, text=True, timeout=30)
            d[ep] = round(float(r.stdout.strip()), 1)
            neuf = True
        except (OSError, ValueError, subprocess.SubprocessError):
            pass
    if neuf:
        fin = "\r\n" if os.path.exists(f) and b"\r\n" in open(f, "rb").read() else "\n"   # la fin de ligne du fichier reste
        with open(f, "w", newline="", encoding="utf-8") as h:
            w = csv.writer(h, lineterminator=fin)
            w.writerow(["episode", "duree_s"])
            for k in sorted(d):
                w.writerow([k, d[k]])
    return d


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def donnees(maintenant=None):
    maintenant = maintenant or datetime.now(timezone.utc)
    st, nm = statuts(), noms()
    du = durees(st)
    cfg = json.load(open(P("editorial", "en_vigueur.json"), encoding="utf-8"))
    pub = json.load(open(P("config", "publication.json"), encoding="utf-8"))
    dernier, dernier_fb = {}, {}
    for r in csv.DictReader(open(P("mesures", "stats_reels.csv"), encoding="utf-8")):
        if r.get("erreur") or num(r["vues"]) is None or r["plateforme"] not in ("instagram", "facebook"):
            continue
        d = dernier if r["plateforme"] == "instagram" else dernier_fb
        if r["episode"] not in d or r["releve"] >= d[r["episode"]]["releve"]:
            d[r["episode"]] = r
    bal = {ep: max(v)[1] for ep, v in DL.balayages().items() if v}          # abandon à 3 s au relevé le plus tardif
    ab, vues = CA.charger()
    est = {p: CA.estimer(ab.get(p, {}), vues.get(p, {}))[0] for p in CA.PLATEFORMES}
    debut_gel = datetime.fromisoformat(cfg["gel"]["debut"])
    gel = sorted((heure_ig(s), ep) for ep, s in st.items()
                 if heure_ig(s) and heure_ig(s) >= debut_gel and "hors gel" not in json.dumps(s, ensure_ascii=False))
    fuseau = ZoneInfo(pub["rythme"].get("jour", "Europe/Brussels"))
    jour = maintenant.astimezone(fuseau).date()
    du_jour = sorted((heure_ig(s), ep) for ep, s in st.items() if heure_ig(s) and heure_ig(s).astimezone(fuseau).date() == jour)

    def abo(ep, p):
        v, a = est[p].get(ep) or (0, 0)
        return round(1000 * a / v, 2) if v else None

    def ligne(ep):
        r, s = dernier.get(ep), st.get(ep, {})
        h = heure_ig(s)
        fb = dernier_fb.get(ep)
        out = {"id": ep, "nom": nm.get(ep, ep.split("_", 2)[-1]), "sortie": h.isoformat() if h else None,
               "gel": any(e == ep for _, e in gel), "vues": None, "vues_fb": int(num(fb["vues"])) if fb else None,
               "abandon": bal.get(ep), "abo_ig": abo(ep, "instagram"), "abo_fb": abo(ep, "facebook")}
        if r:
            port, moy, d = num(r["portee"]), num(r["duree_moy_s"]), du.get(ep)
            pm = lambda k: round(1000 * (num(r[k]) or 0) / port, 1) if port else None
            out.update(vues=int(num(r["vues"])), releve=r["releve"], age_h=num(r["heures"]),
                       pct=round(100 * moy / d) if moy and d else None, moy_s=moy,
                       part_pm=pm("partages"), enr_pm=pm("enregistrements"), likes_pm=pm("likes"), com_pm=pm("commentaires"))
        elif fb:
            out.update(releve=fb["releve"], age_h=num(fb["heures"]))
        return out

    fort = lambda x: max(x["vues"] or 0, x["vues_fb"] or 0)
    top = sorted((ligne(ep) for ep in set(dernier) | set(dernier_fb)), key=lambda x: -fort(x))[:8]
    recents = sorted((ligne(ep) for ep, s in st.items() if heure_ig(s)), key=lambda x: x["sortie"], reverse=True)[:4]
    abonnes = {}
    for p in CA.PLATEFORMES:
        if ab.get(p):
            c = CA.compte(ab[p], vues.get(p, {}))
            abonnes[p] = {"n": int(ab[p][max(ab[p])]), "pm_vues": round(c[0], 2) if c else None,
                          "du": c[3].isoformat() if c else None, "au": c[4].isoformat() if c else None}
    e, m = LOT.etat(), LOT.mesure()
    lot = {k: e[k] for k in ("taille", "sortis", "juges", "non_jugeables", "percees", "tardives", "tiennent", "freins_sujet", "passages_outre",
                             "pronostics_justes", "verdict", "phrase", "baisse")}
    lot.update(pilotes=len(e["pilotes"]), seuils={k: m["lot"][k] for k in ("confirme", "aucun_gain", "arret_sur", "arret_percees")},
               percee_vues=m["percee_vues"], retention=m["retention"], compte=m["compte"],
               films=[{"nom": nm.get(f["id"], f["id"]), "percee": f["percee_h24"]} for f in e["films"]])
    return {"genere": maintenant.isoformat(timespec="minutes"),
            "releve": max((r["releve"] for r in dernier.values()), default=None),
            "abonnes": (abonnes.get("instagram") or {}).get("n"), "abonnes_par": abonnes, "top": top, "recents": recents, "lot": lot,
            "gel": {"n": len(gel), "n100k": sum(1 for _, e_ in gel if num((dernier.get(e_) or {}).get("vues")) and num(dernier[e_]["vues"]) >= 100000), "taille": cfg["gel"]["taille"], "texte": cfg["gel"]["texte"],
                    "reels": [nm.get(e_, e_) for _, e_ in gel]},
            "rythme": {"n": len(du_jour), "max": pub["rythme"]["max_par_jour"], "jour": jour.isoformat(), "fuseau": fuseau.key},
            "regles": cfg["regles"], "hypothese": cfg["hypothese"], "objectif": cfg["objectif"], "regles_maj": cfg["maj"]}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--sortie", default=P("tmp", "vue_reels.html"))
    a.add_argument("--json", action="store_true")
    o = a.parse_args()
    d = donnees()
    if o.json:
        print(json.dumps(d, ensure_ascii=False, indent=1))
        return
    page = open(P("tools", "vue_reels.html"), encoding="utf-8").read()
    page = page.replace("/*DONNEES*/null", json.dumps(d, ensure_ascii=False).replace("</", "<\\/"))
    os.makedirs(os.path.dirname(os.path.abspath(o.sortie)), exist_ok=True)
    open(o.sortie, "w", encoding="utf-8").write(page)
    print(o.sortie, f"· {len(d['top'])} Reels · relevé {d['releve']} · lot V2 {d['lot']['sortis']}/{d['lot']['taille']}, {d['lot']['percees']} percée(s)")


if __name__ == "__main__":
    main()
