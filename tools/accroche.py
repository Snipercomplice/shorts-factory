#!/usr/bin/env python3
"""Accroche (1re phrase dite) : contrôle par le code de la règle A du brief §2 quater (v2.9, 2/11).
  python3 tools/accroche.py "Your 3,000-mile oil change is throwing money away."   # verdict d'une phrase
  python3 tools/accroche.py --historique        # toutes les accroches publiées, verdict + stats Instagram
  python3 tools/accroche.py --historique --csv  # même chose en CSV (pour l'analyste ou le bilan)

Règle A (remplace, pour la 1re phrase seulement, la règle 1 du §2 bis « une scène, pas un sujet ») : la 1re phrase
  1. parle au spectateur (you / your, ou impératif « Never… », « Stop… ») ;
  2. porte une PERTE pour lui (argent, corps, voiture), attaque une croyance qu'il a (« you think… », « myth ») ou
     interdit un geste (« Never wear this while driving. ») ;
  3. ouvre un manque précis sans le combler : la cause, l'objet ou le « pourquoi » reste caché jusqu'à 5-8 s.
Les points 1 et 2 sont vérifiés ici (ALERTE) ; le point 3 est un indice (ATTENTION) : c'est le juge texte
(critique_planche.py --texte, critère C0) qui le tranche. Une description neutre de la situation (« You change your oil
every 3,000 miles, like the sticker says. ») échoue au point 2 : c'est le défaut relevé par le retour externe du 2/11.

Utilisé par tools/check_script.py (section « accroche »). Code de sortie 1 si ALERTE sur la phrase donnée."""
import csv, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

YOU = re.compile(r"\byou(r|'re|'ve|'ll|'d)?\b", re.I)
ARGENT = re.compile(r"\$\s?\d|\b(dollars?|bucks|money|cash|pay(s|ing)?|paid|cost(s|ing)?|wast(e|es|ed|ing)|"
                    r"throw(s|ing)? away|bills?|overpay\w*|extra|price|budget|scam\w*)\b", re.I)
CORPS = re.compile(r"\b(kill\w*|die[sd]?|dying|dead(ly)?|death|crash\w*|break(s|ing)?|broken|hurt\w*|injur\w*|legs?|"
                   r"neck|skull|ribs?|fire|burn(s|ing|ed)?|blind\w*|skid\w*|wreck\w*|destroy\w*|ruin\w*|damag\w*|"
                   r"explod\w*|smash\w*|fail(s|ing)?|dies|stranded|danger\w*|hit(s|ting)?|floor)\b", re.I)
CROYANCE = re.compile(r"\b(you (probably |still |really )?(think|believe)|you've been told|everyone (says|thinks)|"
                      r"they told you|myth|lie|wrong|actually|not what you think)\b", re.I)
INTERDIT = re.compile(r"^\s*(never|stop|don't|do not|quit)\b", re.I)   # impératif : parle à « you » et annonce un risque
MANQUE = re.compile(r"(\?|\b(this|that|these|those|one|why|here's|the reason|mistake|habit|secret|trick|"
                    r"never|stop|don't|do not|nobody|no one)\b)", re.I)


def verdict(phrase):
    """[(niveau, message)] pour une 1re phrase. niveau = ALERTE | ATTENTION | ''."""
    out = []
    interdit = bool(INTERDIT.search(phrase))
    if not YOU.search(phrase) and not interdit:
        out.append(("ALERTE", "accroche-A : ni « you » ni « your » dans la 1re phrase (règle A1)"))
    perte = [n for n, r in (("argent", ARGENT), ("corps/voiture", CORPS)) if r.search(phrase)]
    croy = bool(CROYANCE.search(phrase))
    if not perte and not croy and not interdit:
        out.append(("ALERTE", "accroche-A : aucune perte pour « you » (argent, corps, voiture) ni croyance attaquée dans "
                              "la 1re phrase : c'est une description de la situation, pas une accroche (règle A2)"))
    if not MANQUE.search(phrase):
        out.append(("ATTENTION", "accroche-A : aucun manque visible (this/that/one…, why, interdiction, question) ; "
                                 "vérifier que la 1re phrase ne donne pas déjà la réponse (règle A3, juge texte C0)"))
    if not out:
        out.append(("", f"accroche-A : you + {' + '.join(perte + (['croyance'] if croy else []) + (['interdiction'] if interdit else []))} + manque (règle A)"))
    return out


def premiere_phrase(text):
    m = re.match(r"(.+?[.?!])(\s|$)", text)
    return (m.group(1) if m else text).strip()


def historique():
    stats = {}
    p = os.path.join(ROOT, "mesures", "stats_reels.csv")
    for r in csv.DictReader(open(p, encoding="utf-8")) if os.path.exists(p) else []:
        if r["plateforme"] == "instagram" and r["vues"]:
            stats[r["episode"]] = r                       # dernier relevé
    rows = []
    for ep, r in sorted(stats.items()):
        d = os.path.join(ROOT, "episodes", ep)
        try:
            s = json.load(open(os.path.join(d, "script.json"), encoding="utf-8"))
        except (OSError, ValueError):
            continue
        dur = None
        if os.path.exists(os.path.join(d, "words.json")):
            w = json.load(open(os.path.join(d, "words.json"), encoding="utf-8"))
            w = w.get("words", w) if isinstance(w, dict) else w
            dur = w[-1]["end"] if w else None
        phrase = premiere_phrase(s["lines"][0]["text"])
        v = verdict(phrase)
        niv = "ALERTE" if any(n == "ALERTE" for n, _ in v) else ("ATTENTION" if any(n == "ATTENTION" for n, _ in v) else "ok")
        vues, part = int(r["vues"]), int(r["partages"] or 0)
        pct = round(100 * float(r["duree_moy_s"]) / (dur + 2)) if dur and r["duree_moy_s"] else ""   # +2 s : carton final
        rows.append({"episode": ep, "heures": round(float(r["heures"])), "vues": vues, "pct_regarde_approx": pct,
                     "partages_pm": round(1000 * part / vues, 1) if vues else "", "regle_A": niv, "accroche": phrase})
    return rows


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(2)
    if a[0] == "--historique":
        rows = historique()
        if "--csv" in a:
            w = csv.DictWriter(sys.stdout, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows); return
        for r in rows:
            print(f"{r['episode']:24} {r['heures']:4} h {r['vues']:5} vues {str(r['pct_regarde_approx']):>3} % "
                  f"{r['partages_pm']:>4} ‰  {r['regle_A']:<9} {r['accroche']}")
        for niv in ("ok", "ATTENTION", "ALERTE"):
            g = sorted(r["pct_regarde_approx"] for r in rows if r["regle_A"] == niv and r["pct_regarde_approx"] != "" and r["heures"] >= 24)
            if g:
                print(f"  {niv:<9} n={len(g):2}  % regardé médian {g[len(g) // 2]} %  (relevés ≥ 24 h)")
        print("  (% regardé approché = durée moyenne IG ÷ (voix + 2 s) ; le sujet change aussi la rétention : indice, pas preuve)")
        return
    phrase = " ".join(a)
    v = verdict(phrase)
    for n, m in v:
        print(f"  {n:<9} {m}")
    sys.exit(1 if any(n == "ALERTE" for n, _ in v) else 0)


if __name__ == "__main__":
    main()
