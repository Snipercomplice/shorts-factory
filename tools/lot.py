#!/usr/bin/env python3
"""Journal et verdict du lot de 20 Reels de la V2 : chaque film, sa variable, ses pronostics, ses lectures, le compte.

  python3 tools/lot.py                  # le lot tel qu'il est : une ligne par film, le compte, l'état du verdict
  python3 tools/lot.py --json           # les mêmes données (lues par tools/vue_reels.py)
  python3 tools/lot.py --ecrire         # réécrit mesures/journal_lot.md (fichier généré : ne pas l'éditer)
  python3 tools/lot.py --noter <épisode> lecon="ce que ce film apprend" [variable="…"] [commentaires="…"] [courbe="…"]
                                        # ce qui s'écrit à la main : une ligne datée de plus dans mesures/journal_lot.csv
  python3 tools/lot.py --essai          # prouve que chaque seuil du verdict sait tomber (lots de bac à sable)

Pourquoi (cahier de h du 8/12/2026, §10 et §12 ; docs/refonte_2026-12-08.md, section 6) : le verdict de la V2 se lit
sur 20 films, et le cahier demande un journal : chaque film, sa variable, son pronostic, son résultat, ce qu'on en
apprend. mesures/bilans_reels.md ne peut pas le porter : tools/stats_reels.py le réécrit en entier à chaque heure.

Ce qui est un film du lot : un épisode sorti dont publish_at est postérieur à config/publication.json →
verrou_sortie.depuis (même définition que la règle de baisse du verrou), sauf les pilotes nommés dans
editorial/en_vigueur.json → reperes.mesure.lot.pilotes. Les 20 premiers, par heure de sortie.

D'où vient chaque colonne (rien n'est recopié à la main, sauf la leçon) :
  variable       type de fin et type de hook codés AVANT la sortie (mesures/codage_prealable.csv, R27) ; une note
                 « variable » du journal la remplace si elle existe
  pronostics     statut.json → pronostic_claude, pronostic_h : une bande chacun, écrite avant la sortie (le verrou de
                 sortie le vérifie) ; « juste » si la bande est celle du plus haut des deux relevés à H+24
  lectures       tools/double_lecture.py : Instagram à H+1,5, Facebook à H+12 et à H+24, verdict à H+24
  rétention      abandon à 3 s et part regardée au relevé Instagram le plus proche de H+24 (tools/double_lecture.py)
  abonnés        pour 1 000 vues, Instagram et Facebook : estimation au prorata des vues du jour
                 (tools/conversion_abonnes.py) ; ce n'est pas un compte par Reel, que l'API ne donne pas
  passages outre lignes de mesures/passages_outre.csv qui nomment ce film
  courbe, commentaires, leçon   mesures/journal_lot.csv (--noter ; tools/courbe_retention.py --episode écrit « courbe »)
Une mesure absente s'écrit « non relevé ». Visites du profil : non relevées, l'API Instagram refuse « follows » et
« profile_visits » sur un Reel (tools/stats_reels.py les demande à chaque passage ; mesures/abonnements_ig.csv n'a
jamais été créé).

Verdict (seuils dans editorial/en_vigueur.json → reperes.mesure, seul endroit où ils s'écrivent) : percée = 10 000 vues
à H+24 sur Instagram ou sur Facebook. Sur 20 : 9 ou plus, confirmée ; 5 ou moins, aucun gain montré ; entre les deux,
indécis. Sur les 10 premiers : 1 percée ou moins, arrêt et révision ; si en plus aucun ne tient la rétention, c'est la
recette qui se révise ; si certains la tiennent, le frein est le sujet ou la promesse (retour à l'étape 1). Une percée
Facebook venue après H+24 est comptée à part (« tardive ») : elle n'entre pas dans le verdict.
Ce que cet outil ne fait pas : il ne décide rien et n'arrête aucune sortie ; il écrit l'état, h décide.
"""
import csv, json, os, sys, tempfile, types
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, ICI)
import conversion_abonnes as CA   # noqa: E402
import double_lecture as DL       # noqa: E402
import passages_outre             # noqa: E402
import verrou_regles as V         # noqa: E402

BXL = ZoneInfo("Europe/Brussels")
CHAMPS = ("variable", "lecon", "commentaires", "courbe")
COLONNES = ["date", "episode", "champ", "valeur"]
P = lambda racine, *a: os.path.join(racine, *a)


