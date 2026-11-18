"""Traits des scripts (sous-titres) : mesures par le code + codage à l'aveugle (Gemini ne voit ni vues ni classe)."""
import csv,json,sys,os,re,random,time,urllib.request
sys.path.insert(0,os.path.dirname(__file__)); from analyse_strat import analyse
corpus={r['id']:r for r in csv.DictReader(open(sys.argv[1]))}
subs=json.load(open(sys.argv[2])); codes_f=sys.argv[3]
codes=json.load(open(codes_f)) if os.path.exists(codes_f) else {}
def texte(seg,t0=0,t1=1e9): return " ".join(s[2] for s in seg if t0<=s[0]<t1).replace("\n"," ")
def mots_avant(seg,t):
    n=0
    for st,du,tx in seg:
        w=tx.split()
        if st>=t: break
        if du>0 and st+du>t: n+=int(len(w)*(t-st)/du)
        else: n+=len(w)
    return n
Q='''You code the spoken script of car YouTube Shorts (auto-captions, no punctuation). You never see views. For each, return:
- open_object: 1 if the first ~8 words name the concrete object/part the video is about, else 0
- open_problem: 1 if the first ~8 words say what is wrong or at risk, else 0
- open_question: 1 if the first sentence is a question to the viewer
- open_you: 1 if the first sentence addresses "you"
- open_deixis: 1 if it opens with "this/watch/look at this" pointing at something on screen
- open_claim: 1 if it opens with a surprising flat claim or myth ("X is wrong", "never do X")
- open_story: 1 if it opens with a story/situation ("I was...", "my customer...", "imagine...")
- structure: "problem_solution", "myth_bust", "list", "demo_howto", "story", "review_opinion", "other"
- answer_early: 1 if the key answer/solution is said in the first quarter of the script
- pivot_but: 1 if there is a clear turn ("but", "actually", "here's the thing") before the answer
- first_person: 1 if the narrator speaks as "I" about his own experience
- cta_end: 1 if it ends with subscribe/follow/comment/share
- humor: 1 if there is a joke
- number: 1 if a specific number/stat is said
Return JSON {"codes":[{"id":"...", ...}]} same order.
Scripts:
'''
todo=[i for i in subs if i in corpus and corpus[i]['classe'] in ('haut','bas') and subs[i].get('segments') and i not in codes]
random.Random(2).shuffle(todo)
for k in range(0,len(todo),25):
    lot=todo[k:k+25]
    txt="\n".join(f"{i}\t{texte(subs[i]['segments'])[:1200]}" for i in lot)
    body=json.dumps({"contents":[{"parts":[{"text":Q+txt}]}],"generationConfig":{"temperature":0,"responseMimeType":"application/json"}}).encode()
    req=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent",data=body,headers={"Content-Type":"application/json","x-goog-api-key":"x"})
    try:
        for c in json.loads(json.load(urllib.request.urlopen(req,timeout=120))["candidates"][0]["content"]["parts"][0]["text"])["codes"]: codes[c["id"]]=c
    except Exception as e: print("err",e); time.sleep(5)
    json.dump(codes,open(codes_f,'w'))
rows=[]
for i,s in subs.items():
    if i not in corpus or corpus[i]['classe'] not in ('haut','bas') or not s.get('segments'): continue
    seg=s['segments']; dur=s.get('duration') or (seg[-1][0]+seg[-1][1]); tot=len(texte(seg).split())
    r=dict(chaine=corpus[i]['chaine'],classe=corpus[i]['classe'])
    r['debut_parole_lt_0.5s']=int(seg[0][0]<0.5)
    m2=mots_avant(seg,2.0); r['mots_0_2s_ge_5']=int(m2>=5)
    r['debit_ge_3mots_s']=int(tot/max(dur,1)>=3.0)
    r['duree_le_30s']=int(dur<=30); r['duree_le_45s']=int(dur<=45)
    r['mots_le_90']=int(tot<=90)
    c=codes.get(i,{})
    for k2 in ['open_object','open_problem','open_question','open_you','open_deixis','open_claim','open_story','answer_early','pivot_but','first_person','cta_end','humor','number']:
        r[k2]=int(c.get(k2) in (1,'1',True))
    r['open_object+problem']=int(r['open_object'] and r['open_problem'])
    for st in ['problem_solution','myth_bust','list','demo_howto','story','review_opinion']: r['struct_'+st]=int(c.get('structure')==st)
    rows.append(r)
print(len(rows),"scripts")
feats=[k for k in rows[0] if k not in ('chaine','classe')]
print(f"{'trait':24s} %haut %bas  écart  p")
for f,h,b,d,p in sorted(analyse(rows,feats,n=3000),key=lambda x:x[4]): print(f"{f:24s} {h:4d} {b:4d} {d:+7.1f} {p:6.3f}")
