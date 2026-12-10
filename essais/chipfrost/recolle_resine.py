"""Ép. 145 v4, voix d'homme : recolle « A drop of resin would've sealed it » d'une prise à part (Charon, gemini-2.5-flash-preview-tts,
« A DROP of resin… », juge voix 10/12 15:10 : l'attaque /dr/ du montage ne passait pas) dans charon_montee.mp3.
Usage : python3 essais/chipfrost/recolle_resine.py <ligne_seule.wav> ; réécrit prises_v4/charon_montee_recollee.mp3 et mots_charon.json."""
import json, subprocess, sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import lire, rms, SR
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(H, "..", "..", "episodes", "en_ep145_chipfrost", "prises_v4")
from faster_whisper import WhisperModel
base = lire(f"{P}/charon_montee.mp3", mono=True); ligne = lire(sys.argv[1], mono=True)
ligne = ligne / rms(ligne[np.abs(ligne) > 0.01]) * rms(base[np.abs(base) > 0.01])        # même niveau que la prise
M = json.load(open(f"{H}/mots_charon.json"))
iA = next(i for i, m in enumerate(M) if m[0] == "A" and i > 60); iz = iA + 6                # « A … it. »
a, b = M[iA][1] - 0.06, M[iz][2] + 0.06
mono16 = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
seg, _ = WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(np.frombuffer(mono16, np.float32), language="en", temperature=0, word_timestamps=True)
W = [(x.start, x.end) for s in seg for x in s.words]
assert len(W) == 8, W                                                                     # a drop of resin would have sealed it : « would've » = 2 mots
W = W[:4] + [(W[4][0], W[5][1])] + W[6:]
pad = 0.06; d = len(ligne) / SR + 2 * pad - (b - a)
y = np.concatenate([base[:int(a * SR)], np.zeros(int(pad * SR)), ligne, np.zeros(int(pad * SR)), base[int(b * SR):]])
M2 = [m if i < iA else ([m[0], round(m[1] + d, 2), round(m[2] + d, 2)] if i > iz else [m[0], round(a + pad + W[i - iA][0], 2), round(a + pad + W[i - iA][1], 2)]) for i, m in enumerate(M)]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "libmp3lame", "-q:a", "2", f"{P}/charon_montee_recollee.mp3"], input=y.astype(np.float32).tobytes(), check=True)
json.dump(M2, open(f"{H}/mots_charon.json", "w"), ensure_ascii=False)
print(f"{len(y) / SR:.2f} s ; décalage {d:+.2f} s ;", M2[iA:iz + 1], M2[-1])
