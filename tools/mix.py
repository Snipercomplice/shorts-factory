#!/usr/bin/env python3
"""voix + musique (baissée sous la voix) + bruitages -> mix normalisé ensuite par loudnorm.
Usage : python3 mix.py voix.wav musique.wav sfx.wav sortie.wav
        python3 mix.py --long episodes_fr/<id> [--musiques DOSSIER] [--sfx sfx.wav]   # vidéo longue FR : tools/mix_long.py"""
import os, sys
if "--long" in sys.argv:   # chaîne FR (1/11) : musique par chapitre à −32 dB, montées aux chapitres, −14 LUFS
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import mix_long
    sys.exit(mix_long.main([a for a in sys.argv[1:] if a != "--long"]))
import subprocess, numpy as np, soundfile as sf, pyloudnorm as pyln

vp, mp, sp, outp = sys.argv[1:5]
SR = 44100
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vp, "-ar", str(SR), "-ac", "1", "_v.wav"], check=True)
v, _ = sf.read("_v.wav", dtype="float32")
m, _ = sf.read(mp, dtype="float32"); m = m.mean(1) if m.ndim > 1 else m
s, _ = sf.read(sp, dtype="float32"); s = s.mean(1) if s.ndim > 1 else s
n = max(len(v), len(m), len(s))
v, m, s = [np.pad(x, (0, n - len(x))) for x in (v, m, s)]
meter = pyln.Meter(SR)
v = pyln.normalize.loudness(v, meter.integrated_loudness(v), -16.0)
m = pyln.normalize.loudness(m, meter.integrated_loudness(m), -16.0)
hop = 441; fr = n // hop
rms = np.sqrt(np.mean(v[: fr * hop].reshape(fr, hop) ** 2, axis=1))
act = (rms > 0.02 * rms.max()).astype(float)
env = np.zeros(fr)
for i in range(fr):
    p = env[i - 1] if i else 0
    env[i] = p + (0.4 if act[i] > p else 0.05) * (act[i] - p)
env = np.pad(np.repeat(env, hop), (0, n - fr * hop), mode="edge")
# MUSIC_DB : décalage de la musique en dB (h, 29/10 sur l'ép. 9 : « musique de suspense un peu moins fort » → -6)
mg = 10 ** ((-12.0 - 6.0 * env + float(os.environ.get("MUSIC_DB", "0"))) / 20)   # -12 dB dans les pauses, -18 dB sous la voix
sg = 10 ** (-9.0 / 20) * (s / (np.max(np.abs(s)) + 1e-9)) * (np.max(np.abs(v)))
mix = v + m * mg + sg
mix = mix / np.max(np.abs(mix)) * 0.9
sf.write(outp, np.stack([mix, mix], 1).astype(np.float32), SR)
print("ok")
