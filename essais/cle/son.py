#!/usr/bin/env python3
"""Bande-son du Reel « clé mains-libres à plat » (27,4 s). Enregistrements réels Mixkit seulement : parking souterrain (circulation
lointaine filtrée grave), clics du bouton START, bip de confirmation, trousseau secoué, démarrage puis ralenti du moteur ; « Vastness »
(Mixkit n° 292, nappes d'ambiance) tout du long à niveau constant (h 14/11 15:12 : « musique d'ambiance, pas un truc d'ascenseur »).

  python3 essais/cle/son.py sortie.wav
  ffmpeg -i image.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest film.mp4

Sources hors dépôt (licence Mixkit SFX Free lue le 12/11, MANIFEST dans /mnt/project-files/son/pack_v2/) : pack_v2/norm car_ignition (1535),
car_keys (1558), ui_type_soft_click (1125), ui_click_tone (2568), ui_positive_beep (221), src 369 (circulation), 175 (balayage) ;
essence/musique/292.mp3.
Repères (= film.html) : appuis sans effet 0,55 / 1,45 (alerte), trousseau 2,15 ; P2 3,33 ; clé contre le bouton 7,05 (bip) ;
coupe 9,4-15,23 ; appui START 17,42 (démarrage, ralenti jusqu'à la fin) ; carton 20,4 ; envoi 22,9.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 27.4
ENVOI = 22.9                                     # phrase d'envoi (prise séparée), parole de 23,2 à 26,5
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
    N2 = f"{S}/pack_v2/norm"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    coupe = (9.4, 15.23)

    # 1. le parking souterrain : circulation lointaine, filtrée grave (béton), sauf sur la coupe
    st = lire(PV + "/369_amb_city_light_traffic.wav"); st = bande(boucle(st, 0.5, min(20.0, len(st) / SR - 0.5), 0.8), 60, 900); st /= rms(st)
    amb += st * courbe([(0, -30), (9.3, -30), (9.45, -80), (15.15, -80), (15.3, -30), (27.4, -30)])[:, None]

    # 2. le bouton START : clic sec à chaque appui ; deux petits tons d'alerte quand la clé n'est pas détectée
    ck = lire(f"{N2}/ui_type_soft_click.wav"); ck /= np.abs(ck).max()
    for at, gd in [(0.55, 0), (1.45, 0), (7.05, -4), (17.42, 0)]: poser(fx, ck, at - 0.01, 0.0, None, gd, fi=0.001, fo=0.03)
    al = lire(f"{N2}/ui_click_tone.wav"); al = bande(al, 300, 6000); al /= np.abs(al).max()
    for at in (0.72, 0.92, 1.62, 1.82): poser(fx, al, at, 0.0, None, -16, fi=0.002, fo=0.05)
    # 3. le trousseau secoué devant le tableau de bord
    ky = lire(f"{N2}/car_keys.wav"); ky /= np.abs(ky).max(); poser(fx, ky, 2.15, 0.0, None, -2, fi=0.01, fo=0.2)
    # 4. le bip de confirmation quand la clé touche le bouton (« the beeper sounds », manuel Honda)
    bp = lire(f"{N2}/ui_positive_beep.wav"); bp /= np.abs(bp).max(); poser(fx, bp, 7.1, 0.0, None, -12, fi=0.002, fo=0.1)
    # 5. démarrage : le démarreur puis le ralenti (car_ignition à partir de 0,9 s), ralenti bouclé jusqu'à la fin
    ig = lire(f"{N2}/car_ignition.wav"); ig = bande(ig, 40, 8000); ig /= rms(ig[int(4 * SR):int(9 * SR)])
    poser(fx, ig, 17.32, 0.9, 9.4, -23, fi=0.01, fo=0.3)
    idle = boucle(ig, 5.0, 9.0, 0.5); t_loop = 17.32 + 9.4 - 0.9 - 0.3
    fx += idle * (db(-23) * ss(t_loop, t_loop + 0.3, T))[:, None] * courbe([(0, 0), (19.3, 0), (20.3, -5), (27.4, -5)])[:, None]
    # 6. balayage discret vers et depuis la coupe
    tr = lire(PV + "/175_trans_short_sweep.wav"); tr = bande(tr, 200, 8000); tr /= np.abs(tr).max()
    for at in coupe: poser(fx, tr, at - 0.18, 0.0, None, -24, fi=0.02, fo=0.2)
    # 7. musique d'ambiance tout du long, « Vastness » (Mixkit 292), niveau constant, aucune envolée sur le carton
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m) or 1
    amb += m * courbe([(0, -42), (0.6, -31), (26.4, -31), (27.4, -60)])[:, None]

    # 8. voix posée telle quelle (repères = SUBS) ; ambiance et musique −9 dB sous la voix, bruitages −4 dB
    vx = lire("essais/cle/voix/voix.mp3", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ev = lire("essais/cle/voix/envoi/voix.mp3", mono=True); i0 = int(ENVOI * SR); vx[i0:i0 + len(ev)] += ev[:N - i0]
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm

    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("P1 clics", 0.5, 1.0), ("P1 clés", 2.15, 3.0), ("P3 bip", 7.05, 7.5), ("P5 démarreur", 17.4, 19.0), ("P6 ralenti", 19.4, 22.0), ("envoi", 23.2, 26.5)]:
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
