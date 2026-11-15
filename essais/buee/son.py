#!/usr/bin/env python3
"""Bande-son du Reel « pare-brise embué », VERSION GRILLE RÉTENTION (15/11, 31,6 s). Que des enregistrements réels Mixkit, aucun bruitage de dessin animé :
moteur au ralenti un matin froid (dehors en P1 et P5, étouffé dans l'habitacle, très bas sous la coupe), crans de la molette et clics des boutons
(Mixkit 2585), le ventilateur de la clim (Mixkit 1833, déjà retenu pour le Reel clim) qui monte quand le chauffage passe à fond puis quand papa
allume l'A/C, petit « tic » de case cochée (Mixkit 1120) sur le « ✓? » qui vacille, souffle (166) quand la vitre se dégage, et « Vastness »
(Mixkit 292) en ambiance tout du long, niveau constant (h 14/11 15:12, comme la dernière pince) ; fin = ventilateur + moteur, pas d'envolée (h 14/11 01:35).
MIX v2 (h 15/11 01:40 : « le mix, le ventilateur, la musique, l'ambiance ») : lits sonores alignés sur la pince : moteur étouffé −36 dB, ventilateur −38 dB
sauf quand il raconte (molette −30, A/C −27 pendant 2 s), tout coupé sous la coupe (musique seule), moteur dehors −29 ; musique Vastness −31 inchangée.

  python3 essais/buee/son.py sortie.wav [--voix voix_cale.wav]
  ffmpeg -i image.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest film.mp4

Sources (hors dépôt, licence Mixkit Sound Effects / Stock Music Free lue le 12/11) : pneus/src/1621.wav (moteur), retro/src/2585.wav (clic),
clim/src/1833.wav (ventilateur), pack_v2/src/mixkit/166, 175 (balayages), 1120 (tic), essence/musique/292.mp3 (Vastness).
Repères (temps film, = SS et SUBS de film.html) : P1 0-4,9 de face, dehors ; P2 4,9-8,6 habitacle : molette 5,5-6,1, RECIRC allumé 6,65, « ✓? » 7,5 ;
P3 8,6-13,3 coupe ; P4 13,3-27,9 habitacle : essuyage 15,8-17,3, papa RECIRC off 24,45, A/C on 25,35, la vitre se dégage dès 25,6 ;
P5 27,9-31,6 de face, carton 28,4, partage 28,05-31,0.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 31.6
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

    # 1. moteur au ralenti (Mixkit 1621, grave) : dehors en P1 et P5, étouffé dans l'habitacle (P2, P4), très bas sous la coupe
    rd = lire(f"{PN}/1621.wav"); rdl = boucle(rd, 0.4, 9.0, 0.5)
    dedans = bande(rdl, 40, 380); dedans /= rms(dedans)
    dehors = bande(rdl, 50, 1800); dehors /= rms(dehors)
    amb += dehors * courbe([(0, -29), (4.85, -29), (4.95, -80), (27.85, -80), (27.95, -29), (31.0, -31), (31.6, -40)])[:, None]
    amb += dedans * courbe([(0, -80), (4.85, -80), (4.95, -36), (8.55, -36), (8.65, -80), (13.25, -80), (13.35, -36), (27.85, -36), (27.95, -80)])[:, None]

    # 2. le ventilateur (Mixkit 1833) : mix v2 (h 15/11 01:40 « le ventilateur, la musique, l'ambiance ») : il ne s'entend que quand il raconte
    #    quelque chose : il monte à la molette (5,5-6,1) puis redescend, coupé sous la coupe, très bas pendant la buée totale, remonte 2 s quand papa
    #    allume l'A/C (25,35), puis s'efface ; dehors on ne l'entend presque plus. Référence : la pince (vent −30 dB, coupé dans les inserts).
    fan = lire(f"{S}/clim/src/1833.wav"); fan = bande(boucle(fan, 1.0, 19.0, 0.8), 80, 7000); fan /= rms(fan)
    amb += fan * courbe([(0, -80), (4.9, -80), (5.0, -42), (5.5, -42), (6.1, -30), (7.0, -30), (8.0, -36), (8.55, -36), (8.65, -80), (13.25, -80), (13.4, -38), (25.3, -38), (25.7, -27), (27.3, -27), (27.85, -32), (28.0, -38), (31.6, -50)])[:, None]

    # 3. la molette (4 crans doux), les boutons : clic net de RECIRC (le spectateur l'allume), puis de papa : RECIRC off, A/C on ; petit cran sur la molette gardée au chaud
    ck = lire(f"{S}/retro/src/2585.wav"); ck /= np.abs(ck).max()
    for t0 in (5.55, 5.72, 5.89, 6.06): poser(fx, ck, t0, 0.0, 0.2, -14, fi=0.001, fo=0.06)
    poser(fx, ck, 6.65, 0.0, 0.25, 0, fi=0.001, fo=0.08)
    poser(fx, ck, 24.45, 0.0, 0.25, 0, fi=0.001, fo=0.08)
    poser(fx, ck, 25.35, 0.0, 0.25, 0, fi=0.001, fo=0.08)
    poser(fx, ck, 26.45, 0.0, 0.2, -14, fi=0.001, fo=0.06)
    # le « ✓? » qui vacille sur « right? » : tic de case cochée (Mixkit 1120), discret
    tk = lire(PV + "/1120_ui_check_box.wav"); tk = bande(tk, 300, 9000); tk /= np.abs(tk).max()
    poser(fx, tk, 7.50, 0.0, 0.5, -9, fi=0.002, fo=0.15)

    # 4. musique d'ambiance tout du long : « Vastness » (Mixkit 292), niveau constant, fondu sur la toute fin
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m) or 1
    amb += m * courbe([(0, -40), (0.5, -31), (30.6, -31), (31.6, -60)])[:, None]

    # 5. FX doux : balayage discret aux deux coupes de la coupe (175), frottement de la patte sur la vitre (166 filtré bas), souffle quand la buée se retire (166)
    tr = lire(PV + "/175_trans_short_sweep.wav"); tr = bande(tr, 200, 8000); tr /= np.abs(tr).max()
    poser(fx, tr, 8.6 - 0.18, 0.0, None, -22, fi=0.02, fo=0.2)
    poser(fx, tr, 13.3 - 0.18, 0.0, None, -24, fi=0.02, fo=0.2)
    sw = lire(PV + "/166_trans_small_sweep.wav"); sw = bande(sw, 300, 6000); sw /= np.abs(sw).max()
    rub = bande(sw, 200, 1800); rub /= np.abs(rub).max()
    poser(fx, rub, 15.85, 0.0, None, -16, fi=0.1, fo=0.4); poser(fx, rub, 16.5, 0.0, None, -18, fi=0.1, fo=0.4)
    poser(fx, sw, 25.7, 0.0, None, -20, fi=0.05, fo=0.3)
    poser(fx, sw, 28.1, 0.0, None, -22, fi=0.05, fo=0.3)

    # 6. voix posée ; ambiance et musique baissent de 9 dB pendant qu'elle parle, les clics de 4 dB
    vx = lire(voixf, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm

    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("P1 dehors", 0.0, 4.9), ("P2 molette", 5.5, 6.15), ("P2 clic RECIRC", 6.63, 6.8), ("P2 tic ✓?", 7.5, 7.75), ("P3 coupe", 8.6, 13.3), ("P4 essuyage", 15.85, 17.3), ("P4 buée totale", 17.85, 22.9), ("papa clic RECIRC", 24.43, 24.6), ("papa clic A/C", 25.33, 25.5), ("vitre se dégage", 25.7, 27.9), ("P5 dehors carton", 27.9, 31.6)]:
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
