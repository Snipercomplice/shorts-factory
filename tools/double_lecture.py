#!/usr/bin/env python3
"""Double lecture précoce d'un Reel (méta-audit du 6/12, action 1) : Instagram à H+1,5, Facebook à H+12 puis H+24.

Un Reel n'est noté « raté » que s'il rate les deux plateformes : IG < 2 000 vues à H+1,5 ET FB < 3 000 vues à H+24.
FB à H+12 est le premier signal (≥ 3 000 = percée probable), pas le verdict : les phares d'en face avaient 807 vues FB
à H+12 et 25 042 à H+24 (87 007 au final) ; un seuil à H+12 les aurait jetés. Le verdict officiel reste à H+24
(percée = IG ≥ 10 000 à H+24, ou FB ≥ 10 000 au dernier relevé) ; la double lecture est un pronostic écrit. Elle sert à classer « raté », pas à annoncer une percée : sur les 42 Reels
déjà sortis qui ont les deux lectures, 12 classés ratés, 0 percée parmi eux ; 30 « percée possible », dont 13 ont percé.
Elle devient règle de décision si, sur les 10 prochains Reels, aucun Reel classé raté ne perce (critère révisé : le
« 9 justes sur 10 » de l'audit est hors d'atteinte par construction, 25 justes sur 42 en rétrospectif).

Usage :
  python3 tools/double_lecture.py <episode>        # les lectures d'un Reel, sa rétention, et ce qu'elles annoncent
  python3 tools/double_lecture.py --verif          # recalcule les repères du méta-audit sur mesures/stats_reels.csv
  python3 tools/double_lecture.py --suivi          # Reels sortis depuis le 6/12 17:00 UTC : lecture contre verdict
  python3 tools/double_lecture.py --suivi 2026-12-05   # même chose depuis ce jour (UTC)
  python3 tools/double_lecture.py --retro          # même chose sur tous les Reels déjà sortis
  python3 tools/double_lecture.py --retention      # repères de rétention contre percée à H+24, sur tous les Reels lisibles
  python3 tools/double_lecture.py --essai          # prouve que la lecture de rétention sait rendre chaque cas

Rétention (refonte V2, bloc D, 9/12/2026 ; cahier de h du 8/12, §10) : à chaque lecture s'ajoutent l'abandon à 3 s
(mesures/accroche_ig.csv, reels_skip_rate, Instagram seul) et la part regardée (durée moyenne regardée divisée par la
durée du film, mesures/durees_reels.csv), pris au relevé Instagram le plus proche de H+24 à partir de H+20 ; avant,
le dernier relevé, dit « provisoire ». « Tient la rétention » : abandon sous le maximum et part regardée au-dessus du
minimum de editorial/en_vigueur.json → reperes.mesure.retention. « Frein = sujet » : rétention tenue, vues et partages
pour 1 000 vues sous reperes.mesure.frein_sujet, à H+24 ou plus. Une mesure absente s'écrit « non relevé » : elle
n'est ni devinée ni remplacée. La part regardée diffère de la part de spectateurs qui finissent, que l'API ne donne pas.
Le seuil de percée se lit dans reperes.mesure.percee_vues (seul endroit où il s'écrit). « percee_h24 » est le verdict
officiel du lot (10 000 à H+24 sur Instagram ou sur Facebook ; le seuil passé avant H+24 sur une plateforme dont les
relevés cessent ensuite vaut percée, un compteur de vues ne redescend pas ; None tant qu'une plateforme qui a des relevés
n'a pas le sien à H+24) ; « verdict » garde la lecture du méta-audit, qui compte aussi une percée Facebook plus tardive.
Valeurs interpolées entre les deux relevés qui encadrent l'heure visée ; pour IG H+1,5 seulement, à défaut, le relevé
le plus proche entre H+0,9 et H+2,1. Reprises très tardives (roues droites : FB 1 264 à H+48, 18 362 à H+190) : non
annoncées, à noter quand elles arrivent.
"""
import csv, collections, datetime as dt, json, os, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEUIL_IG, H_IG, TOL_IG = 2000, 1.5, 0.6   # relevé le plus proche entre H+0,9 et H+2,1 si rien n'encadre H+1,5
SEUIL_FB, H_FB = 3000, 24.0     # verdict FB à H+24 ; signal à H+12 (même seuil) ; voir --verif


