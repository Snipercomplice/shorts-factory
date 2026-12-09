#!/usr/bin/env python3
"""Briques communes des bandes-son des films Canvas (Reels auto) : lecture ffmpeg, filtre de bande, enveloppes, pose d'un
enregistrement à un instant, boucle d'ambiance, musique du hook et sting de la V2, et lecture des événements que la scène
exporte (`node tools/rendu_html.mjs film.html x --timeline t.json` → window.timeline() = {events: [{name, t}]}).
Chaque film garde son son.py (choix des enregistrements, niveaux, moment sonore) ; ici seulement ce qui se recopiait d'un essai à
l'autre (portière, garage). Exemple : essais/pneus_age/son.py.

Musique d'un Reel V2 (R12, h 3/12 et cahier du 8/12) : dans son.py,
    mus = musique_hook(lire(".../musique.mp3"), N, gain_db=-22)        # joue de 0 s au début du fondu, puis fondu en cosinus
    mus += sting_payoff(lire(".../sting.wav"), N, e("sting"))          # facultatif : 1 s au plus, dans la fenêtre du payoff,
                                                                       # à déclarer dans timeline.json : {"name": "sting", "t": …, "fin": …}
    ecrire_musique(mus, H)                                             # essais/<nom>/musique.wav : la piste que mesure le verrou
    amb += mus
Les secondes (début du fondu, silence, durée du sting) se lisent dans editorial/en_vigueur.json → reperes.film.fenetres.
Sons de synthèse (ping, tock, whoosh) : refusés dans un Reel (h 3/12 : enregistrements Mixkit seulement). Ils ne répondent
qu'avec HORS_REEL=1, pour une épreuve qui ne sort pas (même interrupteur que tools/export.sh).

  python3 tools/son_canvas.py --essai     # musique du hook, sting, refus de la synthèse : 0 = tout rend comme attendu"""
import json, os, subprocess, sys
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


# ---- musique du hook et sting (recette V2, R12) : secondes lues dans reperes.film.fenetres
def fenetres():
    """Les secondes de la structure, lues au seul endroit où elles s'écrivent (editorial/en_vigueur.json)."""
    racine = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return json.load(open(os.path.join(racine, "editorial", "en_vigueur.json"), encoding="utf-8"))["reperes"]["film"]["fenetres"]


def enveloppe_hook(n, sr=SR, entree=0.03, t0=None, t1=None):
    """Gain de la musique du hook sur n échantillons : 1 jusqu'au début du fondu, demi-cosinus jusqu'à 0 au moment du
    silence, puis 0 exactement. `entree` : montée en secondes à 0 s, pour ne pas claquer. t0 et t1 (début du fondu,
    silence) se lisent dans reperes.film.fenetres ; studio/sound.py les donne quand un épisode de la chaîne fixe écrit
    les siens, après avoir vérifié qu'ils tiennent dans ces mêmes fenêtres."""
    f = fenetres()
    t0, t1 = f["musique_fondu_debut"] if t0 is None else t0, f["musique_silence"] if t1 is None else t1
    u = np.arange(n) / sr
    env = np.where(u < t0, 1.0, 0.5 * (1 + np.cos(np.pi * np.clip((u - t0) / (t1 - t0), 0, 1))))
    env[u >= t1] = 0.0
    return env * (np.clip(u / entree, 0, 1) if entree else 1.0)


def musique_hook(x, N, gain_db=-22.0, a=0.0, lo=None, hi=None, sr=SR):
    """Piste stéréo de N échantillons : l'enregistrement x (lu par lire()) joué depuis sa seconde `a`, au niveau RMS
    `gain_db` (dB pleine échelle, mesuré avant le fondu), puis fondu en cosinus jusqu'au silence complet. Après le moment
    du silence la piste vaut zéro : aucune musique ne traîne sous l'explication."""
    t0, t1 = fenetres()["musique_fondu_debut"], fenetres()["musique_silence"]
    n1 = min(int(round(t1 * sr)), N)
    seg = np.array(x[int(a * sr):int(a * sr) + n1], dtype=np.float64)
    if seg.ndim == 1: seg = np.stack([seg, seg], 1)
    if len(seg) < n1:
        raise ValueError(f"musique trop courte : {len(seg) / sr:.1f} s lus depuis {a} s, il en faut {t1}")
    if lo or hi: seg = bande(seg, lo, hi, sr=sr)
    seg = seg / rms(seg[:int(t0 * sr)]) * db(gain_db) * enveloppe_hook(n1, sr)[:, None]
    out = np.zeros((N, 2)); out[:n1] = seg
    return out


