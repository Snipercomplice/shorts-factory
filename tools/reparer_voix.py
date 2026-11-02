#!/usr/bin/env python3
"""Clic en tête et bruit en fin des voix Gemini TTS (défaut corrigé à la source dans voix_gemini.py le 2/11/2026).

gemini-3.8-flash-tts renvoie un fichier WAV complet (en-tête RIFF de 44 octets + bloc C2PA de ~6 Ko) ; voix_gemini.py
le lisait comme du PCM brut : l'en-tête devenait un clic de ~1 ms au début, le bloc C2PA ~0,12 s de bruit blanc en fin,
environ 10 dB AU-DESSUS de la voix, juste après le dernier mot. Toutes les voix Kore de l'ép. 6 à l'ép. 24 l'ont.

Usage :
  python3 tools/reparer_voix.py verifier <voix.mp3> [...]             # code 1 si bruit final ou clic trouvé
  python3 tools/reparer_voix.py verifier <video.mp4> --voix episodes/<id>/voix.mp3
  python3 tools/reparer_voix.py voix episodes/<id>                    # répare voix.mp3 en place (durée inchangée,
                                                                      #   words.json reste valable)
  python3 tools/reparer_voix.py video <entrée.mp4> <sortie.mp4> --voix episodes/<id>/voix.mp3
      # vidéo déjà mixée : la rafale est remplacée par les 0,12 s de fond (musique) qui la précèdent, fondu de 10 ms,
      # clic du début fondu ; l'image est copiée telle quelle (-c:v copy), le son réencodé en AAC 48 kHz.
Le voix.mp3 d'origine sert à situer la rafale dans la vidéo (la voix démarre à t = 0 du mix).
"""
import os, subprocess, sys, tempfile
import numpy as np

W = 0.01   # fenêtre d'analyse : 10 ms


def lire(p, sr):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768


def fenetres(a, sr):
    w = int(W * sr); n = len(a) // w
    f = a[:n * w].reshape(n, w)
    rms = 20 * np.log10(np.sqrt(np.mean(f ** 2, 1)) + 1e-9)
    S = np.abs(np.fft.rfft(f * np.hanning(w), axis=1)) + 1e-9
    plat = np.exp(np.mean(np.log(S), 1)) / np.mean(S, 1)
    return rms, plat


def rafale(a, sr, centre=None, voix_seule=False):
    """(début, fin) en secondes du bruit plat et fort, ou None. centre = instant attendu (fin de la voix).
    voix_seule : la rafale suit un silence (< -45 dB) et dépasse la voix médiane - 6 dB ; dans une vidéo mixée
    (musique dessous, voix plus basse) elle dépasse la voix médiane + 3 dB."""
    rms, plat = fenetres(a, sr)
    n = len(rms)
    lo, hi = (0, n) if centre is None else (max(0, int((centre - 0.6) / W)), min(n, int((centre + 0.3) / W)))
    actif = rms[rms > rms.max() - 30]
    voix = np.median(actif) if len(actif) else -30
    # rafale : ≥ 6 fenêtres d'affilée, plates (bruit blanc) et plus fortes que la voix médiane
    bon = (plat > 0.5) & (rms > (voix - 6 if voix_seule else voix + 3))
    i, best = lo, None
    while i < hi:
        if bon[i]:
            j = i
            while j < n and (bon[j] or (j + 1 < n and bon[j + 1])): j += 1
            if j - i >= 6 and (not voix_seule or min(rms[max(0, i - 5):i], default=-99) < -45): best = (i, j)
            i = j
        i += 1
    if not best: return None
    i, j = best
    return max(0, i - 1) * W, min(n, j + 1) * W


def clic(a, sr):
    """Vrai si les 10 premières ms sont fortes alors que les 40 ms suivantes sont quasi muettes."""
    w = int(W * sr)
    t, s = a[:w], a[w:5 * w]
    return np.max(np.abs(t)) > 0.1 and np.sqrt(np.mean(s ** 2)) < 0.01


