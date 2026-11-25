#!/usr/bin/env python3
"""Bande-son du Reel « un seul rétro le dit » (essais/miroirs/film.html).
Route au crépuscule (grave + pneus au-dessus de 300 Hz pour le haut-parleur du téléphone) ; soulignement de la gravure : trait
qui glisse ; glissé d'un rétro à l'autre (souffle) ; « doesn't » : petit pop sur la bande vide ; vue de dessus : tic sur « flat »,
note qui s'ouvre sur « bulge », les voitures arrivent, clic sur « thirty » ; pari : verre embué (souffle), 3 · 2 · 1 (bip net +
chiffre chaque seconde, R26) sur un souffle tenu, coup sec sur « Less » ; la voiture « fantôme » qui recule ; clignotant (tic-tac
réel du relais, synchronisé sur la flèche) ; tête tournée : souffle + voiture qui passe à droite ; gravure qui s'allume sur « only ».
Musique « Vastness » (Mixkit Stock Music Free, 292) ≈ −20 dB sous la voix.
Sons : /mnt/project-files/son/ (pack_v2 = Mixkit SFX Free ; pack_v1 = synthèse maison / CC0).
  node tools/rendu_html.mjs essais/miroirs/film.html /tmp/x.mp4 --timeline essais/miroirs/timeline.json --frames 0 --out /tmp/f
  python3 essais/miroirs/voix/montage.py C && python3 essais/miroirs/son.py essais/miroirs/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
P_CLIGNO = 2 / 3          # la flèche du film : sin(3π(t − t0)) > 0, donc un « tic » toutes les 0,667 s


def pan(x, p):
    x = np.asarray(x, float); x = x if x.ndim == 2 else np.stack([x, x], 1)
    g = (p + 1) * np.pi / 4; return np.stack([x[:, 0] * np.cos(g) * 1.41, x[:, 1] * np.sin(g) * 1.41], 1)


def bip(f=1046, dur=0.16):
    n = int(dur * SR); u = np.arange(n) / SR
    y = (np.sin(2 * np.pi * f * u) + 0.3 * np.sin(2 * np.pi * 2 * f * u)) * np.exp(-u * 9) * np.clip(u / 0.003, 0, 1)
    return np.stack([y, y], 1)


def relais(seed, aigu=True):   # tic du clignotant : clic sec 1,5-6 kHz + petit corps à 900 Hz
    n = int(0.05 * SR); u = np.arange(n) / SR
    y = bande(np.random.default_rng(seed).standard_normal(n), 1500, 6000) * np.exp(-u * 160) + 0.5 * np.sin(2 * np.pi * (1100 if aigu else 850) * u) * np.exp(-u * 90)
    y /= np.abs(y).max(); return np.stack([y, y], 1)


def glisse(dur, f0, f1, seed=1):   # souffle dont la bande glisse de f0 vers f1 (voiture qui recule, verre qui s'embue)
    n = int(dur * SR); u = np.arange(n) / SR; out = np.zeros(n); rz = np.random.default_rng(seed).standard_normal(n); k = 8
    for i in range(k):
        a, b = i * n // k, (i + 1) * n // k; f = f0 + (f1 - f0) * (i + 0.5) / k
        out[a:b] = bande(rz, f * 0.7, f * 1.4)[a:b]
    out *= np.sin(np.pi * u / dur) ** 1.5; out /= rms(out); return np.stack([out, out], 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2)); rng = np.random.default_rng(3)
    t_pan, t_dessus, t_ret, t_d2, t_vol, t_fin = e("pan"), e("dessus"), e("retros"), e("dessus2"), e("volant"), e("fin")
    # ---- route : grave + pneus ; plus bas sur les vues de dessus (schéma), plein au volant
    br = np.cumsum(rng.standard_normal((N, 2)), 0); br -= moyenne(br[:, 0], int(0.5 * SR))[:, None]; br = bande(br, 30, 220); br /= rms(br)
    pn = bande(rng.standard_normal((N, 2)), 300, 2500) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.4 * T))[:, None]; pn /= rms(pn)
    amb += (br * 0.55 + pn * 0.45) * courbe([(0, -40), (t_dessus - 0.1, -40), (t_dessus + 0.2, -50), (t_ret - 0.1, -50), (t_ret + 0.2, -44),
                                             (t_d2 - 0.1, -44), (t_d2 + 0.2, -50), (t_vol - 0.1, -50), (t_vol + 0.1, -38), (t_fin - 0.1, -38),
                                             (t_fin + 0.3, -46), (DUR - 0.3, -46), (DUR, -90)], T)[:, None]
    clic = norm(bande(lire(f"{S}/pack_v2/norm/ui_type_soft_click.wav"), 300, 6000))
    pop = norm(lire(f"{S}/pack_v2/norm/list_hard_pop_click.wav")); dry = norm(lire(f"{S}/pack_v2/norm/list_dry_pop.wav"))
    # ---- plan 1 : petite lueur sur la gravure, puis le trait qui la souligne
    poser(fx, ping(1568, 0.6, 6, 0.3), 0.05, 0, None, -30)
    poser(fx, glisse(e("times") + 0.3 - e("ceci"), 1800, 3200, 2), e("ceci"), 0, None, -36, fi=0.02, fo=0.05)
    # ---- glissé vers l'autre rétro ; « doesn't » : la bande vide apparaît
    poser(fx, norm(lire(f"{S}/pack_v2/norm/trans_fast_swoosh.wav")), t_pan - 0.05, 0, 0.6, -22, fi=0.005, fo=0.1)
    poser(fx, dry, e("doesnt") - 0.01, 0, 0.3, -16, fi=0.0005, fo=0.08)
    # ---- vue de dessus : tic sur « flat », note qui s'ouvre sur « bulge », les voitures arrivent, clic sur « thirty »
    poser(fx, whoosh(0.5, 400, 2600, seed=5), t_dessus - 0.1, 0, None, -30)
    poser(fx, pan(tock(900, 0.08), -0.4), e("flat") - 0.01, 0, None, -22)
    poser(fx, pan(glisse(0.5, 700, 2200, 3), 0.4), e("bulge") - 0.05, 0, None, -30)
    poser(fx, pan(ping(1175, 0.5, 7, 0.3), 0.4), e("bulge"), 0, None, -28)
    poser(fx, norm(lire(f"{S}/pack_v2/norm/trans_small_sweep.wav")), e("same") - 0.05, 0, 0.5, -28, fi=0.005, fo=0.1)
    poser(fx, clic, e("thirty") - 0.004, 0, 0.3, -18, fi=0.0005, fo=0.1)
    # ---- pari : verre embué, souffle tenu (le film retient son souffle, sans trou), 3 · 2 · 1, coup sec sur « Less »
    poser(fx, pan(glisse(0.45, 3000, 1200, 6), 0.4), e("how") - 0.05, 0, None, -30)
    na = int((e("less") - e("how") - 0.2) * SR); ua = np.arange(na) / SR
    sf = bande(np.random.default_rng(12).standard_normal((na, 2)), 500, 3500) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.7 * ua))[:, None]
    sf += 0.25 * np.stack([np.sin(2 * np.pi * 880 * ua), np.sin(2 * np.pi * 1321 * ua)], 1); sf /= rms(sf)
    poser(fx, sf, e("how") + 0.2, 0, None, -40, fi=0.3, fo=0.1)
    for k, b in enumerate([e("bip3"), e("bip2"), e("bip1")]):
        poser(fx, bip(988 if k < 2 else 1318), b - 0.004, 0, None, -16, fi=0.0005, fo=0.02)
    poser(fx, pan(pop, 0.4), e("less") - 0.004, 0, 0.22, -4, fi=0.0005, fo=0.08)
    poser(fx, pan(ping(1760, 0.6, 7, 0.4), 0.4), e("half"), 0, None, -24)
    # ---- petit = loin : la voiture fantôme recule ; clignotant ; l'écart réel
    poser(fx, whoosh(0.5, 400, 2600, seed=8), t_d2 - 0.1, 0, None, -30)
    poser(fx, pan(glisse(e("far") + 0.3 - e("small") - 0.1, 2400, 600, 9), 0.3), e("small") + 0.1, 0, None, -30)
    for k in range(4):
        tk = e("so") + k * P_CLIGNO
        if tk < t_vol - 0.1: poser(fx, relais(30 + k, k % 2 == 0), tk, 0, None, -24)
    poser(fx, clic, e("gap") - 0.1, 0, 0.3, -18, fi=0.0005, fo=0.1)
    poser(fx, pan(pop, 0.3), e("shorter") - 0.004, 0, 0.22, -12, fi=0.0005, fo=0.08)
    # ---- au volant : manette (clac), relais du clignotant, je tourne la tête, la voiture passe à droite
    poser(fx, pan(norm(lire(f"{S}/pack_v1/norm/maison_click.wav")), -0.3), e("now") - 0.004, 0, 0.3, -10, fi=0.0005, fo=0.08)
    k = 0; tk = e("now") + 0.1
    while tk < t_fin - 0.05: poser(fx, pan(relais(50 + k, k % 2 == 0), -0.2), tk, 0, None, -22); k += 1; tk = e("now") + 0.1 + k * P_CLIGNO
    poser(fx, norm(lire(f"{S}/pack_v2/norm/trans_short_sweep.wav")), e("tete") - 0.05, 0, 0.6, -24, fi=0.005, fo=0.1)
    pas = lire(f"{S}/pack_v2/norm/amb_passing_car_urban.wav"); pas = pas[:int(2.4 * SR)] / rms(pas[:int(2.4 * SR)])
    poser(fx, pan(pas, 0.6), e("head") - 0.3, 0, None, -30, fi=0.3, fo=0.5)
    # ---- fin : les deux rétros ; « Never » : la bande vide ; « only » : la gravure s'allume
    poser(fx, whoosh(0.4, 400, 2600, seed=11), t_fin - 0.1, 0, None, -32)
    poser(fx, pan(dry, -0.4), e("never") - 0.01, 0, 0.3, -18, fi=0.0005, fo=0.08)
    poser(fx, pan(ping(1568, 0.9, 5, 0.4), 0.4), e("only") - 0.02, 0, None, -22); poser(fx, pan(ping(2093, 0.9, 5, 0.3), 0.4), e("only") + 0.08, 0, None, -26)
    poser(fx, ping(1320, 1.4, 2.5, 0.5), e("side") + 0.35, 0, None, -17); poser(fx, ping(1760, 1.4, 2.5, 0.5), e("side") + 0.5, 0, None, -19)   # accord de fin (pas de trou)
    poser(fx, pan(relais(90), 0.4), e("side") + 0.9, 0, None, -28)
    # ---- musique « Vastness » : nappe sous tout le film, baissée pendant le pari, revient sur la réponse
    mu = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); mm = mu[o:o + N].copy(); mm = np.pad(mm, ((0, N - len(mm)), (0, 0))); mm /= rms(mm)
    MB = VOIX_DB - 20
    musq = mm * courbe([(0, MB), (e("how") - 0.3, MB), (e("how") + 0.3, MB - 6), (e("less") - 0.05, MB - 6), (e("less") + 0.3, MB), (e("side"), MB), (e("side") + 0.4, MB + 5),
                        (DUR - 0.6, MB), (DUR, -90)], T)[:, None]
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-3)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    mix = mix / np.abs(mix).max() * db(-1.5)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    lufs = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    gain = -14 - lufs
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={gain}dB,aresample=192000,alimiter=limit=0.70:attack=0.5:release=40:level=disabled,aresample=48000", sortie], check=True)
    os.remove(tmp); print(sortie, f"(gain {gain:+.1f} dB)")


if __name__ == "__main__":
    main()