def mesure(racine=RACINE):
    return DL.reperes(racine)


def notes(racine=RACINE):
    """{épisode: {champ: valeur}} : la dernière ligne écrite pour un champ est celle qui compte."""
    out, f = {}, P(racine, "mesures", "journal_lot.csv")
    if os.path.exists(f):
        for l in csv.DictReader(open(f, encoding="utf-8", newline="")):
            out.setdefault(l["episode"], {})[l["champ"]] = l["valeur"]
    return out


def noter(episode, champs, racine=RACINE, date=None):
    """Ajoute une ligne par champ à mesures/journal_lot.csv. L'historique ne se réécrit pas : une correction est une ligne de plus."""
    inconnus = [c for c in champs if c not in CHAMPS]
    if inconnus:
        raise ValueError(f"champ inconnu : {', '.join(inconnus)} (attendu : {', '.join(CHAMPS)})")
    if not os.path.isdir(P(racine, "episodes", episode)):
        raise ValueError(f"épisode inconnu : episodes/{episode}")
    vides = [c for c, v in champs.items() if not str(v).strip()]
    if vides:
        raise ValueError(f"valeur vide pour : {', '.join(vides)}")
    f = P(racine, "mesures", "journal_lot.csv")
    neuf = not os.path.exists(f)
    with open(f, "a", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, fieldnames=COLONNES, lineterminator="\n")
        if neuf:
            w.writeheader()
        for c, v in champs.items():
            w.writerow({"date": date or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "episode": episode,
                        "champ": c, "valeur": " ".join(str(v).split())})


def films(racine=RACINE, cfg=None, m=None):
    """→ (pilotes, lot, après) : films V2 sortis, par heure de sortie. Chaque entrée : (instant, épisode, statut)."""
    cfg = cfg if cfg is not None else (V.charger(P(racine, "config", "publication.json"), {}) or {})
    m = m or mesure(racine)
    depuis = V._depuis(cfg)
    v2 = sorted(((t, eid, s) for eid, s in V._statuts(racine) if V._sorti(s)
                 for t in [V._instant(s.get("publish_at") or "")] if t and depuis and t >= depuis), key=lambda x: (x[0], x[1]))
    pil = set(m["lot"].get("pilotes") or [])
    hors = [x for x in v2 if x[1] not in pil]
    return [x for x in v2 if x[1] in pil], hors[:m["lot"]["taille"]], hors[m["lot"]["taille"]:]


def codages(racine=RACINE):
    f = P(racine, "mesures", "codage_prealable.csv")
    if not os.path.exists(f):
        return {}
    return {l["episode"]: l for l in csv.DictReader(open(f, encoding="utf-8"))}


def bande_du_resultat(vues, bandes):
    """La bande où tombe un nombre de vues. Les trois bandes se lisent dans reperes.mesure.bandes_pronostic."""
    if vues is None:
        return None
    bornes = sorted({int(x) * 1000 for b in bandes for x in __import__("re").findall(r"\d+", b)})
    bas, haut = bornes[0], bornes[-1]
    for b in bandes:
        if b.lstrip().startswith("<") and vues < bas:
            return b
        if b.lstrip().startswith(">") and vues >= haut:
            return b
    return next((b for b in bandes if not b.lstrip().startswith(("<", ">"))), None)


