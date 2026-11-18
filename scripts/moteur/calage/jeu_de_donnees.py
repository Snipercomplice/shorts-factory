import json,glob,os,re,csv,collections,math,sys
skip=collections.defaultdict(list)
for r in csv.DictReader(open('mesures/accroche_ig.csv')):
    skip[r['episode']].append((float(r['heures']),float(r['valeur'])))
st=collections.defaultdict(list)
for r in csv.DictReader(open('mesures/stats_reels.csv')):
    if r['plateforme']=='instagram' and r['vues']:
        st[r['episode']].append((float(r['heures']),int(r['vues']),int(r['partages'] or 0),r['duree_moy_s']))
rows=[]
for ep in sorted(glob.glob('episodes/en_ep*')):
    e=os.path.basename(ep)
    try: s=json.load(open(ep+'/statut.json'))
    except: continue
    v=s.get('video','') or ''
    m=re.search(r'videos/([^/]+)/',v); d=m.group(1) if m else ''
    sc=None
    for c in [f'essais/{d}/voix/script.json',ep+'/script.json']:
        if os.path.exists(c): sc=c;break
    if not sc: continue
    j=json.load(open(sc)); L=j.get('lines') or []
    if not L: continue
    first=L[0]['text']; allt=' '.join(l['text'] for l in L)
    voix=os.path.join(os.path.dirname(sc),'voix.mp3')
    sk=[x for x in skip.get(e,[]) if 16<=x[0]<=40]; vv=[x for x in st.get(e,[]) if 16<=x[0]<=40]
    if not sk or not vv: continue
    s24=min(sk,key=lambda x:abs(x[0]-24)); v24=min(vv,key=lambda x:abs(x[0]-24))
    vlast=max(st[e])
    rows.append(dict(ep=e,essai=d,skip3=s24[1],vues24=v24[1],part24=v24[2],duree=v24[3],vues_max=vlast[1],part_max=vlast[2],
      h_max=vlast[0],first=first,mots=len(allt.split()),phrases=len(L),voix=voix if os.path.exists(voix) else '',style=j.get('voice_style','')))
w=csv.DictWriter(open(sys.argv[1],'w'),fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(len(rows))
for r in rows: print(r['ep'],r['skip3'],r['vues24'],r['style'],'|',r['first'])
