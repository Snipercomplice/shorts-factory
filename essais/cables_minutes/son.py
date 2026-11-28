#!/usr/bin/env python3
"""Bande-son du Reel « les câbles, cinq minutes trop tôt » (essais/cables_minutes/film.html).
Tout est synthétisé ici (numpy) : les packs Mixkit de /mnt/project-files/son/ n'existent pas dans le projet où ce film
a été fait (28/11). Aucun enregistrement, aucun crédit, aucune musique du commerce.
Partition, lue dans timeline.json (événements du film) : rue de nuit (vent) et ralenti de la voiture de secours, au-dessus de
300 Hz pour le haut-parleur du téléphone ; contact de la clé (key) ; clac sec du solénoïde et tension qui s'effondre (click),
puis un creux de silence : rien ne part ; une note basse quand la jauge remonte d'un cran (alive) ; souffle du recul (recul) ;
page tournée (page) et surligneur (surligne) ; pendant l'attente le ralenti monte un peu (le manuel : « increase the engine
speed slightly ») et un tic s'accélère (attente) ; deux notes à 5:00 (cinq) ; à la fin la clé, le démarreur qui entraîne,
le moteur qui prend (start). Nappe de deux notes très basse sous la voix, accord qui s'ouvre au démarrage.
  node tools/rendu_html.mjs essais/cables_minutes/film.html /tmp/x.mp4 --timeline essais/cables_minutes/timeline.json --frames 0 --out /tmp/f
  python3 essais/cables_minutes/voix/montage.py <prise> && python3 essais/cables_minutes/son.py essais/cables_minutes/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
st = lambda y: np.stack([y, y], 1)


def clic(seed=1, f=950):
    n = int(0.06 * SR); u = np.arange(n) / SR
    y = bande(np.random.default_rng(seed).standard_normal(n), 1500, 6000) * np.exp(-u * 170) + 0.6 * np.sin(2 * np.pi * f * u) * np.exp(-u * 80)
    return st(y / np.abs(y).max())


def solenoide(seed=1):
    """Le « clic » d'un démarreur sans courant : le solénoïde claque (coup métallique sec), puis la tension s'effondre (bourdonnement court qui tombe)."""
    n = int(0.55 * SR); u = np.arange(n) / SR; rng = np.random.default_rng(seed)
    y = 0.9 * np.sin(2 * np.pi * 520 * u) * np.exp(-u * 55) + 0.7 * np.sin(2 * np.pi * 1340 * u) * np.exp(-u * 80) + 0.4 * np.sin(2 * np.pi * 170 * u) * np.exp(-u * 30)
    y += 1.5 * bande(rng.standard_normal(n), 900, 6000) * np.exp(-u * 90)
    f = 118 * (1 - 0.45 * ss(0.02, 0.4, u)); ph = 2 * np.pi * np.cumsum(f) / SR
    y += 0.35 * bande(sum(np.sin(k * ph) / k for k in range(1, 14)), 300, 2400) / 0.4 * ss(0.01, 0.04, u) * np.exp(-u * 7)
    y *= np.clip(u / 0.002, 0, 1); return st(y / np.abs(y).max())


def ralenti(n, f0, f1=None, seed=0):
    """Ralenti d'un moteur : battement grave + harmoniques jusqu'à 900 Hz (présent sur téléphone)."""
    u = np.arange(n) / SR; f = np.linspace(f0, f1 or f0, n) * (1 + 0.012 * np.sin(2 * np.pi * 0.9 * u + seed)); ph = 2 * np.pi * np.cumsum(f) / SR
    y = sum(np.sin(k * ph + k * k) / k for k in range(1, 30)) * (1 + 0.12 * np.sin(2 * ph / 4)); y = bande(y, 50, 950); return y / rms(y)


def demarreur(dur=0.62, seed=7):
    """Le démarreur entraîne : sifflement du moteur électrique, haché par les compressions (9 par seconde, qui accélèrent)."""
    n = int(dur * SR); u = np.arange(n) / SR; rng = np.random.default_rng(seed)
    ph = 2 * np.pi * np.cumsum(360 + 90 * u / dur) / SR; ch = 2 * np.pi * np.cumsum(8 + 6 * u / dur) / SR
    y = sum(np.sin(k * ph + k) / k ** 1.2 for k in range(1, 9)) + 0.6 * bande(rng.standard_normal(n), 700, 3500) / 0.3
    y *= 0.55 + 0.45 * np.sin(ch) ** 2; y = bande(y, 280, 4500); y *= ss(0, 0.03, u) * (1 - ss(dur - 0.08, dur, u)); return st(y / rms(y))


def papier(dur=0.45, seed=3):
    n = int(dur * SR); u = np.arange(n) / SR
    y = bande(np.random.default_rng(seed).standard_normal(n), 1200, 7000) * np.sin(np.pi * u / dur) ** 2 * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * u)); return st(y / rms(y))


def feutre(dur=0.9, seed=4):
    n = int(dur * SR); u = np.arange(n) / SR
    y = bande(np.random.default_rng(seed).standard_normal(n), 2200, 6500) * (0.7 + 0.3 * np.sin(2 * np.pi * 31 * u)) * np.sin(np.pi * u / dur) ** 0.5; return st(y / rms(y))


def nappe(notes, dur, seed=2):
    """Nappe douce : sinus légèrement désaccordés, souffle lent. Notre composition (aucun droit de tiers)."""
    n = int(dur * SR); u = np.arange(n) / SR; rng = np.random.default_rng(seed); L = np.zeros(n); R = np.zeros(n)
    for f in notes:
        for dt, ch in ((-0.25, L), (0.25, R), (0.0, L), (0.0, R)):
            ch += np.sin(2 * np.pi * (f * (1 + dt / 100)) * u + rng.random() * 6.28) * (0.75 + 0.25 * np.sin(2 * np.pi * (0.11 + 0.07 * rng.random()) * u + rng.random() * 6.28))
            ch += 0.25 * np.sin(2 * np.pi * 2 * f * u + rng.random() * 6.28)
    y = np.stack([L, R], 1); return y / rms(y)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2)); rng = np.random.default_rng(3)
    clics, t_page, t_att, t_att1, t_start = EV["click"], e("page"), e("attente"), e("attente_fin"), e("start")
    # ---- la rue : vent de nuit ; la voiture de secours tourne au ralenti (plus vite pendant l'attente), tout s'efface sous la page
    creux = np.ones(N)
    for c in clics: creux *= 1 - 0.75 * ss(c + 0.05, c + 0.2, T) * (1 - ss(c + 0.7, c + 1.1, T))          # après le clac : rien, on entend le vide
    scene = courbe([(0, 0), (t_page - 0.1, 0), (t_page + 0.2, -14), (t_att - 0.2, -14), (t_att + 0.1, 0), (DUR, 0)], T)
    vent = bande(rng.standard_normal((N, 2)), 320, 2400) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.13 * T + 1) * np.sin(2 * np.pi * 0.31 * T))[:, None]; vent /= rms(vent)
    amb += vent * (db(-41) * scene * creux)[:, None]
    fr = 27.5 * (1 + 0.22 * ss(t_att, t_att + 0.5, T) * (1 - ss(t_att1 - 0.3, t_att1 + 0.2, T)))
    ph = 2 * np.pi * np.cumsum(fr) / SR; ral = bande(sum(np.sin(k * ph + k * k) / k for k in range(1, 30)), 50, 950); ral /= rms(ral)
    amb += st(ral) * (courbe([(0, -40), (t_att, -40), (t_att + 0.5, -31), (t_att1, -31), (t_att1 + 0.4, -40), (DUR - 0.2, -40), (DUR, -90)], T) * scene * (0.4 + 0.6 * creux))[:, None]
    # ---- la clé, le clac, le creux
    for i, tk in enumerate(EV["key"]): poser(fx, clic(100 + i, 800), tk - 0.004, 0, None, -17, fi=0.0005, fo=0.03)
    for i, c in enumerate(clics): poser(fx, solenoide(20 + i), c + 0.076, 0, None, -5 if i == 0 else -8, fi=0.0005, fo=0.15)
    # ---- la batterie n'était pas morte : une note basse, la jauge remonte d'un cran
    poser(fx, ping(392, 0.9, 5, 0.3), e("alive") + 0.05, 0, None, -22)
    # ---- recul, page, surligneur
    poser(fx, whoosh(0.8, 300, 1800, seed=5), e("recul") + 0.05, 0, None, -30)
    poser(fx, papier(), t_page - 0.12, 0, None, -24); poser(fx, feutre(), e("surligne"), 0, None, -31, fi=0.04, fo=0.1)
    # ---- l'attente : un tic qui s'accélère, puis deux notes à 5:00
    poser(fx, whoosh(0.5, 400, 2400, seed=6), t_att - 0.15, 0, None, -30)
    tk, k = t_att + 0.3, 0
    while tk < e("cinq") - 0.05: poser(fx, tock(1500, 0.05), tk, 0, None, -15 + min(k, 8) * 0.6); k += 1; tk += max(0.07, 0.24 * 0.86 ** k)
    poser(fx, ping(784, 0.9, 5, 0.3), e("cinq"), 0, None, -17); poser(fx, ping(1175, 1.0, 5, 0.3), e("cinq") + 0.1, 0, None, -19)
    # ---- le démarreur entraîne, le moteur prend
    dd = 0.5
    poser(fx, solenoide(40), t_start + 0.02, 0, 0.12, -9, fi=0.0005, fo=0.03)
    poser(fx, demarreur(dd), t_start + 0.06, 0, None, -15, fi=0.01, fo=0.06)
    t_pris = t_start + 0.06 + dd - 0.1; n2 = N - int(t_pris * SR)
    if n2 > 0:
        u2 = np.arange(n2) / SR; f2 = 30 * (1 + 0.9 * ss(0, 0.25, u2) - 0.45 * ss(0.3, 0.9, u2)); ph2 = 2 * np.pi * np.cumsum(f2) / SR
        m2 = bande(sum(np.sin(k * ph2 + k * k) / k for k in range(1, 34)), 55, 1400); m2 /= rms(m2)
        m2 *= ss(0, 0.07, u2) * (1 - ss(n2 / SR - 0.12, n2 / SR, u2))
        amb[-n2:] += st(m2) * db(-16)
        poser(fx, tock(110, 0.25), t_pris, 0, None, -8)
    # ---- nappe : ré-la sous l'échec, tue sous la page (on lit), accord qui s'ouvre quand le moteur prend
    MB = VOIX_DB - 24
    musq = nappe([146.83, 220.0, 293.66], DUR, 2) * courbe([(0, MB), (t_page - 0.3, MB), (t_page + 0.2, MB - 6), (t_start - 0.1, MB - 2), (t_start + 0.05, -80), (DUR, -80)], T)[:, None]
    musq += nappe([196.0, 293.66, 392.0, 493.88], DUR, 4) * courbe([(0, -80), (t_pris, -80), (t_pris + 0.4, MB + 7), (DUR - 0.3, MB + 7), (DUR, -90)], T)[:, None]
    # ---- voix
    fv = f"{H}/voix/voix_montee.wav"
    if os.path.exists(fv): vx = lire(fv, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    else: vx = np.zeros(N); print("ATTENTION : pas de voix (voix/voix_montee.wav absent), mix sans voix", file=sys.stderr)
    ducking(amb, fx, vx, amb_db=-4, fx_db=-3)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01] if vx.any() else np.ones(1)) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    mix = mix / np.abs(mix).max() * db(-1.5)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    lufs = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    gain = -14 - lufs
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={gain}dB,aresample=192000,alimiter=limit=0.70:attack=0.5:release=40:level=disabled,aresample=48000", sortie], check=True)
    os.remove(tmp); print(sortie, f"(gain {gain:+.1f} dB)")


if __name__ == "__main__":
    main()
