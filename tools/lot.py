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
venue après H+24, sur Instagram ou sur Facebook (sous le seuil à H+24, au-dessus au dernier relevé), est comptée à part
(« tardive ») : elle n'entre pas dans le verdict.
Film non jugeable : reperes.mesure.lot.clos_h heures après sa sortie (30 : la fin de la fenêtre du relevé de H+24), une
plateforme où il est sorti n'a pas de relevé à H+24 (Reel que l'API ne laisse plus lire, relevés en panne). Il n'est ni
« trop tôt » ni raté : la mesure manque. Il compte comme une percée possible. Sur les 10 premiers, l'arrêt n'est acquis
que s'il tient même en les comptant percés ; sinon l'état dit « arrêt à trancher par h ». Sur 20, le compte s'écrit en
fourchette. Si les relevés reprennent et encadrent H+24, le film redevient jugé au passage suivant.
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
    age, seuil = (ctx["maintenant"] - t).total_seconds() / 3600, m["percee_vues"]
    paires = (("Instagram", "instagram", l["ig24"], l["ig_der"]), ("Facebook", "facebook", l["fb24"], l["fb_der"]))
    manque = None
    if l["percee_h24"] is None and age >= m["lot"]["clos_h"]:
        sans = [nom for nom, cle, a24, _ in paires if a24 is None and (ctx["ser"].get((eid, cle)) or s.get(f"{cle}_id"))] or ["Instagram", "Facebook"]
        manque = " et ".join(sans) + (" non relevé à H+24" if len(sans) == 1 else " non relevés à H+24")
    tard = [nom for nom, _, a24, der in paires if a24 is not None and a24 < seuil <= (der or 0)] if l["percee_h24"] is not True else []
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
            "percee_h24": l["percee_h24"], "non_jugeable": manque, "tardive": bool(tard), "tardive_sur": tard, "retention": r,
            "abonnes_pm_vues": abo,
            "passages_outre": len(outre), "courbe": no.get("courbe"), "commentaires": no.get("commentaires"), "lecon": no.get("lecon")}


def verdict(lot, m):
    """→ (code, phrase). Codes : pas_commence, en_cours, arret, arret_a_trancher, confirmee, aucun_gain, indecis."""
    L = m["lot"]
    if not lot:
        return "pas_commence", "le lot n'a pas commencé : aucun film V2 sorti hors pilotes"
    juges = [f for f in lot if f["percee_h24"] is not None]
    nj = [f for f in lot if f["non_jugeable"]]
    dit_nj = lambda fs: f"{len(fs)} film(s) non jugeable(s) à H+24 ({' ; '.join(f['id'] + ' : ' + f['non_jugeable'] for f in fs)})"
    p = sum(f["percee_h24"] is True for f in lot)
    dix = lot[:L["arret_sur"]]
    if len(dix) == L["arret_sur"] and all(f["percee_h24"] is not None or f["non_jugeable"] for f in dix):
        p10 = sum(f["percee_h24"] is True for f in dix)
        nj10 = [f for f in dix if f["non_jugeable"]]
        if p10 + len(nj10) <= L["arret_percees"]:     # l'arrêt tient même si chaque film non jugeable avait percé
            tiennent = sum(f["retention"]["tient"] is True for f in dix)
            suite = (f"{tiennent} film(s) tiennent la rétention : le frein est le sujet ou la promesse, retour à l'étape 1 et à la série"
                     if tiennent else "aucun ne tient la rétention : c'est la recette qui se révise")
            return "arret", (f"arrêt et révision : {p10} percée(s) sur les {L['arret_sur']} premiers (seuil : {L['arret_percees']} ou moins)"
                             + (f", acquis même en comptant percé(s) {dit_nj(nj10)}" if nj10 else "") + f" ; {suite}. On ne publie pas plus pour compenser")
        if p10 <= L["arret_percees"]:
            return "arret_a_trancher", (f"arrêt à trancher par h : {p10} percée(s) sur les {L['arret_sur']} premiers et {dit_nj(nj10)} ; "
                                        f"le seuil d'arrêt ({L['arret_percees']} ou moins) est atteint si aucun d'eux n'a percé, et la mesure ne le dit pas")
    complet = len(lot) >= L["taille"] and len(juges) + len(nj) >= L["taille"]
    reste = L["taille"] - len(juges)     # ni jugés ni sortis, ou non jugeables : comptés comme des percées possibles
    if p >= L["confirme"]:
        return "confirmee", f"V2 confirmée : {p} percées (seuil : {L['confirme']} sur {L['taille']})" + ("" if complet else f", acquis avant la fin du lot ({len(juges)} films jugés)")
    if p + reste <= L["aucun_gain"]:
        return "aucun_gain", f"aucun gain montré : {p} percée(s) (seuil : {L['aucun_gain']} ou moins sur {L['taille']})" + ("" if complet else f", acquis avant la fin du lot ({len(juges)} films jugés)")
    if complet and nj:
        return "indecis", (f"indécis : {p} percée(s) sur {L['taille']} et {dit_nj(nj)} ; selon eux le compte va de {p} à {p + len(nj)} "
                           f"(confirmée à {L['confirme']}, aucun gain montré à {L['aucun_gain']} ou moins)")
    if complet:
        return "indecis", f"indécis : {p} percées sur {L['taille']} (entre {L['aucun_gain'] + 1} et {L['confirme'] - 1})"
    return "en_cours", (f"en cours : {len(lot)} film(s) sorti(s) sur {L['taille']}, {len(juges)} jugé(s) à H+24, {p} percée(s)"
                        + (f", {dit_nj(nj)}" if nj else "") + " ; "
                        f"confirmée à {L['confirme']}, aucun gain montré à {L['aucun_gain']} ou moins, arrêt si {L['arret_percees']} ou moins sur les {L['arret_sur']} premiers")


