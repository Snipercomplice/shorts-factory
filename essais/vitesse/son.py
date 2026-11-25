#!/usr/bin/env python3
"""Bande-son du Reel « 20 ou 30 » (essais/vitesse/film.html) : rue de nuit, ballon qui rebondit, deux moteurs (gauche : elle,
droite : moi), clic sur chaque vitesse dite, le son tombe au quasi-silence pendant le pari (« how fast am I still going? »),
rembobinage au replay, éclat sur le ballon vu, crissement au freinage, coup brillant et sec quand je passe sa ligne (27),
puis silence ; le 27 se pose (tock) ; sa ligne d'arrêt file (glissé) ; 9 m / 12 m (clics) ; la musique revient sur la fin.
Plage visée ≥ 30 dB (p95−p10), ≥ 2 s sous −40 dB avant la réponse.
Sons : /mnt/project-files/son/ (pack_v2 = Mixkit SFX Free ; pack_v1 = synthèse maison / CC0) ; musique Mixkit (licence Stock Music Free).
  node tools/rendu_html.mjs essais/vitesse/film.html /tmp/x.mp4 --timeline essais/vitesse/timeline.json --frames 0 --out /tmp/f
  python3 essais/vitesse/voix/montage.py && python3 essais/vitesse/son.py essais/vitesse/mix.wav"""
import sys, os, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15


def pan(x, p):   # p de −1 (gauche) à 1 (droite)
    x = np.asarray(x, float); x = x if x.ndim == 2 else np.stack([x, x], 1)
    g = (p + 1) * np.pi / 4; return np.stack([x[:, 0] * np.cos(g) * 1.41, x[:, 1] * np.sin(g) * 1.41], 1)


