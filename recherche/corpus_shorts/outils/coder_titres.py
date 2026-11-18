import csv,json,sys,urllib.request,os,random,time
R=[r for r in csv.DictReader(open(sys.argv[1])) if r['classe'] in ('haut','bas')]
random.Random(1).shuffle(R)   # ordre mélangé : le codeur ne voit ni la classe ni les vues
out=json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else {}
Q='''You code YouTube Shorts titles about cars. You only see the title. For each, return:
- type: "driver_gesture" (something any driver does with their hands/feet: braking, shifting, keys, lights, pumping gas), "diy_repair" (fixing or maintaining a part, tools), "diagnosis" (a symptom and its cause), "opinion_news" (car reviews, brands, prices, news, buying advice), "danger" (crash, fire, accident risk), "humor_other".
- counterintuitive: 1 if the title implies the right move is the OPPOSITE of what most adults would do or believe, else 0.
- everyday: 1 if it concerns something most drivers meet every week, else 0.
- stake: "money", "body", "breakdown", "none".
- hidden_feature: 1 if it reveals a hidden function of an object the viewer already owns (key fob, seat, button), else 0.
- format: "question", "warning_dont", "how_to", "statement", "list", "other".
Return JSON {"codes": [{"id": "...", "type": "...", "counterintuitive": 0, "everyday": 0, "stake": "...", "hidden_feature": 0, "format": "..."}]} in the same order.
Titles:
'''
todo=[r for r in R if r['id'] not in out]
for i in range(0,len(todo),40):
    lot=todo[i:i+40]
    body=json.dumps({"contents":[{"parts":[{"text":Q+"\n".join(f'{r["id"]}\t{r["titre"]}' for r in lot)}]}],"generationConfig":{"temperature":0,"responseMimeType":"application/json"}}).encode()
    req=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent",data=body,headers={"Content-Type":"application/json","x-goog-api-key":"x"})
    try:
        j=json.loads(json.load(urllib.request.urlopen(req,timeout=120))["candidates"][0]["content"]["parts"][0]["text"])
        for c in j["codes"]: out[c["id"]]=c
    except Exception as e: print('err',e); time.sleep(5)
    json.dump(out,open(sys.argv[2],'w')); print(len(out))
