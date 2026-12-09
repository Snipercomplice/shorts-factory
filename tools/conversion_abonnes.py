#!/usr/bin/env python3
"""Abonnés gagnés pour 1 000 vues, sur Instagram et sur Facebook : mesure de la série de la V2.
  python3 tools/conversion_abonnes.py            # par plateforme : le compte entier, les Reels récents, la série contre les Reels d'avant
  python3 tools/conversion_abonnes.py --jours    # aussi le taux du compte, jour par jour (heure de Bruxelles)
  python3 tools/conversion_abonnes.py --ancien   # l'essai série du 22/11 (Reels d'avant la V2 qui portent un bloc « serie »)
  python3 tools/conversion_abonnes.py --essai    # prouve le calcul et les trois verdicts sur des relevés fabriqués

Pourquoi Facebook (refonte V2, bloc D, 9/12/2026) : cet outil ne comptait qu'Instagram, alors que du 2/11 au 8/12 la
Page Facebook gagne 5,6 abonnés pour 1 000 vues et le compte Instagram 0,46 (recalcul de la phase 0,
/mnt/project-files/refonte_phase0_2026-12-08/abonnes_pour_1000_vues.py ; ici : la ligne « compte entier »).

Sources : mesures/abonnes.csv (abonnés du compte et de la Page, chaque heure) et mesures/stats_reels.csv (vues de
chaque Reel sur chaque plateforme). Jour = jour de Bruxelles, dernier relevé du jour.
Compte entier : abonnés gagnés entre le premier et le dernier jour relevés, divisés par les vues gagnées par tous les
Reels sur la même période. C'est la seule ligne qui ne suppose rien.
Par Reel (estimation) : les abonnés gagnés un jour sont répartis entre les Reels au prorata des vues que chacun a
gagnées ce jour-là sur cette plateforme. Un abonné peut venir d'un ancien Reel, du profil ou d'ailleurs : c'est une
estimation, à lire sur un groupe de Reels, pas sur un seul. Si l'API donne les abonnés par Reel
(mesures/abonnements_ig.csv, colonne follows, tools/stats_reels.py), la colonne « réels » les affiche et c'est elle
qui compte ; au 9/12/2026 l'API ne les a jamais donnés.
Série de la V2 (editorial/recette.md, « La fin et la série ») : les premiers films du lot (tools/lot.py, hors pilotes)
contre les Reels sortis juste avant l'entrée de la V2, sur chaque plateforme. Tailles des deux groupes et facteur du
verdict : editorial/en_vigueur.json → reperes.mesure.serie. Confirmé si le taux est au moins multiplié par ce facteur,
réfuté s'il ne monte pas ; le verdict ne se rend qu'une fois le groupe complet.
Limite : « à vues comparables » n'est pas contrôlé par le calcul ; les vues des deux groupes sont imprimées, à lire."""
import csv, json, os, sys
from collections import defaultdict
from datetime import datetime
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
BXL = ZoneInfo("Europe/Brussels")
PLATEFORMES = ("instagram", "facebook")


def jour(s):
    return datetime.fromisoformat(s).astimezone(BXL).date()


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def charger(racine=ROOT):
    """→ (ab, vues) : ab[plateforme][jour] = abonnés au dernier relevé du jour ; vues[plateforme][épisode][jour] = vues cumulées."""
    ab, vues = defaultdict(dict), defaultdict(lambda: defaultdict(dict))
    f = os.path.join(racine, "mesures", "abonnes.csv")
    if os.path.exists(f):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            if num(r.get("abonnes")):
                ab[r["plateforme"]][jour(r["releve"])] = num(r["abonnes"])
    for r in csv.DictReader(open(os.path.join(racine, "mesures", "stats_reels.csv"), encoding="utf-8")):
        if not r.get("erreur") and num(r.get("vues")) is not None:
            vues[r["plateforme"]][r["episode"]][jour(r["releve"])] = num(r["vues"])
    return ab, vues


