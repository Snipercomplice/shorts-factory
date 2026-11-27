#!/usr/bin/env python3
"""Bande-son du Reel « la vitre qui redescend toute seule quand il gèle » (essais/vitre_gel/film.html).
Tout est synthétisé ici (numpy) : les packs Mixkit de /mnt/project-files/son/ n'existent pas dans le projet où ce film
a été fait (27/11). Aucun enregistrement, aucun crédit, aucune musique du commerce.
Partition, lue dans timeline.json (événements du film) : parking de nuit (vent + ralenti du moteur, au-dessus de 300 Hz pour
le haut-parleur du téléphone) ; moteur de lève-vitre à chaque montée et descente (up/down), qui peine au contact (strain) ;
craquement de glace à chaque butée (hit) ; clic de commande (tap, pull) ; coup de klaxon derrière (honk) ; deux notes quand la
voiture « voit » des doigts (fingers) ; moufle qui racle le bord (sweep) ; la vitre écrase le givre (push) ; clac de fermeture
(shut) et le dehors s'étouffe d'un coup ; bip de la barrière dès le ticket pris (green) ; la voiture repart (gate). Nappe de deux notes très basse sous la voix.
  node tools/rendu_html.mjs essais/vitre_gel/film.html /tmp/x.mp4 --timeline essais/vitre_gel/timeline.json --frames 0 --out /tmp/f
  python3 essais/vitre_gel/voix/montage.py <prise> && python3 essais/vitre_gel/son.py essais/vitre_gel/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15


def pan(x, p):
    x = np.asarray(x, float); x = x if x.ndim == 2 else np.stack([x, x], 1)
    g = (p + 1) * np.pi / 4; return np.stack([x[:, 0] * np.cos(g) * 1.41, x[:, 1] * np.sin(g) * 1.41], 1)


def moteur(dur, f0, f1, charge=0.0, seed=1):
    """Lève-vitre : ronflement du petit moteur (fondamentale f0→f1 + harmoniques) et sifflement de l'engrenage ;
    charge = 0…1 : il peine (hauteur qui tombe, tremblement à 24 Hz, comme la vitre du film)."""
    n = int(dur * SR); u = np.arange(n) / SR; rng = np.random.default_rng(seed)
    f = np.linspace(f0, f1, n) * (1 - 0.18 * charge * ss(0, 0.25, u)) * (1 + 0.012 * np.sin(2 * np.pi * 7 * u))
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = sum(np.sin(k * ph + k) / k ** 1.1 for k in range(1, 9)) + 0.35 * np.sin(6.3 * ph)
    y += 0.5 * bande(rng.standard_normal(n), 900, 3200) / 0.25
    y *= 1 + 0.5 * charge * np.sin(2 * np.pi * 24 * u)
    y = bande(y, 250, 5000); y *= ss(0, 0.05, u) * (1 - ss(dur - 0.06, dur, u)); y /= rms(y)
    return np.stack([y, y], 1)


def glace(dur=0.28, seed=1, grains=26, lo=1400, hi=8000):
    """Glace qui craque : grains secs (clics filtrés) serrés au début, plus un souffle court."""
    n = int(dur * SR); u = np.arange(n) / SR; rng = np.random.default_rng(seed); y = np.zeros(n)
    for t0 in np.sort(rng.random(grains) ** 1.8) * dur * 0.9:
        m = int((0.004 + 0.012 * rng.random()) * SR); i = int(t0 * SR); m = min(m, n - i)
        if m > 8: y[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / (m / 5)) * (0.4 + rng.random())
    y += 0.25 * rng.standard_normal(n) * np.exp(-u * 18)
    y = bande(y, lo, hi); y /= np.abs(y).max(); return np.stack([y, y], 1)


def clic(seed=1, f=950):
    n = int(0.06 * SR); u = np.arange(n) / SR
    y = bande(np.random.default_rng(seed).standard_normal(n), 1500, 6000) * np.exp(-u * 170) + 0.6 * np.sin(2 * np.pi * f * u) * np.exp(-u * 80)
    y /= np.abs(y).max(); return np.stack([y, y], 1)


def klaxon(dur=0.5):
    """Klaxon d'une voiture derrière : deux notes (420 et 525 Hz) riches en harmoniques, un peu étouffées par la distance."""
    n = int(dur * SR); u = np.arange(n) / SR
    y = sum(sum(np.sin(2 * np.pi * f * k * u + k) / k ** 0.8 for k in range(1, 12)) for f in (420, 525))
    y = bande(y, 350, 3200); y *= ss(0, 0.012, u) * (1 - ss(dur - 0.05, dur, u)); y /= np.abs(y).max()
    return np.stack([y, y], 1)


