"""Repli cloud du calage : imite l'API faster_whisper avec openai-whisper (modèles servis par openaipublic, pas Hugging
Face, que le cloud ne joint pas). Sert quand la tournée Mac ne cale pas (30/10, ép. 11 : demande restée 1 h sans réponse).
Usage (cloud) :
  pip install openai-whisper --extra-index-url https://download.pytorch.org/whl/cpu
  PYTHONPATH=tools/whisper_cloud WHISPER_MODEL=small.en python3 tools/align_voice.py episodes/<id>/script.json voix.wav episodes/<id>
Licence : openai-whisper MIT (code et poids).
"""
from types import SimpleNamespace
import whisper


class WhisperModel:
    def __init__(self, name, device="cpu", compute_type=None):
        self.m = whisper.load_model(name, device=device)

    def transcribe(self, audio, language=None, word_timestamps=True, **kw):
        lang = (language or "en")[:2]
        r = self.m.transcribe(audio, language=lang, word_timestamps=word_timestamps, fp16=False)
        segs = [SimpleNamespace(start=s["start"], end=s["end"], text=s["text"],
                                words=[SimpleNamespace(word=w["word"], start=w["start"], end=w["end"],
                                                       probability=w.get("probability", 1.0)) for w in s.get("words", [])])
                for s in r["segments"]]
        return segs, SimpleNamespace(language=lang)
