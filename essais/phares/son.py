#!/usr/bin/env python3
"""Bande-son du Reel « le voyant bleu » (essais/phares/film.html).
Habitacle de nuit (ronronnement + pneus au-dessus de 300 Hz, pour le haut-parleur du téléphone), lueur sur « blue » ;
grille : un tic par rangée de voitures ; pari : 3 · 2 · 1 (bip net + chiffre chaque seconde, R26) sur un souffle tenu ;
« Eighteen percent » : 18 petites lueurs puis un coup sec ; zoom (souffle) ; route : roulement, éclat sur le cerf vu,
crissement, choc gelé (coup sec, sub, plus de roulement) ; manette : clic franc et carillon bleu ; écran partagé :
glissé, second freinage qui s'arrête net, clic sur « 40 ft » ; musique « Kodama Night Town » ≈ −20 dB sous la voix.
Sons : /mnt/project-files/son/ (pack_v2 = Mixkit SFX Free ; pack_v1 = synthèse maison / CC0) ; musique Mixkit (Stock Music Free).
  node tools/rendu_html.mjs essais/phares/film.html /tmp/x.mp4 --timeline essais/phares/timeline.json --frames 0 --out /tmp/f
  python3 essais/phares/voix/montage.py D && python3 essais/phares/son.py essais/phares/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15


def pan(x, p):
    x = np.asarray(x, float); x = x if x.ndim == 2 else np.stack([x, x], 1)
    g = (p + 1) * np.pi / 4; return np.stack([x[:, 0] * np.cos(g) * 1.41, x[:, 1] * np.sin(g) * 1.41], 1)


def bip(f=1046, dur=0.16):   # bip net : sinus + harmonique, attaque franche
    n = int(dur * SR); u = np.arange(n) / SR
    y = (np.sin(2 * np.pi * f * u) + 0.3 * np.sin(2 * np.pi * 2 * f * u)) * np.exp(-u * 9) * np.clip(u / 0.003, 0, 1)
    return np.stack([y, y], 1)


def craquement(dur, lo, hi, seed, dec=30):   # éclat 1-5 kHz : ce que le haut-parleur du téléphone rend d'un choc
    n = int(dur * SR); u = np.arange(n) / SR
    y = bande(np.random.default_rng(seed).standard_normal(n), lo, hi) * np.exp(-u * dec) * np.clip(u / 0.001, 0, 1)
    y /= np.abs(y).max(); return np.stack([y, y], 1)


def crissement(n, seed):
    u = np.arange(n) / SR; rz = np.random.default_rng(seed).standard_normal(n)
    sq = bande(rz, 900, 2600) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * u)) + 0.5 * np.sin(2 * np.pi * (1150 + 40 * np.sin(2 * np.pi * 3 * u)) * u)
    sq *= np.clip(u / 0.12, 0, 1); sq = np.stack([sq, sq], 1); return sq / rms(sq)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    t_grille, t_zoom, t_man, t_split = e("res") - 0.05, e("zoom"), e("manette"), e("split")
    t_hit, t_push, t_react = e("contact"), e("push"), e("reactFin")
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    rng = np.random.default_rng(3)
    # ---- roulement de nuit : grave + pneus (bande 300-2500 Hz, que le téléphone rend) ; coupé net au choc
    br = np.cumsum(rng.standard_normal((N, 2)), 0); br -= moyenne(br[:, 0], int(0.5 * SR))[:, None]; br = bande(br, 30, 220); br /= rms(br)
    pn = bande(rng.standard_normal((N, 2)), 300, 2500) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.4 * T))[:, None]; pn /= rms(pn)
    route = br * 0.55 + pn * 0.45
    amb += route * courbe([(0, -40), (t_grille - 0.05, -40), (t_grille + 0.1, -52), (t_zoom - 0.1, -52), (t_zoom + 0.5, -40),
                           (t_hit - 0.02, -40), (t_hit + 0.03, -90), (t_man - 0.05, -90), (t_man + 0.05, -42), (t_split - 0.05, -42),
                           (t_split + 0.1, -44), (e("stopHi"), -46), (e("stopHi") + 0.1, -56), (DUR - 0.3, -56), (DUR, -90)], T)[:, None]
    # ---- souffle tenu au-dessus de 300 Hz pendant la grille et le pari (le film retient son souffle, sans trou)
    na = int((t_zoom - t_grille) * SR); ua = np.arange(na) / SR
    sf = bande(np.random.default_rng(12).standard_normal((na, 2)), 500, 3500) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.7 * ua))[:, None]
    sf += 0.25 * np.stack([np.sin(2 * np.pi * 880 * ua), np.sin(2 * np.pi * 1321 * ua)], 1); sf /= rms(sf)
    poser(fx, sf, t_grille, 0, None, -40, fi=0.3, fo=0.3)
    clic = norm(bande(lire(f"{S}/pack_v2/norm/ui_type_soft_click.wav"), 300, 6000))
    pop = norm(lire(f"{S}/pack_v2/norm/list_hard_pop_click.wav")); sub = norm(lire(f"{S}/pack_v1/norm/impact_2_movie_sub.wav"))
    # ---- plan 1 : lueur sur « blue » (l'anneau orange)
    poser(fx, ping(1320, 0.5, 8, 0.3), e("blue"), 0, None, -26)
    # ---- grille : un tic par rangée, de gauche à droite ; « 3,200 cars » : petit clic
    for k, tr in enumerate(EV["rang"]):
        poser(fx, pan(tock(900 + 40 * k, 0.06), -0.6 + 0.12 * k), tr, 0, None, -30)
    poser(fx, clic, e("cars") - 0.004, 0, 0.3, -22, fi=0.0005, fo=0.1)
    # ---- le pari : 3 · 2 · 1
    for k, b in enumerate([e("bip3"), e("bip2"), e("bip1")]):
        poser(fx, bip(988 if k < 2 else 1318), b - 0.004, 0, None, -16, fi=0.0005, fo=0.02)
    # ---- 18 % : dix-huit petites lueurs, puis un coup sec sur le chiffre
    for k in range(18):
        poser(fx, pan(ping(1760 + 40 * (k % 5), 0.25, 18, 0.2), -0.7 + 1.4 * ((k * 7) % 18) / 17), e("eighteen") + (k % 7) * 0.035 + 0.02 * (k // 7), 0, None, -34)
    poser(fx, pop, e("eighteen") + 0.30, 0, 0.22, -4, fi=0.0005, fo=0.08)
    # ---- zoom dans une des 82
    poser(fx, whoosh(0.7, 300, 3000, seed=7), t_zoom, 0, None, -24)
    # ---- route : le cerf entre dans la lumière (éclat), fin de réaction : crissement jusqu'au choc
    poser(fx, ping(2100, 0.45, 9, 0.3), e("three"), 0, None, -24)
    n = int((t_hit - t_react) * SR); poser(fx, crissement(n, 4), t_react, 0, None, -36, fi=0.05, fo=0.02)
    # ---- le choc gelé : coup sec et brillant, sub
    poser(fx, pop, t_hit - 0.004, 0, 0.22, 2, fi=0.0005, fo=0.08)
    poser(fx, ping(2300, 0.5, 8, 0.4), t_hit, 0, None, -14)
    poser(fx, sub, t_hit, 0, 0.7, -13, fi=0.002, fo=0.4)
    poser(fx, craquement(0.18, 1200, 5000, 21, 45), t_hit - 0.004, 0, None, -6, fi=0.0005, fo=0.05)
    poser(fx, ping(660, 1.0, 3, 0.4), t_hit + 0.5, 0, None, -34)          # résonance tenue après le choc (pas de trou)
    # ---- manette : coupe vers l'habitacle (souffle), clic franc sur « push », carillon bleu
    poser(fx, whoosh(0.4, 400, 2600, seed=5), t_man - 0.15, 0, None, -30)
    poser(fx, pan(clic, -0.3), t_push - 0.004, 0, 0.3, -6, fi=0.0005, fo=0.1)
    poser(fx, pan(craquement(0.08, 1500, 6000, 22, 55), -0.3), t_push - 0.002, 0, None, 0, fi=0.0003, fo=0.02)
    poser(fx, ping(1568, 0.8, 5, 0.4), t_push + 0.06, 0, None, -24); poser(fx, ping(2093, 0.8, 5, 0.3), t_push + 0.12, 0, None, -28)
    # ---- écran partagé : glissé ; second freinage qui s'arrête net ; « 40 ft »
    poser(fx, norm(lire(f"{S}/pack_v2/norm/trans_tech_slide.wav")), t_split, 0, 0.8, -26, fi=0.01, fo=0.2)
    poser(fx, ping(2100, 0.4, 9, 0.3), e("hiStart"), 0, None, -28)
    n = int((e("stopHi") - e("hiFrein")) * SR); poser(fx, pan(crissement(n, 5), 0.5), e("hiFrein"), 0, None, -38, fi=0.05, fo=0.05)
    poser(fx, pan(tock(120, 0.2), 0.5), e("stopHi") - 0.02, 0, None, -18)
    poser(fx, pan(clic, 0.5), e("fortyft") + 0.05, 0, 0.3, -16, fi=0.0005, fo=0.1)
    # ---- l'aveu : le 18 % revient (petit pop)
    poser(fx, norm(lire(f"{S}/pack_v2/norm/list_dry_pop.wav")), e("eighteen2") - 0.02, 0, 0.3, -18, fi=0.0005, fo=0.1)
    # ---- musique : de 0 s à la fin, baissée pendant le pari, coupée au choc, revient avec la manette
    mu = lire(f"{S}/fr_long_01_monoxyde/music_mk114_kodama_night_town.mp3"); o = int(9.0 * SR); mm = mu[o:o + N].copy()
    mm = np.pad(mm, ((0, N - len(mm)), (0, 0))); mm /= rms(mm)
    MB = VOIX_DB - 20
    musq = mm * courbe([(0, MB), (e("how") - 0.3, MB), (e("how") + 0.3, MB - 6), (e("eighteen"), MB - 6), (e("eighteen") + 0.4, MB),
                        (t_hit - 0.02, MB), (t_hit + 0.05, -80), (t_man, -80), (t_push + 0.2, MB - 2), (e("sworn"), MB), (DUR - 0.4, MB), (DUR, -90)], T)[:, None]
    poser(fx, ping(1320, 0.9, 4, 0.5), DUR - 1.2, 0, None, -28); poser(fx, ping(1760, 1.0, 4, 0.5), DUR - 1.05, 0, None, -30)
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