def estimer(ab, vues):
    """→ ({épisode: (vues, abonnés estimés)}, [(jour, abonnés gagnés, vues gagnées)]) pour une plateforme."""
    jours = sorted(ab)
    gain = defaultdict(dict)   # épisode -> jour -> vues gagnées ce jour
    for ep, d in vues.items():
        prec = 0
        for j in sorted(d):
            gain[ep][j] = max(d[j] - prec, 0)
            prec = d[j]
    est, lignes = defaultdict(float), []
    for a, b in zip(jours, jours[1:]):
        dab = ab[b] - ab[a]
        tot = sum(g.get(b, 0) for g in gain.values())
        lignes.append((b, dab, tot))
        if tot > 0:
            for ep, g in gain.items():
                est[ep] += dab * g.get(b, 0) / tot
    return {ep: (max(d.values()), est[ep]) for ep, d in vues.items() if ep in est or jours}, lignes


def compte(ab, vues):
    """Le compte entier, sans attribution : (‰, vues gagnées, abonnés gagnés, premier jour, dernier jour) ou None."""
    jours = sorted(ab)
    if len(jours) < 2:
        return None
    a, b = jours[0], jours[-1]
    def total(j):
        return sum(d[max(k for k in d if k <= j)] for d in vues.values() if any(k <= j for k in d))
    dv, da = total(b) - total(a), ab[b] - ab[a]
    return (1000 * da / dv if dv else 0.0), dv, da, a, b


def taux(groupe, est, reels=None):
    v = sum(est[e][0] for e in groupe if e in est)
    a = sum((reels or {}).get(e, est[e][1]) for e in groupe if e in est)
    return (1000 * a / v if v else 0.0), v, a


def verdict(ts, ta, n, taille, facteur):
    if n < taille:
        return f"groupe incomplet ({n} sur {taille}) : pas de verdict"
    if ta <= 0:
        return "taux d'avant nul ou négatif : pas de verdict"
    if ts >= facteur * ta:
        return f"CONFIRMÉ (au moins multiplié par {facteur:g})"
    return "RÉFUTÉ (pas de hausse)" if ts <= ta else f"entre les deux (hausse, moins que multiplié par {facteur:g})"


def groupes(plat, vues, lot, depuis, serie):
    """→ (série, avant) pour une plateforme : premiers films du lot relevés sur elle ; Reels sortis juste avant la V2."""
    sortie = lambda ep: min(vues[ep])
    ser = [e for e in lot if e in vues][:serie["films"]]
    avant = sorted((e for e in vues if depuis and sortie(e) < depuis and e not in lot), key=lambda e: (sortie(e), e))[-serie["avant"]:]
    return ser, avant


def essai():
    """Le calcul sur des relevés fabriqués : 100 abonnés gagnés un jour où deux Reels gagnent 30 000 et 10 000 vues."""
    import datetime as dt
    j = lambda n: dt.date(2026, 12, n)
    ab = {j(1): 1000.0, j(2): 1100.0, j(3): 1100.0}
    vues = {"a": {j(1): 0.0, j(2): 30000.0, j(3): 30000.0}, "b": {j(1): 0.0, j(2): 10000.0, j(3): 12000.0}}
    est, lignes = estimer(ab, vues)
    c = compte(ab, vues)
    cas = [("répartition au prorata des vues du jour : 75 et 25 abonnés", round(est["a"][1]) == 75 and round(est["b"][1]) == 25),
           ("un jour sans abonné gagné n'attribue rien", lignes[-1][1] == 0 and round(est["b"][1]) == 25),
           ("taux d'un groupe : 100 abonnés pour 42 000 vues, 2,38", abs(taux(["a", "b"], est)[0] - 1000 * 100 / 42000) < 1e-9),
           ("compte entier : 100 abonnés pour 42 000 vues gagnées", c is not None and round(c[1]) == 42000 and round(c[2]) == 100),
           ("abonnés réels donnés par l'API : ils remplacent l'estimation", taux(["a"], est, {"a": 3.0})[2] == 3.0),
           ("verdict : taux doublé, groupe complet", verdict(2.0, 1.0, 8, 8, 2).startswith("CONFIRMÉ")),
           ("verdict : taux égal", verdict(1.0, 1.0, 8, 8, 2).startswith("RÉFUTÉ")),
           ("verdict : hausse de moitié", verdict(1.5, 1.0, 8, 8, 2).startswith("entre les deux")),
           ("verdict : 5 films sur 8, pas de verdict", "pas de verdict" in verdict(9.0, 1.0, 5, 8, 2)),
           ("verdict : taux d'avant nul, pas de verdict", "pas de verdict" in verdict(1.0, 0.0, 8, 8, 2)),
           ("groupes : la série prend les premiers films du lot, « avant » les Reels sortis avant la V2",
            groupes("x", {"a": {j(1): 1.0}, "b": {j(5): 1.0}, "c": {j(6): 1.0}}, ["b", "c"], j(4), {"films": 1, "avant": 8}) == (["b"], ["a"]))]
    rates = sum(not ok for _, ok in cas)
    for nom, ok in cas:
        print(f"  {'ok   ' if ok else 'ÉCHEC'} {nom}")
    print(f"abonnés pour 1 000 vues : {len(cas) - rates} sur {len(cas)} comme attendu")
    return 1 if rates else 0


