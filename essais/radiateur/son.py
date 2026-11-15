#!/usr/bin/env python3
"""Bande-son du Reel « le bouchon du radiateur » (30,9 s). Enregistrements réels Mixkit seulement :
vapeur = bouilloire qui bout (1817) filtrée vers le sifflement, ébullition éclair = bulles profondes (1321) + bouilloire pleine, jet = éclaboussure (1311),
ralenti moteur (pack_v2 1535), route au crépuscule (pneus/1554, passage 1538), feux de détresse et bouchon (retro/2585, radiateur/2857) ;
« Vastness » (Mixkit 292) tout du long, niveau constant. Hook audio : sifflement de vapeur + ralenti à 0,00 s.

  python3 essais/radiateur/son.py sortie.wav

Sources hors dépôt (licence Mixkit lue le 12/11) : son/radiateur/src/1817, 1321, 1311, 1538, 2857 (téléchargés 15/11) ; son/pneus/src/1554 ;
son/pack_v2/src/mixkit/1535 ; son/retro/src/2585 ; son/essence/musique/292.mp3.
Voix : voix/voix.mp3 à 0 s ; voix/envoi/voix.mp3 (2e phrase, à partir de 2,25 s) avec « Now » à 27,40 s.
Repères (= film.html) : patte sur le bouchon 4,8 · rayons X 7,4 · ressort 11,9 · quart de tour 15,85 · pression qui tombe 16,9 · ébullition 17,85 ·
jet 18,95 · visage 20,0-21,0 · papa 21,9 · « hands off » 22,95 · attente 24,1-25,4 (le sifflement s'éteint) · vase 25,7 · carton 27,3.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 30.9
N = int(SR * DUR); T = np.arange(N) / SR
S = "/mnt/project-files/son"
R = f"{S}/radiateur/src"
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


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    # 1. vapeur : sifflement continu (bouilloire filtrée au-dessus de 2 kHz), plus fort au jet, qui s'éteint pendant l'attente
    k = lire(f"{R}/1817.wav"); hs = bande(boucle(k, 25.0, 55.0, 0.8), 2000, 12000); hs /= rms(hs)
    amb += hs * courbe([(0, -20), (0.4, -24), (7.4, -26), (17.8, -26), (18.95, -12), (20.0, -14), (21.0, -18), (24.1, -20), (25.4, -55), (30.9, -60)])[:, None]
    # 2. ralenti moteur (le moteur tourne, conseil Nissan) et route au crépuscule
    idl = lire(f"{S}/pack_v2/src/mixkit/1535_car_ignition.wav"); idl = bande(boucle(idl, 5.0, 10.0, 0.4), 40, 5000); idl /= rms(idl)
    amb += idl * courbe([(0, -30), (30.0, -30), (30.9, -60)])[:, None]
    rd = lire(f"{S}/pneus/src/1554.wav"); rd = bande(boucle(rd, 0.5, min(20.0, len(rd) / SR - 0.5), 0.8), 60, 8000); rd /= rms(rd)
    amb += rd * db(-33)
    by = lire(f"{R}/1538.wav"); by /= np.abs(by).max(); poser(amb, by, 2.6, 0, None, -24, fi=0.2, fo=0.6); poser(amb, by, 24.6, 0, None, -26, fi=0.2, fo=0.6)
    # 3. bouchon : contact, quart de tour (cliquet métallique), soulèvement
    lk = lire(f"{R}/2857.wav"); lk /= np.abs(lk).max()
    poser(fx, lk, 4.78, 0, None, -16, fi=0.001, fo=0.1); poser(fx, lk, 15.85, 0, None, -8, fi=0.001, fo=0.1); poser(fx, lk, 16.4, 0, None, -12, fi=0.001, fo=0.1)
    # 4. ébullition éclair puis jet
    bb = lire(f"{R}/1321.wav"); bb = bande(bb, 60, 9000); bb /= rms(bb); poser(fx, bb, 17.85, 0.2, 2.4, -22, fi=0.3, fo=0.3)
    kb = bande(k, 100, 9000); kb /= rms(kb); poser(fx, kb, 17.95, 30.0, 31.9, -25, fi=0.4, fo=0.2)
    sp = lire(f"{R}/1311.wav"); sp /= np.abs(sp).max(); poser(fx, sp, 18.95, 0, None, -9, fi=0.002, fo=0.4)
    # 5. feux de détresse (1,3 Hz) : tic discret tout du long
    bt = lire(f"{S}/retro/src/2585.wav"); bt /= np.abs(bt).max()
    i = 0
    while i / 1.3 < DUR - 0.3:
        if not (19.9 < i / 1.3 < 21.05): poser(fx, bt, i / 1.3, 0, 0.12, -24, fi=0.001, fo=0.04)
        i += 1
    # 6. musique d'ambiance : « Vastness » (Mixkit 292), niveau constant
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m) or 1
    amb += m * courbe([(0, -40), (0.5, -31), (30.1, -31), (30.9, -60)])[:, None]
    # 7. voix telle quelle ; ambiance −9 dB sous la voix, bruitages −4 dB
    vx = lire("essais/radiateur/voix/voix.mp3", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ev = lire("essais/radiateur/voix/envoi/voix.mp3", mono=True)[int(2.25 * SR):]; i0 = int((27.40 - 0.09) * SR); vx[i0:i0 + len(ev)] += ev[:N - i0]
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("0 s vapeur", 0.0, 0.4), ("quart de tour", 15.85, 16.1), ("ébullition", 17.9, 18.9), ("jet", 18.95, 19.6), ("attente", 24.1, 25.4), ("fin", 27.3, 30.5)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:20s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    mix /= np.abs(mix).max() / db(-3)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "alimiter=limit=0.6:attack=1:release=40,loudnorm=I=-14:TP=-2:LRA=9", "-ar", str(SR), sortie], check=True)
    subprocess.run(["rm", "-f", tmp])
    print(sortie)


if __name__ == "__main__":
    main()
