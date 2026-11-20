#!/usr/bin/env python3
"""Briques communes des bandes-son des films Canvas (Reels auto) : lecture ffmpeg, filtre de bande, enveloppes, pose d'un
enregistrement à un instant, boucle d'ambiance, petites synthèses (ping, tock, whoosh) et lecture des événements que la scène
exporte (`node tools/rendu_html.mjs film.html x --timeline t.json` → window.timeline() = {events: [{name, t}]}).
Chaque film garde son son.py (choix des enregistrements, niveaux, moment sonore) ; ici seulement ce qui se recopiait d'un essai à
l'autre (portière, garage). Pas d'usage en ligne de commande. Exemple : essais/pneus_age/son.py."""
import json, subprocess
import numpy as np

SR = 48000


def lire(f, mono=False, ss=None, sr=SR):
    raw = subprocess.check_output(["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss else []) + ["-i", f, "-ac", "1" if mono else "2", "-ar", str(sr), "-f", "f32le", "-"])
    x = np.frombuffer(raw, np.float32).astype(np.float64)
    return x if mono else x.reshape(-1, 2)


def bande(x, lo=None, hi=None, pente=0.3, sr=SR):
    n = len(x); m = 1 << (n - 1).bit_length()
    X = np.fft.rfft(x, n=m, axis=0); f = np.fft.rfftfreq(m, 1 / sr); g = np.ones_like(f)
    if lo: g *= np.clip((f - lo * (1 - pente)) / (lo * pente), 0, 1) ** 2
    if hi: g *= np.clip((hi * (1 + pente) - f) / (hi * pente), 0, 1) ** 2
    return np.fft.irfft(X * (g[:, None] if x.ndim == 2 else g), n=m, axis=0)[:n]


def ss(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def rms(x): return float(np.sqrt((x ** 2).mean())) or 1e-9
def db(v): return 10 ** (v / 20)
def norm(x): return x / (np.abs(x).max() or 1)


def courbe(pts, T):
    """Enveloppe en dB par points (t, dB), lissée, sur l'axe des temps T."""
    out = np.full(len(T), db(pts[0][1]))
    for (t0, d0), (t1, d1) in zip(pts, pts[1:]):
        out = np.where(T >= t0, db(d0) + (db(d1) - db(d0)) * ss(t0, t1, T), out)
    return out


def boucle(x, a, b, N, xf=0.3, sr=SR):
    seg = x[int(a * sr):int(b * sr)]; n = len(seg); f = int(xf * sr); r = np.linspace(0, 1, f)[:, None]
    out = np.zeros((N + n, 2)); i = 0
    while i < N:
        s = seg.copy(); s[:f] *= np.sqrt(r); s[-f:] *= np.sqrt(r[::-1]); out[i:i + n] += s; i += n - f
    return out[:N]


def poser(piste, x, at, a=0.0, b=None, gain_db=0.0, fi=0.005, fo=0.05, vitesse=1.0, sr=SR):
    """Ajoute x[a:b] (secondes) dans piste à l'instant at, fondu d'entrée/sortie, vitesse ≠ 1 = rééchantillonnage (grave = plus lent)."""
    N = len(piste)
    seg = x[int(a * sr):int((b if b else len(x) / sr) * sr)].copy()
    if seg.ndim == 1: seg = np.stack([seg, seg], 1)
    if vitesse != 1.0:
        idx = np.arange(0, len(seg) - 1, vitesse); seg = np.stack([np.interp(idx, np.arange(len(seg)), seg[:, c]) for c in range(2)], 1)
    n = len(seg); u = np.arange(n) / sr
    seg *= (ss(0, fi, u) * (1 - ss(n / sr - fo, n / sr, u)))[:, None]
    i = int(at * sr)
    if i < 0: seg = seg[-i:]; n = len(seg); i = 0  # départ avant 0 : on coupe la tête au lieu de planter
    m = min(n, N - i)
    if m > 0: piste[i:i + m] += seg[:m] * db(gain_db)


# ---- petites synthèses (élégantes, jamais enfantines : sinus amortis, bruit filtré)
def ping(f, dur=0.35, dec=14.0, harm=0.25, sr=SR):
    u = np.arange(int(dur * sr)) / sr
    x = (np.sin(2 * np.pi * f * u) + harm * np.sin(2 * np.pi * f * 2.01 * u) * np.exp(-u * dec * 1.8)) * np.exp(-u * dec)
    return np.stack([x, x], 1) * 0.5


def tock(f=420, dur=0.12, sr=SR):
    u = np.arange(int(dur * sr)) / sr
    x = np.sin(2 * np.pi * f * u * (1 - 0.3 * u / dur)) * np.exp(-u * 45)
    return np.stack([x, x], 1) * 0.6


def whoosh(dur=0.6, lo=300, hi=3000, sr=SR, seed=1):
    rng = np.random.default_rng(seed); u = np.arange(int(dur * sr)) / sr
    x = bande(rng.standard_normal((len(u), 2)) * 0.2, lo, hi, sr=sr)
    env = np.sin(np.pi * np.clip(u / dur, 0, 1)) ** 2
    return x * env[:, None]


def evenements(timeline_json):
    """{nom: [t, …]} à partir du fichier écrit par rendu_html.mjs --timeline."""
    d = json.load(open(timeline_json)); ev = {}
    for e in d.get("events", []) + d.get("years", []): ev.setdefault(e["name"], []).append(float(e["t"]))
    return ev


def moyenne(x, n):
    """Moyenne glissante centrée (= np.convolve(x, ones(n)/n, "same")) par somme cumulée : O(N) au lieu de O(N·n) (16/11)."""
    x = np.asarray(x, dtype=np.float64); c = np.concatenate([[0.0], np.cumsum(x)]); N = len(x)
    i = np.arange(N); a = np.clip(i - n // 2, 0, N); b = np.clip(i - n // 2 + n, 0, N)
    return (c[b] - c[a]) / n


def ducking(amb, fx, vx, amb_db=-9, fx_db=-4, sr=SR):
    """Baisse ambiance et bruitages sous la voix (enveloppe de présence de voix lissée)."""
    env = moyenne(np.abs(vx) > 0.01, int(0.25 * sr)); env = np.clip(env * 4, 0, 1)
    env = moyenne(env, int(0.15 * sr))
    amb *= (1 - env * (1 - db(amb_db)))[:, None]; fx *= (1 - env * (1 - db(fx_db)))[:, None]


def ecrire(mix, sortie, sr=SR):
    mix = mix / (np.abs(mix).max() / db(-3))
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(sr), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "alimiter=limit=0.6:attack=1:release=40,loudnorm=I=-14:TP=-2:LRA=9", "-ar", str(sr), sortie], check=True)
    subprocess.run(["rm", "-f", tmp])
