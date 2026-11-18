import csv,sys,subprocess,numpy as np
sys.path.insert(0,'tools'); import audio_lib as A
def load(p,sr=16000):
    b=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32),sr
def feats(p):
    x,sr=load(p); db,h=A.frames_db(x,sr,0.01)
    on=np.flatnonzero(db>-35); onset=on[0]*0.01 if len(on) else 0
    # pauses >=0.18 s after onset
    sil=db<-38; pauses=[];i=int(onset/0.01)
    while i<len(sil):
        if sil[i]:
            j=i
            while j<len(sil) and sil[j]: j+=1
            if (j-i)*0.01>=0.18: pauses.append((i*0.01,(j-i)*0.01))
            i=j
        else: i+=1
    first_end=pauses[0][0] if pauses else len(x)/sr
    # syllable nuclei: peaks of smoothed energy envelope
    env=np.convolve(10**(db/20),np.ones(5)/5,'same')
    pk=[k for k in range(1,len(env)-1) if env[k]>env[k-1] and env[k]>=env[k+1] and db[k]>-28 and env[k]>1.3*min(env[max(0,k-8):k+8])]
    syl2=sum(1 for k in pk if k*0.01<2.0)
    syl_all=len(pk)/ (len(x)/sr)
    seg=x[:2*sr]; f=A.f0_track(seg[::2],sr//2,fmin=110,fmax=400); f=f[~np.isnan(f)]
    fa=A.f0_track(x[::2],sr//2,fmin=110,fmax=400); fa=fa[~np.isnan(fa)]
    st=lambda f: float(12*np.log2(np.percentile(f,90)/np.percentile(f,10))) if len(f)>20 else float('nan')
    rms2=float(np.sqrt((seg**2).mean())); rmsall=float(np.sqrt((x**2).mean()))
    return dict(onset=round(onset,2),fin_phrase1=round(first_end,2),syl_2s=syl2,syl_s=round(syl_all,2),
        f0_2s=round(float(np.median(f)),0) if len(f) else '',plage_2s=round(st(f),1),plage_tout=round(st(fa),1),
        f0_tout=round(float(np.median(fa)),0),niv_2s_db=round(20*np.log10(rms2/rmsall),1),duree=round(len(x)/sr,1))
if __name__=='__main__':
    R=list(csv.DictReader(open(sys.argv[1]))); out=[]
    for r in R:
        if r['voix']: r.update(feats(r['voix']))
        out.append(r)
    keys=[];[keys.append(k) for r in out for k in r if k not in keys]
    w=csv.DictWriter(open(sys.argv[2],'w'),fieldnames=keys);w.writeheader();w.writerows(out)
    for r in out: print(r['ep'],r['skip3'],r.get('onset'),r.get('fin_phrase1'),r.get('syl_2s'),r.get('syl_s'),r.get('f0_2s'),r.get('plage_2s'),r.get('plage_tout'),r.get('niv_2s_db'),r['style'])