def fiche(n, eid, s, t, ctx):
    m, bandes = ctx["mesure"], ctx["mesure"]["bandes_pronostic"]
    l = DL.lecture(ctx["ser"], eid)
    if s.get("facebook_id") and not ctx["ser"].get((eid, "facebook")) and l["percee_h24"] is False:
        l["percee_h24"] = None          # sorti sur Facebook, aucun relevé Facebook : le verdict ne se rend pas sur Instagram seul
    r = DL.retention(eid, ctx["rel"], ctx["bal"], ctx["dur"], m)
    c = ctx["codages"].get(eid) or {}
    no = ctx["notes"].get(eid, {})
    codee = " ; ".join(f"{k} : {c[k]}" for k in ("type_fin", "type_hook") if c.get(k))
    haut = max((v for v in (l["ig24"], l["fb24"]) if v is not None), default=None)
    res = bande_du_resultat(haut, bandes) if l["percee_h24"] is not None else None
    pron = {}
    for qui in ("claude", "h"):
        b = V.bande_pronostic(s.get(f"pronostic_{qui}"), bandes)
        pron[qui] = {"bande": b, "texte": s.get(f"pronostic_{qui}"), "juste": (b == res) if b and res else None}
    dossier = os.path.basename(os.path.dirname(str(s.get("controle") or ""))) if s.get("controle") else ""
    outre = [x for x in ctx["outre"] if x.get("episode") == eid or (dossier and x.get("film", "").rstrip("/").endswith("/" + dossier))]
    abo = {}
    for p in ("instagram", "facebook"):
        v, a = ctx["abonnes"][p].get(eid) or (0, 0)
        abo[p] = round(1000 * a / v, 2) if v else None
    return {"n": n, "id": eid, "sortie": t.isoformat(), "variable": no.get("variable") or codee or None, "codage": bool(c.get("type_fin")),
            "pronostics": pron, "ig15": l["ig15"], "fb12": l["fb12"], "fb24": l["fb24"], "ig24": l["ig24"], "lecture": l["prono"],
            "percee_h24": l["percee_h24"], "tardive": bool(l["verdict"] and l["percee_h24"] is False), "retention": r,
            "abonnes_pm_vues": abo,
            "passages_outre": len(outre), "courbe": no.get("courbe"), "commentaires": no.get("commentaires"), "lecon": no.get("lecon")}


def verdict(lot, m):
    """→ (code, phrase). Codes : pas_commence, en_cours, arret, confirmee, aucun_gain, indecis."""
    L = m["lot"]
    if not lot:
        return "pas_commence", "le lot n'a pas commencé : aucun film V2 sorti hors pilotes"
    juges = [f for f in lot if f["percee_h24"] is not None]
    p = sum(f["percee_h24"] is True for f in lot)
    dix = lot[:L["arret_sur"]]
    if len(dix) == L["arret_sur"] and all(f["percee_h24"] is not None for f in dix):
        p10 = sum(f["percee_h24"] for f in dix)
        if p10 <= L["arret_percees"]:
            tiennent = sum(f["retention"]["tient"] is True for f in dix)
            suite = (f"{tiennent} film(s) tiennent la rétention : le frein est le sujet ou la promesse, retour à l'étape 1 et à la série"
                     if tiennent else "aucun ne tient la rétention : c'est la recette qui se révise")
            return "arret", (f"arrêt et révision : {p10} percée(s) sur les {L['arret_sur']} premiers (seuil : {L['arret_percees']} ou moins) ; "
                             f"{suite}. On ne publie pas plus pour compenser")
    complet = len(lot) >= L["taille"] and len(juges) >= L["taille"]
    reste = L["taille"] - len(juges)
    if p >= L["confirme"]:
        return "confirmee", f"V2 confirmée : {p} percées (seuil : {L['confirme']} sur {L['taille']})" + ("" if complet else f", acquis avant la fin du lot ({len(juges)} films jugés)")
    if p + reste <= L["aucun_gain"]:
        return "aucun_gain", f"aucun gain montré : {p} percée(s) (seuil : {L['aucun_gain']} ou moins sur {L['taille']})" + ("" if complet else f", acquis avant la fin du lot ({len(juges)} films jugés)")
    if complet:
        return "indecis", f"indécis : {p} percées sur {L['taille']} (entre {L['aucun_gain'] + 1} et {L['confirme'] - 1})"
    return "en_cours", (f"en cours : {len(lot)} film(s) sorti(s) sur {L['taille']}, {len(juges)} jugé(s) à H+24, {p} percée(s) ; "
                        f"confirmée à {L['confirme']}, aucun gain montré à {L['aucun_gain']} ou moins, arrêt si {L['arret_percees']} ou moins sur les {L['arret_sur']} premiers")


