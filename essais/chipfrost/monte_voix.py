"""Ép. 145 : monte une prise de voix entière sur le film (essais/chipfrost/film.html) : pauses ramenées à 0,3 s, sauf après
« So what broke it? » (1,0 s) et avant « A drop of resin » (0,75 s), puis atempo pour viser une durée ; minutage mot à mot
par faster-whisper (base.en), aligné sur les mots du film (MOTS_KORE), écrit en JSON.
Usage : python3 essais/chipfrost/monte_voix.py prise.mp3 sortie.mp3 mots.json [durée visée, défaut 30.0]"""
import json, re, subprocess, sys, difflib, os
import numpy as np
SR = 24000
src, out, mj = sys.argv[1:4]; cible = float(sys.argv[4]) if len(sys.argv) > 4 else 30.0
dec = lambda f, af=None: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f] + (["-af", af] if af else []) + ["-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
def mots(y):
    from faster_whisper import WhisperModel
    a16 = np.interp(np.arange(0, len(y), SR / 16000), np.arange(len(y)), y).astype(np.float32)
    seg, _ = WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(a16, language="en", temperature=0, word_timestamps=True)
    return [[x.word.strip(), x.start, x.end] for s in seg for x in s.words]
x = dec(src); W = mots(x)
# silences (enveloppe 20 ms sous -40 dB, au moins 0,25 s)
e = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")); q = e < 10 ** (-40 / 20)
sil = []; i = 0
while i < len(q):
    if q[i]:
        j = i
        while j < len(q) and q[j]: j += 1
        if (j - i) / SR >= 0.25: sil.append((i / SR, j / SR))
        i = j
    else: i += 1
fin_q = next(w[2] for w in W if w[0].lower().startswith("it?"))
deb_a = next(w[1] for k, w in enumerate(W) if w[0].lower() in ("a", "that") and k + 1 < len(W) and "drop" in W[k + 1][0].lower() or (w[0].lower() == "a" and k + 1 < len(W) and W[k + 1][0].lower().startswith(("chop", "jar"))))
parts = []; last = 0.0
for a, b in sil:
    if a < 0.05: last = b - 0.05; continue
    if b > len(x) / SR - 0.05: break
    garde = 1.0 if abs(a - fin_q) < 0.4 else 0.75 if abs(b - deb_a) < 0.4 else 0.3
    if b - a > garde:
        parts += [x[int(last * SR):int((a + garde / 2) * SR)]]; last = b - garde / 2
parts.append(x[int(last * SR):]); y = np.concatenate(parts)
tempo = max(1.0, min(1.25, len(y) / SR / cible))
open("/tmp/_mv.f32", "wb").write(y.tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "/tmp/_mv.f32", "-af", f"atempo={tempo:.3f}", "-c:a", "libmp3lame", "-q:a", "2", out], check=True)
z = dec(out); W2 = mots(z)
film = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "film.html")).read()
K = json.loads(re.search(r"const MOTS_KORE = (\[\[.*?\]\]);", film).group(1))
n = lambda w: re.sub(r"[^a-z0-9']", "", w.lower()).replace("60", "sixty")
kn = [n(k[0]) for k in K]; wn = ["aaa" if n(w[0]) == "triple" else n(w[0]) for w in W2]
sm = difflib.SequenceMatcher(None, kn, wn, autojunk=False); T = [None] * len(K)
for blk in sm.get_matching_blocks():
    for k in range(blk.size): T[blk.a + k] = (W2[blk.b + k][1], W2[blk.b + k][2])
for i in range(len(K)):
    if T[i] is None:
        j = i
        while T[j] is None: j += 1
        p = T[i - 1][1] if i else 0; r = T[j][0]; c = j - i
        for k in range(c): T[i + k] = (p + (r - p) * k / c, p + (r - p) * (k + 1) / c)
M = [[K[i][0], round(T[i][0], 2), round(T[i][1], 2)] for i in range(len(K))]
json.dump(M, open(mj, "w"), ensure_ascii=False)
print(f"{src} : brute {len(x)/SR:.1f} s, pauses réduites {len(y)/SR:.1f} s, atempo {tempo:.3f} → {len(z)/SR:.2f} s ; {86/(M[-1][2]-M[0][1]):.2f} mots/s")
print("  transcription :", " ".join(w[0] for w in W2))