def main(argv):
    if "--essai" in argv:
        return essai()
    import lot as LOT, verrou_regles as V   # ici et pas en tête : tools/lot.py lit lui-même ce fichier
    ab, vues = charger()
    m = LOT.mesure()
    cfg = V.charger(os.path.join(ROOT, "config", "publication.json"), {}) or {}
    depuis = V._depuis(cfg)
    depuis_j = depuis.astimezone(BXL).date() if depuis else None
    _, films, _ = LOT.films(ROOT, cfg, m)
    lot_ids = [eid for _, eid, _ in films]
    reels = {}
    p = os.path.join(ROOT, "mesures", "abonnements_ig.csv")
    if os.path.exists(p):
        for r in csv.DictReader(open(p, encoding="utf-8")):
            if num(r.get("follows")) is not None:
                reels[r["episode"]] = num(r["follows"])
    def bloc_serie(ep):
        try:
            return json.load(open(os.path.join(ROOT, "episodes", ep, "publication.json"), encoding="utf-8")).get("serie")
        except (OSError, ValueError):
            return None
    S = m["serie"]
    for plat in PLATEFORMES:
        est, lignes = estimer(ab.get(plat, {}), vues.get(plat, {}))
        r = reels if plat == "instagram" else {}
        print(f"== {plat}")
        c = compte(ab.get(plat, {}), vues.get(plat, {}))
        if not c:
            print("  abonnés non relevés sur cette plateforme")
            continue
        print(f"  compte entier, du {c[3]:%d/%m} au {c[4]:%d/%m} : {c[0]:.2f} abonnés pour 1 000 vues ({c[2]:+.0f} abonnés pour {c[1]:.0f} vues gagnées)")
        sortie = lambda ep: min(vues[plat][ep])
        eps = sorted(est, key=lambda e: (sortie(e), e))
        print(f"  {'épisode':28} {'sortie':10} {'vues':>8} {'abo. estimés':>12} {'pour 1 000':>10} {'réels':>6}")
        for ep in eps[-12:]:
            v, a = est[ep]
            print(f"  {ep:28} {sortie(ep).isoformat():10} {v:8.0f} {a:12.1f} {1000 * a / v if v else 0:10.2f} {r.get(ep, ''):>6}"
                  + ("  lot" if ep in lot_ids else ""))
        if "--ancien" in argv:
            ser = [e for e in eps if bloc_serie(e) and (not depuis_j or sortie(e) < depuis_j)]
            avant = [e for e in eps if ser and not bloc_serie(e) and sortie(e) < sortie(ser[0])][-8:]
            titre = "essai série du 22/11 (clos sans verdict : la V2 l'a remplacé)"
        else:
            ser, avant = groupes(plat, vues[plat], lot_ids, depuis_j, S)
            titre = f"série de la V2 ({len(ser)} sur {S['films']} films du lot)"
        ts, vs, as_ = taux(ser, est, r)
        ta, va, aa = taux(avant, est, r)
        print(f"  {titre} : {ts:.2f} abonnés pour 1 000 vues ({as_:.0f} pour {vs:.0f} vues)" if ser else f"  {titre} : aucun film relevé")
        print(f"  {len(avant)} Reels d'avant : {ta:.2f} abonnés pour 1 000 vues ({aa:.0f} pour {va:.0f} vues)")
        if ser:
            print("  verdict :", verdict(ts, ta, len(ser), 8 if "--ancien" in argv else S["films"], S["facteur"]))
        if "--jours" in argv:
            print("  jour        abonnés  vues gagnées  pour 1 000")
            for j, d, v in lignes[-21:]:
                print(f"  {j}  {d:+7.0f}  {v:12.0f}  {1000 * d / v if v else 0:10.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
