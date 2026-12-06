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
  python3 tools/double_lecture.py <episode>        # les lectures d'un Reel et ce qu'elles annoncent
  python3 tools/double_lecture.py --verif          # recalcule les repères du méta-audit sur mesures/stats_reels.csv
  python3 tools/double_lecture.py --suivi          # Reels sortis depuis le 6/12 17:00 UTC : lecture contre verdict
  python3 tools/double_lecture.py --retro          # même chose sur tous les Reels déjà sortis
Valeurs interpolées entre les deux relevés qui encadrent l'heure visée ; pour IG H+1,5 seulement, à défaut, le relevé
le plus proche entre H+0,9 et H+2,1. Reprises très tardives (roues droites : FB 1 264 à H+48, 18 362 à H+190) : non
annoncées, à noter quand elles arrivent.
"""
import csv, collections, datetime as dt, os, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEUIL_IG, H_IG, TOL_IG = 2000, 1.5, 0.6   # relevé le plus proche entre H+0,9 et H+2,1 si rien n'encadre H+1,5
SEUIL_FB, H_FB = 3000, 24.0     # verdict FB à H+24 ; signal à H+12 (même seuil) ; voir --verif
PERCEE = 10000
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
    return dict(ig15=l_ig, fb12=s_fb, fb24=l_fb, ig24=v24, fb_der=fb_der, prono=prono, verdict=verdict)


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
    for e in eps:
        l = lecture(ser, e)
        print(e, {k: (round(v) if isinstance(v, float) else v) for k, v in l.items()})
        if l["verdict"] is None:
            continue
        if l["prono"].startswith("raté"):
            rates += 1; rates_faux += l["verdict"]
        elif l["prono"] == "percée possible":
            possibles += 1; possibles_vrais += l["verdict"]
    print(f"classés ratés : {rates}, dont {rates_faux} ont percé (critère : 0 sur les 10 prochains Reels) ;"
          f" « percée possible » : {possibles_vrais}/{possibles} ont percé")


if __name__ == "__main__":
    ser, pub = charger()
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--verif":
        verif(ser, pub)
    elif sys.argv[1] == "--suivi":
        suivi(ser, pub)
    elif sys.argv[1] == "--retro":
        suivi(ser, pub, dt.datetime(2000, 1, 1, tzinfo=dt.timezone.utc))
    else:
        for k, v in lecture(ser, sys.argv[1]).items():
            print(f"{k:<7} {round(v) if isinstance(v, float) else v}")
