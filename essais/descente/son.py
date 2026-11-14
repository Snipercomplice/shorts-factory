#!/usr/bin/env python3
"""Bande-son du Reel « longue descente : passer un rapport plus bas » (26,0 s). Enregistrements réels Mixkit seulement : vent de montagne
(1267), roulement (1621), moteur (1561 « Cars starting », ralenti 7,6-11,6 s en boucle, filtré grave ; à la rétrogradation il monte en régime par rééchantillonnage
progressif), claquement du levier (2858 filtré), tapotement de la pédale (2857), balayages discrets aux coupes (175) ; « Vastness » (Mixkit 292,
nappes d'ambiance) tout du long, niveau constant (h 14/11 15:12 : « musique d'ambiance, pas un truc d'ascenseur »).

  python3 essais/descente/son.py sortie.wav
  ffmpeg -i image.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest film.mp4

Sources hors dépôt (licence Mixkit SFX Free, MANIFEST dans /mnt/project-files/son/descente/) : descente/src/1561, pack_v1/norm/wind_3_mountain_32s
(1267), pneus/src/1621, essence/src/2858, 2857, pack_v2 175, essence/musique/292.mp3.
Repères (= SS et SUBS de film.html) : P1 0-4,3 montagne, pédale écrasée 2,55 ; P2 4,3-11,1 roue ; P3 11,1-14,1 compteur qui monte ;
P4 14,1-17 levier, D → L 15,35-15,85 ; P5 17-26 moteur qui retient (régime qui monte à 17,0-17,5), carton 20,4, phrase d'envoi 20,85.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 26.0
ENVOI = 20.85                                    # prise séparée de la phrase d'envoi (h 14/11 : finir par « send this to someone… »)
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


def resample_var(x, ratio):          # lit x à vitesse variable (ratio[i] = vitesse à l'échantillon i de sortie) : régime moteur qui monte
    pos = np.cumsum(ratio); pos = pos[pos < len(x) - 1]
    i = pos.astype(int); f = (pos - i)[:, None]
    return x[i] * (1 - f) + x[i + 1] * f


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    dehors = [(0, -24), (4.2, -24), (4.35, -30), (11.0, -30), (11.15, -24), (14.0, -24), (14.15, -36), (16.9, -36), (17.05, -25), (26.0, -25)]

    # 1. vent de montagne (1267) partout, plus bas sur la roue et dans l'habitacle
    wd = lire(f"{S}/pack_v1/norm/wind_3_mountain_32s.wav"); wd = bande(boucle(wd, 1.0, 30.0, 0.8), 80, 7000); wd /= rms(wd)
    amb += wd * courbe(dehors)[:, None] * db(-10)
    # 2. roulement des pneus (1621) : fort sur le gros plan de roue, sourd dans l'habitacle
    rd = lire(f"{PN}/1621.wav"); rd = bande(boucle(rd, 0.4, 9.0, 0.5), 60, 5000); rd /= rms(rd)
    amb += rd * courbe([(0, -40), (1.0, -30), (3.4, -26), (4.25, -26), (4.35, -23), (11.0, -23), (11.15, -24), (14.0, -24), (14.15, -34), (16.9, -34), (17.05, -25), (26.0, -27)])[:, None]
    # 3. moteur (1561, filtré grave) ; à la rétrogradation (15,6) il monte en régime puis reste haut : le frein moteur
    en = lire(f"{S}/descente/src/1561.wav"); en = bande(boucle(en, 7.6, 11.6, 0.4), 40, 4000); en /= rms(en)
    ratio = 0.85 + 0.3 * ss(15.6, 16.4, T)
    ev = resample_var(np.concatenate([en, en, en]), ratio)[:N]; ev = np.pad(ev, ((0, N - len(ev)), (0, 0)))
    fx += ev * courbe([(0, -40), (1.0, -32), (3.4, -29), (4.25, -29), (4.35, -36), (11.0, -36), (11.15, -30), (14.0, -30), (14.15, -27), (15.5, -26), (16.3, -21), (16.9, -21), (17.05, -23), (20.2, -26), (26.0, -31)])[:, None]
    # 4. la pédale écrasée (tapotement sourd) et le levier qui claque en L
    lt = lire(f"{S}/essence/src/2857.wav"); lt = bande(lt, 80, 2500); lt /= np.abs(lt).max()
    poser(fx, lt, 2.55, 0.0, 0.4, 0, fi=0.001, fo=0.1)
    ck = lire(f"{S}/essence/src/2858.wav"); ck = bande(ck, 90, 5000); ck /= np.abs(ck).max()
    poser(fx, ck, 15.82, 0.0, None, -6, fi=0.001, fo=0.15)
    # 5. balayage discret aux coupes
    tr = lire(PV + "/175_trans_short_sweep.wav"); tr = bande(tr, 200, 8000); tr /= np.abs(tr).max()
    for at in (4.3, 11.1, 14.1, 17.0): poser(fx, tr, at - 0.18, 0.0, None, -26, fi=0.02, fo=0.2)
    # 6. musique d'ambiance « Vastness » (Mixkit 292) tout du long, niveau constant, aucune envolée
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m) or 1
    amb += m * courbe([(0, -42), (0.6, -31), (25.2, -31), (26.0, -60)])[:, None]

    # 7. voix posée telle quelle à 0 s, phrase d'envoi à 20,85 ; ambiance et musique −9 dB sous la voix, bruitages −4 dB
    vx = lire("essais/descente/voix/voix.mp3", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    evn = lire("essais/descente/voix/envoi/voix.mp3", mono=True); i0 = int(ENVOI * SR); vx[i0:i0 + len(evn)] += evn[:N - i0]
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm

    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("P1 route", 0.3, 2.5), ("P1 pédale", 2.55, 2.75), ("P2 roue", 5, 10.9), ("P3 compteur", 11.2, 14), ("P4 levier", 15.8, 16.1), ("P4 régime", 16.2, 16.9), ("P5 calme", 17.2, 20), ("P5 carton", 20.5, 25.5)]:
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
