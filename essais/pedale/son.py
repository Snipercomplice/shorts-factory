#!/usr/bin/env python3
"""Bande-son du Reel « la pédale coincée » (accélérateur bloqué → point mort, 29,8 s). Enregistrements réels Mixkit seulement :
moteur (1553, bourdonnement de moteur enregistré, rééchantillonné pour les régimes ; 2723 en dessous pour le rupteur au point mort),
roulement (pneus/1621) et vent (2705), bouton (retro/2585), carillon de témoins (pack_v2 1107), pédale de frein (essence/1131),
levier D → N (essence/2858), feux de détresse (retro/2585) ; « Vastness » (Mixkit 292) tout du long, niveau constant.
Hook audio : moteur qui tire à 0,00 s (fiche rétention, PREPRODUCTION.md §3).

  python3 essais/pedale/son.py sortie.wav

Sources hors dépôt (licence Mixkit lue le 12/11) : son/pedale/src/1553, 2705, 2723 (téléchargés 15/11) ; son/pneus/src/1621 ; son/retro/src/2585 ;
son/essence/src/1131, 2858 ; son/pack_v2/src/mixkit/1107 ; son/essence/musique/292.mp3.
Voix : voix/voix.mp3 à 0 s ; voix/envoi/voix.mp3 (2e phrase, à partir de 1,85 s) avec « Now » à 26,10 s.
Repères (= film.html) : tap 7,0 · maintien 9,25 · moteur coupé (imaginé) 10,55-13,9 · coups de frein 14,2/14,8/15,5/16,2/16,9 · N 20,75 ·
vitesse qui tombe 21-28,7 · feux de détresse dès 26,4.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 29.8
N = int(SR * DUR); T = np.arange(N) / SR
S = "/mnt/project-files/son"
P = f"{S}/pedale/src"
def lire(f, mono=False):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-ac", "1" if mono else "2", "-ar", str(SR), "-f", "f32le", "-"])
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
def courbe(pts):   # [(t, dB)] → gain linéaire, transitions douces
    out = np.full(N, db(pts[0][1]))
    for (t0, d0), (t1, d1) in zip(pts, pts[1:]):
        out = np.where(T >= t0, db(d0) + (db(d1) - db(d0)) * ss(t0, t1, T), out)
    return out


def boucle(x, a, b, xf=0.3):          # répète x[a:b] (s) sur toute la durée, fondus enchaînés de xf s
    seg = x[int(a * SR):int(b * SR)]; n = len(seg); f = int(xf * SR); r = np.linspace(0, 1, f)[:, None]
    out = np.zeros((N + n, 2)); i = 0
    while i < N:
        s = seg.copy(); s[:f] *= np.sqrt(r); s[-f:] *= np.sqrt(r[::-1]); out[i:i + n] += s; i += n - f
    return out[:N]


def poser(piste, x, at, a=0.0, b=None, gain_db=0.0, fi=0.005, fo=0.05):
    seg = x[int(a * SR):int((b if b else len(x) / SR) * SR)].copy(); n = len(seg); u = np.arange(n) / SR
    seg *= (ss(0, fi, u) * (1 - ss(n / SR - fo, n / SR, u)))[:, None]
    i = int(at * SR); m = min(n, N - i); piste[i:i + m] += seg[:m] * db(gain_db)


def regime(x, f):                     # rééchantillonne un enregistrement selon un rapport de vitesse f(t) (≈ régime moteur), sur N échantillons
    pos = np.cumsum(f) ; pos = pos - pos[0]
    pos = np.mod(pos, len(x) - 2)
    i = pos.astype(int); fr = (pos - i)[:, None]
    return x[i] * (1 - fr) + x[i + 1] * fr


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    imag = (T >= 10.55) & (T < 13.9)
    # 1. moteur : régime ≈ 4,6 k en D (pédale au fond), coupé dans la conséquence imaginée, rupteur au point mort
    rpm = np.interp(T, [0, 2.4, 20.85, 21.2, 29.8], [4.4, 4.8, 4.8, 6.7, 6.7])
    rpm = np.where(imag, 4.6 * np.clip(1 - (T - 10.55) / 0.4, 0, 1), rpm)
    lim = (T > 21.0) * 0.22 * np.abs(np.sin(T * 23)); rpm = rpm - lim
    e = lire(f"{P}/1553.wav"); e = e[int(2 * SR):int(30 * SR)]; e /= rms(e)
    eng = regime(e, rpm / 4.0); eng = bande(eng, 50, 7000)
    lev = np.where(imag, -80.0, 0.0) + np.interp(T, [0, 0.05, 20.75, 21.1, 29.8], [-12, -24, -24, -21, -22])
    lev = np.where(imag & (T < 10.95), -24 - 30 * (T - 10.55) / 0.4, lev)
    amb += eng * (10 ** (lev / 20))[:, None]
    sc = lire(f"{P}/2723.wav"); sc = bande(sc, 80, 3200); sc /= rms(sc)                       # rupteur, étouffé par l'habitacle
    poser(amb, sc, 20.8, 2.0, 8.0, -31, fi=0.15, fo=0.6)
    # 2. roulement + vent, selon la vitesse
    mph = np.interp(T, [0, 2.4, 9, 14, 17.5, 20.9, 23.6, 25.9, 27.6, 28.7, 29.8], [62, 78, 81, 80, 81, 81, 70, 45, 16, 0, 0])
    r = lire(f"{S}/pneus/src/1621.wav"); r = bande(boucle(r, 0.5, min(8.0, len(r) / SR - 0.5), 0.5), 60, 6000); r /= rms(r)
    w = lire(f"{P}/2705.wav"); w = bande(boucle(w, 0.3, 4.6, 0.6), 100, 8000); w /= rms(w)
    k = np.clip(mph / 80, 0, 1)[:, None]
    amb += r * k * db(-27) + w * k ** 1.5 * db(-31)
    # 3. bouton : tap (rien), puis appui maintenu ; carillon des témoins quand le moteur meurt
    bt = lire(f"{S}/retro/src/2585.wav"); bt /= np.abs(bt).max()
    poser(fx, bt, 6.98, 0, 0.3, -8, fi=0.001, fo=0.08); poser(fx, bt, 9.23, 0, 0.3, -10, fi=0.001, fo=0.08)
    ch = lire(f"{S}/pack_v2/src/mixkit/1107_ui_page_chime.wav"); ch /= np.abs(ch).max(); poser(fx, ch, 10.56, 0, 1.2, -11, fi=0.002, fo=0.3)
    # 4. pédale de frein pompée
    pk = lire(f"{S}/essence/src/1131.wav"); pk /= np.abs(pk).max()
    for at in [14.2, 14.8, 15.5, 16.2, 16.9]: poser(fx, pk, at - 0.05, 0, 0.25, -7, fi=0.001, fo=0.08)
    # 5. levier D → N : verrou métallique réel
    lk = lire(f"{S}/essence/src/2858.wav"); lk /= np.abs(lk).max(); poser(fx, lk, T_N - 0.03, 0, None, -5, fi=0.001, fo=0.12)
    # 6. feux de détresse
    for i in range(9): poser(fx, bt, 26.4 + i * 0.385, 0, 0.12, -11, fi=0.001, fo=0.04)
    # 7. musique d'ambiance tout du long : « Vastness » (Mixkit 292), niveau constant
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m) or 1
    amb += m * courbe([(0, -40), (0.5, -31), (29.0, -31), (29.8, -60)])[:, None]
    # 8. voix telle quelle ; ambiance −9 dB sous la voix, bruitages −4 dB
    vx = lire("essais/pedale/voix/voix.mp3", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ev = lire("essais/pedale/voix/envoi/voix.mp3", mono=True)[int(1.85 * SR):]; i0 = int((26.10 - 0.07) * SR); vx[i0:i0 + len(ev)] += ev[:N - i0]
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("0 s moteur", 0.0, 0.3), ("tap", 6.98, 7.2), ("moteur coupé", 11.0, 13.8), ("freins", 14.1, 17.0), ("N + rupteur", 20.7, 22.2), ("détresse", 26.4, 29.4)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:20s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    mix /= np.abs(mix).max() / db(-3)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "alimiter=limit=0.6:attack=1:release=40,loudnorm=I=-14:TP=-2:LRA=9", "-ar", str(SR), sortie], check=True)
    subprocess.run(["rm", "-f", tmp])
    print(sortie)


T_N = 20.75
if __name__ == "__main__":
    main()
