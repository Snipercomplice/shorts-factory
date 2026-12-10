# Recalibration des repères avec Facebook et une lecture à H+72 (10/12/2026).
# Usage : python3 recherche/2026-12-10_calibration_ig_fb.py .   (lit mesures/stats_reels.csv, accroche_ig.csv, durees_reels.csv)
# Jalons comme bilans_reels.md : H+3 [2,5 ; 4,5], H+24 [20 ; 30], H+72 [64 ; 84]. Percée H+72 = pic de vues IG ou FB relevé avant 84 h > 10 000.
# r3 = 100 - reels_skip_rate à H+24 (IG) ; pr = durée moyenne regardée / durée (IG H+24) ; sh, sv = partages, enregistrements pour 1 000 vues (IG H+24).
import csv,collections,statistics as st,sys
R=sys.argv[1]
S=collections.defaultdict(list)
for x in csv.DictReader(open(R+'/mesures/stats_reels.csv')):
    if x['vues'] and not x['erreur'] and x['plateforme'] in('instagram','facebook'):
        S[(x['episode'],x['plateforme'])].append(x)
def jal(ep,p,h,lo,hi):
    r=[x for x in S.get((ep,p),[]) if lo<=float(x['heures'])<=hi]
    return min(r,key=lambda x:abs(float(x['heures'])-h)) if r else None
A=collections.defaultdict(list)
for x in csv.DictReader(open(R+'/mesures/accroche_ig.csv')):
    if x['metrique']=='reels_skip_rate' and x['valeur']: A[x['episode']].append(x)
def skip(ep,h,lo,hi):
    r=[x for x in A.get(ep,[]) if lo<=float(x['heures'])<=hi]
    return float(min(r,key=lambda x:abs(float(x['heures'])-h))['valeur']) if r else None
D={l['episode']:float(l['duree_s']) for l in csv.DictReader(open(R+'/mesures/durees_reels.csv')) if l['duree_s']}
eps=sorted({e for e,p in S})
T=[]
for e in eps:
    d=dict(ep=e,sh=None,sv=None,pr=None)
    for p,k in (('instagram','ig'),('facebook','fb')):
        for h,lo,hi,n in ((3,2.5,4.5,'3'),(24,20,30,'24'),(72,64,84,'72')):
            j=jal(e,p,h,lo,hi); d[k+n]=int(j['vues']) if j else None
            if k=='ig' and n=='24' and j:
                v=int(j['vues']); d['sh']=1000*int(j['partages'] or 0)/v if v else None
                d['sv']=1000*int(j['enregistrements'] or 0)/v if v else None
                d['pr']=100*float(j['duree_moy_s'])/D[e] if j['duree_moy_s'] and e in D else None
    s=skip(e,24,20,30); d['r3']=100-s if s is not None else None
    pk=lambda p:max([int(x['vues']) for x in S.get((e,p),[]) if float(x['heures'])<=84],default=None)
    d['pkig'],d['pkfb']=pk('instagram'),pk('facebook')
    d['max72']=max([v for v in (d['pkig'],d['pkfb']) if v is not None],default=None)
    T.append(d)
T=[d for d in T if d['ig24'] is not None or d['max72'] is not None]
med=lambda L:round(st.median(L),2) if L else None
def cmp(name,win):
    W=[d for d in T if win(d) is True]; O=[d for d in T if win(d) is False]
    print(f"\n== {name}: gagnants {len(W)} / {len(W)+len(O)}")
    for k in ('r3','pr','sh','sv'):
        w=[d[k] for d in W if d[k] is not None]; o=[d[k] for d in O if d[k] is not None]
        print(f"  {k}: gagnants {med(w)} (n={len(w)})  autres {med(o)} (n={len(o)})")
    return W
igw=lambda d: None if d['ig24'] is None else d['ig24']>10000
mxw=lambda d: None if d['max72'] is None else d['max72']>10000
W1=cmp('IG H+24 > 10k (calibration Muse)',igw)
W2=cmp('max(IG,FB) H+72 > 10k',mxw)
s1={d['ep'] for d in W1}; s2={d['ep'] for d in W2}
print('\nGagnants à H+72 IG/FB ratés par IG H+24:',sorted(s2-s1))
for d in T:
    if d['ep'] in s2-s1: print('  ',d['ep'],'ig24',d['ig24'],'ig72',d['ig72'],'fb24',d['fb24'],'fb72',d['fb72'],'pic fb<=84h',d['pkfb'])
print('Gagnants IG H+24 absents à H+72:',sorted(s1-s2))
fbonly=[d for d in W2 if (d['pkfb'] or 0)>10000 and (d['pkig'] or 0)<=10000]; print('percées FB seules:',[d['ep'] for d in fbonly])
# H+3 seuil
lo=[d for d in T if d['ig3'] is not None and d['ig3']<2000 and d['max72'] is not None]
print(f"\nIG H+3 < 2000 : {len(lo)} ép., dont {sum(d['max72']>10000 for d in lo)} gagnants à H+72 (IG ou FB):",[d['ep'] for d in lo if d['max72']>10000])
# seuils calibrés: quartiles des tous
for k in ('r3','pr','sh'):
    L=sorted(d[k] for d in T if d[k] is not None); q=st.quantiles(L,n=4)
    print(f"{k} tous: Q1 {q[0]:.1f} méd {q[1]:.1f} Q3 {q[2]:.1f} n={len(L)}")
    w=sorted(d[k] for d in W2 if d[k] is not None); print(f"   gagnants H+72 Q1 {st.quantiles(w,n=4)[0]:.1f} méd {st.median(w):.1f}")
print('n épisodes avec FB H+72:',sum(d['fb72'] is not None for d in T),'IG H+72:',sum(d['ig72'] is not None for d in T))
