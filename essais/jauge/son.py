#!/usr/bin/env python3
"""Bande-son du Reel « la flèche de la jauge » (28,6 s). Que des enregistrements réels Mixkit, aucun bruitage de dessin animé :
ambiance de station la nuit (voitures au loin), moteur qui arrive et repart, portière, pistolet décroché et raccroché, le tuyau
qui se tend (choc sourd), clic sur la flèche, balayages doux aux changements de plan, trappe, pistolet enclenché, essence qui coule.
Musique d'ambiance continue (h 14/11 15:12 : « une musique d'ambiance, pas un truc d'ascenseur ») : Mixkit 292 « Vastness »
(le moins de notes attaquées et le timbre le plus grave des cinq morceaux téléchargés, mesuré), basse sous la voix, sans envolée finale.

  python3 essais/jauge/son.py sortie.wav [--voix voix_cale.wav]
  ffmpeg -i image.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest film.mp4

Sources (hors dépôt, licences Mixkit Sound Effects / Stock Music Free lues le 12/11) : pneus/src/1621.wav (moteur), 1539 (loquet),
1564 (choc), pack_v2 1554 (rue), 166 et 175 (balayages), retro/src/2585 (clic), essence/src/2857, 2858 (pistolet), 3140 (écoulement),
essence/musique/292.mp3.
Repères (temps film, = SS et SUBS de film.html) : P1 0-5,6 vue de dessus (arrivée 0-1,05, portière 1,0 et 5,35, pistolet 1,85,
tuyau tendu 3,40, raccroché 5,05) ; P2 5,6-7,6 habitacle ; P3 7,6-20,0 jauge (tapotement 8,7, vers le schéma 10,05, cartes 13,1 et
15,2, manuel 17,3) ; P4 20,0-28,6 (départ 20,0, retour 21,3-22,8, portière 22,85 et 23,85, trappe 24,9, pistolet 25,0, enclenché 25,4).
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 28.6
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

    # 1. ambiance de station la nuit (rue au loin, 1554) : dehors en P1 et P4, étouffée dans l'habitacle, absente du schéma
    ru = lire(f"{PV}/1554_amb_passing_car_urban.wav"); rul = bande(boucle(ru, 0.3, min(len(ru) / SR - 0.3, 14.0), 0.8), 80, 6000); rul /= rms(rul)
    amb += rul * courbe([(0, -34), (5.55, -34), (5.65, -44), (7.55, -44), (7.65, -80), (19.95, -80), (20.05, -34), (28.6, -36)])[:, None]

    # 2. moteur (1621) : la voiture arrive et se coupe ; repart, revient, se coupe
    rd = lire(f"{PN}/1621.wav"); rdl = boucle(rd, 0.4, 9.0, 0.5); mo = bande(rdl, 45, 2000); mo /= rms(mo)
    amb += mo * courbe([(0, -24), (0.9, -26), (1.4, -80), (19.95, -80), (20.05, -27), (20.9, -25), (21.2, -38), (21.4, -38), (22.2, -27), (22.9, -29), (23.2, -80)])[:, None]

    # 3. portières (1539, loquet), pistolet décroché / raccroché (2857), tuyau tendu (1564, choc sourd, grave)
    lo = lire(f"{PN}/1539.wav"); lo /= np.abs(lo[int(0.3 * SR):int(1.4 * SR)]).max()
    for t0, g0 in ((1.0, -8), (5.33, -6), (22.85, -8), (23.83, -6)): poser(fx, lo, t0 - 0.3, 0.3, 1.4, g0, fi=0.002, fo=0.1)
    tp = lire(f"{S}/essence/src/2857.wav"); tp /= np.abs(tp).max()
    for t0 in (1.85, 5.05, 25.0): poser(fx, tp, t0, 0.0, 0.4, -8, fi=0.001, fo=0.08)
    th = lire(f"{PN}/1564.wav"); th = bande(th, 35, 380); th /= np.abs(th).max()
    poser(fx, th, 3.40, 0.0, 0.6, -6, fi=0.002, fo=0.15)

    # 4. P3 : clic doux quand papa tapote la flèche ; balayages aux changements de plan et à l'arrivée des cartes et du manuel
    ck = lire(f"{S}/retro/src/2585.wav"); ck /= np.abs(ck).max()
    poser(fx, ck, 8.70, 0.0, 0.25, -10, fi=0.001, fo=0.08)
    tr = lire(PV + "/175_trans_short_sweep.wav"); tr = bande(tr, 200, 8000); tr /= np.abs(tr).max()
    for t0, g0 in ((5.6, -24), (7.6, -24), (10.05, -20), (20.0, -24)): poser(fx, tr, t0 - 0.18, 0.0, None, g0, fi=0.02, fo=0.2)
    sw = lire(PV + "/166_trans_small_sweep.wav"); sw = bande(sw, 300, 6000); sw /= np.abs(sw).max()
    for t0 in (13.1, 15.2, 17.3): poser(fx, sw, t0, 0.0, None, -22, fi=0.05, fo=0.3)

    # 5. P4 : la trappe (clic), le pistolet enclenché (2858), l'essence qui coule (3140, grave, sous la phrase de partage)
    poser(fx, ck, 24.92, 0.0, 0.25, -12, fi=0.001, fo=0.08)
    lk = lire(f"{S}/essence/src/2858.wav"); lk /= np.abs(lk).max()
    poser(fx, lk, 25.42, 0.0, 0.6, -6, fi=0.001, fo=0.1)
    po = lire(f"{S}/essence/src/3140.wav"); po = bande(po, 60, 1500); po /= rms(po[int(1 * SR):int(4 * SR)])
    pl = np.zeros((N, 2)); poser(pl, po, 25.5, 0.5, 0.5 + 3.1, 0, fi=0.3, fo=0.4)
    amb += pl * courbe([(0, -30), (28.6, -30)])[:, None]

    # 6. musique d'ambiance tout du long, sans envolée finale
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(4.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m) or 1
    amb += m * courbe([(0, -36), (0.8, -29), (27.4, -29), (28.6, -45)])[:, None]

    # 7. voix posée ; ambiance et musique baissent de 9 dB pendant qu'elle parle, les bruitages de 4 dB
    vx = lire(voixf, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm

    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("P1 arrivée", 0.0, 1.1), ("P1 tuyau", 3.38, 3.7), ("P2 habitacle", 5.6, 7.6), ("P3 jauge", 7.6, 20.0), ("P4 retour", 20.0, 23.0), ("P4 pistolet", 25.4, 25.7), ("P4 fin", 25.8, 28.6)]:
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