def reperes(racine=RACINE):
    """editorial/en_vigueur.json → reperes.mesure : seul endroit où le seuil de percée et les repères de rétention s'écrivent."""
    try:
        m = json.load(open(os.path.join(racine, "editorial", "en_vigueur.json"), encoding="utf-8"))["reperes"]["mesure"]
        m["percee_vues"], m["retention"]["abandon_3s_max"], m["retention"]["part_regardee_min"], m["frein_sujet"]["vues_max"]
        return m
    except (OSError, ValueError, KeyError, TypeError) as e:
        sys.exit(f"editorial/en_vigueur.json → reperes.mesure absent ou incomplet ({type(e).__name__} : {e}) : "
                 "le seuil de percée et les repères de rétention ne s'écrivent que là")


MESURE = reperes()
PERCEE = MESURE["percee_vues"]
DEBUT_SUIVI = dt.datetime(2026, 12, 6, 17, 0, tzinfo=dt.timezone.utc)


def charger():
    ser = collections.defaultdict(list); pub = {}
    for r in csv.DictReader(open(os.path.join(RACINE, "mesures/stats_reels.csv"))):
        if not r["vues"]:
            continue
        h, v = float(r["heures"]), float(r["vues"])
        ser[(r["episode"], r["plateforme"])].append((h, v))
        t = dt.datetime.fromisoformat(r["releve"]) - dt.timedelta(hours=h)
        pub.setdefault((r["episode"], r["plateforme"]), t)
    return {k: sorted(set(v)) for k, v in ser.items()}, pub


def a_heure(s, h, tol=0.0):
    """Vues à l'heure h, interpolées entre les deux relevés qui l'encadrent ; sinon le relevé le plus proche à ± tol h."""
    for (h0, v0), (h1, v1) in zip(s, s[1:]):
        if h0 <= h <= h1:
            return v0 if h1 == h0 else v0 + (v1 - v0) * (h - h0) / (h1 - h0)
    proches = [(abs(hh - h), v) for hh, v in s if abs(hh - h) <= tol]
    return min(proches)[1] if proches else None


def auc(pos, neg):
    if not pos or not neg:
        return float("nan")
    return sum((p > n) + 0.5 * (p == n) for p in pos for n in neg) / (len(pos) * len(neg))