def duree(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def verifier(p, voix=None):
    """Voix seule : cherche la rafale dans sa dernière seconde. Vidéo : autour de la fin de `voix` (sinon les
    bruitages plats, souffles et chocs, passeraient pour des rafales)."""
    sr = 24000
    a = lire(p, sr)
    r = rafale(a, sr, centre=duree(voix) if voix else len(a) / sr, voix_seule=not voix)
    c = clic(a, sr)
    msg = []
    if r: msg.append(f"bruit {r[0]:.2f}-{r[1]:.2f} s")
    if c: msg.append("clic au début")
    print(f"{p} : {'DÉFAUT ' + ', '.join(msg) if msg else 'propre'}")
    return bool(msg)


def ecrire_mp3(a, sr, out):
    with tempfile.NamedTemporaryFile(suffix=".wav") as t:
        import wave
        w = wave.open(t.name, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", t.name, "-ar", str(sr), "-b:a", "160k", out], check=True)


def reparer_voix(ep):
    p = os.path.join(ep, "voix.mp3")
    sr = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate",
                             "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip() or 24000)
    b = lire(p, 24000)   # analyse à 24 kHz (le mp3 coupe les aigus : à 48 kHz le bruit paraît moins plat)
    r, c = rafale(b, 24000, centre=len(b) / 24000, voix_seule=True), clic(b, 24000)
    if not r and not c:
        print(f"{p} : déjà propre"); return
    a = lire(p, sr).copy()
    if r: a[int(r[0] * sr):] = 0   # la rafale va toujours jusqu'à la fin du fichier (bloc C2PA en queue)
    if c: a[:int(W * sr)] = 0
    ecrire_mp3(a, sr, p)
    print(f"{p} : réparé ({f'bruit {r[0]:.2f}-{r[1]:.2f} s mis à zéro' if r else 'pas de bruit'}"
          f"{', clic du début mis à zéro' if c else ''} ; durée inchangée)")


def reparer_video(src, dst, voix):
    sr = 48000
    dv = duree(voix)
    ch = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels",
                             "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip() or 2)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    st = np.frombuffer(raw, np.float32).reshape(-1, ch).astype(np.float64).copy()
    r = rafale(lire(src, 24000), 24000, centre=dv - 0.06)   # analyse à 24 kHz : l'AAC coupe au-dessus de 16 kHz
    if not r: sys.exit(f"{src} : pas de rafale trouvée près de {dv:.2f} s — rien fait")
    i, j = int(r[0] * sr), int(r[1] * sr)
    L, x = j - i, int(0.01 * sr)
    A = st.copy()
    fond = A[i - L - x:j - L + x] if i - L - x >= 0 else np.zeros((L + 2 * x, ch))   # le fond juste avant la rafale
    ramp = np.linspace(0, 1, x)[:, None]
    st[i - x:i] = A[i - x:i] * (1 - ramp) + fond[:x] * ramp
    st[i:j] = fond[x:x + L]
    st[j:j + x] = fond[x + L:] * (1 - ramp) + A[j:j + x] * ramp
    f = int(0.005 * sr); st[:int(W * sr)] *= 0; st[int(W * sr):int(W * sr) + f] *= np.linspace(0, 1, f)[:, None]
    pcm = st.astype(np.float32).tobytes()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-f", "f32le", "-ar", str(sr), "-ac", str(ch), "-i", "-",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", str(sr),
                    "-movflags", "+faststart", dst], input=pcm, check=True)
    print(f"{dst} : rafale {r[0]:.2f}-{r[1]:.2f} s remplacée par le fond, début fondu")


if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    cmd = sys.argv[1]
    if cmd == "verifier":
        args, voix = sys.argv[2:], None
        if "--voix" in args: voix = args.pop(args.index("--voix") + 1); args.remove("--voix")
        sys.exit(1 if any([verifier(p, voix) for p in args]) else 0)
    if cmd == "voix":
        for ep in sys.argv[2:]: reparer_voix(ep.rstrip("/"))
    elif cmd == "video":
        reparer_video(sys.argv[2], sys.argv[3], sys.argv[sys.argv.index("--voix") + 1])
    else:
        sys.exit(__doc__)
