#!/usr/bin/env python3
"""Bande-son du Reel « la portière gelée » (33,0 s). Enregistrements réels Mixkit seulement, choisis pour correspondre à l'action :
pas dans la neige (539) et sur sol gelé (538 : le craquement de la glace), clic mécanique (1131 : la poignée), craquements de bois et de coque
(1163, 3076, 337 : la portière et la poignée qui travaillent), caoutchouc qui couine (1009 : le joint qui s'étire), brindille qui casse (2945 : la
fente du joint, la poignée qui fend), portière de voiture (1539 : la porte qui s'ouvre, 1564 filtré grave : la caisse qui encaisse), glaçons dans
un verre (2834 filtré aigu : les éclats de glace qui tombent), case cochée (1120 : le petit « ✓? »), vent d'hiver (1175) ; « Vastness » (292) en
ambiance constante (h 14/11). Moment sonore conçu : « Push… hear the ice crack? » = trois poussées, trois craquements de plus en plus francs,
puis la porte qui s'ouvre et le vent qui entre.

  python3 essais/portiere/son.py sortie.wav [--jusqua 10.6]
  ffmpeg -i image.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest film.mp4

Sources hors dépôt (licence Mixkit Sound Effects lue le 12/11, `son/jasmin/preuves/`) : son/portiere/src/<id>.wav (téléchargés 15/11) ;
musique son/essence/musique/292.mp3. Voix : voix/voix_montee.wav (voix.mp3 dont les pauses après « Dad's trick » sont ramenées à 0,38 s) à 0 s ;
voix/envoi/voix.mp3 (2e phrase, à partir de 5,5 s) à 30,5 s. Repères (= film.html, T) : grab 0,0 · pull1 1,0 · regrip 3,45 · pull2 4,3 · paw2 5,2 ·
pull3 5,5 · lean 6,5 · pull4 7,6 · ✓? 8,45 · coupe 9,7 · glace 12,3 · pull0 14,0 · pullX 16,6 · lift 18,0 · tear 19,0 · snap 20,15 · bend 20,4 ·
crack 21,15 · visage 21,4 · papa 22,46 · away 23,6 · palm 24,9 · push1 25,15 · push2 27,0 · push3 28,4 · grip 29,3 · open 29,7 · carton 31,0.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 33.0
N = int(SR * DUR); T = np.arange(N) / SR
S = "/mnt/project-files/son"
D = f"{S}/portiere/src"


def lire(f, mono=False, ss=None):
    raw = subprocess.check_output(["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss else []) + ["-i", f, "-ac", "1" if mono else "2", "-ar", str(SR), "-f", "f32le", "-"])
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
def courbe(pts):
    out = np.full(N, db(pts[0][1]))
    for (t0, d0), (t1, d1) in zip(pts, pts[1:]):
        out = np.where(T >= t0, db(d0) + (db(d1) - db(d0)) * ss(t0, t1, T), out)
    return out


def boucle(x, a, b, xf=0.3):
    seg = x[int(a * SR):int(b * SR)]; n = len(seg); f = int(xf * SR); r = np.linspace(0, 1, f)[:, None]
    out = np.zeros((N + n, 2)); i = 0
    while i < N:
        s = seg.copy(); s[:f] *= np.sqrt(r); s[-f:] *= np.sqrt(r[::-1]); out[i:i + n] += s; i += n - f
    return out[:N]


def poser(piste, x, at, a=0.0, b=None, gain_db=0.0, fi=0.005, fo=0.05, vitesse=1.0):
    seg = x[int(a * SR):int((b if b else len(x) / SR) * SR)].copy()
    if vitesse != 1.0:   # rééchantillonnage simple (grave = plus lent)
        idx = np.arange(0, len(seg) - 1, vitesse); seg = np.stack([np.interp(idx, np.arange(len(seg)), seg[:, c]) for c in range(2)], 1)
    n = len(seg); u = np.arange(n) / SR
    seg *= (ss(0, fi, u) * (1 - ss(n / SR - fo, n / SR, u)))[:, None]
    i = int(at * SR); m = min(n, N - i); piste[i:i + m] += seg[:m] * db(gain_db)


def norm(x): return x / (np.abs(x).max() or 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    jusqua = float(sys.argv[sys.argv.index("--jusqua") + 1]) if "--jusqua" in sys.argv else None
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    # 1. l'aube d'hiver : vent (1175) en fond, absent dans la coupe, revient plus présent quand la porte s'ouvre (l'air entre)
    w = lire(f"{S}/demarrage/src/1175.wav"); w = bande(boucle(w, 0.5, 12.5, 0.8), 80, 7000); w /= rms(w)
    amb += w * courbe([(0, -31), (9.6, -31), (9.8, -70), (20.1, -70), (20.3, -31), (21.4, -33), (22.4, -31), (29.7, -31), (30.4, -27), (33.0, -30)])[:, None]
    # 2. pas dans la neige : le raton arrive (0 s), papa arrive (22,3-23,3)
    snow = norm(lire(f"{D}/539.wav"))
    poser(fx, snow, 0.0, 0.0, 0.7, -5, fi=0.001, fo=0.2); poser(fx, snow, 22.3, 1.2, 1.9, -12, fo=0.2); poser(fx, snow, 22.85, 2.6, 3.3, -11, fo=0.2)
    # 3. la poignée : clic mécanique (1131) à chaque prise ; craquement (1163 court, 3076 long) à chaque traction, de plus en plus fort ; la caisse encaisse (1564 grave)
    clk = norm(lire(f"{D}/1131.wav")); crk = norm(lire(f"{D}/1163.wav")); hull = norm(lire(f"{D}/3076.wav")); slam = norm(bande(lire(f"{D}/1564.wav"), 35, 380))
    rub = norm(lire(f"{D}/1009.wav")); twig = norm(lire(f"{D}/2945.wav"))
    poser(fx, clk, 0.02, 0.0, 0.25, -5, fi=0.001)
    poser(fx, clk, 1.0, 0.0, 0.25, -8, fi=0.001); poser(fx, crk, 1.05, 0.0, 0.6, -16, fo=0.2)
    poser(fx, clk, 3.45, 0.0, 0.25, -9, fi=0.001)
    poser(fx, clk, 4.3, 0.0, 0.25, -7, fi=0.001); poser(fx, hull, 4.33, 0.4, 1.3, -12, fo=0.25); poser(fx, slam, 4.4, 0.0, 0.5, -16, fo=0.2)
    poser(fx, clk, 5.2, 0.0, 0.25, -11, fi=0.001)
    poser(fx, hull, 5.5, 0.4, 1.6, -8, fo=0.3); poser(fx, rub, 5.6, 0.0, 0.8, -17, fo=0.3); poser(fx, slam, 5.55, 0.0, 0.5, -13, fo=0.2)
    poser(fx, hull, 6.5, 2.0, 3.0, -12, fo=0.3)
    poser(fx, hull, 7.6, 0.4, 1.8, -6, fo=0.3); poser(fx, rub, 7.7, 0.0, 1.0, -13, fo=0.3); poser(fx, slam, 7.65, 0.0, 0.5, -10, fo=0.2)
    # 4. le petit « ✓? » : une case cochée (1120), nette (−14 → −2 dB, filtrée > 1,2 kHz, le 15/11 04:15 : masquée par « right? » à l'écoute Gemini avant publication)
    poser(fx, norm(bande(lire(f"{D}/1120.wav"), 1200, None)), 8.45, 0.0, None, -2, fi=0.001)  # aigu seulement : passe au-dessus du mot « right? »
    # 5. la coupe : traction douce (14,0) qui tient ; traction forte (16,6) : caoutchouc qui s'étire, craquement de coque, puis fente (19,0) et retour (20,15)
    poser(fx, rub, 14.0, 0.0, 0.9, -16, fo=0.3); poser(fx, crk, 14.05, 0.0, 0.7, -18, fo=0.3)
    poser(fx, rub, 16.6, 0.0, 1.6, -8, fo=0.4, vitesse=0.85); poser(fx, hull, 16.7, 0.4, 2.0, -11, fo=0.4)
    poser(fx, rub, 18.0, 1.2, 2.6, -7, fo=0.4, vitesse=0.75); poser(fx, twig, 19.0, 0.0, 0.6, -3, fi=0.001, fo=0.2)
    poser(fx, slam, 20.15, 0.0, 0.5, -11, fo=0.2)
    # 6. la poignée plie puis fend : craquement de plancher (337) puis brindille (2945)
    poser(fx, norm(lire(f"{D}/337.wav")), 20.4, 0.0, None, -9, fo=0.2, vitesse=0.8); poser(fx, twig, 21.15, 0.0, 0.6, -5, fi=0.001, fo=0.2); poser(fx, slam, 21.17, 0.0, 0.4, -14, fo=0.2)
    # 7. papa : trois poussées (paume sur la tôle = choc grave), la glace craque (538 sol gelé, de plus en plus franc) ; éclats qui tombent (2834 aigu, très doux)
    frozen = norm(lire(f"{D}/538.wav")); chips = norm(bande(lire(f"{D}/2834.wav"), 1800, 12000))
    for at, g1, g2, a0 in [(25.15, -12, -11, 0.1), (27.0, -9, -6, 2.6), (28.4, -7, -3, 6.3)]:
        poser(fx, slam, at - 0.02, 0.0, 0.45, g1, fo=0.2); poser(fx, frozen, at + 0.03, a0, a0 + 0.9, g2, fi=0.002, fo=0.3)
    poser(fx, twig, 27.05, 0.0, 0.5, -12, fi=0.001, fo=0.2); poser(fx, twig, 28.43, 0.0, 0.6, -8, fi=0.001, fo=0.2)
    poser(fx, chips, 27.15, 0.0, 0.8, -24, fo=0.3); poser(fx, chips, 28.55, 0.0, 1.0, -20, fo=0.4)
    # 8. il tire : clic de poignée, la porte s'ouvre (1539 : loquet + portière), le vent entre
    poser(fx, clk, 29.3, 0.0, 0.25, -8, fi=0.001)
    poser(fx, norm(lire(f"{D}/1539.wav")), 29.45, 2.8, 4.4, -5, fi=0.002, fo=0.4)
    # 9. musique d'ambiance tout du long : « Vastness » (Mixkit 292), niveau constant
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m) or 1
    amb += m * courbe([(0, -40), (0.5, -31), (32.2, -31), (33.0, -60)])[:, None]
    # 10. voix telle quelle ; ambiance −9 dB sous la voix, bruitages −4 dB
    vx = lire("essais/portiere/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ev = lire("essais/portiere/voix/envoi/voix.mp3", mono=True, ss=5.5); i0 = int(30.5 * SR); vx[i0:i0 + len(ev)] += ev[:N - i0]
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("0 s pas+clic", 0.0, 0.4), ("pull2 4,3", 4.3, 5.0), ("pull4 7,6", 7.6, 8.4), ("✓? 8,45", 8.45, 8.75), ("étire 16,6", 16.6, 18.0), ("fente 19,0", 19.0, 19.5), ("poignée fend 21,15", 21.15, 21.6), ("push2 27,0", 27.0, 27.8), ("push3 28,4", 28.4, 29.2), ("porte 29,7", 29.7, 30.8)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:20s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    if jusqua:
        n = int(jusqua * SR); mix = mix[:n]; mix[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    mix /= np.abs(mix).max() / db(-3)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "alimiter=limit=0.6:attack=1:release=40,loudnorm=I=-14:TP=-2:LRA=9", "-ar", str(SR), sortie], check=True)
    subprocess.run(["rm", "-f", tmp])
    print(sortie)


if __name__ == "__main__":
    main()