def racle(dur, seed=5):
    """La moufle qui fait tomber la glace du bord : frottement granuleux qui avance, petits éclats."""
    n = int(dur * SR); u = np.arange(n) / SR; rng = np.random.default_rng(seed)
    y = bande(rng.standard_normal(n), 1800, 7000) * (0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 11 * u + 3 * np.sin(2 * np.pi * 2.3 * u))))
    y *= np.sin(np.pi * u / dur) ** 0.6; y /= rms(y); return np.stack([y, y], 1)


def clac(grave=72):
    """Vitre plaquée dans le joint : coup sourd court (72 Hz + 190 Hz) et claquement sec."""
    n = int(0.5 * SR); u = np.arange(n) / SR
    y = 0.3 * np.sin(2 * np.pi * grave * u * (1 - 0.12 * u)) * np.exp(-u * 11) + 0.5 * np.sin(2 * np.pi * 190 * u) * np.exp(-u * 26) + 0.9 * np.sin(2 * np.pi * 420 * u) * np.exp(-u * 34)
    y += 0.8 * np.sin(2 * np.pi * 950 * u) * np.exp(-u * 60) + 1.4 * bande(np.random.default_rng(9).standard_normal(n), 900, 5500) * np.exp(-u * 70)   # le claquement, audible au téléphone
    y *= np.clip(u / 0.002, 0, 1); y /= np.abs(y).max(); return np.stack([y, y], 1)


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
    t_shut, t_gate, t_contact, t_release = e("shut"), e("gate"), e("contact"), e("release")
    # ---- dehors : vent de nuit (bande qui respire) ; il entre par la vitre ouverte, il s'étouffe d'un coup à la fermeture
    vent = bande(rng.standard_normal((N, 2)), 320, 2400) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.13 * T + 1) * np.sin(2 * np.pi * 0.31 * T))[:, None]; vent /= rms(vent)
    sourd = bande(vent, 300, 700); sourd /= rms(sourd)
    ouvert = courbe([(0, -42), (t_shut - 0.6, -42), (t_shut - 0.08, -45), (t_shut - 0.03, -90), (DUR, -90)], T)
    ferme = courbe([(0, -90), (t_shut - 0.02, -90), (t_shut + 0.05, -52), (DUR - 0.3, -52), (DUR, -90)], T)
    amb += vent * ouvert[:, None] + sourd * ferme[:, None]
    # ---- ralenti du moteur : battement grave + harmoniques au-dessus de 300 Hz (présent sur téléphone), constant
    ral = sum(np.sin(2 * np.pi * 27.5 * k * T + k * k) / k for k in range(1, 26)) * (1 + 0.1 * np.sin(2 * np.pi * 0.8 * T)); ral = bande(ral, 50, 900); ral /= rms(ral)
    amb += np.stack([ral, ral], 1) * courbe([(0, -46), (DUR - 0.3, -46), (DUR, -90)], T)[:, None]
    # ---- lève-vitre : descentes (plus aigu, libre), montées (plus grave), effort au contact
    for i, t0 in enumerate(EV.get("up", [])):
        t1 = EV["up_end"][i]
        if t1 - t0 < 0.3: continue          # montée trop courte pour s'entendre (elle retape pendant la redescente)
        dernier = i == len(EV["up"]) - 1 and t1 > e("pull")
        poser(fx, moteur(t1 - t0 - 0.05, 300, 285 if not dernier else 270, seed=20 + i), t0, 0, None, -36 if dernier else -33, fi=0.03, fo=0.03)   # se tait 50 ms avant la butée (contraste)
    for i, t0 in enumerate(EV.get("down", [])):
        t1 = EV["down_end"][i]
        if t1 > t0 + 0.05: poser(fx, moteur(t1 - t0, 345, 330, seed=40 + i), t0, 0, None, -34, fi=0.03, fo=0.12)
    for i, t0 in enumerate(EV.get("strain", [])):
        poser(fx, moteur(EV["strain_end"][i] - t0, 285, 240, charge=1.0, seed=60 + i), t0, 0, None, -34, fi=0.02, fo=0.06)
    # la poussée finale : le moteur force dans le givre, la glace s'écrase en continu
    t_push = e("push")
    poser(fx, moteur(t_shut - t_push - 0.07, 270, 215, charge=0.7, seed=70), t_push, 0, None, -33, fi=0.05, fo=0.03)
    poser(fx, glace(t_shut - t_push - 0.07, seed=71, grains=int(60 * (t_shut - t_push)), lo=1200, hi=7000), t_push, 0, None, -30, fi=0.02, fo=0.03)
    # ---- butées sur la glace du joint : craquement + petit choc ; puis le relais qui inverse
    for i, th in enumerate(EV["hit"]):
        poser(fx, glace(0.26, seed=80 + i), th - 0.004, 0, None, -8 if i == 0 else -14, fi=0.0005, fo=0.08)
        poser(fx, tock(210, 0.12), th, 0, None, -12 if i == 0 else -17)
        poser(fx, clic(90 + i, 700), th + 0.09, 0, None, -22)
    # ---- commande : deux appuis agacés, puis la commande tirée et tenue
    for i, tt in enumerate(EV["tap"]): poser(fx, pan(clic(100 + i), -0.4), tt - 0.004, 0, None, -15, fi=0.0005, fo=0.03)
    poser(fx, pan(clic(110, 800), -0.4), e("pull") - 0.004, 0, None, -12, fi=0.0005, fo=0.03)
    # ---- on klaxonne derrière : deux coups brefs
    for i, (dur, g) in enumerate([(0.22, -24), (0.28, -22), (0.5, -21)]): poser(fx, pan(klaxon(dur), -0.55), e("honk", i), 0, None, g)
    # ---- la preuve : au contact, un coup sourd ; « fingers » : deux notes ; relâche : le relais
    poser(fx, tock(150, 0.2), t_contact, 0, None, -12); poser(fx, glace(0.2, seed=120, grains=14), t_contact, 0, None, -16, fi=0.0005, fo=0.08)
    poser(fx, ping(880, 0.8, 5, 0.3), e("fingers") - 0.02, 0, None, -20); poser(fx, ping(1318, 0.9, 5, 0.3), e("fingers") + 0.09, 0, None, -22)
    poser(fx, clic(121, 700), t_release, 0, None, -18)
    # ---- la moufle fait tomber la glace : frottement + éclats qui tombent
    ts, te = e("sweep"), e("sweep_end")
    poser(fx, pan(racle(te - ts), 0.1), ts, 0, None, -30, fi=0.05, fo=0.1)
    for k in range(7):
        poser(fx, pan(glace(0.09, seed=130 + k, grains=6, lo=2500, hi=9000), -0.3 + 0.1 * k), ts + (te - ts) * (0.12 + 0.13 * k), 0, None, -24, fi=0.0005, fo=0.04)
    # ---- fermée : clac, le dehors se tait ; la barrière : deux bips étouffés
    poser(fx, clac(), t_shut - 0.004, 0, None, -4, fi=0.0005, fo=0.2)
    for k in range(2): poser(fx, pan(ping(1175, 0.16, 16, 0.2), 0.4), e("green") + 0.2 * k, 0, None, -24)       # ticket pris : la barrière bipe et se lève
    poser(fx, pan(moteur(1.1, 180, 195, seed=140), 0.4), e("green") + 0.05, 0, None, -36, fi=0.1, fo=0.3)
    # elle repart : le ralenti monte, les pneus roulent sur le sol gelé (étouffé : la vitre est fermée)
    ng = N - int(t_gate * SR)
    if ng > 0:
        ug = np.arange(ng) / SR; ph = 2 * np.pi * np.cumsum(27.5 * (1 + 0.55 * ss(0, 1.6, ug))) / SR
        rev = bande(sum(np.sin(k * ph + k * k) / k for k in range(1, 22)), 60, 800); rev /= rms(rev)
        roul = bande(np.random.default_rng(150).standard_normal(ng), 300, 1100); roul /= rms(roul)
        dep = (rev * db(-38) + roul * db(-40)) * (ss(0, 0.9, ug) * (1 - ss(ng / SR - 0.3, ng / SR, ug)))
        amb[-ng:] += np.stack([dep, dep], 1)
    # ---- nappe : ré-la sous l'agacement, coupée au contact (on écoute la voiture), accord qui s'ouvre à la fermeture
    MB = VOIX_DB - 24
    musq = nappe([146.83, 220.0, 293.66], DUR, 2) * courbe([(0, MB), (t_contact - 0.4, MB), (t_contact, -80), (t_shut - 0.05, -80), (DUR, -80)], T)[:, None]
    musq += nappe([196.0, 293.66, 392.0, 493.88], DUR, 4) * courbe([(0, -80), (t_shut, -80), (t_shut + 0.5, MB + 6), (DUR - 0.5, MB + 6), (DUR, -90)], T)[:, None]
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
