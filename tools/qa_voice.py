"""Contrôle d'une voix (Shorts) : pauses > 150 ms et micro-coupures.
  python3 tools/qa_voice.py voix.mp3 [autre.mp3 …]
  python3 tools/qa_voice.py --long episodes_fr/<id>            # vidéo longue FR : Whisper, nombres, silences, coutures
  python3 tools/qa_voice.py --mots-a-risque episodes_fr/<id>   # extrait d'écoute des sigles, nombres, unités (B4)
Les deux modes longs sont dans tools/qa_voice_long.py."""
import os
import sys
if "--long" in sys.argv or "--mots-a-risque" in sys.argv:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import qa_voice_long
    sys.exit(qa_voice_long.main(sys.argv[1:]))
import sys, subprocess, numpy as np, soundfile as sf
for p in sys.argv[1:]:
    subprocess.run(["ffmpeg","-v","error","-y","-i",p,"-ar","44100","-ac","1","/tmp/_q.wav"],check=True)
    x,sr=sf.read("/tmp/_q.wav"); hop=int(sr*0.005)
    n=len(x)//hop; r=np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))+1e-9; db=20*np.log10(r/ r.max())
    sil=db< -40
    # pauses >150 ms
    pauses=[];i=0
    while i<n:
        if sil[i]:
            j=i
            while j<n and sil[j]: j+=1
            if (j-i)*0.005>0.15: pauses.append((i*0.005,(j-i)*0.005))
            i=j
        else: i+=1
    # micro-dropouts 10-60 ms below -55 dB inside speech
    deep=db< -55; drops=0;i=0
    while i<n:
        if deep[i]:
            j=i
            while j<n and deep[j]: j+=1
            d=(j-i)*0.005
            if 0.01<=d<=0.06 and i>0 and j<n and db[i-1]>-30 and db[j]>-30: drops+=1
            i=j
        else: i+=1
    dur=len(x)/sr; ptot=sum(d for _,d in pauses)
    print(f"{p}: {dur:.1f}s, pauses>150ms {len(pauses)} total {ptot:.1f}s, longest {max(d for _,d in pauses):.2f}s, dropouts {drops} ({drops/(dur-ptot):.2f}/s)")
