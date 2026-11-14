#!/usr/bin/env python3
"""Bande-son du Reel « la dernière pince » (câbles de démarrage, 29,0 s). Enregistrements réels Mixkit seulement : claquement de pince (2858),
crépitements électriques (2595 petit, 1455 + 2598 l'étincelle dans le gaz), vent d'hiver (1175), démarreur (1559) et ralenti (1535) ;
« Vastness » (Mixkit 292) tout du long, niveau constant (h 14/11 15:12 : musique d'ambiance).
Hook audio : claquement + crépitement à 0,00 s (grille rétention, PREPRODUCTION.md §3).

  python3 essais/demarrage/son.py sortie.wav
  ffmpeg -i image.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest film.mp4

Sources hors dépôt (licence Mixkit lue le 12/11) : son/demarrage/src/1175, 1455, 2595, 2598 (téléchargés 14/11) ; son/essence/src/2858 ;
son/pack_v2/src/mixkit/1559, 1535 ; son/essence/musique/292.mp3. Voix : voix/voix.mp3 à 0 s ; voix/envoi/voix.mp3 (2e phrase, à partir de 1,85 s) à 26,33 s.
Repères (= film.html) : étincelle 0,0 · pince qui claque à vide 3,2 · pastilles 4,79 / 5,50 / 6,25 · 4e pince 8,15 · coupe 9,95 · retour 14,05 ·
étincelle dans le gaz 16,35 · manuel 17,1 · visage 20,4 · papa décroche 22,3 · pose sur le métal 24,68 · démarreur 26,35.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 29.0
N = int(SR * DUR); T = np.arange(N) / SR
S = "/mnt/project-files/son"
PV = f"{S}/pack_v2/src/mixkit"
D = f"{S}/demarrage/src"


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
    # 1. dehors, nuit d'hiver : vent (1175) en fond, coupé dans la coupe de batterie et la page du manuel
    w = lire(f"{D}/1175.wav"); w = bande(boucle(w, 0.5, 12.5, 0.8), 80, 7000); w /= rms(w)
    amb += w * courbe([(0, -30), (9.9, -30), (10.0, -44), (17.0, -44), (17.1, -80), (20.35, -80), (20.45, -30), (29.0, -32)])[:, None]
    # 2. pinces : claquement réel 2858
    lk = lire(f"{S}/essence/src/2858.wav"); lk /= np.abs(lk).max()
    for at, gdb in [(0.0, -3), (3.2, -11), (4.79, -8), (5.50, -8), (6.25, -8), (8.15, -5), (14.05, -14), (22.3, -8), (24.68, -5)]:
        poser(fx, lk, at, 0, None, gdb, fi=0.001, fo=0.12)
    # 3. étincelles : petit crépitement (2595) à 0,0 et sur le métal ; gros crépitement (1455) + éclats (2598) dans le gaz
    sp = lire(f"{D}/2595.wav"); sp /= np.abs(sp).max()
    poser(fx, sp, 0.0, 0, 0.45, -6, fi=0.001, fo=0.1); poser(fx, sp, 24.68, 0, 0.4, -12, fi=0.001, fo=0.1)
    big = lire(f"{D}/1455.wav"); big /= np.abs(big).max(); poser(fx, big, 16.35, 0, 1.2, -3, fi=0.001, fo=0.3)
    sk = lire(f"{D}/2598.wav"); sk /= np.abs(sk).max(); poser(fx, sk, 16.37, 0, 1.0, -10, fi=0.001, fo=0.3)
    # 4. le moteur part : démarreur (1559 à partir de 0,7 s), puis ralenti (1535)
    stt = lire(PV + "/1559_car_start_ignition.wav"); stt /= np.abs(stt).max(); poser(fx, stt, 26.35, 0.7, 2.6, -4, fi=0.02, fo=0.5)
    idl = lire(PV + "/1535_car_ignition.wav"); idl = bande(boucle(idl, 5.0, 10.0, 0.4), 40, 6000); idl /= rms(idl)
    amb += idl * courbe([(0, -80), (27.1, -80), (27.6, -31), (28.6, -32), (29.0, -60)])[:, None]
    # 5. musique d'ambiance tout du long : « Vastness » (Mixkit 292), niveau constant
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m) or 1
    amb += m * courbe([(0, -40), (0.5, -31), (28.2, -31), (29.0, -60)])[:, None]
    # 6. voix telle quelle ; ambiance −9 dB sous la voix, bruitages −4 dB
    vx = lire("essais/demarrage/voix/voix.mp3", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ev = lire("essais/demarrage/voix/envoi/voix.mp3", mono=True)[int(1.85 * SR):]; i0 = int(26.33 * SR); vx[i0:i0 + len(ev)] += ev[:N - i0]
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("0 s pince+étincelle", 0.0, 0.4), ("pastilles", 4.75, 6.6), ("4e pince", 8.1, 8.4), ("étincelle gaz", 16.3, 17.0), ("métal", 24.6, 25.0), ("démarreur", 26.35, 27.5), ("fin", 27.6, 28.8)]:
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
