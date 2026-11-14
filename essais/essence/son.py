#!/usr/bin/env python3
"""Bande-son du Reel « s'arrêter au déclic de la pompe » (26,3 s). Enregistrements réels Mixkit seulement : station (circulation légère),
essence qui coule (eau versée dans une cuve, filtrée grave), déclic métallique du pistolet, roulement sur la route ; « Possible Dreams »
« Vastness » (Mixkit n° 292, nappes d'ambiance) tout du long, sans envolée finale (h 14/11 15:12 : « musique d'ambiance, pas un truc d'ascenseur »).

  python3 essais/essence/son.py sortie.wav [--voix essais/essence/voix/voix.mp3]
  ffmpeg -i image.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest film.mp4

Sources hors dépôt (licence Mixkit lue le 12/11, MANIFEST dans /mnt/project-files/son/essence/) : essence/src/3140 (« Long giant water pour
into vat »), 2858 (« Gear metallic lock sound »), 2857 (« Gear fast lock tap »), pack_v2 369 (circulation), 175 (balayage), pneus/src/1621
(roulement), essence/musique/292.mp3.
Repères (= SS et SUBS de film.html) : P1 0-4,85 pompe, déclic 0,9, trois serrages 1,5 / 2,3 / 3,1 ; P2 4,85-16 coupe, déclic 9,7,
serrages 12,3 / 13,0 / 13,7 ; P3 16-19 route, voyant 17,55 ; P4 19-26,3 pompe, déclic 20,3, carton 21,9, phrase d'envoi 22,35.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 26.3
ENVOI = 22.35                                    # prise séparée de la phrase d'envoi (h 14/11 : finir par « send this to someone… »)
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
    voixf = sys.argv[sys.argv.index("--voix") + 1] if "--voix" in sys.argv else "essais/essence/voix/voix.mp3"
    E = f"{S}/essence/src"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    pompe = [(0, 4.85), (19.0, 24.5)]

    # 1. la station : circulation légère au loin (369), plans à la pompe seulement
    st = lire(PV + "/369_amb_city_light_traffic.wav"); st = bande(boucle(st, 0.5, min(20.0, len(st) / SR - 0.5), 0.8), 80, 9000); st /= rms(st)
    amb += st * courbe([(0, -27), (4.75, -27), (4.9, -80), (18.9, -80), (19.05, -28), (21.9, -27), (26.3, -27)])[:, None]
    # 2. route (1621) sous le plan de face
    rd = lire(f"{PN}/1621.wav"); rd = bande(boucle(rd, 0.4, 9.0, 0.5), 60, 5000); rd /= rms(rd)
    amb += rd * courbe([(0, -80), (15.9, -80), (16.05, -24), (18.9, -26), (19.0, -80)])[:, None]

    # 3. l'essence qui coule : eau versée dans une cuve, filtrée grave (bruit sourd dans le réservoir)
    fl = lire(f"{E}/3140.wav"); fl = bande(boucle(fl, 2.0, 14.0, 0.4), 70, 2200); fl /= rms(fl)
    coule = np.zeros(N)
    for a, b, d in [(0, 0.9, -20), (1.5, 1.9, -22), (2.3, 2.7, -22), (3.1, 3.5, -22), (4.85, 9.7, -32), (12.3, 12.65, -29), (13.0, 13.35, -29), (13.7, 14.05, -29), (19.0, 20.3, -21)]:
        coule = np.maximum(coule, db(d) * ss(a - 0.04, a + 0.04, T) * (1 - ss(b - 0.03, b + 0.02, T)))
    fx += fl * coule[:, None]

    # 4. le déclic du pistolet (2858), net à la pompe, plus doux sur le schéma ; petit claquement de gâchette relâchée (2857)
    ck = lire(f"{E}/2858.wav"); ck /= np.abs(ck).max()
    for at, gd in [(0.9, -1), (9.7, -8), (20.3, -1)]: poser(fx, ck, at - 0.02, 0.0, None, gd, fi=0.001, fo=0.15)
    lt = lire(f"{E}/2857.wav"); lt = bande(lt, 300, 9000); lt /= np.abs(lt).max()
    for at in (1.9, 2.7, 3.5): poser(fx, lt, at, 0.0, 0.4, -16, fi=0.001, fo=0.1)

    # 5. balayage discret aux coupes vers et depuis le schéma
    tr = lire(PV + "/175_trans_short_sweep.wav"); tr = bande(tr, 200, 8000); tr /= np.abs(tr).max()
    for at in (4.85, 16.0, 19.0): poser(fx, tr, at - 0.18, 0.0, None, -24, fi=0.02, fo=0.2)

    # 6. musique d'ambiance tout du long (h 14/11 15:12 : « une musique d'ambiance, pas un truc d'ascenseur ») : « Vastness »
    #    (Mixkit n° 292, nappes sans rythme), niveau constant, aucune envolée sur le carton (leçon du Reel buée : la fin = sons réels)
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m) or 1
    amb += m * courbe([(0, -42), (0.6, -31), (25.4, -31), (26.3, -60)])[:, None]

    # 7. voix posée telle quelle (repères = SUBS) ; ambiance et musique −9 dB sous la voix, bruitages −4 dB
    vx = lire(voixf, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ev = lire("essais/essence/voix/envoi/voix.mp3", mono=True); i0 = int(ENVOI * SR); vx[i0:i0 + len(ev)] += ev[:N - i0]   # « Now send this to someone… »
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm

    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("P1 coule", 0.0, 0.85), ("P1 déclic", 0.88, 1.05), ("P1 serrages", 1.5, 3.5), ("P2 coule", 5, 9.6), ("P2 déclic", 9.68, 9.85), ("P3 route", 16, 19), ("P4 déclic", 20.28, 20.45), ("P4 carton", 22.3, 26.0)]:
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
