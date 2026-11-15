#!/usr/bin/env python3
"""Bande-son du Reel « la clé relayée » (30,4 s). Enregistrements réels Mixkit pour tout ce qui existe dans le monde (clés qui tintent 1558, clés
qu'on lâche 2839, pas sur graviers 1269, couvercle de casserole 1802, clic mécanique 1131, démarrage 1559, voiture qui s'en va 1538, loquet 1539,
case cochée 1120, vent 1175) ; synthèse maison (numpy) seulement pour ce qui n'a pas de son réel : l'appel radio du boîtier (ping descendant doux),
la réponse de la clé (double blip), le relais (tic-tac de données très bas), le bip de verrouillage de la voiture (double note). « Vastness » (292)
en ambiance constante (h 14/11). Fond quasi nul comme la pince : le vent de dehors reste à −42 dB, les sons n'arrivent que quand ils racontent.
Moment sonore conçu : « Unlocks. Starts. Gone. » = bip de déverrouillage net, démarreur à travers la vitre, la voiture qui file, puis rien.

  python3 essais/cle_relais/son.py sortie.wav [--jusqua 10.6]
  ffmpeg -i image.mp4 -i sortie.wav -c:v copy -c:a aac -b:a 192k -shortest film.mp4

Sources hors dépôt (licence Mixkit Sound Effects lue le 12/11, `son/jasmin/preuves/`) : son/cle_relais/*.wav (essais/cle_relais/sons.json, 15/11) ;
son/pack_v2/src/mixkit/1559, 1538 ; son/portiere/src/1131, 1120, 1539 ; son/demarrage/src/1175 ; musique son/essence/musique/292.mp3.
Voix : voix/voix.mp3 à 0 s ; voix/envoi/voix.mp3 (2e phrase, à partir de 1,5 s) à 26,1 s. Repères (= film.html, T) : hang 0,0 · thief 0,35 · boxOn 1,05 ·
lockBlink 3,95 · check 6,45 · call 7,55 · reply 8,3/8,85/9,4 · relay 10,9 · carCall 14,8/15,6 · unlock 16,75 · start 17,42 · go 18,6 · gone 19,6 ·
dad 21,4 · grab 21,7 · drop 24,45 · lid 25,3 · pulse 26,45 · ok 27,1 · carton 27,7.
"""
import subprocess, sys
import numpy as np

SR, DUR = 48000, 30.4
N = int(SR * DUR); T = np.arange(N) / SR
S = "/mnt/project-files/son"
D = f"{S}/cle_relais"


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
    if vitesse != 1.0:
        idx = np.arange(0, len(seg) - 1, vitesse); seg = np.stack([np.interp(idx, np.arange(len(seg)), seg[:, c]) for c in range(2)], 1)
    n = len(seg); u = np.arange(n) / SR
    seg *= (ss(0, fi, u) * (1 - ss(n / SR - fo, n / SR, u)))[:, None]
    i = int(at * SR); m = min(n, N - i); piste[i:i + m] += seg[:m] * db(gain_db)


def norm(x): return x / (np.abs(x).max() or 1)
def stereo(m): return np.stack([m, m], 1)


# ---- synthèse maison : ce qui n'a pas de son réel
def ping(dur=0.28, f0=880, f1=560):                          # l'appel radio du boîtier : sinus qui descend, attaque douce, queue courte
    u = np.arange(int(dur * SR)) / SR; f = f0 + (f1 - f0) * u / dur
    env = ss(0, 0.012, u) * np.exp(-u * 9); return stereo(norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env))


def blip(n=2, f=1480, dur=0.07, gap=0.09):                   # la clé répond : deux petites notes sèches
    out = np.zeros(int((n * (dur + gap)) * SR)); u = np.arange(int(dur * SR)) / SR
    note = np.sin(2 * np.pi * f * u) * ss(0, 0.004, u) * (1 - ss(dur - 0.02, dur, u))
    for k in range(n): i = int(k * (dur + gap) * SR); out[i:i + len(note)] += note
    return stereo(norm(out))


