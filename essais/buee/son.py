#!/usr/bin/env python3
"""Bande-son du Reel « pare-brise embué » (24,6 s). Que des enregistrements réels Mixkit, aucun bruitage de dessin animé :
moteur au ralenti un matin froid (dehors, puis étouffé dans l'habitacle), clics des boutons RECIRC et A/C, le ventilateur
de la clim qui démarre à l'appui sur A/C (Mixkit 1833, déjà retenu pour le Reel clim), et « Possible Dreams » (Mixkit 599,
musique douce sous la voix, consigne de h du 14/11 01:03), coupée sur le dernier plan (h 01:35) : la fin = ventilateur et moteur.

  python3 essais/buee/son.py sortie.wav [--voix voix_cale.wav]
  ffmpeg -i image.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest film.mp4

Sources (hors dépôt, licence Mixkit Sound Effects / Stock Music Free lue le 12/11) : pneus/src/1621.wav (moteur),
retro/src/2585.wav (clic), clim/src/1833.wav (ventilateur), pack_v2/src/mixkit/166 et 175 (balayages), jasmin/musique/599.mp3.
Repères (temps film, = SS et SUBS de film.html) : P1 0-4,0 de face, dehors ; P2 4,0-9,2 habitacle, RECIRC à 5,32, A/C à 7,12,
molette 7,9-8,4 ; P3 9,2-19,4 coupe ; P4 19,4-24,6 de face, la vitre se dégage, carton à 20,0.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 28.0
N = int(SR * DUR); T = np.arange(N) / SR
S = "/mnt/project-files/son"
PN = f"{S}/pneus/src"
PV = f"{S}/pack_v2/src/mixkit"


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
    args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and not sys.argv[i - 1].startswith("--")]
    sortie = args[0] if args else "son.wav"
    voixf = sys.argv[sys.argv.index("--voix") + 1] if "--voix" in sys.argv else "voix_cale.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))

    # 1. moteur au ralenti (Mixkit 1621, grave) : dehors en P1 et P4, étouffé dans l'habitacle (P2), très bas sous la coupe
    rd = lire(f"{PN}/1621.wav"); rdl = boucle(rd, 0.4, 9.0, 0.5)
    dedans = bande(rdl, 40, 380); dedans /= rms(dedans)
    dehors = bande(rdl, 50, 1800); dehors /= rms(dehors)
    amb += dehors * courbe([(0, -30), (3.95, -30), (4.05, -80), (19.35, -80), (19.45, -27), (28.0, -30)])[:, None]
    amb += dedans * courbe([(0, -80), (3.95, -80), (4.05, -27), (9.15, -27), (9.25, -38), (19.35, -38), (19.45, -80)])[:, None]

    # 2. le ventilateur de la clim (Mixkit 1833) : démarre à l'appui sur A/C, monte quand la molette passe au chaud,
    #    reste en dessous pendant la coupe, s'entend encore dehors, plus bas, quand la vitre se dégage
    fan = lire(f"{S}/clim/src/1833.wav"); fan = bande(boucle(fan, 1.0, 19.0, 0.8), 80, 7000); fan /= rms(fan)
    amb += fan * courbe([(0, -80), (7.10, -80), (7.6, -26), (8.0, -26), (8.5, -24), (9.15, -24), (9.3, -31), (19.3, -31), (19.5, -22), (22.5, -23), (26.5, -26), (28.0, -34)])[:, None]

    # 3. les boutons : clic net de RECIRC et de A/C, un cran plus doux pour la molette
    ck = lire(f"{S}/retro/src/2585.wav"); ck /= np.abs(ck).max()
    poser(fx, ck, 5.32, 0.0, 0.25, -3, fi=0.001, fo=0.08)
    poser(fx, ck, 7.12, 0.0, 0.25, -3, fi=0.001, fo=0.08)
    for t0 in (7.95, 8.12, 8.30): poser(fx, ck, t0, 0.0, 0.2, -14, fi=0.001, fo=0.06)

    # 4. musique tout du long (« a little song all along ») : « Possible Dreams », basse sous la voix ;
    #    la phrase qui s'ouvre (22,4 s de la source) tombe sur le carton (20,0 s du film)
    mu = lire(f"{S}/jasmin/musique/599.mp3"); off = int((22.4 - 20.0) * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m[int(20.0 * SR):]) or 1
    amb += m * courbe([(0, -40), (0.6, -30), (9.1, -30), (9.3, -28), (18.6, -28), (19.4, -80), (28.0, -80)])[:, None]   # h 14/11 01:35 : « la musique à la fin retire, il faut des bons sons »

    # 5. FX doux (« a little more pure FX (soft) ») : balayage discret aux deux coupes de la coupe (175), souffle léger quand
    #    la buée se retire du pare-brise (166)
    tr = lire(PV + "/175_trans_short_sweep.wav"); tr = bande(tr, 200, 8000); tr /= np.abs(tr).max()
    poser(fx, tr, 9.2 - 0.18, 0.0, None, -22, fi=0.02, fo=0.2)
    poser(fx, tr, 19.4 - 0.18, 0.0, None, -24, fi=0.02, fo=0.2)
    sw = lire(PV + "/166_trans_small_sweep.wav"); sw = bande(sw, 300, 6000); sw /= np.abs(sw).max()
    poser(fx, sw, 19.6, 0.0, None, -20, fi=0.05, fo=0.3)

    # 6. voix posée ; ambiance et musique baissent de 9 dB pendant qu'elle parle, les clics de 4 dB
    vx = lire(voixf, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm

    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("P1 dehors", 0.0, 4.0), ("P2 habitacle", 4.0, 9.2), ("P2 clic", 5.3, 5.45), ("P2 ventilo", 8.5, 9.2), ("P3 coupe", 9.2, 19.4), ("P4 dehors", 19.4, 24.6), ("P4 carton", 20.3, 23.2)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:13s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")

    mix /= np.abs(mix).max() / db(-3)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "alimiter=limit=0.6:attack=1:release=40,loudnorm=I=-14:TP=-2:LRA=9", "-ar", str(SR), sortie], check=True)
    subprocess.run(["rm", "-f", tmp])
    print(sortie)


if __name__ == "__main__":
    main()
