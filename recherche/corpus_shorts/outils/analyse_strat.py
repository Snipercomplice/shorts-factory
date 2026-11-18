import csv,json,sys,random,collections
def analyse(rows,feats,n=4000,seed=1):
    """rows: dict avec chaine, classe (haut/bas) et features binaires. Test par permutation des classes DANS chaque chaîne."""
    by=collections.defaultdict(list)
    for r in rows: by[r['chaine']].append(r)
    rng=random.Random(seed); res=[]
    for f in feats:
        def stat(lab):
            return sum(r[f] for r,l in zip(rows,lab) if l=='haut')
        lab=[r['classe'] for r in rows]; s0=stat(lab)
        # permutation stratifiée
        idx={ch:[i for i,r in enumerate(rows) if r['chaine']==ch] for ch in by}
        cnt=0; S=[]
        for _ in range(n):
            l2=lab[:]
            for ch,ii in idx.items():
                v=[lab[i] for i in ii]; rng.shuffle(v)
                for i,x in zip(ii,v): l2[i]=x
            S.append(stat(l2))
        m=sum(S)/n
        p=sum(abs(s-m)>=abs(s0-m) for s in S)/n
        h=[r[f] for r in rows if r['classe']=='haut']; b=[r[f] for r in rows if r['classe']=='bas']
        res.append((f,round(100*sum(h)/len(h)),round(100*sum(b)/len(b)),round(s0-m,1),p))
    return res
if __name__=='__main__':
    C={r['id']:r for r in csv.DictReader(open(sys.argv[1]))}
    codes=json.load(open(sys.argv[2]))
    rows=[]
    for i,c in codes.items():
        if i not in C: continue
        r=dict(chaine=C[i]['chaine'],classe=C[i]['classe'])
        for t in ['driver_gesture','diy_repair','diagnosis','opinion_news','danger','humor_other']: r['type_'+t]=int(c.get('type')==t)
        for k in ['counterintuitive','everyday','hidden_feature']: r[k]=int(c.get(k) in (1,'1',True))
        for s in ['money','body','breakdown','none']: r['stake_'+s]=int(c.get('stake')==s)
        for fm in ['question','warning_dont','how_to','statement','list']: r['fmt_'+fm]=int(c.get('format')==fm)
        rows.append(r)
    print(len(rows),'codés')
    feats=[k for k in rows[0] if k not in ('chaine','classe')]
    print(f"{'trait':22s} %haut %bas  écart-attendu  p")
    for f,h,b,d,p in sorted(analyse(rows,feats),key=lambda x:x[4]): print(f"{f:22s} {h:4d} {b:4d} {d:+8.1f} {p:6.3f}")