def moteur(f0, n, seed):
    rng = np.random.default_rng(seed); u = np.arange(n) / SR
    wob = 1 + 0.01 * np.sin(2 * np.pi * 0.7 * u + seed)
    y = sum(np.sin(2 * np.pi * f0 * k * np.cumsum(wob) / SR) / k ** 1.3 for k in range(1, 7))
    y = y + 0.4 * bande(rng.standard_normal(n), 60, 400)
    return bande(y, 30, 900)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    t_how, t_rep, t_see, t_brk, t_hit = e("how"), e("replay"), e("see"), e("brake"), e("hit")
    t_there, t_before, t_aveu = e("there"), e("before"), e("aveu")
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    # ---- rue de nuit : grondement + trafic lointain ; quasi-silence pendant le pari ; coupé net au choc, revient doucement
    rng = np.random.default_rng(3); br = np.cumsum(rng.standard_normal((N, 2)), 0); br -= moyenne(br[:, 0], int(0.5 * SR))[:, None]
    br = bande(br, 30, 240); br /= rms(br)
    traf = boucle(bande(lire(f"{S}/pack_v2/norm/amb_city_light_traffic.wav"), 80, 4000), 1.0, 12.0, N, 1.0); traf /= rms(traf)
    route = br * 0.6 + traf * 0.4
    amb += route * courbe([(0, -44), (t_how - 0.3, -44), (t_how + 0.8, -50), (t_rep - 0.05, -50), (t_rep + 0.3, -44), (t_hit - 0.02, -44),
                           (t_hit + 0.03, -90), (t_hit + 1.6, -90), (t_there, -56), (DUR - 0.3, -50), (DUR, -90)], T)[:, None]
    # ---- deux moteurs : elle à gauche (plus grave), moi à droite ; ralentis (hauteur plus basse) pendant le replay
    for side, f0, sd, lv in ((-0.75, 31, 1, -40), (0.75, 39, 2, -38)):
        m = pan(moteur(f0, N, sd), side); m /= rms(m)
        stop = t_hit if side > 0 else t_there
        amb += m * courbe([(0, lv), (t_how - 0.2, lv), (t_how + 0.6, -80), (t_rep, -80), (t_rep + 0.4, lv - 4), (stop - 0.05, lv - 6), (stop + 0.05, -90), (DUR, -90)], T)[:, None]
    # ---- ballon : rebonds jusqu'au lâcher, puis il file
    for tb in EV.get("rebond", []):
        poser(fx, pan(tock(180, 0.09), 0.6) + pan(tock(180, 0.09), -0.6), tb, 0, None, -26)
    # ---- les mots qui allument une image : lueur sur l'enfant, clic sur chaque vitesse dite, tic sur « how fast »
    clic = norm(bande(lire(f"{S}/pack_v2/norm/ui_type_soft_click.wav"), 300, 6000))
    poser(fx, ping(1320, 0.5, 8, 0.3), e("kid"), 0, None, -30)
    poser(fx, pan(clic, -0.6), e("vingt") - 0.004, 0, 0.3, -18, fi=0.0005, fo=0.1)
    poser(fx, pan(clic, 0.6), e("trente") - 0.004, 0, 0.3, -18, fi=0.0005, fo=0.1)
    poser(fx, pan(ping(1760, 0.35, 12, 0.3), 0.5), t_how, 0, None, -24)
    # ---- le pari : tic-tac très bas, rien d'autre (le silence tient)
    tick = norm(lire(f"{S}/pack_v1/norm/alt_tick_cc0_1.wav"))
    k = 0
    for tt in np.arange(e("going") + 0.5, t_rep - 0.2, 0.5):
        poser(fx, pan(tick, 0.3 if k % 2 else -0.3), tt, 0, 0.2, -24, fi=0.001, fo=0.05); k += 1
    # sous le pari : un grave tenu (on entend que le film retient son souffle, pas que le son a sauté ; relecture 25/11)
    nd = int((t_rep - e("going")) * SR); ud = np.arange(nd) / SR
    dr = bande(np.random.default_rng(11).standard_normal(nd), 50, 180) + 0.6 * np.sin(2 * np.pi * 55 * ud)
    dr = np.stack([dr, dr], 1); dr /= rms(dr)
    poser(fx, dr, e("going"), 0, None, -42, fi=0.6, fo=0.25)
    # … et un souffle tenu au-dessus de 300 Hz (le haut-parleur du téléphone ne rend pas le grave : relecture 3)
    sf = bande(np.random.default_rng(12).standard_normal((nd, 2)), 500, 3500) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.7 * ud))[:, None]
    sf += 0.25 * np.stack([np.sin(2 * np.pi * 880 * ud), np.sin(2 * np.pi * 1321 * ud)], 1)
    sf /= rms(sf)
    poser(fx, sf, e("going"), 0, None, -38, fi=0.8, fo=0.3)
    # ---- replay : éclat sur le ballon vu (pas de rembobinage : le silence du pari tient jusqu'au replay)
    poser(fx, ping(2100, 0.45, 9, 0.3), t_see, 0, None, -26)
    # ---- freinage : crissement des deux côtés (ralenti : grave), le mien coupé au choc
    for side, fin, sd in ((-0.6, t_there, 4), (0.6, t_hit, 5)):
        n = int((fin - t_brk) * SR); u = np.arange(n) / SR
        rz = np.random.default_rng(sd).standard_normal(n)
        sq = bande(rz, 900, 2600) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * u)) + 0.5 * np.sin(2 * np.pi * (1150 + 40 * np.sin(2 * np.pi * 3 * u)) * u)
        sq *= np.clip(u / 0.12, 0, 1); sq = pan(sq, side); sq /= rms(sq)
        poser(fx, sq, t_brk, 0, None, -44, fi=0.05, fo=0.02 if side > 0 else 0.4)
    # ---- le choc gelé : coup sec et brillant, sub, puis plus rien
    pop = norm(lire(f"{S}/pack_v2/norm/list_hard_pop_click.wav")); sub = norm(lire(f"{S}/pack_v1/norm/impact_2_movie_sub.wav"))
    poser(fx, pop, t_hit - 0.004, 0, 0.22, 2, fi=0.0005, fo=0.08)
    poser(fx, ping(2300, 0.5, 8, 0.4), t_hit, 0, None, -14)
    poser(fx, sub, t_hit, 0, 0.7, -7, fi=0.002, fo=0.4)
    # ---- le 27 vole et se pose
    poser(fx, whoosh(0.6, 400, 3000, seed=7), t_hit + 0.1, 0, None, -30); poser(fx, tock(520, 0.12), e("pose27") - 0.004, 0, None, -16); poser(fx, pan(clic, 0.0), e("pose27") - 0.004, 0, 0.2, -14, fi=0.0005, fo=0.08)
    # ---- elle s'arrête : petit à-coup de suspension ; sa ligne file jusqu'à ma voie
    poser(fx, pan(tock(110, 0.2), -0.5), t_there - 0.02, 0, None, -22)
    poser(fx, pan(norm(lire(f"{S}/pack_v2/norm/trans_tech_slide.wav")), 0.2), t_there + 0.05, 0, 0.8, -26, fi=0.01, fo=0.2)
    # ---- 9 m / 12 m
    poser(fx, pan(clic, 0.4), e("nine") - 0.004, 0, 0.3, -18, fi=0.0005, fo=0.1)
    poser(fx, whoosh(0.5, 300, 2400, seed=8), e("twelve") - 0.25, 0, None, -30)
    poser(fx, pan(clic, 0.1), e("twelve") + 0.5, 0, 0.3, -18, fi=0.0005, fo=0.1)
    # ---- musique : présente dès 0 s, retirée au pari, absente au choc, revient avec « Before my foot », monte sur l'aveu
    mu = lire(f"{S}/fr_long_01_monoxyde/music_mk114_kodama_night_town.mp3"); o = int(9.0 * SR); mm = mu[o:o + N].copy()
    mm = np.pad(mm, ((0, N - len(mm)), (0, 0))); mm /= rms(mm)
    MB = VOIX_DB - 20
    musq = mm * courbe([(0, MB), (t_how - 0.4, MB), (t_how + 0.4, -80), (t_before - 0.3, -80), (t_before + 1.5, MB - 4), (t_aveu, MB - 2), (DUR - 0.4, MB), (DUR, -90)], T)[:, None]
    # ---- fin : carillon doux
    poser(fx, ping(1320, 0.9, 4, 0.5), DUR - 1.2, 0, None, -28); poser(fx, ping(1760, 1.0, 4, 0.5), DUR - 1.05, 0, None, -30)
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-4, fx_db=-3)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    # écriture sans compression de dynamique (pas de loudnorm dynamique : la plage du pari doit survivre)
    mix = mix / np.abs(mix).max() * db(-1.5)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    lufs = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    gain = -14 - lufs
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={gain}dB,aresample=192000,alimiter=limit=0.79:attack=0.5:release=40:level=disabled,aresample=48000", sortie], check=True)
    os.remove(tmp); print(sortie, f"(gain {gain:+.1f} dB)")


if __name__ == "__main__":
    main()
