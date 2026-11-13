#!/usr/bin/env python3
"""Bande-son du Reel pression des pneus, version voix (24,2 s). Que des enregistrements réels Mixkit, aucun bruitage de
dessin animé : l'air de la borne, la rue derrière la station, le roulement de la route, des chocs de caisse sourds,
le loquet de la portière, et « Possible Dreams » (Mixkit n° 599, déjà retenue par h) très bas, qui s'ouvre sur la fin douce.
Ambiance et musique baissent de 9 dB sous la voix ; les chocs et l'air seulement de 4 dB.

  python3 essais/pneus/son.py sortie.wav [--voix voix_cale.wav]
  ffmpeg -i image.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest film.mp4

Sources (hors dépôt, licence Mixkit Sound Effects / Stock Music Free lue, MANIFEST dans /mnt/project-files/son/pneus/) :
pneus/src/2709.wav (air comprimé, « Hydraulic bus door »), 369.wav (rue, circulation légère), 1621.wav (roulement
régulier, « Truck driving steady »), 1564.wav (portière claquée, filtrée grave = choc de caisse), 2754.wav (cliquetis
métallique lourd), 1539.wav (loquet de portière) ; jasmin/musique/599.mp3.
Repères (temps film, = VS et SUBS de film.html) : P1 0-3,4 station, gonflage 0,3-2,6 ; P2 3,4-7,0 dans la voiture,
chocs 4,06 / 5,02 / 5,86 / 6,52 ; P3 7,0-10,6 roue dehors, saut 9,70, retombée ≈ 10,1 ; P4 10,6-14,2 portière
(loquet 10,62) ; P5 14,2-17,2 station, dégonflage 14,5-16,6 ; P6 17,2-18,8 roue, le pneu avale le trou à 17,85 ;
P7 18,8-24,2 route douce, la musique s'ouvre avec le carton (20,9).
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 24.2
N = int(SR * DUR); T = np.arange(N) / SR
S = "/mnt/project-files/son"
SRC = f"{S}/pneus/src"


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

    # 1. station : la rue derrière (circulation légère), P1 et P5 ; très bas dans l'encadrement de portière (P4)
    st = lire(f"{SRC}/369.wav"); st = bande(boucle(st, 0.6, 22.5, 0.8), 90, 6000); st /= rms(st)
    amb += st * courbe([(0, -27), (3.35, -27), (3.45, -80), (10.55, -80), (10.65, -38), (14.1, -38), (14.25, -27), (17.15, -27), (17.25, -80), (24.2, -80)])[:, None]

    # 2. roulement (Mixkit 1621, régulier) : étouffé dans l'habitacle (P2, P7), plein dehors près de la roue (P3, P6)
    rd = lire(f"{SRC}/1621.wav"); rdl = boucle(rd, 0.4, 9.0, 0.5)
    dedans = bande(rdl, 40, 420); dedans /= rms(dedans)
    dehors = bande(rdl, 60, 5000); dehors /= rms(dehors)
    amb += dedans * courbe([(0, -80), (3.35, -80), (3.45, -24), (6.95, -24), (7.05, -80), (18.75, -80), (18.85, -27), (22.5, -29), (24.2, -34)])[:, None]
    amb += dehors * courbe([(0, -80), (6.95, -80), (7.05, -22), (10.55, -22), (10.65, -80), (17.15, -80), (17.25, -24), (18.75, -24), (18.85, -80)])[:, None]

    # 3. air comprimé (Mixkit 2709) : gonflage 0,3-2,6 en deux appuis ; dégonflage par la valve 14,5-16,6, plus aigu
    air = lire(f"{SRC}/2709.wav"); air /= rms(air[int(0.2 * SR):int(1.5 * SR)])
    gonfle = bande(air, 250, 7000)
    poser(fx, gonfle, 0.30, 0.10, 1.62, -17, fi=0.03, fo=0.10)
    poser(fx, gonfle, 1.50, 0.25, 1.62, -17, fi=0.04, fo=0.25)
    poser(fx, gonfle, 2.45, 1.30, 1.70, -19, fi=0.02, fo=0.15)        # fin du second appui, il lâche à 2,6
    sort = bande(air, 1200, 11000)
    poser(fx, sort, 14.50, 0.10, 1.62, -18, fi=0.08, fo=0.10)
    poser(fx, sort, 15.45, 0.20, 1.40, -20, fi=0.10, fo=0.60)         # la pression baisse : le sifflement s'éteint vers 16,6

    # 4. chocs de caisse : portière claquée (1564) filtrée grave = coup sourd de suspension ; 2754 = cliquetis métallique
    th = lire(f"{SRC}/1564.wav"); th = bande(th, 35, 380); th /= np.abs(th).max()
    for t0, g in [(4.06, -12), (5.02, -11), (5.86, -12), (6.52, -11)]:      # P2 : chaque fissure, vue de l'habitacle
        poser(fx, th, t0 - 0.10, 0.05, None, g, fo=0.15)
    poser(fx, th, 9.70 - 0.10, 0.05, None, -6, fo=0.2)                        # P3 : la roue dure saute sur le trou
    cl = lire(f"{SRC}/2754.wav"); cl = bande(cl, 300, 4500); cl /= np.abs(cl).max()
    poser(fx, cl, 9.72, 0.78, 1.25, -18, fo=0.2)                              # la suspension cogne en butée
    poser(fx, th, 10.12 - 0.10, 0.05, None, -11, fo=0.2)                      # retombée
    tsoft = bande(lire(f"{SRC}/1564.wav"), 30, 160); tsoft /= np.abs(tsoft).max()
    poser(fx, tsoft, 17.85 - 0.10, 0.05, None, -20, fi=0.03, fo=0.2)          # P6 : le pneu avale le trou (à peine)

    # 5. P4 : la portière qui s'ouvre (loquet de 1539, la poignée vers 0,5 s de la source)
    lo = lire(f"{SRC}/1539.wav"); lo /= np.abs(lo[int(0.3 * SR):int(1.4 * SR)]).max()
    poser(fx, lo, 10.62 - 0.17, 0.33, 1.40, -14, fi=0.01, fo=0.3)

    # 6. musique : « Possible Dreams », la phrase qui s'ouvre (22,4 s de la source) tombe sur le carton (20,9 s du film)
    mu = lire(f"{S}/jasmin/musique/599.mp3"); d0 = 14.2; off = int((22.4 - (20.9 - d0)) * SR)
    m = np.zeros((N, 2)); seg = mu[off:off + N - int(d0 * SR)]; m[int(d0 * SR):int(d0 * SR) + len(seg)] = seg; m /= rms(m[int(20.9 * SR):]) or 1
    mus = m * courbe([(0, -80), (d0, -80), (15.5, -38), (18.6, -36), (20.6, -33), (21.2, -25), (23.4, -25), (24.2, -50)])[:, None]
    amb += mus

    # 7. voix posée ; ambiance et musique baissent de 9 dB pendant qu'elle parle, les bruitages de 4 dB
    vx = lire(voixf, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm

    # mesure plan par plan (dB RMS par rapport à la voix quand elle parle)
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("P1 gonflage", 0.3, 2.6), ("P2 habitacle", 3.4, 7.0), ("P3 saut", 9.6, 10.4), ("P4 portière", 10.6, 14.2),
                        ("P5 dégonflage", 14.5, 16.6), ("P6 avale", 17.2, 18.8), ("P7 route douce", 18.8, 24.2), ("P7 carton", 21.2, 23.4)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:15s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")

    mix /= np.abs(mix).max() / db(-3)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", str(SR), sortie], check=True)
    subprocess.run(["rm", "-f", tmp])
    print(sortie)


if __name__ == "__main__":
    main()
