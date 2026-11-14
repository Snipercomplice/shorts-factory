#!/usr/bin/env python3
"""Bande-son du Reel « languette du rétroviseur », version voix (23,3 s). Que des enregistrements réels Mixkit, aucun bruitage
de dessin animé : grillons d'une nuit d'été et roulement dehors (plans de face), roulement étouffé dans l'habitacle, le clic
d'un interrupteur pour la languette, et « Possible Dreams » (Mixkit n° 599, déjà retenue par h) qui s'ouvre sur le carton.
Ambiance et musique baissent de 9 dB sous la voix ; le clic de 4 dB.

  python3 essais/retro/son.py sortie.wav [--voix voix_cale.wav]
  ffmpeg -i image.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest film.mp4

Sources (hors dépôt, licence Mixkit Sound Effects / Stock Music Free lue le 12/11, MANIFEST dans /mnt/project-files/son/retro/) :
pneus/src/1621.wav (roulement, « Truck driving steady »), jasmin/src/1787.wav (« Summer night crickets »),
retro/src/2585.wav (« On or off light switch tap »), pack_v2/src/mixkit/1538 (« Fast car drive by »), 166 et 175
(balayages), jasmin/musique/599.mp3 (tout du long depuis le 14/11 01:03).
Repères (temps film, = VS et SUBS de film.html) : P1 0-3,7 de face, dehors ; P2 3,7-8,5 habitacle, la patte bascule la
languette à 5,82 ; P3 8,5-18,3 coupe (schéma), la languette bascule à 13,8 ; P4 18,3-23,3 de face, carton à 19,3.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 23.3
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

    # 1. grillons (nuit d'été) : dehors seulement, plans de face P1 et P4 ; un souffle dans la coupe
    cr = lire(f"{S}/jasmin/src/1787.wav"); cr = bande(boucle(cr, 0.5, min(20.0, len(cr) / SR - 0.5), 0.8), 300, 12000); cr /= rms(cr)
    amb += cr * courbe([(0, -25), (3.65, -25), (3.75, -80), (18.25, -80), (18.35, -31), (23.3, -36)])[:, None]

    # 2. roulement (Mixkit 1621) : plein dehors (P1, P4), étouffé dans l'habitacle (P2), très bas sous la coupe (P3)
    rd = lire(f"{PN}/1621.wav"); rdl = boucle(rd, 0.4, 9.0, 0.5)
    dedans = bande(rdl, 40, 420); dedans /= rms(dedans)
    dehors = bande(rdl, 60, 5000); dehors /= rms(dehors)
    amb += dehors * courbe([(0, -27), (3.0, -22), (3.65, -22), (3.75, -80), (18.25, -80), (18.35, -32), (23.3, -38)])[:, None]
    amb += dedans * courbe([(0, -80), (3.65, -80), (3.75, -25), (8.45, -25), (8.55, -34), (18.25, -34), (18.35, -80)])[:, None]

    # 3. la languette : un clic d'interrupteur, net dans l'habitacle (P2), plus doux sur le schéma (P3)
    ck = lire(f"{S}/retro/src/2585.wav"); ck /= np.abs(ck).max()
    poser(fx, ck, 5.82, 0.0, 0.25, -3, fi=0.001, fo=0.08)
    poser(fx, ck, 13.80, 0.0, 0.25, -7, fi=0.001, fo=0.08)

    # 4. musique tout du long (h 14/11 01:03 : « a little song all along ») : « Possible Dreams », basse sous la voix,
    #    la phrase qui s'ouvre (22,4 s de la source) tombe toujours sur le carton (19,3 s du film)
    mu = lire(f"{S}/jasmin/musique/599.mp3"); off = int((22.4 - 19.3) * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m[int(19.3 * SR):]) or 1
    amb += m * courbe([(0, -40), (0.6, -30), (8.4, -30), (8.6, -28), (18.3, -28), (19.1, -26), (19.6, -19), (22.4, -19), (23.3, -45)])[:, None]

    # 4 bis. bruitages ajoutés (h : « a little more FX ») : la voiture qui suit monte derrière (P1, Mixkit 1538 filtré),
    #    un souffle léger quand l'image vive quitte le miroir (P2, 166), un balayage discret aux deux coupes de la coupe (175)
    dv = PV + "/1538_car_fast_drive_by.wav"; dr = bande(lire(dv), 50, 2500); dr /= rms(dr[int(1.4 * SR):int(2.0 * SR)])
    poser(fx, dr, 0.0, 0.85, 2.10, -29, fi=0.5, fo=0.4)                     # elle approche, pic vers 1 s (l'éblouissement)
    poser(fx, dr, 1.25, 2.10, 3.70, -34, fi=0.05, fo=1.2)                   # elle reste collée derrière, le bruit s'efface
    sw = lire(PV + "/166_trans_small_sweep.wav"); sw = bande(sw, 300, 6000); sw /= np.abs(sw).max()
    poser(fx, sw, 5.92, 0.0, None, -23, fi=0.02, fo=0.2)
    tr = lire(PV + "/175_trans_short_sweep.wav"); tr = bande(tr, 200, 8000); tr /= np.abs(tr).max()
    poser(fx, tr, 8.5 - 0.18, 0.0, None, -22, fi=0.02, fo=0.2)
    poser(fx, tr, 18.3 - 0.18, 0.0, None, -24, fi=0.02, fo=0.2)

    # 5. voix posée ; ambiance et musique baissent de 9 dB pendant qu'elle parle, le clic de 4 dB
    vx = lire(voixf, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm

    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("P1 dehors", 0.0, 3.7), ("P1 voiture", 0.6, 1.6), ("P2 habitacle", 3.7, 8.5), ("P2 clic", 5.8, 5.95), ("P3 coupe", 8.5, 18.3), ("P3 clic", 13.78, 13.93), ("P4 dehors", 18.3, 23.3), ("P4 carton", 19.6, 22.4)]:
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
