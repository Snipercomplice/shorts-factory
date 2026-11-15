# Duel de débit (15/11) : même paragraphe de l'ép. 1 à 2,7 / 3,0 mots/s (atempo) et nouvelle prise dite à 3,0.
# Usage : python3 essais/identite_fr/duel_debit.py c3p3 [--neuf]   (--neuf : 1 à 3 appels Gemini TTS, payant)
# Sorties : /mnt/project-files/voix/_duel_debit/
import sys,os,json
sys.path.insert(0,'tools')
import voix_long as V, long_lib as L, audio_lib as A
import soundfile as sf, numpy as np
ep='episodes_fr/fr_long_01_monoxyde'
s=json.load(open(ep+'/script.json'))
ps={p['id']:p for p in V.paragraphes(s,V.prononciation(ep))}
pid=sys.argv[1]; p=ps[pid]; mots=p['mots']
out='/mnt/project-files/voix/_duel_debit/'; os.makedirs(out,exist_ok=True)
raw,sr=sf.read(f'/mnt/project-files/voix/fr_long_01_monoxyde/morceaux/{pid}.wav',dtype='float32')
m=V.mesure(raw,mots); print('brut',m)
def save(name,x):
    x=A.trim(x,sr) if hasattr(A,'trim') else x
    tmp=out+name+'.wav'; sf.write(tmp,x,sr)
    os.system(f'ffmpeg -v error -y -i {tmp} -af loudnorm=I=-16:TP=-1.5 -ar 48000 -b:a 256k {out}{name}.mp3 && rm {tmp}')
    print(name, V.mesure(x,mots))
save('A_actuel_2,7',V.atempo(raw,2.7/m['debit']))
save('B_meme_prise_3,0',V.atempo(raw,3.0/m['debit']))
if '--neuf' in sys.argv:
    t=V.consigne(p).replace("Pace: slow and posed, about two and a half words per second, natural pauses of about half a second between sentences.",
      "Pace: lively and fluent, about three words per second, like a friend who knows the subject well and is eager to tell you; short natural pauses of about a third of a second between sentences, never rushed, every word clear.")
    best=None
    for k in range(3):
        x=V.appel(t); mm=V.mesure(x,mots); print('prise',k,mm)
        if best is None or abs(mm['debit']-3.0)<abs(best[1]['debit']-3.0): best=(x,mm)
        if 2.9<=mm['debit']<=3.15: break
    save('C_nouvelle_prise_3,0',best[0])