def etat(racine=RACINE, maintenant=None):
    """maintenant : l'instant de la lecture (par défaut, l'heure qu'il est) ; il sert à dire qu'un film sans relevé à H+24
    est non jugeable une fois la fenêtre close. L'essai le fixe, pour ne pas dépendre du jour où il tourne."""
    cfg = V.charger(P(racine, "config", "publication.json"), {}) or {}
    m = mesure(racine)
    rel = DL.releves(racine)
    ab, vues = CA.charger(racine)
    ctx = {"mesure": m, "rel": rel, "maintenant": maintenant or datetime.now(timezone.utc), "ser": {k: sorted({(r["heures"], r["vues"]) for r in v}) for k, v in rel.items()},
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
    return {"genere": ctx["maintenant"].isoformat(timespec="minutes"), "depuis": depuis.isoformat() if depuis else None,
            "taille": m["lot"]["taille"], "sortis": len(fiches), "juges": sum(f["percee_h24"] is not None for f in fiches),
            "non_jugeables": sum(bool(f["non_jugeable"]) for f in fiches),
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
    tard = f" (percée tardive sur {' et '.join(f['tardive_sur'])}, hors verdict)" if f["tardive"] else ""
    perc = {True: "oui", False: "non" + tard, None: (f"non jugeable : {f['non_jugeable']}" + tard) if f["non_jugeable"] else "trop tôt"}[f["percee_h24"]]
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
           + (f" ; non jugeables (une plateforme sans relevé à H+24, {m['lot']['clos_h']} h après la sortie) : {e['non_jugeables']}" if e["non_jugeables"] else "")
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
    print(f"sortis {e['sortis']}/{e['taille']} · jugés {e['juges']} · non jugeables {e['non_jugeables']} · percées {e['percees']} · tardives {e['tardives']} · rétention tenue {e['tiennent']} · "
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

def _bac(m, plan, pilotes=(), plus=None):
    """Dépôt de bac à sable. plan : liste de (vues IG à H+24, abandon à 3 s, % regardé) ; None = un seul relevé Instagram, à
    H+3 (film pas encore jugé, ou Reel que l'API ne lit plus). plus : {rang du film: {plateforme: [(âge h, vues), …]}},
    des relevés en plus ; un film qui en a sur Facebook porte un facebook_id."""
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
        enplus = (plus or {}).get(i, {})
        st = {"etape": "video_validee", "publish_at": t.strftime("%Y-%m-%dT%H:%M:%SZ"), "instagram_id": str(i),
              "pronostic_claude": "3-10 k : essai", "pronostic_h": "> 10 k (h 10/12 17:00 « ça va percer »)"}
        if enplus.get("facebook"):
            st["facebook_id"] = "fb" + str(i)
        json.dump(st, open(P(d, "episodes", eid, "statut.json"), "w"))
        dur.append((eid, 30.0))
        for plat, pts in enplus.items():
            stats += [(t + timedelta(hours=h), eid, plat, h, v, None) for h, v in pts]
        if x is None:
            stats.append((t + timedelta(hours=3), eid, "instagram", 3.0, 900, 14.0))
            continue
        vues, abandon, part = x
        for h, v in ((1.5, vues * 0.2), (23.0, vues * 0.97), (25.0, vues * 1.03)):
            stats.append((t + timedelta(hours=h), eid, "instagram", h, v, 30.0 * part / 100))
        bal.append((eid, 23.0, abandon))
    with open(P(d, "mesures", "stats_reels.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["releve", "episode", "plateforme", "heures", "vues", "portee", "duree_moy_s", "partages", "enregistrements", "likes", "commentaires", "erreur"])
        for t, eid, plat, h, v, moy in sorted(stats, key=lambda x: x[:4]):
            w.writerow([t.isoformat(timespec="minutes"), eid, plat, h, round(v)] + ([round(v * 0.7), moy, 1, 1] if moy is not None else ["", "", "", ""]) + [10, 0, ""])
    with open(P(d, "mesures", "accroche_ig.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["releve", "episode", "heures", "metrique", "valeur"])
        w.writerows(["2026-12-11T16:00+00:00", eid, h, "reels_skip_rate", a] for eid, h, a in bal)
    with open(P(d, "mesures", "durees_reels.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["episode", "duree_s"]); w.writerows(dur)
    with open(P(d, "mesures", "abonnes.csv"), "w", newline="") as f:
        csv.writer(f).writerow(["releve", "plateforme", "abonnes", "erreur"])
    return d


def _lu(plan, heures=26.0):
    """L'instant de lecture d'un bac à sable : `heures` après la sortie du dernier film du plan (un film par jour). À 26 h,
    le dernier film a ses relevés de H+23 et H+25, ou n'a que celui de H+3 et il est trop tôt pour le dire non jugeable."""
    return datetime(2026, 12, 10, 17, 0, tzinfo=timezone.utc) + timedelta(days=max(len(plan) - 1, 0), hours=heures)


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
        # films non jugeables : un seul relevé Instagram à H+3, fenêtre de H+24 close (le film n'est pas le dernier du plan)
        (f"{L['arret_percees'] - 1} percée et 1 film non jugeable sur les {A} premiers : arrêt acquis, même s'il avait percé",
         [oui] * (L["arret_percees"] - 1) + [None] + [non] * (A - L["arret_percees"]), "arret", "acquis même en comptant percé(s) 1 film(s) non jugeable(s)"),
        (f"{L['arret_percees']} percée et 1 film non jugeable sur les {A} premiers : arrêt à trancher par h",
         [oui] * L["arret_percees"] + [None] + [non] * (A - L["arret_percees"] - 1), "arret_a_trancher", "la mesure ne le dit pas"),
        (f"{L['aucun_gain']} percées et 1 film non jugeable sur {T} : indécis, compte en fourchette",
         [oui] * L["aucun_gain"] + [None] + [non] * (T - L["aucun_gain"] - 1), "indecis", f"le compte va de {L['aucun_gain']} à {L['aucun_gain'] + 1}"),
        (f"{L['aucun_gain'] - 1} percées et 1 film non jugeable sur {T} : aucun gain montré, même s'il avait percé",
         [oui] * (L["aucun_gain"] - 1) + [None] + [non] * (T - L["aucun_gain"]), "aucun_gain", None),
        (f"{L['confirme']} percées et 1 film non jugeable sur {T} : confirmée", [oui] * L["confirme"] + [None] + [non] * (T - L["confirme"] - 1), "confirmee", None),
    ]
    rates = 0
    for nom, plan, attendu, mots in cas:
        e = etat(_bac(m, plan), _lu(plan))
        ok = e["verdict"] == attendu and (not mots or mots in e["phrase"]) and e["sortis"] == min(len(plan), T)
        rates += not ok
        print(f"  {'ok   ' if ok else 'ÉCHEC'} {nom}" + ("" if ok else f" → {e['verdict']} : {e['phrase']}"))
    # un pilote n'entre pas dans le lot ; les pronostics se comptent ; la rétention tenue se compte
    plan = [oui, oui, non, tient]
    d = _bac(m, plan, pilotes=["en_ep799_pilote"])
    e = etat(d, _lu(plan))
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
    e2 = etat(d, _lu(plan))
    autres.append(("une leçon corrigée : la dernière ligne compte, la première reste dans le fichier",
                   e2["films"][0]["lecon"] == "le gros plan tient, la fin fuit" and sum(1 for _ in open(P(d, "mesures", "journal_lot.csv"))) == 3))
    # le cas du 9/12 (siège trop près du volant) : Instagram illisible après H+3, Facebook 1 935 à H+24 puis 24 782 à H+40
    fb125 = [(12.0, 1006), (23.0, 1900), (25.0, 1970), (40.0, 24782)]
    plan3 = [non, None, non]
    e3 = etat(_bac(m, plan3, plus={1: {"facebook": fb125}, 2: {"instagram": [(38.0, pv * 1.1)]}}), _lu(plan3, 39.0))
    f1, f2 = e3["films"][1], e3["films"][2]
    md3 = markdown(e3, m)
    autres += [
        ("Reel illisible sur Instagram, 63 h après sa sortie : non jugeable, il n'est plus « trop tôt »",
         f1["percee_h24"] is None and f1["non_jugeable"] == "Instagram non relevé à H+24" and e3["non_jugeables"] == 1 and e3["juges"] == 2),
        ("le même film perce sur Facebook après H+24 : percée tardive sur Facebook, hors verdict", f1["tardive"] and f1["tardive_sur"] == ["Facebook"]),
        ("Instagram sous le seuil à H+24 puis au-dessus à H+38 : percée tardive sur Instagram, hors verdict",
         f2["percee_h24"] is False and f2["tardive_sur"] == ["Instagram"] and e3["tardives"] == 2 and e3["percees"] == 0),
        ("le journal écrit les deux états", "non jugeable : Instagram non relevé à H+24 (percée tardive sur Facebook, hors verdict)" in md3
         and "non (percée tardive sur Instagram, hors verdict)" in md3 and "non jugeables (une plateforme sans relevé à H+24" in md3),
        ("le même film, lu 26 h après sa sortie : encore « trop tôt »", etat(_bac(m, [non, None]), _lu([non, None]))["films"][1]["non_jugeable"] is None),
    ]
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