def etat(racine=RACINE):
    cfg = V.charger(P(racine, "config", "publication.json"), {}) or {}
    m = mesure(racine)
    rel = DL.releves(racine)
    ab, vues = CA.charger(racine)
    ctx = {"mesure": m, "rel": rel, "ser": {k: sorted({(r["heures"], r["vues"]) for r in v}) for k, v in rel.items()},
           "bal": DL.balayages(racine), "dur": DL.durees(racine), "codages": codages(racine), "notes": notes(racine),
           "outre": passages_outre.lire(P(racine, "mesures", "passages_outre.csv")),
           "abonnes": {p: CA.estimer(ab.get(p, {}), vues.get(p, {}))[0] for p in ("instagram", "facebook")}}
    pil, lot, apres = films(racine, cfg, m)
    fiches = [fiche(i, eid, s, t, ctx) for i, (t, eid, s) in enumerate(lot, 1)]
    pilotes = [fiche(0, eid, s, t, ctx) for t, eid, s in pil]
    code, phrase = verdict(fiches, m)
    depuis = V._depuis(cfg)
    outre_v2 = [x for x in ctx["outre"] if depuis and (V._instant(x.get("date") or "") or datetime.min.replace(tzinfo=timezone.utc)) >= depuis]
    try:
        _, baisse = V.baisse(types.SimpleNamespace(config=cfg, racine=racine))
    except Exception as ex:   # noqa: BLE001 (l'état de la baisse ne doit pas empêcher d'écrire le journal)
        baisse = f"baisse : calcul en panne ({type(ex).__name__} : {ex})"
    pr = {q: [sum(f["pronostics"][q]["juste"] is True for f in fiches), sum(f["pronostics"][q]["juste"] is not None for f in fiches)] for q in ("claude", "h")}
    return {"genere": datetime.now(timezone.utc).isoformat(timespec="minutes"), "depuis": depuis.isoformat() if depuis else None,
            "taille": m["lot"]["taille"], "sortis": len(fiches), "juges": sum(f["percee_h24"] is not None for f in fiches),
            "percees": sum(f["percee_h24"] is True for f in fiches), "tardives": sum(f["tardive"] for f in fiches),
            "tiennent": sum(f["retention"]["tient"] is True for f in fiches), "freins_sujet": sum(bool(f["retention"]["frein_sujet"]) for f in fiches),
            "passages_outre": len(outre_v2), "pronostics_justes": pr, "verdict": code, "phrase": phrase, "baisse": baisse,
            "apres_le_lot": [eid for _, eid, _ in apres], "pilotes": pilotes, "films": fiches}


# ---------- écriture ----------

def _n(v, u=""):
    return "non relevé" if v is None else (f"{v:,.0f}".replace(",", " ") if abs(v) >= 100 else f"{v:g}") + u


def _pron(p):
    if not p["bande"]:
        return "non écrit" if not p["texte"] else str(p["texte"])[:40]
    return p["bande"] + ({True: " (juste)", False: " (faux)", None: ""}[p["juste"]])


def _ligne(f):
    r = f["retention"]
    perc = {True: "oui", False: "non" + (" (percée tardive, hors verdict)" if f["tardive"] else ""), None: "trop tôt"}[f["percee_h24"]]
    quand = datetime.fromisoformat(f["sortie"]).astimezone(BXL).strftime("%d/%m %H:%M")
    ab = f["abonnes_pm_vues"]
    return [str(f["n"] or "pilote"), f["id"], quand, f["variable"] or "non notée", _pron(f["pronostics"]["claude"]), _pron(f["pronostics"]["h"]),
            _n(f["ig15"]), _n(f["fb12"]), _n(f["fb24"]), _n(f["ig24"]), perc,
            _n(r["abandon_3s"], " %"), _n(r["part_regardee"], " %") + (" (provisoire)" if r["provisoire"] else ""),
            _n(r["partages_pm_vues"]), f"{_n(ab['instagram'])} / {_n(ab['facebook'])}", str(f["passages_outre"]),
            f["courbe"] or "non relevée", f["commentaires"] or "non notés", f["lecon"] or "à écrire"]


ENTETES = ["n", "Reel", "sortie (Bruxelles)", "variable", "pronostic Claude", "pronostic h", "IG H+1,5", "FB H+12", "FB H+24", "IG H+24",
           "percée à H+24", "abandon à 3 s", "part regardée", "partages pour 1 000 vues", "abonnés pour 1 000 vues, IG / FB (estimés)",
           "passages outre", "courbe", "commentaires", "leçon"]


