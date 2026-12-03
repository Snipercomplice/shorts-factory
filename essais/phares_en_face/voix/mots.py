#!/usr/bin/env python3
"""Minutage mot à mot des prises (faster-whisper small, CPU) : voix/mots_<P>.json.
  python3 essais/phares_en_face/voix/mots.py B C"""
import json, os, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
V = os.path.dirname(os.path.abspath(__file__)); s = json.load(open(f"{V}/../../../episodes/en_ep111_glare/script.json"))
texte = " ".join(l["text"] for l in s["lines"]); m = WhisperModel("small", device="cpu", compute_type="int8")
for p in sys.argv[1:]:
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{V}/prise_{p}.mp3", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    seg, _ = m.transcribe(a, language="en", word_timestamps=True, initial_prompt=texte)
    W = [[round(x.start, 2), round(x.end, 2), x.word.strip()] for sg in seg for x in sg.words]
    json.dump(W, open(f"{V}/mots_{p}.json", "w"), ensure_ascii=False)
    print(p, f"{len(a) / 16000:.1f} s", len(W), "/", len(texte.split()), ":", " ".join(f"{w[2]}@{w[0]}" for w in W))
