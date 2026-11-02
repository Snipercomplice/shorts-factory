#!/usr/bin/env python3
"""Essai tiré au sort : accroche règle A contre accroche « scène » (protocole préenregistré, recherche/veille/ESSAIS.md n° 2).
  python3 tools/essai_accroche.py attribuer episodes/<id> --type <type_sujet> --creneau <A|B|C>
        → écrit `accroche_variante` ("A" ou "S") dans script.json et une ligne dans mesures/essai_accroche.csv ;
          un épisode déjà attribué garde sa variante (idempotent) ; essai arrêté → toujours "A", rien d'écrit
  python3 tools/essai_accroche.py bilan [--heures 24]      # n, % regardé, partages ‰ par bras, rééchantillonnage, niveau
  python3 tools/essai_accroche.py arreter | reprendre      # retour arrière : mesures/essai_accroche.json → actif false/true
  python3 tools/essai_accroche.py --test                   # équilibrage et idempotence sur un journal temporaire

Tirage : strate = (type de sujet, créneau). Dans la strate, la variante la moins servie ; à égalité, pile ou face
déterministe (hachage de l'identifiant d'épisode + graine du protocole), donc rejouable et sans choix humain.
Variante A = règle A du brief §2 quater (you + perte ou croyance attaquée + manque). Variante S = règle 1 du §2 bis
d'avant le 2/11 (« une scène, pas un sujet » : you en train de faire le geste, sans perte annoncée). Tout le reste
identique (mascotte, clarté, fin, juges). Les deux variantes restent vraies telles quelles (règle 11 du §2 bis).
Lecture : H+24 (et H+72 pour confirmer), taux de partage rapporté aux vues, % regardé. Un épisode n'entre dans le bilan
que s'il a un relevé Instagram dans la fenêtre (H+24 ± 8 h, H+72 ± 12 h ; revue GPT du 2/11, h) ; un épisode dont la
variante du journal diffère de `accroche_variante` dans script.json est exclu tant que l'incohérence n'est pas corrigée.
Le ratio n'est calculé que si chaque bras totalise ≥ 5 partages (garde-fou provisoire : 0/0 n'est jamais « robuste »).
Niveaux (préenregistrés) :
  prometteur   : ≥ 8 Reels par bras, taux de partage ≥ 2 × l'autre bras ET % regardé médian ≥ +10 points ;
  non concluant : tout le reste ;
  robuste      : ≥ 24 Reels par bras, ratio ≥ 2 dont l'intervalle à 90 % par rééchantillonnage exclut 1, à H+24 et H+72.
Les 14 premiers jours sont exploratoires : aucune règle ne devient permanente avant « robuste »."""
import csv, hashlib, json, os, random, statistics, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(ROOT, "mesures", "essai_accroche.csv")
ETAT = os.path.join(ROOT, "mesures", "essai_accroche.json")
COLS = ["episode", "variante", "type", "creneau", "date", "mode"]
GRAINE = "accroche-2026-11-02"
TOLERANCE_H = {24: 8, 72: 12}      # fenêtre admise autour de l'âge cible (h, 2/11)
PARTAGES_MIN = 5                   # partages par bras en dessous desquels aucun ratio n'est calculé


def etat():
    try:
        return json.load(open(ETAT, encoding="utf-8"))
    except (OSError, ValueError):
        return {"actif": True, "graine": GRAINE, "debut": "2026-11-03"}


def journal(path=CSV):
    return list(csv.DictReader(open(path, encoding="utf-8"))) if os.path.exists(path) else []


def tirer(eid, typ, cren, rows, graine=GRAINE):
    """→ (variante, mode) ; mode = 'equilibre' (minorité de la strate) ou 'hasard' (égalité)."""
    strate = [r for r in rows if r["type"] == typ and r["creneau"] == cren]
    na = sum(1 for r in strate if r["variante"] == "A")
    ns = len(strate) - na
    if na != ns:
        return ("S" if na > ns else "A"), "equilibre"
    h = hashlib.sha256(f"{graine}:{eid}".encode()).hexdigest()
    return ("A" if int(h, 16) % 2 == 0 else "S"), "hasard"


