#!/usr/bin/env python3
"""Analyste des stats : le dernier juge de la chaîne. Il lit ce que le public a fait (mesures/stats_reels.csv) et le
confronte à ce que les juges avaient dit (dossiers de bord, critique_*.json), pour deux choses :
  1. tenir à jour la vue d'ensemble (/mnt/project-files/strategie/vue_ensemble_*.md) : tableau mesuré par épisode,
     écrit entre les balises <!-- analyste:debut --> et <!-- analyste:fin --> (le reste de la page n'est pas touché) ;
  2. CALIBRER les juges : si un juge note haut des épisodes que le public lâche, sa note ne prédit rien et il faut
     changer sa grille (corrélation de rang note du juge ↔ % regardé, avec n) ; chaque épisode reçoit une ligne
     « stats » dans son dossier de bord (le juge qui avait dit ok d'un épisode sous la médiane est nommé).

  python3 tools/analyste.py                   # tableau + calibrage, écrit la vue d'ensemble et mesures/analyste.md
  python3 tools/analyste.py --sec             # sans rien écrire (affiche seulement)
  python3 tools/analyste.py --heures 24       # relevé de référence le plus proche de H+24 (défaut), dans H+24 ± 8 h
  python3 tools/analyste.py --heures 72       # idem à H+72 ± 12 h (--tolerance pour une autre fenêtre)

Fenêtres (4/11, addendum GPT validé par h) : seul un relevé dans la fenêtre de l'âge demandé est admis (H+24 ± 8 h,
H+72 ± 12 h, comme essai_accroche.py) ; médianes, calibrage, prévisions, étiquettes et lignes « stats » du bord
utilisent les mêmes relevés admis. Un épisode sans relevé dans la fenêtre est compté et nommé (« exclus » s'il a dépassé
la fenêtre, « pas encore à l'âge » sinon), jamais retiré en silence ; mesures/stats_reels.csv n'est jamais modifié.

Sans IA (0 token, 0 quota) ; la session lit la sortie (~400 tokens). Instagram seulement : Facebook renvoie 403
(read_insights) et YouTube n'a pas la durée regardée. % regardé = durée moyenne ÷ durée de la voix (≈ vidéo − carton)."""
import argparse, csv, glob, json, os, re, statistics, subprocess, sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bord

ROOT = bord.ROOT
DEB, FIN = "<!-- analyste:debut -->", "<!-- analyste:fin -->"


def duree_voix(ep):
    p = os.path.join(ep, "voix.mp3")
    if not os.path.exists(p):
        return None
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


FENETRES = {24: 8, 72: 12}       # heures : tolérance ± (mêmes fenêtres que tools/essai_accroche.py)


def tolerance(cible_h):
    return FENETRES.get(cible_h, max(8, cible_h / 6))


def releves(cible_h, tol=None, lignes=None):
    """Par épisode : la ligne Instagram la plus proche de H+cible_h, admise seulement dans cible_h ± tol (et au moins H+6).
    Renvoie (admis, hors) ; hors = {épisode: (heures du relevé le plus proche, "exclus" | "pas encore à l'âge")}."""
    tol = tolerance(cible_h) if tol is None else tol
    if lignes is None:
        lignes = csv.DictReader(open(os.path.join(ROOT, "mesures/stats_reels.csv"), encoding="utf-8"))
    proche, age_max = {}, {}
    for r in lignes:
        if r["plateforme"] != "instagram" or not r["vues"] or not r["heures"]:
            continue
        h = float(r["heures"])
        if h < 6:
            continue
        age_max[r["episode"]] = max(h, age_max.get(r["episode"], 0))
        best = proche.get(r["episode"])
        if best is None or abs(h - cible_h) < abs(float(best["heures"]) - cible_h):
            proche[r["episode"]] = r
    admis, hors = {}, {}
    for eid, r in proche.items():
        h = float(r["heures"])
        if abs(h - cible_h) <= tol:
            admis[eid] = r
        else:
            hors[eid] = (h, "pas encore à l'âge" if age_max[eid] < cible_h - tol else "exclus")
    return admis, hors


def notes_juges(ep):
    """Dernière note de chaque juge : dossier de bord d'abord, sinon les critique_*.json des épisodes d'avant le 1/11."""
    n = {e: v.get("note") for e, v in bord.derniers(ep).items() if v.get("note") is not None}
    for f in glob.glob(os.path.join(ep, "critique_*.json")):
        k = os.path.basename(f)[9:-5]
        if k in bord.ETAPES and k not in n:
            try:
                n[k] = json.load(open(f, encoding="utf-8")).get("note_sur_10")
            except ValueError:
                pass
    return {k: float(v) for k, v in n.items() if isinstance(v, (int, float))}


