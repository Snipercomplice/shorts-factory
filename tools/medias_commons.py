#!/usr/bin/env python3
"""Inventaire d'une catégorie Wikimedia Commons (sous-catégories comprises) : résolution, type, licence, auteur.
Usage : python3 tools/medias_commons.py            # écrit commons.json dans le dossier courant (catégorie en tête de fichier)
Sert à chercher des médias existants AVANT de générer. L'API limite le débit : pauses et relances intégrées (~5 min).
Licences : CC0 / Public domain = libre sans crédit ; CC BY = crédit obligatoire ; CC BY-SA = à écarter (partage à l'identique).
"""
import json,urllib.request,urllib.parse,re,time,sys
UA={'User-Agent':'shorts-factory-audit/1.0 (https://github.com/Snipercomplice/shorts-factory; media licence audit)'}
def api(**p):
    p.update(format='json',maxlag=5); u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p)
    for k in range(6):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40))
        except Exception as e:
            print('retry',k,e,file=sys.stderr); time.sleep(4*(k+1))
    raise SystemExit('api down')
cats=['Category:Jasminum sambac']; seen=set(); files={}
while cats:
    c=cats.pop()
    if c in seen: continue
    seen.add(c); cont={}
    while True:
        r=api(action='query',generator='categorymembers',gcmtitle=c,gcmlimit=200,gcmtype='file|subcat',prop='imageinfo',iiprop='size|mime|extmetadata|url',iiextmetadatafilter='LicenseShortName|Artist',**cont)
        for pg in r.get('query',{}).get('pages',{}).values():
            if pg['ns']==14: cats.append(pg['title'])
            elif 'imageinfo' in pg:
                ii=pg['imageinfo'][0]; em=ii.get('extmetadata',{})
                files[pg['title']]=dict(w=ii['width'],h=ii['height'],mime=ii['mime'],lic=em.get('LicenseShortName',{}).get('value','?'),artist=re.sub('<[^>]+>','',em.get('Artist',{}).get('value','?')).strip()[:40],url=ii['url'],page=ii['descriptionurl'],cat=c)
        time.sleep(1.2)
        if 'continue' in r: cont=r['continue']
        else: break
json.dump(files,open('commons.json','w'),ensure_ascii=False,indent=1)
print(len(seen),'catégories',len(files),'fichiers')
from collections import Counter
print(Counter(f['lic'] for f in files.values()).most_common(12))
print(Counter(f['mime'] for f in files.values()))
