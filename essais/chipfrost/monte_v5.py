"""Ép. 145 v5 (partition) : monte une prise Kore entière sur le texte v5 : pauses ramenées à 0,3 s, sauf après « scraper? »
(1,0 s, pause de prédiction : l'image écarte les candidats), après « Look closer. » (1,1 s : l'eau remplit l'éclat, la voix se tait)
et avant « Could I » (0,5 s) ; puis atempo vers la durée visée ; minutage mot à mot faster-whisper aligné sur les mots du texte.
Usage : python3 essais/chipfrost/monte_v5.py prise.mp3 sortie.mp3 mots.json [durée visée, défaut 30.0]"""
import json, re, subprocess, sys, difflib, os
import numpy as np
SR = 24000
src, out, mj = sys.argv[1:4]; cible = float(sys.argv[4]) if len(sys.argv) > 4 else 30.0
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
TXT = " ".join(l["text"] for l in json.load(open(f"{R}/scripts/moteur/eclat_premier_gel/script_v5.json"))["lines"]).replace("sixty percent", "60%").split()
dec = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
def mots(y):
    from faster_whisper import WhisperModel
    a16 = np.interp(np.arange(0, len(y), SR / 16000), np.arange(len(y)), y).astype(np.float32)
    seg, _ = WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(a16, language="en", temperature=0, word_timestamps=True)
    return [[x.word.strip(), x.start, x.end] for s in seg for x in s.words]
n = lambda w: re.sub(r"[^a-z0-9']", "", w.lower()).replace("60", "sixty")
def aligne(W):
    kn = [n(k) for k in TXT]; wn = []; ww = []
    for w in W:
        for p in (["triple", "a"] if n(w[0]) == "aaa" else [w[0]]): wn.append("aaa" if n(p) == "triple" else n(p)); ww.append(w)
    sm = difflib.SequenceMatcher(None, kn, wn, autojunk=False); T = [None] * len(TXT)
    for b in sm.get_matching_blocks():
        for k in range(b.size): T[b.a + k] = (ww[b.b + k][1], ww[b.b + k][2])
    for i in range(len(TXT)):
        if T[i] is None:
            j = i
            while j < len(TXT) and T[j] is None: j += 1
            p = T[i - 1][1] if i else 0; r = T[j][0] if j < len(TXT) else p + 0.3 * (j - i); c = j - i
            for k in range(c): T[i + k] = (p + (r - p) * k / c, p + (r - p) * (k + 1) / c)
    return [[TXT[i], round(float(T[i][0]), 2), round(float(T[i][1]), 2)] for i in range(len(TXT))]
x = dec(src); M = aligne(mots(x))
t_of = lambda w, fin=True: next(m[2] if fin else m[1] for m in M if m[0] == w)
reperes = [(t_of("scraper?"), 1.0), (t_of("closer."), 1.1), (t_of("Could", False), 0.5)]
e = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")); q = e < 10 ** (-40 / 20)
sil = []; i = 0
while i < len(q):
    if q[i]:
        j = i
        while j < len(q) and q[j]: j += 1
        if (j - i) / SR >= 0.2: sil.append((i / SR, j / SR))
        i = j
    else: i += 1
parts = []; last = 0.0
for a, b in sil:
    if a < 0.05: last = max(0, b - 0.05); continue
    if b > len(x) / SR - 0.05: break
    garde = next((g for t, g in reperes if a - 0.35 <= t <= b + 0.35), 0.3)
    if b - a > garde: parts.append(x[int(last * SR):int((a + garde / 2) * SR)]); last = b - garde / 2
    elif garde > 0.3:                                                       # silence trop court là où il en faut un : on l'allonge
        parts += [x[int(last * SR):int(((a + b) / 2) * SR)], np.zeros(int((garde - (b - a)) * SR), np.float32)]; last = (a + b) / 2
parts.append(x[int(last * SR):]); y = np.concatenate(parts)
tempo = max(1.0, min(1.12, len(y) / SR / cible))
open("/tmp/_mv5.f32", "wb").write(y.astype(np.float32).tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "/tmp/_mv5.f32", "-af", f"atempo={tempo:.3f}", "-c:a", "libmp3lame", "-q:a", "2", out], check=True)
z = dec(out); W2 = mots(z); M2 = aligne(W2)
json.dump(M2, open(mj, "w"), ensure_ascii=False)
print(f"{src} : brute {len(x)/SR:.1f} s, pauses {len(y)/SR:.1f} s, atempo {tempo:.3f} → {len(z)/SR:.2f} s ; {len(TXT)/(M2[-1][2]-M2[0][1]):.2f} mots/s")
print("  ", " ".join(w[0] for w in W2))