def markdown(e, m):
    ret, c = m["retention"], m["compte"]
    out = ["# Journal du lot de la V2 (généré par tools/lot.py --ecrire, ne pas éditer)", "",
           f"Mis à jour {e['genere']}. Films V2 : sortis après {e['depuis']} (config/publication.json → verrou_sortie.depuis), pilotes à part. "
           "Ce qui s'écrit à la main passe par `python3 tools/lot.py --noter` (mesures/journal_lot.csv). Colonnes et sources : en-tête de tools/lot.py.", "",
           f"**État du verdict.** {e['phrase'][0].upper() + e['phrase'][1:]}.", "",
           f"- Films du lot sortis : {e['sortis']} sur {e['taille']} ; jugés à H+24 : {e['juges']} ; percées : {e['percees']}"
           + (f" ; percées tardives, hors verdict : {e['tardives']}" if e["tardives"] else "") + ".",
           f"- Rétention tenue (abandon à 3 s sous {ret['abandon_3s_max']} %, plus de {ret['part_regardee_min']} % regardé) : {e['tiennent']} film(s) ; "
           f"rétention tenue sans percée (frein = sujet ou promesse) : {e['freins_sujet']}.",
           f"- Médianes du compte à battre (au {c['au']}) : {c['part_regardee']} % regardé, {c['abandon_3s']} % d'abandon, {c['partages_pm_vues']:g} partage pour 1 000 vues.",
           f"- Pronostics justes : Claude {e['pronostics_justes']['claude'][0]} sur {e['pronostics_justes']['claude'][1]}, h {e['pronostics_justes']['h'][0]} sur {e['pronostics_justes']['h'][1]}.",
           f"- Passages outre du verrou depuis l'entrée de la V2 : {e['passages_outre']} (mesures/passages_outre.csv).",
           f"- Rythme : {e['baisse']}.", ""]
    for titre, fs in (("Le lot", e["films"]), ("Les pilotes (hors lot)", e["pilotes"])):
        out += [f"## {titre}", ""]
        if not fs:
            out += ["Aucun film sorti.", ""]
            continue
        out += ["| " + " | ".join(ENTETES) + " |", "|" + "---|" * len(ENTETES)]
        out += ["| " + " | ".join(x.replace("|", "/") for x in _ligne(f)) + " |" for f in fs]
        out.append("")
    if e["apres_le_lot"]:
        out += [f"Sortis après le {e['taille']}e film, hors lot : {', '.join(e['apres_le_lot'])}.", ""]
    return "\n".join(out)


def imprimer(e):
    print(e["phrase"])
    print(f"sortis {e['sortis']}/{e['taille']} · jugés {e['juges']} · percées {e['percees']} · tardives {e['tardives']} · rétention tenue {e['tiennent']} · "
          f"passages outre depuis la V2 {e['passages_outre']}")
    print(e["baisse"])
    for titre, fs in (("lot", e["films"]), ("pilotes", e["pilotes"])):
        for f in fs:
            l = _ligne(f)
            print(f"[{titre} {l[0]}] {l[1]} · sorti {l[2]} · variable : {l[3]} · pronostics : Claude {l[4]}, h {l[5]}")
            print(f"    IG H+1,5 {l[6]} · FB H+12 {l[7]} · FB H+24 {l[8]} · IG H+24 {l[9]} · percée à H+24 : {l[10]}")
            print(f"    abandon à 3 s {l[11]} · part regardée {l[12]} · partages pour 1 000 vues {l[13]} · abonnés pour 1 000 vues IG / FB {l[14]} · passages outre {l[15]}")
            print(f"    courbe : {l[16]} · commentaires : {l[17]} · leçon : {l[18]}")


# ---------- essai : chaque seuil doit savoir tomber ----------

