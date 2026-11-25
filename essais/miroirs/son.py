#!/usr/bin/env python3
"""Bande-son du Reel « un seul rétro le dit » v2 (essais/miroirs/film.html) : partition à jour (rétros empilés, surprise « Same distance »).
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
    t_pan, t_emp, t_rev, t_exp, t_vol, t_fin = e("pan"), e("empiles"), e("revele"), e("explique"), e("volant"), e("fin")
    # ---- route : grave + pneus ; plus bas sous la vue de dessus et les rétros empilés, plein au volant
    br = np.cumsum(rng.standard_normal((N, 2)), 0); br -= moyenne(br[:, 0], int(0.5 * SR))[:, None]; br = bande(br, 30, 220); br /= rms(br)
    pn = bande(rng.standard_normal((N, 2)), 300, 2500) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.4 * T))[:, None]; pn /= rms(pn)
    amb += (br * 0.55 + pn * 0.45) * courbe([(0, -40), (t_emp - 0.05, -40), (t_emp + 0.1, -46), (t_vol - 0.1, -46), (t_vol + 0.1, -38),
                                             (t_fin - 0.1, -38), (t_fin + 0.2, -46), (DUR - 0.3, -46), (DUR, -90)], T)[:, None]
    clic = norm(bande(lire(f"{S}/pack_v2/norm/ui_type_soft_click.wav"), 300, 6000))
    pop = norm(lire(f"{S}/pack_v2/norm/list_hard_pop_click.wav")); dry = norm(lire(f"{S}/pack_v2/norm/list_dry_pop.wav")); sub = norm(lire(f"{S}/pack_v1/norm/impact_2_movie_sub.wav"))
    # ---- plan 1 : lueur sur la gravure, trait qui la souligne ; glissé vers l'autre rétro ; « doesn't » : la bande vide
    poser(fx, ping(1568, 0.6, 6, 0.3), 0.05, 0, None, -30)
    poser(fx, glisse(e("times") + 0.3 - e("ceci"), 1800, 3200, 2), e("ceci"), 0, None, -36, fi=0.02, fo=0.05)
    poser(fx, norm(lire(f"{S}/pack_v2/norm/trans_fast_swoosh.wav")), t_pan - 0.05, 0, 0.6, -24, fi=0.005, fo=0.1)
    poser(fx, dry, e("doesnt") - 0.01, 0, 0.3, -16, fi=0.0005, fo=0.08)
    # ---- rétros empilés : clac de coupe, les deux voitures arrivent, la question s'affiche (pop), 3 · 2 · 1 sur un souffle tenu
    poser(fx, tock(240, 0.12), t_emp, 0, None, -22)
    poser(fx, pan(glisse(0.7, 600, 1800, 3), -0.2), e("cars") - 0.2, 0, None, -32)
    poser(fx, pop, e("which") - 0.02, 0, 0.22, -20, fi=0.0005, fo=0.08)
    na = int((e("same") - e("closerF") - 0.05) * SR); ua = np.arange(na) / SR
    sf = bande(np.random.default_rng(12).standard_normal((na, 2)), 500, 3500) * (0.7 + 0.3 * ua / ua[-1])[:, None]
    sf += 0.25 * np.stack([np.sin(2 * np.pi * 880 * ua), np.sin(2 * np.pi * 1321 * ua)], 1); sf /= rms(sf)
    poser(fx, sf, e("closerF"), 0, None, -38, fi=0.2, fo=0.02)
    for k, b in enumerate([e("bip3"), e("bip2"), e("bip1")]):
        poser(fx, bip(988 if k < 2 else 1318), b - 0.004, 0, None, -16, fi=0.0005, fo=0.02)
    # ---- LA SURPRISE : la caméra monte d'un coup (souffle + coup sec + sub) ; « Thirty » : clic
    poser(fx, norm(lire(f"{S}/pack_v2/norm/trans_fast_whoosh.wav")), t_rev - 0.12, 0, 0.6, -18, fi=0.003, fo=0.1)
    poser(fx, pop, e("same") - 0.004, 0, 0.22, -2, fi=0.0005, fo=0.08)
    poser(fx, sub, e("same"), 0, 0.7, -14, fi=0.002, fo=0.4)
    poser(fx, ping(2093, 0.7, 6, 0.4), e("same") + 0.02, 0, None, -20)
    poser(fx, clic, e("thirty") - 0.004, 0, 0.3, -16, fi=0.0005, fo=0.1)
    # ---- explication : FLAT (tic), CURVED (note qui s'ouvre), la silhouette (souffle), « less » (coup sec)
    poser(fx, tock(240, 0.12), t_exp, 0, None, -24)
    poser(fx, pan(tock(900, 0.08), -0.3), e("flat") - 0.01, 0, None, -22)
    poser(fx, pan(ping(1175, 0.5, 7, 0.3), 0.3), e("bulges"), 0, None, -26)
    poser(fx, glisse(0.5, 2600, 1200, 6), e("shrinks") - 0.05, 0, None, -32)
    poser(fx, pop, e("less") - 0.004, 0, 0.22, -8, fi=0.0005, fo=0.08)
    # ---- au volant : coup d'œil au rétro (glissé), clignotant (relais synchronisé sur la flèche), tête tournée, la voiture passe à droite
    poser(fx, norm(lire(f"{S}/pack_v2/norm/trans_small_sweep.wav")), e("regard") - 0.02, 0, 0.5, -26, fi=0.005, fo=0.1)
    poser(fx, pan(norm(lire(f"{S}/pack_v1/norm/maison_click.wav")), -0.3), e("so") - 0.004, 0, 0.3, -10, fi=0.0005, fo=0.08)
    k = 0; tk = e("so")
    while tk < t_fin - 0.05: poser(fx, pan(relais(50 + k, k % 2 == 0), -0.2), tk, 0, None, -22); k += 1; tk = e("so") + k * P_CLIGNO
    poser(fx, norm(lire(f"{S}/pack_v2/norm/trans_short_sweep.wav")), e("tete") - 0.02, 0, 0.6, -22, fi=0.005, fo=0.1)
    pas = lire(f"{S}/pack_v2/norm/amb_passing_car_urban.wav"); pas = pas[:int(2.4 * SR)] / rms(pas[:int(2.4 * SR)])
    poser(fx, pan(pas, 0.6), e("head") - 0.4, 0, None, -28, fi=0.3, fo=0.5)
    # ---- fin : « Never » : la bande vide ; « only » : la gravure s'allume ; accord de fin
    poser(fx, tock(240, 0.12), t_fin, 0, None, -24)
    poser(fx, pan(dry, -0.4), e("never") - 0.01, 0, 0.3, -18, fi=0.0005, fo=0.08)
    poser(fx, ping(1568, 0.9, 5, 0.4), e("only") - 0.02, 0, None, -22); poser(fx, ping(2093, 0.9, 5, 0.3), e("only") + 0.08, 0, None, -26)
    poser(fx, ping(1320, 1.4, 2.5, 0.5), e("side") + 0.35, 0, None, -17); poser(fx, ping(1760, 1.4, 2.5, 0.5), e("side") + 0.5, 0, None, -19)
    # ---- musique « Vastness » : nappe ; baissée pendant le pari, coupée net à la surprise puis revenue ; remontée en fin
    mu = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); mm = mu[o:o + N].copy(); mm = np.pad(mm, ((0, N - len(mm)), (0, 0))); mm /= rms(mm)
    MB = VOIX_DB - 20
    musq = mm * courbe([(0, MB), (e("closerF") - 0.3, MB), (e("closerF") + 0.3, MB - 7), (e("same") - 0.02, MB - 7), (e("same"), -80), (e("same") + 0.6, -80),
                        (e("same") + 1.4, MB), (e("side"), MB), (e("side") + 0.4, MB + 5), (DUR - 0.6, MB + 5), (DUR, -90)], T)[:, None]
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
