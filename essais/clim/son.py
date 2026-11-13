#!/usr/bin/env python3
"""Bande-son du Reel clim, version voix (28,4 s). Aucun bruitage de dessin animé : de l'air, une turbine, deux clics
de commande, un peu de vent dehors, et « Possible Dreams » (Mixkit n° 599, déjà retenue par h) très bas, qui s'ouvre
sur le matin propre. Ambiance et musique baissent de 9 dB sous la voix.

  python3 essais/clim/son.py sortie.wav [--voix essais/clim/voix/voix_cale.wav]
  ffmpeg -i image.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest film.mp4

Sources (hors dépôt, licences Mixkit lues, MANIFEST dans /mnt/project-files/son/) : jasmin/src/1237.wav (vent en forêt),
jasmin/musique/599.mp3 (Possible Dreams), pack_v1/norm/maison_click.wav (clic fait maison). Air et turbine : bruit filtré
et harmoniques synthétisés ici.
Repères (temps film, = WK de film.html) : P1 0-3,2 dehors, chaleur ; clic A/C 3,75 puis souffle des aérateurs ;
P3 5,0-8,4 habitacle ; P4 8,4 plongée (souffle), 9,1-14,0 dans le boîtier, turbine ; P5 14,0 turbine qui s'arrête
(14,0-15,3), silence humide, redémarrage 17,3 ; P6 18,4-22,4 crépuscule, roulage doux, clic A/C off 20,6, la ventilation
continue ; P7 22,4-25,0 air de séchage ; P8 25,0 matin dehors, la musique s'ouvre.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 28.4
N = int(SR * DUR); T = np.arange(N) / SR
rng = np.random.default_rng(13)
S = "/mnt/project-files/son"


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


def stereo(x, pan=0.0): return np.stack([x * (1 - pan), x * (1 + pan)], 1) / 2 ** 0.5


def main():
    args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and not sys.argv[i - 1].startswith("--")]
    sortie = args[0] if args else "son.wav"
    voixf = sys.argv[sys.argv.index("--voix") + 1] if "--voix" in sys.argv else "essais/clim/voix/voix_cale.wav"
    mix = np.zeros((N, 2))

    # 1. dehors : vent léger (P1, P3 étouffé derrière les vitres, P8)
    v = lire(f"{S}/jasmin/src/1237.wav"); v = np.tile(v, (N // len(v) + 1, 1))[:N]; v = bande(v, 120, 4000); v /= rms(v)
    mix += v * courbe([(0, -30), (3.2, -30), (3.4, -40), (5.0, -40), (5.2, -38), (8.3, -38), (8.5, -80), (24.9, -80), (25.2, -31), (28.4, -31)])[:, None]

    # 2. la clim (h 13/11 20:41 : « pas bien à entendre ») : un vrai ventilateur enregistré au lieu de bruit synthétisé.
    #    Mixkit 1833 « Small stove extractor fan » (Gemini, écoute du 13/11 : « peut passer pour une ventilation de voiture
    #    entendue depuis l'habitacle ») : montée en régime 1,9-3,0 s, régime stable 4,5-14,8 s, arrêt progressif 14,9-20,3 s.
    fan = lire(f"{S}/clim/src/1833.wav"); fan = bande(fan, 220, None); fan = fan + 1.2 * bande(fan, 1800, 7000)   # sifflement d'air dans les grilles, audible sur un téléphone
    air = np.zeros((N, 2))
    def placer(a, b, at, fi=0.02, fo=0.3):
        seg = fan[int(a * SR):int(b * SR)].copy(); n = len(seg); u = np.arange(n) / SR
        seg *= (ss(0, fi, u) * (1 - ss(n / SR - fo, n / SR, u)))[:, None]
        i = int(at * SR); m = min(n, N - i); air[i:i + m] += seg[:m]
    placer(1.80, 12.55, 3.75, fo=0.3)          # appui 3,75 : la turbine monte en régime (src 2,0 → 3,95 film), tourne jusqu'au boîtier
    placer(14.60, 17.80, 13.70, fi=0.3, fo=0.6) # 14,0 : contact coupé, arrêt progressif (src 14,9 → 14,0 film)
    placer(1.80, 13.00, 17.20, fi=0.35, fo=0.4)         # 17,3 : redémarrage (montée en régime), puis tout le reste du film
    air /= rms(air[int(5 * SR):int(12 * SR)])
    G_AIR = courbe([(0, -80), (3.7, -80), (3.75, -14), (5.0, -14), (5.15, -22), (8.2, -22), (9.0, -18), (9.4, -20), (13.8, -20), (14.0, -15), (17.0, -15), (17.2, -14), (18.3, -17), (18.45, -24), (20.6, -24), (20.75, -25), (22.3, -25), (22.5, -20), (24.9, -20), (25.1, -31), (28.4, -31)])
    # embrayage du compresseur de clim, juste après le clic (petit choc sourd réel, pas un bruitage de dessin animé)
    k = lire(f"{S}/pack_v1/norm/maison_clunk.wav"); k = bande(k, None, 900); i0 = int(3.95 * SR); n = min(len(k), N - i0)
    # (retiré le 13/11 : filtré grave, il sonnait comme un grondement de « monstre » à l'écoute Gemini)

    # 4. P6 : roulage doux au crépuscule (grondement grave sous la voix)
    rd = bande(rng.standard_normal(N), 30, 160); rd /= rms(rd)
    mix += stereo(rd * courbe([(0, -80), (18.35, -80), (18.5, -31), (22.3, -31), (22.45, -80)]))

    # 5. clics de commande, discrets (A/C on 3,75 ; A/C off 20,6)
    c = lire(f"{S}/pack_v1/norm/maison_click.wav")
    for t0, g in [(3.75, -20), (20.6, -20)]:
        i = int(t0 * SR); n = min(len(c), N - i); mix[i:i + n] += c[:n] * db(g) / max(1e-9, np.abs(c).max())

    # 6. plongée dans l'aérateur : souffle grave qui s'ouvre (8,4-9,2), fait maison
    sw = bande(rng.standard_normal(N), 90, 1400) * ss(8.35, 8.9, T) * (1 - ss(8.9, 9.4, T)); sw /= max(1e-9, rms(sw[int(8.4 * SR):int(9.2 * SR)]))
    mix += stereo(sw * db(-24))

    # 7. musique : « Possible Dreams », la phrase qui s'ouvre (22,4 s de la source) tombe sur le matin (25,0 s du film)
    mu = lire(f"{S}/jasmin/musique/599.mp3"); off = int((22.4 - 25.0 + 3.0) * SR)
    m = np.zeros((N, 2)); seg = mu[off:off + N - int(3.0 * SR)]; m[int(3.0 * SR):int(3.0 * SR) + len(seg)] = seg; m /= rms(m[int(25 * SR):]) or 1
    mix += m * courbe([(0, -80), (3.0, -80), (5.0, -36), (14.0, -36), (14.3, -44), (17.2, -44), (17.6, -36), (24.6, -36), (25.3, -24), (27.6, -24), (28.4, -60)])[:, None]

    # 8. voix posée ; tout le reste baisse de 9 dB pendant qu'elle parle
    vx = lire(voixf, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    mix *= (1 - env * (1 - db(-9)))[:, None]
    airm = air * (G_AIR * (1 - env * (1 - db(-4))))[:, None]                 # la clim ne baisse que de 4 dB sous la voix
    fen = ((T > 13.9) & (T < 18.0)).astype(float); fen = np.convolve(fen, np.ones(SR // 5) / (SR // 5), 'same')
    airm = airm * (1 + fen * (db(4) - 1))[:, None]                             # arrêt et redémarrage : on ne les baisse pas sous la voix
    mix += airm
    voixm = stereo(vx / rms(vx[np.abs(vx) > 0.01]) * db(-15))
    mix += voixm
    # mesure : niveau de la clim par rapport à la voix, plan par plan (dB RMS ; la voix = sa propre moyenne quand elle parle)
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003]) 
    for nom, a0, a1 in [("P2 appui A/C", 3.9, 5.0), ("P3 habitacle", 5.0, 8.4), ("P4 boîtier", 9.1, 14.0), ("P5 garé", 15.3, 17.3), ("P6 crépuscule", 18.4, 22.4), ("P7 séchage", 22.4, 25.0), ("P8 matin", 25.0, 28.4)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:15s} clim {20 * np.log10(rms(airm[i:j]) / vref):6.1f} dB · reste {20 * np.log10(rms((mix - airm - voixm)[i:j]) / vref):6.1f} dB (par rapport à la voix)")

    mix /= np.abs(mix).max() / db(-3)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", str(SR), sortie], check=True)
    subprocess.run(["rm", "-f", tmp])
    print(sortie)


if __name__ == "__main__":
    main()