def _bac(m, plan, pilotes=()):
    """Dépôt de bac à sable. plan : liste de (vues IG à H+24, abandon à 3 s, % regardé) ; None = film pas encore jugé."""
    d = tempfile.mkdtemp(prefix="lot_essai_")
    for sous in ("config", "editorial", "mesures", "episodes"):
        os.makedirs(P(d, sous))
    json.dump({"verrou_sortie": {"depuis": "2026-12-10T00:00:00Z"}, "baisse": {"fenetre": 7}}, open(P(d, "config", "publication.json"), "w"))
    mm = json.loads(json.dumps(m)); mm["lot"]["pilotes"] = list(pilotes)
    json.dump({"reperes": {"mesure": mm}}, open(P(d, "editorial", "en_vigueur.json"), "w"))
    stats, bal, dur = [], [], []
    t0 = datetime(2026, 12, 10, 17, 0, tzinfo=timezone.utc)
    noms = list(pilotes) + [f"en_ep{800 + i}_bac" for i in range(len(plan) - len(pilotes))]   # les pilotes sortent les premiers
    for i, (eid, x) in enumerate(zip(noms, plan)):
        t = t0 + timedelta(days=i)
        os.makedirs(P(d, "episodes", eid))
        json.dump({"etape": "video_validee", "publish_at": t.strftime("%Y-%m-%dT%H:%M:%SZ"), "instagram_id": str(i),
                   "pronostic_claude": "3-10 k : essai", "pronostic_h": "> 10 k (h 10/12 17:00 « ça va percer »)"},
                  open(P(d, "episodes", eid, "statut.json"), "w"))
        dur.append((eid, 30.0))
        if x is None:
            stats.append((t + timedelta(hours=3), eid, 3.0, 900, 14.0))
            continue
        vues, abandon, part = x
        for h, v in ((1.5, vues * 0.2), (23.0, vues * 0.97), (25.0, vues * 1.03)):
            stats.append((t + timedelta(hours=h), eid, h, v, 30.0 * part / 100))
        bal.append((eid, 23.0, abandon))
    with open(P(d, "mesures", "stats_reels.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["releve", "episode", "plateforme", "heures", "vues", "portee", "duree_moy_s", "partages", "enregistrements", "likes", "commentaires", "erreur"])
        for t, eid, h, v, moy in sorted(stats):
            w.writerow([t.isoformat(timespec="minutes"), eid, "instagram", h, round(v), round(v * 0.7), moy, 1, 1, 10, 0, ""])
    with open(P(d, "mesures", "accroche_ig.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["releve", "episode", "heures", "metrique", "valeur"])
        w.writerows(["2026-12-11T16:00+00:00", eid, h, "reels_skip_rate", a] for eid, h, a in bal)
    with open(P(d, "mesures", "durees_reels.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["episode", "duree_s"]); w.writerows(dur)
    with open(P(d, "mesures", "abonnes.csv"), "w", newline="") as f:
        csv.writer(f).writerow(["releve", "plateforme", "abonnes", "erreur"])
    return d


def essai():
    m = mesure()
    L, pv = m["lot"], m["percee_vues"]
    oui, non, tient = (pv * 1.5, 40, 45), (pv * 0.2, 40, 45), (pv * 0.3, m["retention"]["abandon_3s_max"] - 3, m["retention"]["part_regardee_min"] + 2)
    T, A = L["taille"], L["arret_sur"]
    cas = [
        ("aucun film sorti : le lot n'a pas commencé", [], "pas_commence", None),
        (f"{L['confirme']} percées sur {T} : confirmée", [oui] * L["confirme"] + [non] * (T - L["confirme"]), "confirmee", None),
        (f"{L['aucun_gain']} percées sur {T} : aucun gain montré", [oui] * L["aucun_gain"] + [non] * (T - L["aucun_gain"]), "aucun_gain", None),
        (f"{L['aucun_gain'] + 1} percées sur {T} : indécis", [oui] * (L["aucun_gain"] + 1) + [non] * (T - L["aucun_gain"] - 1), "indecis", None),
        (f"{L['confirme'] - 1} percées sur {T} : indécis", [oui] * (L["confirme"] - 1) + [non] * (T - L["confirme"] + 1), "indecis", None),
        (f"{L['arret_percees']} percée sur les {A} premiers, aucun ne tient la rétention : arrêt, la recette se révise",
         [oui] * L["arret_percees"] + [non] * (A - L["arret_percees"]), "arret", "c'est la recette qui se révise"),
        (f"aucune percée sur les {A} premiers, 2 tiennent la rétention : arrêt, le frein est le sujet", [tient, tient] + [non] * (A - 2), "arret", "le frein est le sujet ou la promesse"),
        (f"{L['arret_percees'] + 1} percées sur les {A} premiers : le lot continue", [oui] * (L["arret_percees"] + 1) + [non] * (A - L["arret_percees"] - 1), "en_cours", None),
        (f"{A} films sortis, le dernier pas encore à H+24 : pas d'arrêt avant son verdict", [non] * (A - 1) + [None], "en_cours", None),
        (f"{L['confirme']} percées dès {L['confirme'] + 2} films : confirmée avant la fin", [oui] * L["confirme"] + [non] * 2, "confirmee", "acquis avant la fin"),
        (f"{T + 2} films sortis, {L['confirme'] - 1} percées dans les {T} premiers et 2 après : indécis, le verdict se lit sur les {T} premiers",
         [oui] * (L["confirme"] - 1) + [non] * (T - L["confirme"] + 1) + [oui, oui], "indecis", None),
    ]
    rates = 0
    for nom, plan, attendu, mots in cas:
        e = etat(_bac(m, plan))
        ok = e["verdict"] == attendu and (not mots or mots in e["phrase"]) and e["sortis"] == min(len(plan), T)
        rates += not ok
        print(f"  {'ok   ' if ok else 'ÉCHEC'} {nom}" + ("" if ok else f" → {e['verdict']} : {e['phrase']}"))
    # un pilote n'entre pas dans le lot ; les pronostics se comptent ; la rétention tenue se compte
    d = _bac(m, [oui, oui, non, tient], pilotes=["en_ep799_pilote"])
    e = etat(d)
    autres = [
        ("le pilote est compté à part : 3 films au lot, 1 pilote", e["sortis"] == 3 and len(e["pilotes"]) == 1 and e["pilotes"][0]["id"] == "en_ep799_pilote"),
        ("percées du lot comptées sans le pilote : 1", e["percees"] == 1),
        ("rétention tenue comptée : 1 film, frein = sujet", e["tiennent"] == 1 and e["freins_sujet"] == 1),
        ("pronostic de h « > 10 k » juste sur la percée, faux sur les autres", e["pronostics_justes"]["h"] == [1, 3]),
        ("pronostic de Claude « 3-10 k » juste sur le film à 3 000 vues", e["pronostics_justes"]["claude"][0] == 1),
        ("le journal s'écrit et nomme chaque film", all(f["id"] in markdown(e, m) for f in e["films"] + e["pilotes"])),
    ]
    noter(e["films"][0]["id"], {"lecon": "le gros plan tient"}, d, "2026-12-12T08:00Z")
    noter(e["films"][0]["id"], {"lecon": "le gros plan tient, la fin fuit"}, d, "2026-12-13T08:00Z")
    e2 = etat(d)
    autres.append(("une leçon corrigée : la dernière ligne compte, la première reste dans le fichier",
                   e2["films"][0]["lecon"] == "le gros plan tient, la fin fuit" and sum(1 for _ in open(P(d, "mesures", "journal_lot.csv"))) == 3))
    for champs, quoi in (({"humeur": "bonne"}, "champ inconnu refusé"), ({"lecon": "  "}, "leçon vide refusée")):
        try:
            noter(e["films"][0]["id"], champs, d)
            autres.append((quoi, False))
        except ValueError:
            autres.append((quoi, True))
    try:
        noter("en_ep000_absent", {"lecon": "x"}, d)
        autres.append(("épisode inconnu refusé", False))
    except ValueError:
        autres.append(("épisode inconnu refusé", True))
    for nom, ok in autres:
        rates += not ok
        print(f"  {'ok   ' if ok else 'ÉCHEC'} {nom}")
    n = len(cas) + len(autres)
    print(f"lot : {n - rates} sur {n} comme attendu")
    return 1 if rates else 0


def main(argv):
    if argv[:1] == ["--essai"]:
        return essai()
    if argv[:1] == ["--noter"]:
        if len(argv) < 3 or any("=" not in a for a in argv[2:]):
            print('usage : python3 tools/lot.py --noter <épisode> lecon="…" [variable="…"] [commentaires="…"] [courbe="…"]')
            return 1
        try:
            noter(argv[1], dict(a.split("=", 1) for a in argv[2:]))
        except ValueError as ex:
            print(f"refusé : {ex}")
            return 1
        print(f"noté dans mesures/journal_lot.csv ({argv[1]}) ; python3 tools/lot.py --ecrire met le journal à jour")
        return 0
    e = etat()
    if argv[:1] == ["--json"]:
        print(json.dumps(e, ensure_ascii=False, indent=1))
    elif argv[:1] == ["--ecrire"]:
        open(P(RACINE, "mesures", "journal_lot.md"), "w", encoding="utf-8").write(markdown(e, mesure()))
        print(f"mesures/journal_lot.md écrit · {e['phrase']}")
    elif argv:
        print(__doc__)
        return 1
    else:
        imprimer(e)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
