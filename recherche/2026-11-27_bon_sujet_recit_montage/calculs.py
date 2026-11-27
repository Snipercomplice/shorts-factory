#!/usr/bin/env python3
"""Calculs de la recherche « bon sujet, bon récit, bon montage » (27/11/2026).

Usage, depuis la racine du dépôt :
    python3 -I -B recherche/2026-11-27_bon_sujet_recit_montage/calculs.py

Lit mesures/stats_reels.csv, durees_reels.csv, accroche_ig.csv, etiquettes.csv,
codage_aveugle/codes.csv et episodes/*/statut.json. N'écrit rien.
Refait, dans l'ordre : la table par Reel, la distribution des vues, les corrélations,
le test à H+3, le test des critères de sujet, les traits de forme codés à l'aveugle
contre la part regardée, le croisement hiver × nuit, l'espacement des publications.

Le codage des sujets (SUJETS, plus bas) a été fait par Claude EN CONNAISSANT les vues :
il est donné ici pour être contesté ligne par ligne, pas comme une mesure.
Seuil de « gagnant » : plus de 10 000 vues Instagram au dernier relevé.
"""
import collections
import csv
import datetime as dt
import glob
import json
import math
import os
import random
import statistics as st
from math import comb

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
DEBUT_CANVAS = '2026-11-13'
SEUIL = 10000


def lire(nom):
    return list(csv.DictReader(open(os.path.join(R, 'mesures', nom), encoding='utf-8')))


def fisher(a, b, c, d):
    """Test exact de Fisher bilatéral sur [[a, b], [c, d]]."""
    n, r1, c1 = a + b + c + d, a + b, a + c
    p0 = comb(r1, a) * comb(n - r1, c1 - a) / comb(n, c1)
    p = 0.0
    for x in range(max(0, c1 - (n - r1)), min(r1, c1) + 1):
        q = comb(r1, x) * comb(n - r1, c1 - x) / comb(n, c1)
        if q <= p0 + 1e-12:
            p += q
    return round(p, 3)