def _n(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def releves(racine=RACINE):
    """{(épisode, plateforme): [relevé, …]} par âge croissant ; chaque relevé garde les colonnes chiffrées du CSV."""
    out = collections.defaultdict(list)
    for r in csv.DictReader(open(os.path.join(racine, "mesures", "stats_reels.csv"), encoding="utf-8")):
        if r.get("erreur") or _n(r.get("vues")) is None or _n(r.get("heures")) is None:
            continue
        out[(r["episode"], r["plateforme"])].append({k: _n(r.get(k)) for k in
            ("heures", "vues", "portee", "duree_moy_s", "partages", "enregistrements", "likes", "commentaires")})
    return {k: sorted(v, key=lambda x: x["heures"]) for k, v in out.items()}


def balayages(racine=RACINE):
    """{épisode: [(âge h, % d'abandon à 3 s)]} : mesures/accroche_ig.csv, Instagram seul."""
    out, f = collections.defaultdict(list), os.path.join(racine, "mesures", "accroche_ig.csv")
    if os.path.exists(f):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            h, v = _n(r.get("heures")), _n(r.get("valeur"))
            if h is not None and v is not None:
                out[r["episode"]].append((h, v))
    return out


def durees(racine=RACINE):
    f = os.path.join(racine, "mesures", "durees_reels.csv")
    if not os.path.exists(f):
        return {}
    return {r["episode"]: _n(r["duree_s"]) for r in csv.DictReader(open(f, encoding="utf-8")) if _n(r.get("duree_s"))}


def retention(ep, rel, bal, dur, mesure=None):
    """Abandon à 3 s, part regardée et rapports aux comptes touchés d'un Reel sur Instagram, au relevé le plus proche
    de H+24 à partir de H+20 ; sinon au dernier relevé, « provisoire ». Une mesure absente vaut None (« non relevé »)."""
    m = mesure or MESURE
    rs = rel.get((ep, "instagram"), [])
    vide = dict(age_h=None, provisoire=None, vues=None, abandon_3s=None, part_regardee=None, duree_moy_s=None,
                partages_pm_vues=None, pm_touches={}, tient=None, frein_sujet=None)
    if not rs:
        return vide
    tard = [r for r in rs if r["heures"] >= 20]
    r = min(tard, key=lambda x: abs(x["heures"] - 24.0)) if tard else rs[-1]
    proches = [(abs(h - r["heures"]), v) for h, v in bal.get(ep, []) if abs(h - r["heures"]) <= 1.5]
    abandon = min(proches)[1] if proches else None
    d = dur.get(ep)
    part = round(100 * r["duree_moy_s"] / d, 1) if r["duree_moy_s"] and d else None
    pm = {k: round(1000 * r[k] / r["portee"], 1) for k in ("partages", "enregistrements", "likes", "commentaires")
          if r["portee"] and r[k] is not None}
    ppv = round(1000 * r["partages"] / r["vues"], 2) if r["vues"] and r["partages"] is not None else None
    tient = None if abandon is None or part is None else (abandon < m["retention"]["abandon_3s_max"] and part > m["retention"]["part_regardee_min"])
    frein = None
    if tient is not None and tard and ppv is not None:
        frein = bool(tient and r["vues"] < m["frein_sujet"]["vues_max"] and ppv < m["frein_sujet"]["partages_pm_vues_max"])
    return dict(age_h=r["heures"], provisoire=not tard, vues=r["vues"], abandon_3s=abandon, part_regardee=part,
                duree_moy_s=r["duree_moy_s"], partages_pm_vues=ppv, pm_touches=pm, tient=tient, frein_sujet=frein)


def lecture(ser, ep):
    ig, fb = ser.get((ep, "instagram"), []), ser.get((ep, "facebook"), [])
    l_ig, l_fb, s_fb = a_heure(ig, H_IG, TOL_IG), a_heure(fb, H_FB), a_heure(fb, 12.0)
    v24 = a_heure(ig, 24.0); fb_der = fb[-1][1] if fb else None
    rate_ig = l_ig is not None and l_ig < SEUIL_IG
    rate_fb = l_fb is not None and l_fb < SEUIL_FB
    if l_ig is None and l_fb is None:
        prono = "pas de lecture"
    elif rate_ig and rate_fb:
        prono = "raté (rate les deux)"
    elif l_fb is None and rate_ig:
        prono = "IG raté ; FB " + ("≥ 3 000 à H+12 : percée probable" if s_fb and s_fb >= SEUIL_FB else "à lire à H+24")
    else:
        prono = "percée possible"
    ig_max = max((v for h, v in ig if h <= 24), default=0)
    if ig_max >= PERCEE or (fb_der or 0) >= PERCEE:
        verdict = True          # percée acquise sur l'une des deux plateformes
    elif ig and ig[-1][0] >= 24 and (not fb or fb[-1][0] >= 48):
        verdict = False
    else:
        verdict = None          # trop tôt
    fb_max = max((v for h, v in fb if h <= 24), default=0)
    if max(v24 or 0, l_fb or 0, ig_max, fb_max) >= PERCEE:
        h24 = True              # verdict officiel du lot : 10 000 à H+24, sur l'une des deux plateformes ; un compteur de
                                # vues ne redescend pas : le seuil passé avant H+24 vaut à H+24, même si les relevés cessent
    elif (ig or fb) and (not ig or v24 is not None) and (not fb or l_fb is not None):
        h24 = False
    else:
        h24 = None              # une plateforme n'a pas encore son relevé à H+24
    return dict(ig15=l_ig, fb12=s_fb, fb24=l_fb, ig24=v24, fb_der=fb_der, ig_der=ig[-1][1] if ig else None, prono=prono,
                verdict=verdict, percee_h24=h24)


def verif(ser, pub):
    eps = sorted({e for e, p in ser if p == "instagram"})
    print("1. Taux de percée IG (≥ 10 k à H+24), par période de sortie")
    per = collections.defaultdict(lambda: [0, 0])
    for e in eps:
        v = a_heure(ser[(e, "instagram")], 24.0)
        if v is None:
            continue
        d = pub[(e, "instagram")].date()
        k = "avant 14/11" if d < dt.date(2026, 11, 14) else ("14-22/11" if d < dt.date(2026, 11, 23) else "depuis 23/11")
        per[k][1] += 1; per[k][0] += v >= PERCEE
    for k in ("avant 14/11", "14-22/11", "depuis 23/11"):
        a, n = per[k]; print(f"   {k:<13} {a}/{n}")
    print(f"2. Lecture IG à H+{H_IG} (seuil {SEUIL_IG}) contre percée IG H+24")
    sous = [0, 0]; dessus = [0, 0]; pos, neg = [], []
    for e in eps:
        s = ser[(e, "instagram")]; l, v = a_heure(s, H_IG, TOL_IG), a_heure(s, 24.0)
        if l is None or v is None:
            continue
        (pos if v >= PERCEE else neg).append(l)
        b = sous if l < SEUIL_IG else dessus; b[1] += 1; b[0] += v >= PERCEE
    print(f"   sous {SEUIL_IG} : {sous[0]}/{sous[1]} ; à partir de {SEUIL_IG} : {dessus[0]}/{dessus[1]} ; AUC {auc(pos, neg):.2f} sur {len(pos)+len(neg)}")
    print("3. Facebook : vues à H+3, H+12 et H+24 contre percée FB (≥ 10 k au dernier relevé, suivi ≥ 48 h)")
    for h in (3.0, 12.0, 24.0):
        pos, neg = [], []
        for (e, p), s in ser.items():
            if p != "facebook" or s[-1][0] < 48:
                continue
            l = a_heure(s, h)
            if l is not None:
                (pos if s[-1][1] >= PERCEE else neg).append(l)
        print(f"   H+{h:g} : AUC {auc(pos, neg):.2f} sur {len(pos)+len(neg)} ({len(pos)} percées)", end="")
        if h >= 12 and pos:
            print(f" ; seuil {SEUIL_FB} : percées au-dessus {sum(x >= SEUIL_FB for x in pos)}/{len(pos)}, ratés au-dessus {sum(x >= SEUIL_FB for x in neg)}/{len(neg)}")
        else:
            print()
    print("4. Durée (mesures/durees_reels.csv) contre percée IG H+24")
    dur = {r["episode"]: float(r["duree_s"]) for r in csv.DictReader(open(os.path.join(RACINE, "mesures/durees_reels.csv"))) if r["duree_s"]}
    tr = collections.defaultdict(lambda: [0, 0])
    for e in eps:
        v = a_heure(ser[(e, "instagram")], 24.0)
        if v is None or e not in dur:
            continue
        d = dur[e]; k = "< 25 s" if d < 25 else "25-32 s" if d < 32 else "32-45 s" if d <= 45 else "> 45 s"
        tr[k][1] += 1; tr[k][0] += v >= PERCEE
    for k in ("< 25 s", "25-32 s", "32-45 s", "> 45 s"):
        print(f"   {k:<8} {tr[k][0]}/{tr[k][1]}")


def suivi(ser, pub, debut=DEBUT_SUIVI):
    eps = sorted({e for (e, p), t in pub.items() if t >= debut})
    rates = rates_faux = possibles = possibles_vrais = 0
    rel, bal, dur = releves(), balayages(), durees()
    for e in eps:
        l = lecture(ser, e)
        r = retention(e, rel, bal, dur)
        l.update(abandon_3s=r["abandon_3s"], part_regardee=r["part_regardee"], tient=r["tient"])
        print(e, {k: (round(v) if isinstance(v, float) else v) for k, v in l.items()})
        if l["verdict"] is None:
            continue
        if l["prono"].startswith("raté"):
            rates += 1; rates_faux += l["verdict"]
        elif l["prono"] == "percée possible":
            possibles += 1; possibles_vrais += l["verdict"]
    print(f"classés ratés : {rates}, dont {rates_faux} ont percé (critère : 0 sur les 10 prochains Reels) ;"
          f" « percée possible » : {possibles_vrais}/{possibles} ont percé")


def croisement(ser, rel=None, bal=None, dur=None, mesure=None):
    """Les repères de rétention disent-ils quelque chose de la percée ? Tous les Reels dont la rétention se lit à H+24
    (ni provisoire, ni « non relevé ») et qui ont un verdict à H+24. → (tient et perce, tient sans percer, ne tient pas
    et perce, ne tient pas sans percer, p du test exact de Fisher). Observation sans tirage au sort : la rétention se lit
    après la sortie, sur un film que la plateforme a déjà plus ou moins montré ; elle ne trie rien avant."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import codage_prealable
    rel, bal, dur = rel or releves(), bal or balayages(), dur or durees()
    t = collections.Counter()
    for ep in sorted({e for e, p in rel if p == "instagram"}):
        r = retention(ep, rel, bal, dur, mesure)
        if not r or r.get("tient") is None or r.get("provisoire"):
            continue
        perce = lecture(ser, ep)["percee_h24"]
        if perce is not None:
            t[bool(r["tient"]), bool(perce)] += 1
    a, b, c, d = t[True, True], t[True, False], t[False, True], t[False, False]
    return a, b, c, d, (codage_prealable.fisher(a, b, c, d) if (a + b) and (c + d) and (a + c) and (b + d) else None)


def dire_retention(r):
    """Les lignes de rétention d'un Reel, mesure absente écrite « non relevé »."""
    if r["age_h"] is None:
        return ["rétention : non relevé (aucun relevé Instagram)"]
    nr = lambda v, u="": "non relevé" if v is None else f"{v:g}{u}"
    ret = MESURE["retention"]
    etat = {True: "tient la rétention", False: "ne tient pas la rétention", None: "rétention non jugée (mesure absente)"}[r["tient"]]
    out = [f"rétention à H+{r['age_h']:.1f}{' (provisoire, avant H+20)' if r['provisoire'] else ''} : abandon à 3 s {nr(r['abandon_3s'], ' %')}"
           f" (repère : sous {ret['abandon_3s_max']} %), part regardée {nr(r['part_regardee'], ' %')} (repère : plus de {ret['part_regardee_min']} %) : {etat}",
           "pour 1 000 comptes touchés : " + (", ".join(f"{k} {v:g}" for k, v in r["pm_touches"].items()) or "non relevé")
           + f" ; partages pour 1 000 vues : {nr(r['partages_pm_vues'])}"]
    if r["frein_sujet"]:
        out.append("rétention tenue sans percée : le frein est le sujet ou la promesse, retour à l'étape 1 (recette, « Les vérifications »)")
    return out


def essai():
    """Chaque cas de la lecture de rétention et du verdict à H+24 doit sortir comme attendu, sur des relevés fabriqués."""
    m = {"percee_vues": 10000, "retention": {"abandon_3s_max": 28, "part_regardee_min": 58},
         "frein_sujet": {"vues_max": 5000, "partages_pm_vues_max": 1.0}}
    def rel(h, vues, moy, part=0, portee=1000):
        return {"heures": h, "vues": vues, "portee": portee, "duree_moy_s": moy, "partages": part, "enregistrements": 2, "likes": 10, "commentaires": 1}
    cas = [
        ("tient : 25 % d'abandon, 60 % regardé", {("a", "instagram"): [rel(3, 900, 15), rel(24.2, 2971, 18, 1)]}, {"a": [(24.0, 25)]}, {"a": 30},
         lambda r: r["tient"] is True and r["frein_sujet"] is True and r["part_regardee"] == 60 and not r["provisoire"]),
        ("ne tient pas : 32 % d'abandon", {("a", "instagram"): [rel(24.2, 2971, 18, 1)]}, {"a": [(24.0, 32)]}, {"a": 30}, lambda r: r["tient"] is False and r["frein_sujet"] is False),
        ("ne tient pas : 55 % regardé", {("a", "instagram"): [rel(24.2, 2971, 16.5, 1)]}, {"a": [(24.0, 25)]}, {"a": 30}, lambda r: r["tient"] is False),
        ("tient et dépasse 5 000 vues : pas de frein sujet", {("a", "instagram"): [rel(24.2, 6000, 18, 1)]}, {"a": [(24.0, 25)]}, {"a": 30}, lambda r: r["tient"] is True and r["frein_sujet"] is False),
        ("tient, 2 partages pour 1 000 vues : pas de frein sujet", {("a", "instagram"): [rel(24.2, 3000, 18, 6)]}, {"a": [(24.0, 25)]}, {"a": 30}, lambda r: r["tient"] is True and r["frein_sujet"] is False),
        ("abandon non relevé : rétention non jugée", {("a", "instagram"): [rel(24.2, 2971, 18, 1)]}, {}, {"a": 30}, lambda r: r["tient"] is None and r["abandon_3s"] is None and r["frein_sujet"] is None),
        ("durée du film inconnue : part regardée non relevée", {("a", "instagram"): [rel(24.2, 2971, 18, 1)]}, {"a": [(24.0, 25)]}, {}, lambda r: r["part_regardee"] is None and r["tient"] is None),
        ("avant H+20 : provisoire, frein sujet non jugé", {("a", "instagram"): [rel(3.1, 900, 18, 0)]}, {"a": [(3.0, 25)]}, {"a": 30}, lambda r: r["provisoire"] is True and r["tient"] is True and r["frein_sujet"] is None),
        ("abandon relevé à plus de 1,5 h du relevé : non relevé", {("a", "instagram"): [rel(24.2, 2971, 18, 1)]}, {"a": [(20.0, 25)]}, {"a": 30}, lambda r: r["abandon_3s"] is None),
        ("aucun relevé Instagram", {}, {}, {"a": 30}, lambda r: r["age_h"] is None and r["tient"] is None),
    ]
    rates = 0
    for nom, rl, bal, dur, attendu in cas:
        ok = attendu(retention("a", rl, bal, dur, m))
        rates += not ok
        print(f"  {'ok   ' if ok else 'ÉCHEC'} {nom}")
    s = lambda *pts: sorted(pts)
    verdicts = [
        ("IG 12 000 à H+24 : percée", {("a", "instagram"): s((1.5, 3000.0), (23.0, 11000.0), (25.0, 13000.0))}, True),
        ("FB 10 500 à H+24, IG 2 000 : percée", {("a", "instagram"): s((1.5, 900.0), (23.0, 1900.0), (25.0, 2100.0)), ("a", "facebook"): s((12.0, 4000.0), (23.0, 10000.0), (25.0, 11000.0))}, True),
        ("IG 2 000 et FB 2 500 à H+24 : pas de percée", {("a", "instagram"): s((1.5, 900.0), (23.0, 1900.0), (25.0, 2100.0)), ("a", "facebook"): s((12.0, 1000.0), (23.0, 2400.0), (25.0, 2600.0))}, False),
        ("FB 807 à H+12 puis 87 000 à H+190, sous 10 000 à H+24 : pas de percée à H+24", {("a", "instagram"): s((1.5, 900.0), (23.0, 1900.0), (25.0, 2100.0)), ("a", "facebook"): s((12.0, 807.0), (23.0, 5000.0), (25.0, 6000.0), (190.0, 87000.0))}, False),
        ("IG relevé jusqu'à H+10 seulement : trop tôt", {("a", "instagram"): s((1.5, 900.0), (10.0, 1500.0))}, None),
        ("IG à H+24 sous le seuil, FB sans relevé après H+12 : trop tôt", {("a", "instagram"): s((1.5, 900.0), (23.0, 1900.0), (25.0, 2100.0)), ("a", "facebook"): s((3.0, 100.0), (12.0, 900.0))}, None),
        ("IG 12 000 à H+10 puis plus aucun relevé : percée, le seuil est passé avant H+24", {("a", "instagram"): s((1.5, 3000.0), (10.0, 12000.0))}, True),
        ("FB 11 000 à H+20 puis plus aucun relevé, IG 2 000 à H+24 : percée", {("a", "instagram"): s((1.5, 900.0), (23.0, 1900.0), (25.0, 2100.0)), ("a", "facebook"): s((12.0, 4000.0), (20.0, 11000.0))}, True),
        ("IG illisible après H+5, FB 1 935 à H+24 puis 24 782 à H+40 : pas de verdict à H+24 (Instagram manque)", {("a", "instagram"): s((1.5, 1300.0), (4.7, 1918.0)), ("a", "facebook"): s((12.0, 1006.0), (23.0, 1900.0), (25.0, 1970.0), (40.0, 24782.0))}, None),
    ]
    for nom, ser, attendu in verdicts:
        ok = lecture(ser, "a")["percee_h24"] is attendu
        rates += not ok
        print(f"  {'ok   ' if ok else 'ÉCHEC'} {nom}")
    n = len(cas) + len(verdicts)
    print(f"double lecture : {n - rates} sur {n} comme attendu")
    return 1 if rates else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--essai":
        sys.exit(essai())
    ser, pub = charger()
    if sys.argv[1] == "--verif":
        verif(ser, pub)
    elif sys.argv[1] == "--suivi":
        debut = DEBUT_SUIVI
        if len(sys.argv) > 2:
            debut = dt.datetime.fromisoformat(sys.argv[2]).replace(tzinfo=dt.timezone.utc)
        suivi(ser, pub, debut)
    elif sys.argv[1] == "--retention":
        a, b, c, d, p = croisement(ser)
        R = MESURE["retention"]
        print(f"repères de rétention (abandon à 3 s sous {R['abandon_3s_max']} %, plus de {R['part_regardee_min']} % regardé) contre percée à H+24, {a + b + c + d} Reels lisibles")
        print(f"  tiennent les deux repères : {a} percée(s) sur {a + b}")
        print(f"  ne les tiennent pas       : {c} percée(s) sur {c + d}")
        print("  test exact de Fisher : " + (f"p = {p:.3f}" if p is not None else "non calculable (une ligne ou une colonne vide)")
              + " ; observation sans tirage au sort, lue après la sortie")
    elif sys.argv[1] == "--retro":
        suivi(ser, pub, dt.datetime(2000, 1, 1, tzinfo=dt.timezone.utc))
    else:
        for k, v in lecture(ser, sys.argv[1]).items():
            print(f"{k:<10} {round(v) if isinstance(v, float) else v}")
        for l in dire_retention(retention(sys.argv[1], releves(), balayages(), durees())):
            print(l)
