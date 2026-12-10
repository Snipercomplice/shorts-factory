"""Montage de la voix d'homme (ép. 145 v4) : prise Charon brute ralentie à 0,95, « A drop of resin would've sealed it » à 0,76,
silences ajoutés après le pari (+0,40 s) et avant la résine (+0,35 s) ; minutage remappé depuis mots_charon.json (ancien montage).
Usage : à lancer dans un dossier qui contient Charon.mp3 (= episodes/en_ep145_chipfrost/prises_v4/charon_brute.mp3) et mots_charon.json.
"""
import json,subprocess,numpy as np
SR=24000
def dec(pre,args): return np.frombuffer(subprocess.run(['ffmpeg','-v','error']+pre+['-i','Charon.mp3']+args+['-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
# segments bruts [a,b), tempo, silence ajoutée après
SEG=[(0,8.9,0.95,0.40),(8.9,22.62,0.95,0.35),(22.62,24.15,0.76,0.0),(24.15,None,0.95,0.0)]
parts=[];maps=[];t0=0.0
for a,b,tp,sil in SEG:
    x=dec(['-ss',str(a)]+(['-to',str(b)] if b else []),['-af',f'atempo={tp}']); parts+=[x,np.zeros(int(sil*SR),np.float32)]
    maps.append((a,b if b else 1e9,tp,t0)); t0+=len(x)/SR+sil
y=np.concatenate(parts)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-q:a','2','charon_montee2.mp3'],input=y.tobytes(),check=True)
def mp(t):
    for a,b,tp,o in maps:
        if a<=t<b: return round(o+(t-a)/tp,2)
# minutage brut : défaire l'ancien montage (ins 8.9 et 22.62, +0.45 chacun)
M=json.load(open('mots_charon.json'))
def raw(t): return t-0.45*(t>=8.9+0.45)-0.45*(t>=22.62+0.9)
M2=[[w,mp(raw(s)),mp(raw(e))] for w,s,e in M]
json.dump(M2,open('mots_charon2.json','w'),ensure_ascii=False)
print(len(y)/SR, 86/(M2[-1][2]-M2[0][1]), [m for m in M2 if m[0] in('it?','Below','chip.','A','it.','chip?')])
