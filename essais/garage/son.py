#!/usr/bin/env python3
"""Bande-son du Reel « la voiture qu'on fait chauffer dans le garage » (28,0 s). Enregistrements réels Mixkit : démarreur (1566) à 0,00 s, ralenti du
moteur (1621 filtré grave, en boucle) qui tourne tout le film, vent d'hiver (1175) par la porte ouverte, case cochée (1120) pour le ✓? et les pastilles,
cœur lent (494) quand le raton s'endort, toc toc de papa sur la vitre (197 filtré aigu), loquet (1131) et moteur qui monte (1561) pour la marche arrière.
Synthèse numpy seulement pour les petites bulles des molécules CO (aucun son réel). Vastness (292) constant. Moment conçu : l'endormissement : le monde
s'étouffe (tout passe sous 450 Hz), on n'entend plus que le cœur ; « toc toc » net : tout revient d'un coup.

  python3 essais/garage/son.py sortie.wav [--jusqua 10.6]

Sources hors dépôt (licence Mixkit Sound Effects lue le 12/11) : son/garage/*.wav (essais/garage/sons.json, 15/11) ; son/pack_v2/src/mixkit/1566 ;
son/pneus/src/1621 ; son/portiere/src/1131, 1120 ; son/demarrage/src/1175 ; musique son/essence/musique/292.mp3.
Voix : voix/voix.mp3 à 0 s ; voix/envoi/voix.mp3 (à partir de 1,82 s) à 24,65 s.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 28.0
N = int(SR * DUR); T = np.arange(N) / SR
S = "/mnt/project-files/son"
D = f"{S}/garage"


def lire(f, mono=False, ss=None):
    raw = subprocess.check_output(["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss else []) + ["-i", f, "-ac", "1" if mono else "2", "-ar", str(SR), "-f", "f32le", "-"])
    x = np.frombuffer(raw, np.float32).astype(np.float64)
    return x if mono else x.reshape(-1, 2)


def bande(x, lo=None, hi=None, pente=0.3):
    n = len(x); m = 1 << (n - 1).bit_length()
    X = np.fft.rfft(x, n=m, axis=0); f = np.fft.rfftfreq(m, 1 / SR); g = np.ones_like(f)
    if lo: g *= np.clip((f - lo * (1 - pente)) / (lo * pente), 0, 1) ** 2
    if hi: g *= np.clip((hi * (1 + pente) - f) / (hi * pente), 0, 1) ** 2
    return np.fft.irfft(X * (g[:, None] if x.ndim == 2 else g), n=m, axis=0)[:n]


def ss(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def rms(x): return float(np.sqrt((x ** 2).mean())) or 1e-9
def db(v): return 10 ** (v / 20)
def courbe(pts):
    out = np.full(N, db(pts[0][1]))
    for (t0, d0), (t1, d1) in zip(pts, pts[1:]):
        out = np.where(T >= t0, db(d0) + (db(d1) - db(d0)) * ss(t0, t1, T), out)
    return out


def boucle(x, a, b, xf=0.3):
    seg = x[int(a * SR):int(b * SR)]; n = len(seg); f = int(xf * SR); r = np.linspace(0, 1, f)[:, None]
    out = np.zeros((N + n, 2)); i = 0
    while i < N:
        s = seg.copy(); s[:f] *= np.sqrt(r); s[-f:] *= np.sqrt(r[::-1]); out[i:i + n] += s; i += n - f
    return out[:N]


def poser(piste, x, at, a=0.0, b=None, gain_db=0.0, fi=0.005, fo=0.05, vitesse=1.0):
    seg = x[int(a * SR):int((b if b else len(x) / SR) * SR)].copy()
    if vitesse != 1.0:
        idx = np.arange(0, len(seg) - 1, vitesse); seg = np.stack([np.interp(idx, np.arange(len(seg)), seg[:, c]) for c in range(2)], 1)
    n = len(seg); u = np.arange(n) / SR
    seg *= (ss(0, fi, u) * (1 - ss(n / SR - fo, n / SR, u)))[:, None]
    i = int(at * SR); m = min(n, N - i); piste[i:i + m] += seg[:m] * db(gain_db)


def norm(x): return x / (np.abs(x).max() or 1)
def stereo(m): return np.stack([m, m], 1)



def bulle(f=900):
    u = np.arange(int(0.09 * SR)) / SR; ff = f * (1 + 1.5 * u / 0.09)
    return stereo(norm(np.sin(2 * np.pi * np.cumsum(ff) / SR) * ss(0, 0.004, u) * np.exp(-u * 40)))


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    jusqua = float(sys.argv[sys.argv.index("--jusqua") + 1]) if "--jusqua" in sys.argv else None
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2)); eng = np.zeros((N, 2))
    sleep = courbe([(0, -200), (15.87, -200), (18.4, 0), (19.05, 0), (19.2, -200), (28, -200)]); sleep = np.clip(sleep, 0, 1)   # 0 → 1 : étouffement
    # 1. le moteur : démarreur à 0 s, puis ralenti en boucle tout du long (plus présent dans le garage, plus loin dehors)
    st = norm(bande(lire(f"{S}/pack_v2/src/mixkit/1566_car_engine_start.wav"), 50, 6000)); poser(fx, st, 0.0, 0.0, 1.6, -2, fi=0.001, fo=0.4)
    idle = lire(f"{S}/pneus/src/1621.wav"); idle = bande(boucle(idle, 1.0, 9.0, 0.6), 35, 520); idle /= rms(idle)
    eng += idle * courbe([(0, -44), (0.9, -36), (19.7, -36), (20.2, -29), (21.6, -38), (22.2, -32), (25.5, -40), (28, -46)])[:, None]
    # 2. dehors : vent d'hiver par la porte ouverte
    w = lire(f"{S}/demarrage/src/1175.wav"); w = bande(boucle(w, 0.5, 12.5, 0.8), 80, 6000); w /= rms(w)
    amb += w * courbe([(0, -36), (7.4, -36), (8.0, -44), (19.7, -44), (21.6, -32), (28, -34)])[:, None]
    # 3. ✓? (6,33), étiquette CO (8,6), « No color » (10,61), « No smell » (11,61), ✗ porte (14,37), carton (24,55) : case cochée aiguë
    tick = norm(bande(lire(f"{S}/portiere/src/1120.wav"), 1200, None))
    for at, gdb in [(6.33, 4), (8.6, -6), (10.61, -4), (11.61, -4), (14.07, -2), (24.55, -2)]: poser(fx, tick, at, 0.0, None, gdb, fi=0.001)
    # 4. les molécules qui apparaissent : petites bulles douces, de plus en plus serrées (8,6 → 12,8)
    rng = np.random.default_rng(5)
    for k in range(18):
        at = 8.6 + k * 0.23 + 0.05 * rng.random(); poser(fx, bulle(700 + 500 * rng.random()), at, 0.0, None, -15 - 4 * rng.random())
    # 5. l'endormissement : cœur lent (494) qui monte ; le monde s'étouffe (voir 8.)
    hb = norm(lire(f"{D}/coeur_lent.wav")); poser(fx, hb, 15.6, 0.0, 3.6, -6, fi=0.4, fo=0.3)
    # 6. toc toc de papa sur la vitre (197, aigu) ; le raton sursaute
    knock = norm(bande(lire(f"{D}/toc_porte.wav"), 700, 9000)); poser(fx, knock, 18.85, 0.0, 0.9, 0, fi=0.001, fo=0.2)
    # 7. marche arrière : loquet de vitesse (1131), le moteur monte (1561), puis il roule doucement
    clk = norm(lire(f"{S}/portiere/src/1131.wav")); poser(fx, clk, 19.6, 0.0, 0.25, -6, fi=0.001)
    rev = norm(bande(lire(f"{D}/moteurs_demarrent.wav"), 40, 3000)); poser(fx, rev, 19.75, 1.2, 3.2, -10, fi=0.2, fo=0.6); poser(fx, rev, 22.2, 1.2, 3.6, -14, fi=0.3, fo=1.0)
    # 8. étouffement : moteur, vent et bruitages passent sous 450 Hz pendant que le raton s'endort
    def etouffe(x): lo = bande(x, None, 450); return x * (1 - sleep)[:, None] + lo * sleep[:, None]
    hb_only = np.zeros((N, 2)); poser(hb_only, hb, 15.6, 0.0, 3.6, -6, fi=0.4, fo=0.3)
    fx = etouffe(fx - hb_only) + hb_only; eng = etouffe(eng); amb = etouffe(amb)
    # 9. musique d'ambiance tout du long : « Vastness » (Mixkit 292), niveau constant, coupée pendant l'endormissement
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m) or 1
    amb += m * courbe([(0, -40), (0.5, -31), (15.6, -31), (16.4, -48), (19.05, -48), (19.4, -31), (27.2, -31), (28.0, -60)])[:, None]
    amb += eng
    # 10. voix telle quelle ; ambiance −9 dB sous la voix, bruitages −4 dB
    vx = lire("essais/garage/voix/voix.mp3", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ev = lire("essais/garage/voix/envoi/voix.mp3", mono=True, ss=1.82); i0 = int(24.65 * SR); vx[i0:i0 + len(ev)] += ev[:N - i0]
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("0 s démarreur", 0.0, 0.6), ("ralenti 3", 3.0, 5.0), ("✓? 6,33", 6.33, 6.6), ("bulles 9-12", 9.0, 12.0), ("cœur 16-18,5", 16.0, 18.5), ("toc 18,85", 18.85, 19.3), ("marche arr. 19,7", 19.7, 21.0), ("dehors 22-24", 22.0, 24.0)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:18s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+moteur+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    if jusqua:
        n = int(jusqua * SR); mix = mix[:n]; mix[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    mix /= np.abs(mix).max() / db(-3)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "alimiter=limit=0.6:attack=1:release=40,loudnorm=I=-14:TP=-2:LRA=9", "-ar", str(SR), sortie], check=True)
    subprocess.run(["rm", "-f", tmp])
    print(sortie)


if __name__ == "__main__":
    main()