def sting_payoff(x, N, t, gain_db=-20.0, a=0.0, dur=None, sr=SR):
    """Un sting au payoff : x[a:a+dur] posé à l'instant t, sorti en fondu. La durée ne dépasse pas `sting_max` et t tombe
    dans la fenêtre du payoff (sinon ValueError : le verrou refuserait le film). À déclarer dans timeline.json."""
    f = fenetres(); dur = f["sting_max"] if dur is None else dur
    if dur > f["sting_max"] + 1e-9:
        raise ValueError(f"sting de {dur} s : {f['sting_max']} s au plus (reperes.film.fenetres.sting_max)")
    if not f["payoff"][0] <= t <= f["payoff"][1]:
        raise ValueError(f"sting à {t} s : hors de la fenêtre du payoff ({f['payoff'][0]} à {f['payoff'][1]} s)")
    out = np.zeros((N, 2))
    poser(out, np.asarray(x, dtype=np.float64), t, a, a + dur, gain_db, fi=0.005, fo=min(0.25, dur / 3), sr=sr)
    return out


def ecrire_musique(piste, dossier, sr=SR):
    """Écrit <dossier>/musique.wav : la piste de musique seule, telle qu'elle entre dans le mix (ni normalisée ni limitée).
    C'est le fichier que tools/verrou_regles.py mesure pour R12."""
    sortie = os.path.join(dossier, "musique.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(sr), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", sortie],
                   input=np.asarray(piste, dtype=np.float64).tobytes(), check=True)
    return sortie


# ---- petites synthèses : refusées dans un Reel (h 3/12, R12 : enregistrements Mixkit seulement)
def _hors_reel(nom):
    if os.environ.get("HORS_REEL") != "1":
        raise SystemExit(f"son_canvas.{nom}() : son de synthèse refusé dans un Reel (h 3/12, R12 : enregistrements Mixkit "
                         "seulement, tools/sons_mixkit.py). HORS_REEL=1 pour une épreuve qui ne sort pas.")


def ping(f, dur=0.35, dec=14.0, harm=0.25, sr=SR):
    _hors_reel("ping")
    u = np.arange(int(dur * sr)) / sr
    x = (np.sin(2 * np.pi * f * u) + harm * np.sin(2 * np.pi * f * 2.01 * u) * np.exp(-u * dec * 1.8)) * np.exp(-u * dec)
    return np.stack([x, x], 1) * 0.5


def tock(f=420, dur=0.12, sr=SR):
    _hors_reel("tock")
    u = np.arange(int(dur * sr)) / sr
    x = np.sin(2 * np.pi * f * u * (1 - 0.3 * u / dur)) * np.exp(-u * 45)
    return np.stack([x, x], 1) * 0.6


def whoosh(dur=0.6, lo=300, hi=3000, sr=SR, seed=1):
    _hors_reel("whoosh")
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


