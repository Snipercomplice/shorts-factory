#!/usr/bin/env python3
"""Bande-son du Reel garage V2 (28,6 s). Enregistrements réels Mixkit : ralenti du moteur (1621 filtré grave, en boucle) dès 0 s, vent d'hiver (1175)
qui entre quand la porte se lève, case cochée (1120) pour ✓?, flèches, étiquettes et pastilles, cœur lent (494) quand les paupières du raton tombent,
loquet (1131) et moteur qui monte (1561) pour la marche arrière, Vastness (292). Synthèse numpy : la porte sectionnelle qui se lève à 0 s (grondement +
cliquetis de chaîne : aucun enregistrement Mixkit de porte de garage) et les petites bulles des molécules CO.
Moment conçu : « It can knock you out » : le monde s'étouffe sous 450 Hz, on n'entend que le cœur ; « So back it out » : tout revient d'un coup.

  python3 essais/garage/v2/son.py sortie.wav [--jusqua 10.6]

Sources hors dépôt (licence Mixkit lue le 12/11) : son/garage/*.wav (essais/garage/sons.json) ; son/pneus/src/1621 ; son/portiere/src/1131, 1120 ;
son/demarrage/src/1175 ; musique son/essence/musique/292.mp3. Voix : essais/garage/v2/voix/voix_serree.mp3 à 0 s (envoi compris).
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 28.6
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


def porte():                                                            # porte sectionnelle : grondement grave + cliquetis de chaîne, 1,15 s, puis butée
    n = int(1.4 * SR); u = np.arange(n) / SR; rng = np.random.default_rng(3)
    env = ss(0, 0.08, u) * (1 - ss(1.0, 1.15, u))
    rum = bande(rng.standard_normal(n), 40, 220) * env; rum = norm(rum) * 0.8
    ch = np.zeros(n)
    for k, t0 in enumerate(np.arange(0.02, 1.12, 1 / 15)):
        i = int(t0 * SR); m = int(0.025 * SR); ch[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / SR * 220) * (0.6 + 0.4 * rng.random())
    ch = norm(bande(ch, 1500, 6000)) * 0.45
    th = np.zeros(n); i = int(1.15 * SR); m = int(0.18 * SR); th[i:i + m] = np.sin(2 * np.pi * 70 * np.arange(m) / SR) * np.exp(-np.arange(m) / SR * 25)
    return stereo(norm(rum + ch + th))


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    jusqua = float(sys.argv[sys.argv.index("--jusqua") + 1]) if "--jusqua" in sys.argv else None
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2)); eng = np.zeros((N, 2))
    sleep = courbe([(0, -200), (16.42, -200), (17.9, 0), (18.6, 0), (18.72, -200), (28.6, -200)]); sleep = np.clip(sleep, 0, 1)   # 0 → 1 : étouffement
    # 0. la porte qui se lève à 0 s
    poser(fx, porte(), 0.08, 0.0, None, -9, fi=0.01, fo=0.1)
    # 1. le moteur tourne déjà : ralenti en boucle tout du long
    idle = lire(f"{S}/pneus/src/1621.wav"); idle = bande(boucle(idle, 1.0, 9.0, 0.6), 35, 520); idle /= rms(idle)
    eng += idle * courbe([(0, -33), (2.5, -36), (19.0, -36), (19.4, -29), (20.7, -38), (21.5, -32), (25.5, -40), (28.6, -46)])[:, None]
    # 2. dehors : le vent d'hiver entre quand la porte se lève
    w = lire(f"{S}/demarrage/src/1175.wav"); w = bande(boucle(w, 0.5, 12.5, 0.8), 80, 6000); w /= rms(w)
    amb += w * courbe([(0, -52), (0.3, -50), (1.3, -34), (6.0, -38), (7.0, -46), (8.5, -42), (19.0, -44), (20.7, -32), (28.6, -34)])[:, None]
    # 3. cases cochées : ✓? 3,48 · flèches 4,31 · maison 6,31 · CO 8,37 · No color 9,6 · no smell 10,57 · mur mitoyen 13,8 · ✗ porte 15,2 · ① 18,8 · carton 24,75
    tick = norm(bande(lire(f"{S}/portiere/src/1120.wav"), 1200, None))
    for at, gdb in [(3.48, 4), (4.31, -4), (6.31, -6), (8.37, -4), (9.6, -4), (10.57, -4), (13.8, -3), (15.2, -2), (18.8, -2), (24.75, -2)]: poser(fx, tick, at, 0.0, None, gdb, fi=0.001)
    # 4. les molécules qui apparaissent : petites bulles douces (8,4 → 12,5)
    rng = np.random.default_rng(5)
    for k in range(18):
        at = 8.4 + k * 0.23 + 0.05 * rng.random(); poser(fx, bulle(700 + 500 * rng.random()), at, 0.0, None, -15 - 4 * rng.random())
    # 5. paupières qui tombent : cœur lent (494)
    hb = norm(lire(f"{D}/coeur_lent.wav")); poser(fx, hb, 16.2, 0.0, 2.5, -6, fi=0.4, fo=0.15)
    # 7. marche arrière : loquet de vitesse (1131), le moteur monte (1561), puis il roule doucement
    clk = norm(lire(f"{S}/portiere/src/1131.wav")); poser(fx, clk, 18.95, 0.0, 0.25, -6, fi=0.001)
    rev = norm(bande(lire(f"{D}/moteurs_demarrent.wav"), 40, 3000)); poser(fx, rev, 19.1, 1.2, 3.2, -10, fi=0.2, fo=0.6); poser(fx, rev, 21.5, 1.2, 3.6, -14, fi=0.3, fo=1.0)
    # 8. étouffement
    def etouffe(x): lo = bande(x, None, 450); return x * (1 - sleep)[:, None] + lo * sleep[:, None]
    hb_only = np.zeros((N, 2)); poser(hb_only, hb, 16.2, 0.0, 2.5, -6, fi=0.4, fo=0.15)
    fx = etouffe(fx - hb_only) + hb_only; eng = etouffe(eng); amb = etouffe(amb)
    # 9. Vastness (292), coupée pendant l'étouffement
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m) or 1
    amb += m * courbe([(0, -44), (1.2, -31), (16.2, -31), (16.9, -48), (18.65, -48), (18.9, -31), (27.8, -31), (28.6, -60)])[:, None]
    amb += eng
    # 10. voix telle quelle ; ambiance −9 dB sous la voix, bruitages −4 dB
    vx = lire("essais/garage/v2/voix/voix_serree.mp3", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("0 s porte", 0.0, 1.3), ("✓? 3,48", 3.48, 3.8), ("bulles 9-12", 9.0, 12.0), ("cœur 16,4-18,5", 16.4, 18.5), ("marche arr. 19", 19.0, 20.5), ("dehors 21-24", 21.0, 24.0)]:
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