def rangs(x):
    s = sorted(range(len(x)), key=lambda i: x[i])
    r = [0.0] * len(x)
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and x[s[j + 1]] == x[s[i]]:
            j += 1
        for k in range(i, j + 1):
            r[s[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(a, b):
    p = [(x, y) for x, y in zip(a, b) if x is not None and y is not None]
    ra, rb = rangs([x for x, _ in p]), rangs([y for _, y in p])
    ma, mb = st.mean(ra), st.mean(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = math.sqrt(sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb))
    return round(num / den, 2), len(p)


def permutation(a, b, n=4000):
    obs = abs(st.mean(a) - st.mean(b))
    tout, c = a + b, 0
    for _ in range(n):
        random.shuffle(tout)
        if abs(st.mean(tout[:len(a)]) - st.mean(tout[len(a):])) >= obs - 1e-12:
            c += 1
    return c / n


def deux(nom, avec, sans):
    wa, wb = sum(d['v'] > SEUIL for d in avec), sum(d['v'] > SEUIL for d in sans)
    pa = 100 * wa / len(avec) if avec else 0
    pb = 100 * wb / len(sans) if sans else 0
    print(f"  {nom:<40} avec {wa}/{len(avec)} ({pa:.0f} %)  sans {wb}/{len(sans)} ({pb:.0f} %)"
          f"  p = {fisher(wa, len(avec) - wa, wb, len(sans) - wb)}")


# ---------------------------------------------------------------- table par Reel
releves = collections.defaultdict(list)
for r in lire('stats_reels.csv'):
    if r['plateforme'] == 'instagram' and r['vues']:
        releves[r['episode']].append(r)
duree = {r['episode']: float(r['duree_s']) for r in lire('durees_reels.csv')}
abandon = collections.defaultdict(list)
for r in lire('accroche_ig.csv'):
    if r['metrique'] == 'reels_skip_rate':
        abandon[r['episode']].append((float(r['heures']), float(r['valeur'])))
sortie = {r['episode']: r['publish_at'] for r in lire('etiquettes.csv')}
for f in glob.glob(os.path.join(R, 'episodes', '*', 'statut.json')):
    e = os.path.basename(os.path.dirname(f))
    try:
        j = json.load(open(f, encoding='utf-8'))
    except Exception:
        continue
    if e not in sortie and j.get('publish_at'):
        sortie[e] = j['publish_at']

D = {}
for e, l in releves.items():
    l.sort(key=lambda r: float(r['heures']))
    fin = l[-1]
    num = lambda k: float(fin[k]) if fin[k] not in ('', None) else None
    D[e] = dict(ep=e, pub=sortie.get(e), v=int(float(fin['vues'])), wt=num('duree_moy_s'), dur=duree.get(e),
                sh=num('partages') or 0.0, sv=num('enregistrements') or 0.0, lk=num('likes') or 0.0,
                skip=(sorted(abandon[e])[-1][1] if e in abandon else None), releves=l)
for d in D.values():
    d['part'] = d['wt'] / d['dur'] if d['wt'] and d['dur'] else None

TOUS = sorted(D.values(), key=lambda d: d['pub'] or '')
CANVAS = [d for d in TOUS if (d['pub'] or '') >= DEBUT_CANVAS]
print(f"Reels Instagram avec stats : {len(TOUS)} ; Canvas depuis le 13/11 : {len(CANVAS)}, "
      f"dont {sum(d['v'] > SEUIL for d in CANVAS)} au-dessus de 10 k")

# ---------------------------------------------------------------- distribution
v = sorted((d['v'] for d in CANVAS), reverse=True)
print(f"\nDistribution (Canvas) : médiane {st.median(v):.0f} ; les 5 premiers = {sum(v[:5]) / sum(v):.0%} des vues, "
      f"les 10 premiers = {sum(v[:10]) / sum(v):.0%} ; écart-type de log10(vues) = "
      f"{st.pstdev([math.log10(x) for x in v]):.2f}")

print("\nCorrélations de rang avec les vues finales (Canvas, mesures du dernier relevé) :")
vues = [d['v'] for d in CANVAS]
for nom, f in [('abandon avant 3 s', lambda d: d['skip']), ('part regardée', lambda d: d['part']),
               ('durée du film', lambda d: d['dur']), ('partages pour 1 000', lambda d: 1000 * d['sh'] / d['v']),
               ('enregistrements pour 1 000', lambda d: 1000 * d['sv'] / d['v']),
               ('j\'aime pour 1 000', lambda d: 1000 * d['lk'] / d['v'])]:
    print(f"  {nom:<28} rho = {spearman(vues, [f(d) for d in CANVAS])}")

# ---------------------------------------------------------------- test à H+3
print("\nTest à H+3 (relevé entre H+1,5 et H+6, le plus proche de H+3) :")
tot = []
for d in CANVAS:
    if not d['dur']:
        continue
    c = [r for r in d['releves'] if 1.5 <= float(r['heures']) <= 6 and r['duree_moy_s']]
    if not c:
        continue
    r = min(c, key=lambda r: abs(float(r['heures']) - 3))
    v0 = float(r['vues'])
    tot.append(dict(ep=d['ep'], v=d['v'], v0=v0, p0=float(r['duree_moy_s']) / d['dur'],
                    sh0=1000 * float(r['partages'] or 0) / v0, pf=d['part']))
print(f"  {len(tot)} Reels, {sum(o['v'] > SEUIL for o in tot)} gagnants")
vf = [o['v'] for o in tot]
print(f"  rho vues finales ~ vues à H+3 {spearman(vf, [o['v0'] for o in tot])} ; ~ part regardée à H+3 "
      f"{spearman(vf, [o['p0'] for o in tot])} ; ~ partages à H+3 {spearman(vf, [o['sh0'] for o in tot])}")
deux('2 500 vues ou plus à H+3', [o for o in tot if o['v0'] >= 2500], [o for o in tot if o['v0'] < 2500])
deux('part regardée à H+3 >= 58 %', [o for o in tot if o['p0'] >= 0.58], [o for o in tot if o['p0'] < 0.58])
avec_duree = [d for d in CANVAS if d['part']]
deux('part regardée FINALE >= 58 %', [d for d in avec_duree if d['part'] >= 0.58],
     [d for d in avec_duree if d['part'] < 0.58])
g = [o['pf'] - o['p0'] for o in tot if o['v'] > SEUIL]
a = [o['pf'] - o['p0'] for o in tot if o['v'] <= SEUIL]
print(f"  hausse de la part regardée entre H+3 et la fin : gagnants {st.mean(g):+.3f}, autres {st.mean(a):+.3f}")

# ---------------------------------------------------------------- critères de sujet
# (vécu au moins une fois par saison, enjeu 0 aucun / 1 panne, coût, blocage / 2 corps,
#  geste faisable sur place, réflexe ou croyance contredit, sujet d'hiver)
SUJETS = {
    'ep35_acsmell': (1, 0, 1, 0, 0), 'ep36_tirepressure': (1, 1, 1, 1, 0), 'ep37_mirrortab': (1, 0, 1, 0, 0),
    'ep41_deadfob': (0, 1, 1, 1, 0), 'ep38_fuelclick': (1, 1, 1, 1, 0), 'ep42_downhill': (0, 2, 1, 0, 0),
    'ep43_wheellock': (0, 1, 1, 1, 0), 'ep44_jumpstart': (0, 2, 1, 1, 1), 'ep45_frozendoor': (1, 1, 1, 1, 1),
    'ep46_garagewarmup': (1, 2, 1, 1, 1), 'ep47_tireage': (0, 2, 1, 1, 0), 'ep49_hotwater': (1, 1, 1, 1, 1),
    'ep51_lugnuts': (0, 2, 1, 1, 0), 'ep52_stucksnow': (0, 1, 1, 1, 1), 'ep53_hardpedal': (1, 2, 1, 0, 0),
    'ep54_frozenwipers': (1, 1, 1, 1, 1), 'ep55_pumpstatic': (1, 2, 1, 1, 1), 'ep56_nextlane': (1, 0, 0, 1, 0),
    'ep57_winterwash': (1, 1, 1, 1, 1), 'ep58_roofsnow': (1, 2, 1, 0, 1), 'ep59_keyrelay': (1, 1, 1, 0, 0),
    'ep60_headrest': (0, 2, 0, 1, 0), 'ep61_blowout': (0, 2, 1, 1, 0), 'ep62_radiatorcap': (0, 2, 1, 1, 0),
    'ep63_textblind': (1, 2, 0, 0, 0), 'ep64_oilquiz': (0, 1, 1, 1, 0), 'ep65_dadsays': (1, 1, 1, 0, 0),
    'ep67_epbbrake': (0, 2, 1, 1, 0), 'ep69_reclined': (1, 2, 1, 1, 0), 'ep71_heater': (0, 1, 1, 1, 0),
    'ep68_hoodfire': (0, 2, 1, 1, 0), 'ep70_spare': (0, 2, 1, 1, 0), 'ep74_floormat': (1, 2, 1, 1, 1),
    'ep75_mirrorout': (1, 2, 1, 1, 0), 'ep76_recirc': (1, 2, 1, 1, 0), 'ep78_wheellock2': (0, 1, 1, 1, 0),
    'ep79_washerwater': (1, 2, 1, 1, 1), 'ep81_parkpawl': (1, 1, 1, 1, 0), 'ep85_childbelt3': (0, 1, 1, 1, 0),
    'ep86_dipstick': (0, 1, 1, 1, 0), 'ep87_defog': (1, 1, 1, 1, 1), 'ep89_snowflake': (1, 2, 0, 1, 1),
    'ep91_blackbox': (0, 1, 0, 1, 0), 'ep92_odometer': (0, 1, 1, 1, 0), 'ep93_keygone': (0, 1, 1, 0, 0),
    'ep96_backseat': (1, 2, 1, 1, 0), 'ep101_mirrordefrost': (1, 1, 1, 1, 1), 'ep102_handontop': (1, 2, 1, 1, 0),
    'ep103_twentythirty': (1, 2, 1, 1, 0), 'ep104_bluelight': (1, 2, 1, 0, 0), 'ep105_mirror': (1, 2, 1, 1, 0),
}
S = [dict(D['en_' + k], c=c) for k, c in SUJETS.items() if 'en_' + k in D]
print(f"\nCritères de sujet (codage non aveugle de Claude, {len(S)} Reels, "
      f"{sum(d['v'] > SEUIL for d in S)} gagnants) :")
for nom, f in [('vécu chaque saison', lambda c: c[0] == 1), ('enjeu pour le corps', lambda c: c[1] == 2),
               ('enjeu panne ou coût', lambda c: c[1] == 1), ('aucun enjeu', lambda c: c[1] == 0),
               ('geste faisable sur place', lambda c: c[2] == 1), ('réflexe ou croyance contredit', lambda c: c[3] == 1),
               ('sujet d\'hiver', lambda c: c[4] == 1),
               ('vécu + réflexe faux + enjeu', lambda c: c[0] == 1 and c[3] == 1 and c[1] >= 1)]:
    deux(nom, [d for d in S if f(d['c'])], [d for d in S if not f(d['c'])])

# ---------------------------------------------------------------- traits de forme codés à l'aveugle
codes = {r['episode']: r for r in lire(os.path.join('codage_aveugle', 'codes.csv'))}
F = [d for d in CANVAS if d['part'] and d['ep'] in codes]
random.seed(1)
print(f"\nTraits de forme codés à l'aveugle ({len(F)} Reels Canvas) : moyenne avec / sans, p par permutation")
print(f"  {'trait':<24} n   part regardée        abandon 3 s          log10 vues")
for t in ['coupe_objet', 'nuit_dominante', 'lumiere_objet', 'main_0s', 'main_partout', 'mascotte_0_3s', 'jour_0_3s',
          'gros_plan_0s', 'texte_titre_0s', 'danger_0s', 'transformation', 'fausse_solution_jouee', 'question_0_3s']:
    a = [d for d in F if codes[d['ep']][t] == '1']
    b = [d for d in F if codes[d['ep']][t] == '0']
    if len(a) < 4 or len(b) < 4:
        continue
    cols = []
    for f in (lambda d: d['part'], lambda d: d['skip'], lambda d: math.log10(d['v'])):
        x, y = [f(d) for d in a], [f(d) for d in b]
        cols.append(f"{st.mean(x):6.2f} /{st.mean(y):6.2f} p {permutation(x, y):.2f}")
    print(f"  {t:<24} {len(a):<3} " + '   '.join(cols))
print(f"  rho nombre de lieux ~ part regardée : "
      f"{spearman([int(codes[d['ep']]['lieux_n']) for d in F], [d['part'] for d in F])}")

print("\nHiver × scène sombre (gagnants / Reels) :")
for h in (1, 0):
    for n in ('1', '0'):
        g = [d for d in S if d['c'][4] == h and d['ep'] in codes and codes[d['ep']]['nuit_dominante'] == n]
        if g:
            print(f"  hiver {h}, nuit {n} : {sum(d['v'] > SEUIL for d in g)}/{len(g)}, "
                  f"médiane {st.median([d['v'] for d in g]):.0f}")

# ---------------------------------------------------------------- espacement
T = {d['ep']: dt.datetime.fromisoformat(d['pub'].replace('Z', '+00:00')) for d in CANVAS}
print("\nPublication isolée (aucun autre Reel dans la fenêtre) :")
for h in (6, 12):
    seul = [d for d in CANVAS if not any(e != d['ep'] and abs((T[e] - T[d['ep']]).total_seconds()) < h * 3600 for e in T)]
    deux(f'isolé à ± {h} h', seul, [d for d in CANVAS if d not in seul])
