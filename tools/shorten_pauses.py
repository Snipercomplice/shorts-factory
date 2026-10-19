"""Raccourcit seulement les silences longs (jamais la parole) : tout silence > MAXP est ramené à MAXP, avec fondus de 15 ms."""
import sys, subprocess, numpy as np, soundfile as sf
src, out = sys.argv[1], sys.argv[2]; MAXP = float(sys.argv[3]) if len(sys.argv) > 3 else 0.30
subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-ar","44100","-ac","1","/tmp/_s.wav"],check=True)
x,sr=sf.read("/tmp/_s.wav"); hop=int(sr*0.005); n=len(x)//hop
r=np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))+1e-9; db=20*np.log10(r/r.max())
sil=db<-45; keep=np.ones(len(x),bool); i=0
while i<n:
    if sil[i]:
        j=i
        while j<n and sil[j]: j+=1
        d=(j-i)*0.005
        if d>MAXP and i>0:            # on garde le début et la fin du silence, on retire le milieu
            half=int(MAXP/2*sr); a=i*hop+half; b=j*hop-half
            keep[a:b]=False
        i=j
    else: i+=1
# fondus aux jointures
y=x.copy(); f=int(0.015*sr); edges=np.flatnonzero(np.diff(keep.astype(int)))
for e in edges:
    if keep[e]:   y[max(0,e-f):e+1]*=np.linspace(1,0,min(f,e)+1)
    else:         y[e+1:e+1+f]*=np.linspace(0,1,len(y[e+1:e+1+f]))
y=y[keep]; sf.write(out,y.astype(np.float32),sr)
print(f"{len(x)/sr:.1f}s -> {len(y)/sr:.1f}s")