def attribuer(ep, typ, cren, path=CSV, ecrire_script=True):
    eid = os.path.basename(ep.rstrip("/"))
    sp = os.path.join(ep, "script.json")
    s = json.load(open(sp, encoding="utf-8")) if os.path.exists(sp) else {}
    if not etat().get("actif", True):
        return "A", "essai arrêté"
    for r in journal(path):
        if r["episode"] == eid:
            if ecrire_script and s and s.get("accroche_variante") != r["variante"]:
                s["accroche_variante"] = r["variante"]          # script créé après le tirage : recopie (revue GPT 2/11, point 3)
                json.dump(s, open(sp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
                open(sp, "a", encoding="utf-8").write("\n")
            return r["variante"], "déjà attribué"
    var, mode = tirer(eid, typ, cren, journal(path), etat().get("graine", GRAINE))
    neuf = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        if neuf:
            w.writeheader()
        from datetime import datetime, timezone
        w.writerow({"episode": eid, "variante": var, "type": typ, "creneau": cren,
                    "date": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "mode": mode})
    if ecrire_script and s:
        s["accroche_variante"] = var
        json.dump(s, open(sp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        open(sp, "a", encoding="utf-8").write("\n")
    return var, mode


def _duree_voix(ep):
    p = os.path.join(ep, "voix.mp3")
    if not os.path.exists(p):
        return None
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def tolerance(cible):
    return TOLERANCE_H.get(int(cible), 8 if cible <= 48 else 12)


def _releve(cible, path=None):
    """{episode: relevé IG le plus proche de H+cible}, seulement dans la fenêtre ± tolerance(cible) ; sinon l'épisode est absent."""
    par = {}
    tol = tolerance(cible)
    p = path or os.path.join(ROOT, "mesures", "stats_reels.csv")
    for r in csv.DictReader(open(p, encoding="utf-8")) if os.path.exists(p) else []:
        if r["plateforme"] != "instagram" or not r["vues"] or abs(float(r["heures"]) - cible) > tol:
            continue
        b = par.get(r["episode"])
        if b is None or abs(float(r["heures"]) - cible) < abs(float(b["heures"]) - cible):
            par[r["episode"]] = r
    return par


def coherent(eid, variante):
    """False si script.json existe et porte une autre variante que le journal (épisode exclu du bilan)."""
    sp = os.path.join(ROOT, "episodes", eid, "script.json")
    if not os.path.exists(sp):
        return True
    try:
        return json.load(open(sp, encoding="utf-8")).get("accroche_variante") == variante
    except ValueError:
        return False


def intervalle(a, s, n_boot, graine=GRAINE):
    """Intervalle à 90 % du ratio partages A/S par rééchantillonnage ; un tirage où un bras tombe à 0 partage compte 1
    (il ne sépare pas les bras), donc l'intervalle ne peut jamais exclure 1 par un infini."""
    rng = random.Random(graine)
    ratios = []
    for _ in range(n_boot):
        ra = _taux([rng.choice(a) for _ in a]); rs = _taux([rng.choice(s) for _ in s])
        ratios.append(ra / rs if ra and rs else 1.0)
    ratios.sort()
    return ratios[int(0.05 * n_boot)], ratios[int(0.95 * n_boot) - 1]


def _taux(bras):
    v = sum(x["vues"] for x in bras); p = sum(x["partages"] for x in bras)
    return 1000 * p / v if v else 0


def bilan(cible=24, n_boot=4000):
    rows = journal()
    if not rows:
        print("aucun épisode attribué"); return
    rel = _releve(cible)
    bras = {"A": [], "S": []}
    sans_releve, incoherents = [], []
    for r in rows:
        if not coherent(r["episode"], r["variante"]):
            incoherents.append(r["episode"]); continue
        st = rel.get(r["episode"])
        if not st:
            sans_releve.append(r["episode"]); continue
        d = _duree_voix(os.path.join(ROOT, "episodes", r["episode"]))
        pct = 100 * float(st["duree_moy_s"]) / d if d and st["duree_moy_s"] else None
        bras[r["variante"]].append({"episode": r["episode"], "vues": int(st["vues"]), "partages": int(st["partages"] or 0), "pct": pct})
    print(f"Essai accroche A contre S, relevé H+{cible:g} ± {tolerance(cible)} h (attribués {len(rows)}, mesurés {sum(len(b) for b in bras.values())}, "
          f"exclus sans relevé dans la fenêtre {len(sans_releve)}, exclus journal ≠ script {len(incoherents)})")
    if incoherents:
        print("  À CORRIGER avant toute lecture (variante du journal ≠ script.json) : " + ", ".join(incoherents))
    for k, b in bras.items():
        pcts = [x["pct"] for x in b if x["pct"] is not None]
        print(f"  {k} : n = {len(b):2}  partages {_taux(b):.2f} ‰  % regardé médian {statistics.median(pcts):.0f} %" if pcts
              else f"  {k} : n = {len(b):2}  (pas de % regardé)")
    a, s = bras["A"], bras["S"]
    if not a or not s or min(len(a), len(s)) < 2:
        print("  niveau : NON CONCLUANT (moins de 2 Reels mesurés dans un bras)"); return "non concluant"
    pa_, ps_ = sum(x["partages"] for x in a), sum(x["partages"] for x in s)
    if min(pa_, ps_) < PARTAGES_MIN:
        print(f"  niveau : NON CONCLUANT (partages A = {pa_}, S = {ps_} ; au moins {PARTAGES_MIN} par bras avant tout ratio)"); return "non concluant"
    ratio = _taux(a) / _taux(s)
    lo, hi = intervalle(a, s, n_boot)
    pa = statistics.median(x["pct"] for x in a if x["pct"] is not None) if any(x["pct"] is not None for x in a) else None
    ps = statistics.median(x["pct"] for x in s if x["pct"] is not None) if any(x["pct"] is not None for x in s) else None
    dpct = (pa - ps) if pa is not None and ps is not None else None
    print(f"  ratio partages A/S = {ratio:.2f} (intervalle 90 % par rééchantillonnage {lo:.2f}-{hi:.2f}) ; "
          f"% regardé A − S = {dpct:+.0f} pts" if dpct is not None else f"  ratio partages A/S = {ratio:.2f} ({lo:.2f}-{hi:.2f})")
    n = min(len(a), len(s))
    gagnant = ratio >= 2 or (ratio <= 0.5)
    if n >= 24 and gagnant and (lo > 1 or hi < 1):
        niveau = "ROBUSTE"
    elif n >= 8 and gagnant and dpct is not None and abs(dpct) >= 10 and (dpct > 0) == (ratio > 1):
        niveau = "PROMETTEUR (exploratoire : on continue, rien ne devient permanent)"
    else:
        niveau = "NON CONCLUANT"
    print(f"  niveau : {niveau} (n par bras = {n} ; prometteur ≥ 8, robuste ≥ 24)")
    return niveau


def test():
    import tempfile
    fails = 0
    def expect(name, ok):
        nonlocal fails
        print(f"  {'ok ' if ok else 'ÉCHEC'} {name}")
        fails += 0 if ok else 1
    tmp = os.path.join(tempfile.mkdtemp(), "j.csv")
    seq = []
    for i in range(8):
        v, mode = attribuer(f"/nonexistent/ep{i}", "mythe_argent", "A", path=tmp, ecrire_script=False)
        seq.append(v)
    expect("8 tirages même strate → 4 A et 4 S", seq.count("A") == 4 and seq.count("S") == 4)
    expect("jamais 3 fois de suite la même variante", all(len(set(seq[i:i + 3])) > 1 for i in range(6)))
    v2, mode = attribuer("/nonexistent/ep0", "mythe_argent", "A", path=tmp, ecrire_script=False)
    expect("idempotent : ep0 garde sa variante", v2 == seq[0] and mode == "déjà attribué")
    v3, m3 = attribuer("/nonexistent/epX", "danger_corps", "C", path=tmp, ecrire_script=False)
    expect("nouvelle strate → pile ou face (mode hasard)", m3 == "hasard" and v3 in "AS")
    expect("déterministe : même id, même graine, même résultat", tirer("epX", "danger_corps", "C", [])[0] == v3)
    # revue GPT 2/11, point 3 : script créé après le tirage → la variante est recopiée au 2e appel
    d = tempfile.mkdtemp(); ep = os.path.join(d, "ep_tard"); os.makedirs(ep)
    v4, _ = attribuer(ep, "mythe_argent", "B", path=tmp)
    json.dump({"lines": [{"text": "x"}]}, open(os.path.join(ep, "script.json"), "w"))
    v5, m5 = attribuer(ep, "mythe_argent", "B", path=tmp)
    expect("script créé après le tirage : variante recopiée au 2e appel",
           m5 == "déjà attribué" and json.load(open(os.path.join(ep, "script.json"))).get("accroche_variante") == v4 == v5)
    # point 1 : relevé hors fenêtre exclu
    st = os.path.join(d, "stats.csv")
    with open(st, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["releve", "episode", "plateforme", "heures", "vues", "partages", "duree_moy_s"]); w.writeheader()
        w.writerow({"releve": "x", "episode": "jeune", "plateforme": "instagram", "heures": "6.0", "vues": "500", "partages": "1", "duree_moy_s": "10"})
        w.writerow({"releve": "x", "episode": "bon", "plateforme": "instagram", "heures": "24.2", "vues": "2000", "partages": "2", "duree_moy_s": "12"})
        w.writerow({"releve": "x", "episode": "bon", "plateforme": "instagram", "heures": "58.0", "vues": "2500", "partages": "2", "duree_moy_s": "12"})
    expect("H+24 ± 8 h : relevé à H+6 exclu, H+24,2 retenu", set(_releve(24, st)) == {"bon"})
    expect("H+72 ± 12 h : H+58 exclu, personne", set(_releve(72, st)) == set())
    # point 2 : 0/0 et bras à 0 partage ne sont jamais « robustes »
    za = [{"episode": f"a{i}", "vues": 2000, "partages": 0, "pct": 50} for i in range(24)]
    zs = [{"episode": f"s{i}", "vues": 2000, "partages": 0, "pct": 45} for i in range(24)]
    lo, hi = intervalle(za, zs, 400)
    expect("0/0 : intervalle = 1-1, n'exclut pas 1", lo == 1.0 and hi == 1.0)
    za[0]["partages"] = 3
    lo, hi = intervalle(za, zs, 400)
    expect("3 partages contre 0 : intervalle n'exclut pas 1", lo <= 1 <= hi)
    expect("seuil : 5 partages par bras avant tout ratio", PARTAGES_MIN == 5)
    print(f"{fails} échec(s)" if fails else "tous les tests passent")
    return fails


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); sys.exit(2)
    if a[0] == "--test":
        sys.exit(1 if test() else 0)
    if a[0] in ("arreter", "reprendre"):
        e = etat(); e["actif"] = a[0] == "reprendre"
        json.dump(e, open(ETAT, "w", encoding="utf-8"), indent=1); print(f"essai accroche : actif = {e['actif']} → {ETAT}"); return
    if a[0] == "bilan":
        h = float(a[a.index("--heures") + 1]) if "--heures" in a else 24
        bilan(h); return
    if a[0] == "attribuer":
        ep = a[1]
        typ = a[a.index("--type") + 1] if "--type" in a else "?"
        cren = a[a.index("--creneau") + 1] if "--creneau" in a else "?"
        v, mode = attribuer(ep, typ, cren)
        print(f"{os.path.basename(ep.rstrip('/'))} : accroche variante {v} ({mode}) ; strate {typ}/{cren}")
        print("  A = you + perte ou croyance attaquée + manque (brief §2 quater) ; S = scène vécue sans perte annoncée (règle 1 du §2 bis). Vraie telle quelle dans les deux cas.")
        return
    print(__doc__); sys.exit(2)


if __name__ == "__main__":
    main()