def chirp_verrou():                                          # bip de verrouillage de la voiture : deux notes, la 2e plus haute, légèrement nasillardes (carré adouci)
    out = np.zeros(int(0.5 * SR))
    for k, f in enumerate([1900, 2500]):
        u = np.arange(int(0.11 * SR)) / SR; note = (np.sin(2 * np.pi * f * u) + 0.3 * np.sin(2 * np.pi * 3 * f * u)) * ss(0, 0.004, u) * (1 - ss(0.09, 0.11, u))
        i = int(k * 0.16 * SR); out[i:i + len(note)] += note
    return stereo(norm(out))


def tictac(dur):                                             # le relais : bouffées de bruit filtré, 4 par seconde, très bas
    n = int(dur * SR); x = np.random.default_rng(3).standard_normal(n); u = np.arange(n) / SR
    env = np.clip(np.sin(2 * np.pi * 4 * u) ** 24, 0, 1); return bande(stereo(norm(x * env)), 1800, 5000)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    jusqua = float(sys.argv[sys.argv.index("--jusqua") + 1]) if "--jusqua" in sys.argv else None
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    # 1. dehors : vent d'hiver (1175) très bas, derrière la vitre (filtré) ; un peu plus présent quand la voiture s'en va et que la nuit reste
    w = lire(f"{S}/demarrage/src/1175.wav"); w = bande(boucle(w, 0.5, 12.5, 0.8), 80, 2500); w /= rms(w)
    amb += w * courbe([(0, -42), (18.6, -42), (19.6, -38), (21.4, -40), (24.0, -48), (30.4, -50)])[:, None]
    # 2. 0 s : les clés tintent (1558) quand on vient de les accrocher et qu'elles balancent ; pas sur graviers dehors (1269), étouffés par le mur, qui s'arrêtent
    keys = norm(lire(f"{D}/cles_bougent.wav")); steps = norm(bande(lire(f"{D}/pas_graviers.wav"), 120, 1800))
    poser(fx, keys, 0.02, 0.0, 0.9, 2, fi=0.001, fo=0.4); poser(fx, keys, 1.2, 0.9, 1.3, -22, fo=0.3)
    poser(fx, steps, 0.3, 1.0, 1.75, -20, fi=0.05, fo=0.25)
    # 3. 1,05 : le boîtier s'allume (221 « Positive interface beep », filtré, lointain)
    bip = norm(bande(lire(f"{D}/bip.wav"), 900, 6000)); poser(fx, bip, 1.05, 0.0, 0.5, -15, fo=0.2)
    # 4. 3,95 : « Car's locked » : bip de verrouillage à travers la vitre + clic
    clk = norm(lire(f"{S}/portiere/src/1131.wav")); verrou = bande(chirp_verrou(), None, 5000)
    poser(fx, verrou, 3.95, 0.0, None, -16); poser(fx, clk, 4.02, 0.0, 0.25, -14, fi=0.001)
    # 5. 6,45 : le petit « ✓? » (1120, aigu seulement, net : leçon portière)
    tick = norm(bande(lire(f"{S}/portiere/src/1120.wav"), 1200, None)); poser(fx, tick, 6.45, 0.0, None, 4, fi=0.001)
    # 6. l'appel bleu (7,55 ; 8,45 ; 11,2) et la réponse de la clé (8,3 ; 8,85 ; 9,4 ; 14,5 ; 15,3)
    pg = ping(); bl = blip()
    for at, gdb in [(7.55, -12), (8.45, -15), (11.2, -16)]: poser(fx, pg, at, 0.0, None, gdb)
    for at, gdb in [(8.3, -12), (8.85, -13), (9.4, -14), (14.5, -15), (15.3, -15)]: poser(fx, bl, at, 0.0, None, gdb)
    # 7. le relais ① → ② : tic-tac de données, très bas, du relais jusqu'au départ ; l'appel rejoué par ② (14,8 ; 15,6), plus loin
    poser(fx, tictac(7.6), 10.9, 0.0, None, -16, fi=0.2, fo=0.4)
    for at in [14.8, 15.6]: poser(fx, bande(pg, None, 3000), at, 0.0, None, -19)
    # 8. « Unlocks. Starts. Gone. » : bip de déverrouillage + loquet (1539) ; démarreur (1559) derrière la vitre ; la voiture file (1538) et s'éloigne
    poser(fx, verrou, 16.75, 0.0, None, -11); poser(fx, clk, 16.8, 0.0, 0.25, -12, fi=0.001)
    poser(fx, norm(bande(lire(f"{S}/portiere/src/1539.wav"), None, 3500)), 17.0, 2.8, 3.6, -16, fo=0.3)
    ign = norm(bande(lire(f"{S}/pack_v2/src/mixkit/1559_car_start_ignition.wav"), 60, 3800)); poser(fx, ign, 17.4, 0.0, 2.2, -3, fi=0.01, fo=0.6)
    drive = norm(bande(lire(f"{S}/pack_v2/src/mixkit/1538_car_fast_drive_by.wav"), 60, 3000)); poser(fx, drive, 18.45, 0.3, 3.4, -5, fi=0.3, fo=1.0)
    # 9. papa : les clés tintent quand il les décroche (21,7) et les porte (23,4) ; elles tombent dans la boîte (2839, résonance métal) ; couvercle (1802)
    poser(fx, keys, 21.7, 0.0, 0.7, -10, fi=0.002, fo=0.3); poser(fx, keys, 23.4, 0.9, 1.4, -16, fo=0.3)
    drop = norm(lire(f"{D}/cles_tombent.wav")); poser(fx, drop, 24.45, 0.0, 0.8, -6, fi=0.001, fo=0.3); poser(fx, bande(drop, 2500, 9000), 24.47, 0.0, 0.8, -12, fi=0.001, fo=0.5)
    lid = norm(lire(f"{D}/couvercle_ferme.wav")); poser(fx, lid, 25.55, 0.0, 0.7, 0, fi=0.001, fo=0.3)
    # 10. 26,45 : l'appel arrive, étouffé, et meurt sur la paroi ; 27,1 : ✓
    poser(fx, bande(pg, None, 1200), 26.45, 0.0, None, -16); poser(fx, bande(pg, None, 700), 27.0, 0.0, None, -24)
    poser(fx, tick, 27.1, 0.0, None, 2, fi=0.001)
    # 11. musique d'ambiance tout du long : « Vastness » (Mixkit 292), niveau constant
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m) or 1
    amb += m * courbe([(0, -40), (0.5, -31), (29.6, -31), (30.4, -60)])[:, None]
    # 12. voix telle quelle ; ambiance −9 dB sous la voix, bruitages −4 dB
    vx = lire("essais/cle_relais/voix/voix.mp3", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ev = lire("essais/cle_relais/voix/envoi/voix.mp3", mono=True, ss=1.5); i0 = int(26.1 * SR); vx[i0:i0 + len(ev)] += ev[:N - i0]
    env = np.convolve(np.abs(vx) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); env = np.clip(env * 4, 0, 1)
    env = np.convolve(env, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    amb *= (1 - env * (1 - db(-9)))[:, None]
    fx *= (1 - env * (1 - db(-4)))[:, None]
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("0 s clés", 0.0, 0.5), ("pas 0,3", 0.3, 1.0), ("boîtier 1,05", 1.05, 1.4), ("verrou 3,95", 3.95, 4.3), ("✓? 6,45", 6.45, 6.75), ("appel 7,55", 7.55, 7.85), ("réponse 8,3", 8.3, 8.6), ("relais 12", 12.0, 13.0), ("unlock 16,75", 16.75, 17.1), ("start 17,4", 17.4, 18.2), ("file 18,6", 18.6, 20.0), ("tombent 24,45", 24.45, 24.9), ("couvercle 25,55", 25.55, 25.9), ("appel mort 26,45", 26.45, 26.8), ("✓ 27,1", 27.1, 27.4)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:18s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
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
