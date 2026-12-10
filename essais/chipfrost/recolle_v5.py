"""Ép. 145 v5 : retouches de la voix montée (prises_v5/kore_v5_montee.mp3) → prises_v5/kore_v5_finale.mp3 et mots_v5.json :
silence après « AAA quotes. » ramené à 0,4 s (juge 15:43 : 1,07 s de trou sur le 60 % immobile) ; ligne 6 remplacée par une prise à
part « Could I have stopped it? One drop of resin would've sealed it. » (h 15:43 « one drop of resine »), 0,5 s de silence avant, pause interne 0,45 s ; atempo vers 30,2 s.
Usage : python3 essais/chipfrost/recolle_v5.py"""
import json, re, subprocess, os, difflib
import numpy as np
SR = 24000; H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "..", ".."); P = f"{R}/episodes/en_ep145_chipfrost/prises_v5"
dec = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
TXT = " ".join(l["text"] for l in json.load(open(f"{R}/scripts/moteur/eclat_premier_gel/script_v5.json"))["lines"]).replace("sixty percent", "60%").split()
from faster_whisper import WhisperModel
WM = WhisperModel("base.en", device="cpu", compute_type="int8")
def mots(y):
    a16 = np.interp(np.arange(0, len(y), SR / 16000), np.arange(len(y)), y).astype(np.float32)
    seg, _ = WM.transcribe(a16, language="en", temperature=0, word_timestamps=True)
    return [[x.word.strip(), x.start, x.end] for s in seg for x in s.words]
rms = lambda v: np.sqrt(np.mean(v[np.abs(v) > 0.01] ** 2))
x = dec(f"{P}/kore_v5_montee.mp3"); W = mots(x)
iq = next(i for i, w in enumerate(W) if w[0].lower().startswith("quotes")); ic = next(i for i, w in enumerate(W) if w[0].lower() == "could")
iz = next(i for i, w in enumerate(W) if i > ic and w[0].lower().startswith("it.") and W[i - 1][0].lower().startswith("seal"))
q_fin, l_deb = W[iq][2], W[iq + 1][1]                                  # trou après « quotes. »
c_deb, z_fin = W[ic][1], W[iz][2]
l6 = dec(f"{P}/kore_v5_l6_resine.mp3"); e = np.abs(l6) > 0.01; l6 = l6[np.argmax(e):len(l6) - np.argmax(e[::-1])]
l6 = l6 / rms(l6) * rms(x)
W6 = mots(l6); i1 = next(i for i, w in enumerate(W6) if w[0].lower().startswith("it?"))
g0, g1 = W6[i1][2] + 0.05, W6[i1 + 1][1] - 0.05                         # pause interne « it? … One » ramenée à 0,45 s
if g1 - g0 > 0.35: l6 = np.concatenate([l6[:int(g0 * SR)], l6[int((g1 - 0.35) * SR):]])
y = np.concatenate([x[:int((q_fin + 0.2) * SR)], x[int((l_deb - 0.2) * SR):int((c_deb - 0.02) * SR)], np.zeros(int(0.35 * SR), np.float32), l6,
                    np.zeros(int(0.1 * SR), np.float32), x[int((z_fin + 0.05) * SR):]])
out = f"{P}/kore_v5_finale.mp3"
tempo = max(1.0, min(1.06, len(y) / SR / 30.2))                       # vers 30,2 s (repère 27-30 s)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={tempo:.3f}", "-c:a", "libmp3lame", "-q:a", "2", out], input=y.astype(np.float32).tobytes(), check=True)
W2 = mots(dec(out)); n = lambda w: re.sub(r"[^a-z0-9']", "", w.lower()).replace("60", "sixty")
kn = [n(k) for k in TXT]; wn = []; ww = []
for w in W2:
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
M = [[TXT[i], round(float(T[i][0]), 2), round(float(T[i][1]), 2)] for i in range(len(TXT))]
json.dump(M, open(f"{H}/mots_v5.json", "w"), ensure_ascii=False)
print(f"atempo {tempo:.3f}, {M[-1][2]:.2f} s, {len(TXT)} mots, {len(TXT)/(M[-1][2]-M[0][1]):.2f} mots/s ; non alignés : {[TXT[i] for i in range(len(TXT)) if not any(b.a <= i < b.a + b.size for b in sm.get_matching_blocks())]}")
print("  ", " ".join(w[0] for w in W2))
