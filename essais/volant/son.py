#!/usr/bin/env python3
"""Bande-son du Reel « la clé ne tourne pas, volant bloqué » (28,6 s). Enregistrements réels Mixkit seulement : clés qui tintent (1558),
claquements métalliques (2858 verrou, 2857 tape), démarreur et moteur qui prend (1559), ralenti (1535), circulation lointaine (369) ;
« Vastness » (Mixkit n° 292, nappes d'ambiance) tout du long, niveau constant (h 14/11 15:12 : « musique d'ambiance, pas un truc d'ascenseur »).

  python3 essais/volant/son.py sortie.wav
  ffmpeg -i image.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest film.mp4

Sources hors dépôt (licence Mixkit lue le 12/11) : son/pack_v2/src/mixkit/1558, 1559, 1535, 369, 175 ; son/essence/src/2858, 2857 ;
son/essence/musique/292.mp3. Voix : voix/voix.mp3 à 0 s ; voix/envoi/envoi_seul.mp3 (2e phrase de la prise, Gemini improvise sur une phrase seule) à ENVOI.
Repères (= SS de film.html) : P1a 0-2 clé qui bute 0,12 / 0,72 / 1,32 · P1b 2-4,9 volant tiré 2,25 / 2,75 / 3,25 · P2 4,9-15,3 clé retirée 5,5,
pêne 7,1, butée 9,9, essais 13,45 / 14,0 · P3a 15,3-16,55 · P3b 16,55-20,3 volant remué · P3c 20,3-22,65 pêne libéré 21,7 · P3d 22,65-24 démarrage 23,0
· P4 24-28,6 ralenti, carton 24,3, phrase d'envoi 24,6.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 28.6
ENVOI = 24.6                                     # prise séparée de la phrase d'envoi (règle h 14/11 : finir par « send this to someone… »)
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
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    PK = f"{PV}"
    E = f"{S}/essence/src"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))

    # 1. dehors : circulation lointaine (369), pleine dans l'allée, étouffée dans l'habitacle et absente de la coupe
    st = lire(PK + "/369_amb_city_light_traffic.wav"); st = boucle(st, 0.5, min(20.0, len(st) / SR - 0.5), 0.8)
    out_ = bande(st, 80, 9000); out_ /= rms(out_); inn = bande(st, 60, 900); inn /= rms(inn)
    amb += out_ * courbe([(0, -80), (1.95, -80), (2.05, -29), (4.8, -29), (4.95, -80), (15.25, -80), (15.35, -30), (16.5, -30), (16.6, -80), (23.95, -80), (24.05, -30), (28.6, -30)])[:, None]
    amb += inn * courbe([(0, -36), (1.95, -36), (2.0, -80), (16.5, -80), (16.6, -36), (20.25, -36), (20.35, -80), (22.6, -80), (22.7, -36), (24.0, -80)])[:, None]

    # 2. la clé qui bute (tintement 1558 + petit claquement 2857 au bout de la course)
    ky = lire(PK + "/1558_car_keys.wav"); ky = bande(ky, 200, 12000); ky /= np.abs(ky).max()
    tp = lire(f"{E}/2857.wav"); tp = bande(tp, 300, 9000); tp /= np.abs(tp).max()
    lk = lire(f"{E}/2858.wav"); lk /= np.abs(lk).max()
    for at in (0.12, 0.72, 1.32): poser(fx, ky, at, 0.1, 0.65, -9, fo=0.12); poser(fx, tp, at + 0.15, 0, 0.35, -11, fi=0.001)
    # 3. le volant tiré, verrouillé : choc sourd (2857 filtré grave)
    th = bande(lire(f"{E}/2857.wav"), 60, 1400); th /= np.abs(th).max()
    for at in (2.3, 2.8, 3.3): poser(fx, th, at, 0, 0.4, -6, fi=0.001)
    # 4. la coupe : clé retirée, pêne qui claque, butée du cran, la clé qui force
    poser(fx, ky, 5.5, 0.05, 1.0, -10, fo=0.2)
    poser(fx, lk, 7.08, 0, None, -3, fi=0.001, fo=0.15)
    poser(fx, th, 9.88, 0, 0.4, -4, fi=0.001)
    for at in (13.45, 14.0): poser(fx, ky, at, 0.1, 0.5, -12, fo=0.1); poser(fx, tp, at + 0.12, 0, 0.3, -12, fi=0.001)
    # 5. il remue le volant : petits tintements de clé au rythme du geste
    for at in (16.95, 17.6, 18.25, 18.9, 19.55): poser(fx, ky, at, 0.15, 0.5, -12, fo=0.1)
    # 6. le pêne se libère (P3c), la clé passe, démarreur et moteur (1559 à partir de 0,7 s), ralenti ensuite (1535)
    for at in (20.6, 21.2): poser(fx, ky, at, 0.15, 0.5, -12, fo=0.1)
    poser(fx, lk, 21.68, 0, None, -6, fi=0.001, fo=0.15)
    poser(fx, ky, 22.72, 0.1, 0.7, -10, fo=0.12)
    stt = lire(PK + "/1559_car_start_ignition.wav"); stt /= np.abs(stt).max()
    poser(fx, stt, 22.98, 0.7, 2.9, -3, fi=0.02, fo=0.6)
    idl = lire(PK + "/1535_car_ignition.wav"); idl = bande(boucle(idl, 5.0, 10.0, 0.4), 40, 6000); idl /= rms(idl)
    amb += idl * courbe([(0, -80), (23.6, -80), (24.2, -32), (28.0, -33), (28.6, -60)])[:, None]
    # 7. balayages discrets aux entrées et sorties de la coupe
    tr = lire(PK + "/175_trans_short_sweep.wav"); tr = bande(tr, 200, 8000); tr /= np.abs(tr).max()
    for at in (4.9, 15.3, 20.3, 22.65): poser(fx, tr, at - 0.18, 0.0, None, -25, fi=0.02, fo=0.2)

    # 8. musique d'ambiance tout du long : « Vastness » (Mixkit 292), niveau constant, aucune envolée sur le carton
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m) or 1
    amb += m * courbe([(0, -42), (0.6, -31), (27.7, -31), (28.6, -60)])[:, None]

    # 9. voix posée telle quelle ; ambiance et musique −9 dB sous la voix, bruitages −4 dB
    vx = lire("essais/volant/voix/voix.mp3", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ev = lire("essais/volant/voix/envoi/envoi_seul.mp3", mono=True); i0 = int(ENVOI * SR); vx[i0:i0 + len(ev)] += ev[:N - i0]
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm

    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("P1a clé", 0.1, 1.8), ("P1b volant", 2.2, 3.7), ("P2 pêne", 7.05, 7.3), ("P2 butée", 9.85, 10.2), ("P3b remue", 16.9, 20.0), ("P3c libre", 21.65, 21.9), ("P3d démarre", 23.0, 24.0), ("P4 ralenti", 24.2, 28.4)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:12s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")

    mix /= np.abs(mix).max() / db(-3)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "alimiter=limit=0.6:attack=1:release=40,loudnorm=I=-14:TP=-2:LRA=9", "-ar", str(SR), sortie], check=True)
    subprocess.run(["rm", "-f", tmp])
    print(sortie)


if __name__ == "__main__":
    main()