def previsions_juges(ep):
    """Prévision de chaque juge (dossier de bord, 1/11 soir) : {etape: {"pct": % regardé prévu, "pm": partages ‰ prévus}}."""
    out = {}
    for e, v in bord.derniers(ep).items():
        pv = v.get("prevision")
        if isinstance(pv, dict) and isinstance(pv.get("pct_regarde"), (int, float)):
            out[e] = {"pct": float(pv["pct_regarde"]), "pm": float(pv.get("partages_pm") or 0)}
    return out


def spearman(xs, ys):
    def rangs(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
                j += 1
            for k in range(i, j + 1):
                r[o[k]] = (i + j) / 2
            i = j + 1
        return r
    a, b = rangs(xs), rangs(ys)
    ma, mb = statistics.mean(a), statistics.mean(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
    return num / den if den else 0.0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sec", action="store_true")
    ap.add_argument("--heures", type=float, default=24)
    ap.add_argument("--tolerance", type=float, help="± heures admises autour de --heures (défaut : 8 à H+24, 12 à H+72)")
    a = ap.parse_args()
    tol = tolerance(a.heures) if a.tolerance is None else a.tolerance
    admis, hors = releves(a.heures, tol)
    rows = []
    for eid, r in sorted(admis.items()):
        ep = os.path.join(ROOT, "episodes", eid)
        d = duree_voix(ep)
        vues = int(r["vues"])
        pct = 100 * float(r["duree_moy_s"]) / d if d and r["duree_moy_s"] else None
        rows.append({"eid": eid, "ep": ep, "h": float(r["heures"]), "vues": vues, "pct": pct,
                     "partages_pm": 1000 * int(r["partages"] or 0) / vues if vues else 0,
                     "enr_pm": 1000 * int(r["enregistrements"] or 0) / vues if vues else 0,
                     "notes": notes_juges(ep), "prev": previsions_juges(ep)})
    if not rows:
        print("aucun relevé Instagram exploitable"); return
    pcts = [x["pct"] for x in rows if x["pct"] is not None]
    med = statistics.median(pcts) if pcts else 0
    med_part = statistics.median(x["partages_pm"] for x in rows)
    exclus = sorted((e, h) for e, (h, k) in hors.items() if k == "exclus")
    jeunes = sorted(e for e, (h, k) in hors.items() if k != "exclus")
    L = [DEB, f"## Mesuré par l'analyste ({datetime.now(timezone.utc):%d/%m %H:%MZ}, Instagram, relevé le plus proche de "
         f"H+{a.heures:g}, admis dans ± {tol:g} h)", "", f"Médianes : % regardé {med:.0f} %, partages {med_part:.1f} ‰ (n = {len(rows)}).",
         f"Hors fenêtre : {len(exclus)} exclu(s)" + (" (" + ", ".join(f"{e.replace('en_', '')} H+{h:.0f}" for e, h in exclus) + ")"
                                                      if exclus else "")
         + f", {len(jeunes)} pas encore à l'âge" + (" (" + ", ".join(e.replace("en_", "") for e in jeunes) + ")" if jeunes else "")
         + " ; données brutes intactes dans mesures/stats_reels.csv.", "",
         "| Épisode | H+ | vues | % regardé | partages ‰ | enreg. ‰ | notes des juges |", "|---|---|---|---|---|---|---|"]
    for x in rows:
        notes = " ".join(f"{k[:3]} {v:g}" for k, v in x["notes"].items())
        L.append(f"| {x['eid'].replace('en_', '')} | {x['h']:.0f} | {x['vues']:,} | "
                 f"{'' if x['pct'] is None else format(x['pct'], '.0f') + ' %'} | {x['partages_pm']:.1f} | "
                 f"{x['enr_pm']:.1f} | {notes} |")
    L += ["", "**Calibrage des juges** (corrélation de rang entre la note du juge et le % regardé ; |ρ| < 0,3 ou n < 6 = la "
          "note ne prédit rien encore) :", ""]
    for etape in bord.ETAPES[:-1]:
        paires = [(x["notes"][etape], x["pct"]) for x in rows if etape in x["notes"] and x["pct"] is not None]
        if len(paires) < 3:
            L.append(f"- {etape} : n = {len(paires)}, pas assez d'épisodes notés")
            continue
        rho = spearman([p[0] for p in paires], [p[1] for p in paires])
        avis = ("trop peu d'épisodes (n < 6), à confirmer" if len(paires) < 6 else "prédit" if rho >= 0.3 else
                "NE PRÉDIT PAS : revoir sa grille à la prochaine veille de cette étape")
        L.append(f"- {etape} : ρ = {rho:+.2f} (n = {len(paires)}) → {avis}")
    # prévisions annoncées par les juges (1/11 soir) contre le mesuré : erreur moyenne et rang
    L += ["", "**Prévisions des juges** (chaque juge annonce un % regardé et des partages ‰ ; écart moyen au mesuré, et "
          "corrélation de rang entre prévu et mesuré ; un juge qui se trompe de plus de 15 points ou dont ρ < 0,3 à n ≥ 6 "
          "est à recaler) :", ""]
    for etape in bord.ETAPES[:-1]:
        pr = [(x["prev"][etape], x) for x in rows if etape in x["prev"] and x["pct"] is not None]
        if not pr:
            L.append(f"- {etape} : aucune prévision encore"); continue
        e_pct = statistics.mean(abs(p["pct"] - x["pct"]) for p, x in pr)
        e_pm = statistics.mean(abs(p["pm"] - x["partages_pm"]) for p, x in pr)
        rho = spearman([p["pct"] for p, _ in pr], [x["pct"] for _, x in pr]) if len(pr) >= 3 else None
        L.append(f"- {etape} : n = {len(pr)}, écart moyen {e_pct:.0f} pts de % regardé et {e_pm:.1f} ‰ de partages"
                 + (f", ρ = {rho:+.2f}" if rho is not None else ""))
    # 2/11 (regard extérieur) : lecture par caractéristique, pas par vidéo ; abonnés par jour, jamais par Reel
    try:
        import etiquettes
        et = etiquettes.lire()
        L += ["", "**Par étiquette** (Instagram, même relevé ; médianes ; n petit = indice, pas preuve ; `tools/etiquettes.py`) :", "",
              "| étiquette | n | % regardé médian | partages ‰ (total) | vues médianes |", "|---|---|---|---|---|"]
        for champ in ("accroche", "mascotte", "type", "fin", "creneau"):
            groupes = {}
            for x in rows:
                k = et.get(x["eid"], {}).get(champ, "?")
                groupes.setdefault(k, []).append(x)
            for k in sorted(groupes):
                g = groupes[k]
                pc = [y["pct"] for y in g if y["pct"] is not None]
                vt = sum(y["vues"] for y in g)
                pt = sum(y["partages_pm"] * y["vues"] / 1000 for y in g)
                L.append(f"| {champ} = {k} | {len(g)} | {statistics.median(pc):.0f} % | {1000 * pt / vt:.1f} | "
                         f"{statistics.median(y['vues'] for y in g):,.0f} |" if pc else f"| {champ} = {k} | {len(g)} | | | |")
    except Exception as e:   # noqa: BLE001 (le bloc mesuré ne dépend pas des étiquettes)
        L += ["", f"(étiquettes indisponibles : {str(e)[:80]})"]
    ab = os.path.join(ROOT, "mesures", "abonnes.csv")
    if os.path.exists(ab):
        par_jour = {}
        for r in csv.DictReader(open(ab, encoding="utf-8")):
            if r["plateforme"] == "instagram" and r["abonnes"]:
                par_jour[r["releve"][:10]] = int(r["abonnes"])          # dernier relevé du jour
        jours = sorted(par_jour)
        if jours:
            L += ["", f"**Abonnés Instagram** (compte entier, dernier relevé de chaque jour ; gagnés = différence avec la veille, "
                      f"jamais attribués à un Reel) : {par_jour[jours[-1]]} le {jours[-1]}."]
            for a_, b_ in zip(jours, jours[1:]):
                L.append(f"- {b_} : {par_jour[b_] - par_jour[a_]:+d} (total {par_jour[b_]})")
    L += ["", FIN]
    bloc = "\n".join(L)
    print(bloc)
    if a.sec:
        return
    open(os.path.join(ROOT, "mesures/analyste.md"), "w", encoding="utf-8").write(bloc + "\n")
    vues = sorted(glob.glob("/mnt/project-files/strategie/vue_ensemble_*.md"))
    if vues:
        t = open(vues[-1], encoding="utf-8").read()
        t = re.sub(re.escape(DEB) + ".*?" + re.escape(FIN), lambda m: bloc, t, flags=re.S) if DEB in t else t.rstrip() + "\n\n" + bloc + "\n"
        open(vues[-1], "w", encoding="utf-8").write(t)
        print(f"→ {vues[-1]} (bloc analyste)")
    # une ligne « stats » par épisode jugé à ≥ H+20, une seule fois
    for x in rows:
        if x["h"] < 20 or x["pct"] is None or "stats" in bord.derniers(x["ep"]):
            continue
        bas = x["pct"] < med
        v = {"ok": not bas, "note_sur_10": round(min(10, x["pct"] / 10), 1),
             "resume": f"{x['pct']:.0f} % regardé (médiane {med:.0f} %), {x['partages_pm']:.1f} ‰ partages, {x['vues']} vues IG à H+{x['h']:.0f}",
             "non_examine": ["Facebook (403 read_insights)", "YouTube (pas de durée regardée)", "courbe de rétention seconde par seconde"],
             "p1": []}
        if bas:
            for e, n in x["notes"].items():
                if n >= 7:
                    v["p1"].append({"plan": 0, "probleme": f"le juge {e} notait {n:g}/10 mais le public décroche (sous la médiane)",
                                    "correction": "recaler la grille de ce juge à la prochaine veille", "cible": e})
        bord.ecrire(x["ep"], "stats", v, "analyste")


if __name__ == "__main__":
    main()