# ---- essai
def essai():
    """Chaque brique neuve a son cas, et le cas qui doit refuser refuse. Le signal d'essai est fabriqué ici (bruit et
    sinus) : il ne sort dans aucun film."""
    import tempfile
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import verrou_regles
    f = fenetres(); t0, t1 = f["musique_fondu_debut"], f["musique_silence"]
    dur = 12.0; N = int(dur * SR); u = np.arange(N) / SR
    rng = np.random.default_rng(7)
    x = np.stack([np.sin(2 * np.pi * 220 * u) + 0.3 * rng.standard_normal(N)] * 2, 1) * 0.2
    echecs, n = [], 0

    def dire(ok, quoi):
        nonlocal n
        n += 1
        print(("ok   " if ok else "ÉCHEC") + " " + quoi)
        if not ok:
            echecs.append(quoi)

    mus = musique_hook(x, N, gain_db=-22)
    avant = 20 * np.log10(rms(mus[int(0.3 * SR):int((t0 - 0.1) * SR)]))
    dire(abs(avant - (-22)) < 0.3, f"avant {t0:g} s la musique est au niveau demandé ({avant:.1f} dB pour −22)")
    dire(not mus[int(round(t1 * SR)):].any(), f"après {t1:g} s la piste vaut zéro, échantillon par échantillon")
    env = enveloppe_hook(int(5 * SR))
    pas = np.abs(np.diff(env[int(0.1 * SR):])).max()
    dire(pas <= np.pi / (2 * (t1 - t0) * SR) * 1.01, f"aucun saut du gain d'un échantillon au suivant pendant le fondu (pas maximal {pas:.2e})")
    dire(abs(env[int((t0 + t1) / 2 * SR)] - 0.5) < 0.01, "à mi-fondu le gain vaut un demi (demi-cosinus)")
    tmp = tempfile.mkdtemp(prefix="son_canvas_essai_")
    p = ecrire_musique(mus, tmp)
    niv = verrou_regles._niveaux(p)
    k = int(round(t0 * 10)) - 3
    dire((niv[3:k] > -50).mean() >= 0.8 and not (niv[int(round(t1 * 10)):] > -60).any(),
         "musique.wav écrite passe la mesure du verrou (présente au début, sous −60 dB après le silence)")
    brut = x / rms(x) * db(-22)
    ecrire_musique(brut, tmp)
    niv = verrou_regles._niveaux(os.path.join(tmp, "musique.wav"))
    dire((niv[int(round(t1 * 10)):] > -60).any(), "une musique posée sans musique_hook() est vue comme audible après le silence (le verrou la refuse)")
    try:
        musique_hook(x[:int(2 * SR)], N); ok = False
    except ValueError:
        ok = True
    dire(ok, "un enregistrement plus court que le hook est refusé")
    tp = (f["payoff"][0] + f["payoff"][1]) / 2
    st = sting_payoff(x, int(30 * SR), tp)
    actif = np.flatnonzero(np.abs(st).max(1) > 0)
    dire(len(actif) and actif[0] >= int(tp * SR) - 1 and (actif[-1] - actif[0]) / SR <= f["sting_max"] + 1e-6,
         f"le sting dure {f['sting_max']:g} s au plus et commence à l'instant demandé")
    for quoi, appel in (("un sting plus long que le maximum est refusé", lambda: sting_payoff(x, N, tp, dur=f["sting_max"] + 0.5)),
                        ("un sting hors de la fenêtre du payoff est refusé", lambda: sting_payoff(x, N, f["payoff"][0] - 5))):
        try:
            appel(); ok = False
        except ValueError:
            ok = True
        dire(ok, quoi)
    ancien = os.environ.pop("HORS_REEL", None)
    for nom, appel in (("ping", lambda: ping(440)), ("tock", lambda: tock()), ("whoosh", lambda: whoosh())):
        try:
            appel(); ok = False
        except SystemExit:
            ok = True
        dire(ok, f"{nom}() est refusé dans un Reel")
    os.environ["HORS_REEL"] = "1"
    dire(len(ping(440)) > 0 and len(tock()) > 0 and len(whoosh()) > 0, "avec HORS_REEL=1 les synthèses répondent (épreuve qui ne sort pas)")
    if ancien is None:
        del os.environ["HORS_REEL"]
    else:
        os.environ["HORS_REEL"] = ancien
    subprocess.run(["rm", "-rf", tmp])
    print(f"\n{n - len(echecs)} sur {n} comme attendu")
    return 1 if echecs else 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["--essai"]:
        sys.exit(essai())
    print(__doc__)
