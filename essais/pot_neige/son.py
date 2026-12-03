#!/usr/bin/env python3
"""Bande-son du Reel « le pot d'échappement sous la neige » (essais/pot_neige/film.html).
Tout est synthétisé ici (numpy) : ce projet n'a ni la banque Mixkit ni le réseau (3/12). Aucun enregistrement, aucun crédit,
aucune musique du commerce. Le film peut sortir sans narratrice (pas de clé de voix ici) : la bande-son porte alors seule,
sans creux sous les mots.
Partition, lue dans timeline.json : nuit de neige (vent feutré) et ralenti de NOTRE voiture, étouffé tant que le pot est bouché ;
coups de pelle dans la neige (scoop, wheel) ; à « the problem », deux coups sourds : les bouffées qui butent dans la neige ;
la plaque du toit qui glisse et s'écrase (roof, slab), la neige des portes (doors) ; à « Then » tout se retire, un battement
de cœur monte ; la pelle tombe (drop) ; note grave sur le pot bouché (pipe), un grain qui s'élève avec le monoxyde (co) ;
trois coups de pelle pressés (dig), le pot crache (free) et le ralenti s'ouvre ; la portière (door) ; deux notes quand elle
refait coucou (wave).
  node tools/rendu_html.mjs essais/pot_neige/film.html muet.mp4 --timeline essais/pot_neige/timeline.json
  python3 essais/pot_neige/son.py essais/pot_neige/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
st = lambda y: np.stack([y, y], 1)


def pelle(dur=0.34, seed=1, grave=1.0):
    """Un coup de pelle dans la neige : la lame entre (crissement serré), puis la neige se tasse (grave court)."""
    n = int(dur * SR); u = np.arange(n) / SR; rng = np.random.default_rng(seed)
    y = bande(rng.standard_normal(n), 900, 5200) * (0.55 + 0.45 * np.sin(2 * np.pi * (38 + 10 * rng.random()) * u) ** 2) * ss(0, 0.02, u) * np.exp(-u * 9)
    y += 0.5 * grave * bande(rng.standard_normal(n), 250, 800) * np.exp(-u * 16) / 0.35
    return st(y / np.abs(y).max())


def jet(dur=0.5, seed=2):
    """La neige lancée : un souffle doux qui retombe en grésil."""
    n = int(dur * SR); u = np.arange(n) / SR; rng = np.random.default_rng(seed)
    y = bande(rng.standard_normal(n), 1400, 6500) * np.sin(np.pi * np.clip(u / dur, 0, 1)) ** 2 * (0.7 + 0.3 * rng.random(n))
    return st(y / np.abs(y).max())


def paquet(dur=0.5, seed=3):
    """Un paquet de neige qui s'écrase : coup sourd et souffle bref."""
    n = int(dur * SR); u = np.arange(n) / SR; rng = np.random.default_rng(seed)
    f = 95 * (1 - 0.4 * ss(0, 0.2, u)); y = 0.12 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-u * 13) + 0.4 * np.sin(2 * np.pi * 3.6 * np.cumsum(f) / SR) * np.exp(-u * 16)
    y += 0.9 * bande(rng.standard_normal(n), 450, 4200) * np.exp(-u * 18) / 0.3 + 0.5 * np.sin(2 * np.pi * 330 * u) * np.exp(-u * 30) + 1.2 * bande(rng.standard_normal(n), 1500, 5500) * np.exp(-u * 70) / 0.3
    return st(y / np.abs(y).max())


def glisse(dur=0.7, seed=4):
    """La plaque de neige qui glisse sur la tôle du toit."""
    n = int(dur * SR); u = np.arange(n) / SR
    y = bande(np.random.default_rng(seed).standard_normal(n), 500, 3800) * ss(0, 0.5, u / dur) ** 1.5 * (1 - ss(0.85, 1, u / dur)); return st(y / np.abs(y).max())


def bouffee(dur=0.22, seed=5):
    """Une bouffée d'échappement qui bute dans la neige : un coup feutré, sans aigu (se lit sur téléphone par ses harmoniques à 300-700 Hz)."""
    n = int(dur * SR); u = np.arange(n) / SR; rng = np.random.default_rng(seed)
    y = 0.5 * np.sin(2 * np.pi * 150 * u) * np.exp(-u * 26) + 0.9 * np.sin(2 * np.pi * 310 * u + 1) * np.exp(-u * 34) + 0.5 * np.sin(2 * np.pi * 470 * u) * np.exp(-u * 40) + 0.9 * bande(rng.standard_normal(n), 350, 1500) * np.exp(-u * 30) / 0.3
    return st(y / np.abs(y).max())


def coeur(dur=0.42):
    """Un battement : deux coups graves rapprochés, avec assez d'harmoniques pour un haut-parleur de téléphone."""
    n = int(dur * SR); u = np.arange(n) / SR; y = np.zeros(n)
    for t0, a in ((0.0, 1.0), (0.16, 0.7)):
        v = np.clip(u - t0, 0, None); y += a * (0.5 * np.sin(2 * np.pi * 62 * v) + 0.8 * np.sin(2 * np.pi * 124 * v) + 0.8 * np.sin(2 * np.pi * 248 * v + 1) + 0.6 * np.sin(2 * np.pi * 372 * v) * np.exp(-v * 30) + 0.5 * np.sin(2 * np.pi * 620 * v) * np.exp(-v * 60)) * np.exp(-v * 24) * (u >= t0)
    return st(y / np.abs(y).max())


def fracas(dur=0.5, seed=6):
    """La pelle lâchée : la lame d'alu sonne (deux partiels), le manche claque dans la neige."""
    n = int(dur * SR); u = np.arange(n) / SR; rng = np.random.default_rng(seed)
    y = 0.8 * np.sin(2 * np.pi * 1180 * u) * np.exp(-u * 16) + 0.6 * np.sin(2 * np.pi * 1930 * u + 1) * np.exp(-u * 22) + 0.5 * np.sin(2 * np.pi * 640 * u) * np.exp(-u * 12)
    y += 2.0 * bande(rng.standard_normal(n), 700, 5000) * np.exp(-u * 60) / 0.3 * 0.4 + 0.2 * np.sin(2 * np.pi * 380 * u) * np.exp(-u * 18)
    y *= np.clip(u / 0.002, 0, 1); return st(y / np.abs(y).max())


def crache(dur=0.9, seed=7):
    """Le pot dégagé : la pression part d'un coup (souffle large qui s'éteint), deux battements d'échappement libres."""
    n = int(dur * SR); u = np.arange(n) / SR; rng = np.random.default_rng(seed)
    y = bande(rng.standard_normal(n), 400, 4500) / 0.3 * 0.5 * ss(0, 0.004, u) * (0.45 * np.exp(-u * 5.5) + np.exp(-u * 45)) + 0.2 * np.sin(2 * np.pi * 84 * u) * np.exp(-u * 9) + 0.5 * np.sin(2 * np.pi * 420 * u) * np.exp(-u * 40)
    return st(y / np.abs(y).max())


def portiere(seed=8):
    """La portière qu'on ouvre : la poignée (clic), le pêne qui lâche, le joint qui se décolle."""
    n = int(0.5 * SR); u = np.arange(n) / SR; rng = np.random.default_rng(seed); y = np.zeros(n)
    for t0, f, a, d in ((0.0, 1500, 1.0, 120), (0.07, 520, 1.0, 45), (0.09, 360, 0.3, 22)):
        v = np.clip(u - t0, 0, None); y += a * np.sin(2 * np.pi * f * v) * np.exp(-v * d) * (u >= t0)
    y += 1.6 * bande(rng.standard_normal(n), 600, 4500) / 0.3 * 0.4 * np.exp(-np.clip(u - 0.07, 0, None) * 50) * (u >= 0.07) + 0.25 * bande(rng.standard_normal(n), 300, 1800) * ss(0.12, 0.3, u) * (1 - ss(0.3, 0.5, u))
    return st(y / np.abs(y).max())


def ralenti(f0, etouffe):
    """Ralenti du moteur sur toute la durée ; etouffe (0..1, par échantillon) ferme les aigus : le pot est sous la neige."""
    ph = 2 * np.pi * np.cumsum(f0 * (1 + 0.012 * np.sin(2 * np.pi * 0.9 * T))) / SR
    brut = sum(np.sin(k * ph + k * k) / k for k in range(1, 34)) * (1 + 0.12 * np.sin(2 * ph / 4))
    sourd = bande(brut, 130, 620); ouvert = bande(brut, 110, 1700); sourd /= rms(sourd); ouvert /= rms(ouvert)
    return sourd * etouffe + ouvert * (1 - etouffe)


def nappe(notes, seed=2):
    """Nappe douce : sinus légèrement désaccordés, souffle lent. Notre composition (aucun droit de tiers)."""
    rng = np.random.default_rng(seed); L = np.zeros(N); R = np.zeros(N)
    for f in notes:
        for dt, ch in ((-0.25, L), (0.25, R), (0.0, L), (0.0, R)):
            ch += np.sin(2 * np.pi * (f * (1 + dt / 100)) * T + rng.random() * 6.28) * (0.75 + 0.25 * np.sin(2 * np.pi * (0.11 + 0.07 * rng.random()) * T + rng.random() * 6.28))
            ch += 0.25 * np.sin(2 * np.pi * 2 * f * T + rng.random() * 6.28)
    y = np.stack([L, R], 1); return y / rms(y)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2)); rng = np.random.default_rng(3)
    t_eng, t_then, t_drop, t_pipe, t_co, t_free, t_door, t_wave = e("engine"), e("then"), e("drop"), e("pipe"), e("co"), e("free"), e("door"), e("wave")
    digs = EV["dig"]
    # ---- la nuit : vent feutré par la neige ; il se retire quand elle ne fait plus coucou (on n'entend plus que le cœur), revient à la fin
    retrait = 1 - 0.8 * ss(t_then, t_then + 0.5, T) * (1 - ss(t_free - 0.1, t_free + 0.3, T))
    vent = bande(rng.standard_normal((N, 2)), 320, 2200) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.13 * T + 1) * np.sin(2 * np.pi * 0.31 * T))[:, None]; vent /= rms(vent)
    amb += vent * (db(-36) * retrait)[:, None]
    # ---- notre moteur : étouffé (pot bouché) jusqu'à free, mis en avant à « The engine ran fine », puis libre et plus fort
    et = 1 - ss(t_free - 0.02, t_free + 0.25, T)
    niveau = courbe([(0, -30), (t_eng - 0.3, -30), (t_eng + 0.2, -23), (t_eng + 1.4, -23), (t_eng + 2.4, -29), (t_then, -30), (t_then + 0.6, -36), (t_pipe - 0.2, -36), (t_pipe + 0.2, -27), (t_free - 0.05, -27), (t_free + 0.25, -22), (t_door, -25), (DUR - 0.25, -24), (DUR, -90)], T)
    amb += st(ralenti(27.5, et)) * niveau[:, None]
    # ---- les bouffées qui butent dans la neige : sous l'image du talus (« That was the problem »), puis sous le pot bouché
    tb = t_eng + 0.9; k = 0
    while tb < e("roof") - 0.6: poser(fx, bouffee(seed=30 + k), tb, 0, None, -15 if tb > t_eng + 1.2 else -20, fi=0.002, fo=0.05); tb += 0.48; k += 1
    tb = t_pipe - 0.1
    while tb < digs[0] - 0.2: poser(fx, bouffee(seed=50 + k), tb, 0, None, -14, fi=0.002, fo=0.05); tb += 0.48; k += 1
    # ---- la pelle : devant nous au début, aux roues ensuite ; la neige part
    poser(fx, jet(seed=19), 0.1, 0, None, -22)                                                 # le film s'ouvre au milieu d'un coup de pelle : la neige part déjà
    for i, tk in enumerate(EV.get("scoop", [])):
        loin = -7 if tk > t_eng - 0.3 else 0                                                    # la caméra est partie vers le talus : la pelle continue hors champ, plus bas
        poser(fx, pelle(seed=10 + i), tk - 0.01, 0, None, -12 + loin, fi=0.001, fo=0.06); poser(fx, jet(seed=20 + i), tk + 0.36, 0, None, -24 + loin)
    for i, tk in enumerate(EV.get("wheel", [])): poser(fx, pelle(seed=14 + i), tk - 0.01, 0, None, -13, fi=0.001, fo=0.06); poser(fx, jet(seed=24 + i), tk + 0.3, 0, None, -25)
    # ---- le toit : la plaque glisse, s'écrase sur le talus (donc sur le pot) ; les portes
    poser(fx, glisse(0.62), e("roof") - 0.02, 0, None, -19); poser(fx, paquet(0.6, 3), e("slab") - 0.01, 0, None, -8, fi=0.001, fo=0.1)
    poser(fx, paquet(0.4, 4), e("doors") + 0.02, 0, None, -13, fi=0.001, fo=0.1); poser(fx, paquet(0.4, 5), e("doors") + 0.2, 0, None, -15, fi=0.001, fo=0.1)
    # ---- elle ne fait plus coucou : une note aiguë très fine se tend, le cœur monte et accélère ; la pelle tombe
    tens = (np.sin(2 * np.pi * 1318.5 * T) + 0.5 * np.sin(2 * np.pi * 1975.5 * T + 1)) * ss(t_then, t_drop + 0.8, T) * (1 - ss(digs[0] - 0.3, digs[0], T))
    fx += st(tens) * db(-34)
    tb, per, k = t_then + 0.15, 0.62, 0
    while tb < t_free - 0.25: poser(fx, coeur(), tb, 0, None, -15 + min(k, 6) * 0.9, fi=0.002, fo=0.05); tb += per; per = max(0.4, per * 0.955); k += 1
    poser(fx, fracas(), t_drop - 0.01, 0, None, -9, fi=0.0005, fo=0.15)
    # ---- le pot bouché, puis le monoxyde qui monte dans la voiture
    poser(fx, ping(196, 1.4, 3.2, 0.6), t_pipe, 0, None, -15); poser(fx, tock(420, 0.2), t_pipe, 0, None, -13)
    nco = int(1.8 * SR); u = np.arange(nco) / SR
    gr = bande(np.random.default_rng(9).standard_normal(nco), 500, 2600) * (0.5 + 0.5 * np.sin(2 * np.pi * 17 * u) ** 2) * np.sin(np.pi * u / 1.8) ** 1.2
    poser(fx, st(gr / np.abs(gr).max()), t_co - 0.1, 0, None, -27)
    for i in range(6): poser(fx, ping(520 * 2 ** (i * 2 / 12), 0.25, 16, 0.2), t_co + 0.05 + i * 0.2, 0, None, -27)
    # ---- on dégage le pot : trois coups pressés, il crache, le ralenti s'ouvre
    for i, tk in enumerate(digs): poser(fx, pelle(0.28, 40 + i, grave=1.3), tk - 0.01, 0, None, -11 - i, fi=0.001, fo=0.05); poser(fx, jet(0.35, 44 + i), tk + 0.14, 0, None, -22)
    poser(fx, crache(), t_free - 0.005, 0, None, -3, fi=0.0005, fo=0.2)
    # ---- la portière, le coucou
    poser(fx, portiere(), t_door - 0.01, 0, None, -7, fi=0.0005, fo=0.1)
    poser(fx, ping(659.3, 1.0, 5, 0.3), t_wave + 0.02, 0, None, -17); poser(fx, ping(987.8, 1.1, 5, 0.3), t_wave + 0.14, 0, None, -19)
    # ---- nappe : la-mi très bas sous la pelle ; un demi-ton qui frotte dès « Then » ; l'accord s'ouvre quand elle refait coucou
    MB = VOIX_DB - 22
    musq = nappe([220.0, 329.63, 440.0], 2) * courbe([(0, MB), (t_then - 0.1, MB), (t_then + 0.5, -80), (DUR, -80)], T)[:, None]
    musq += nappe([220.0, 233.08, 466.16], 5) * courbe([(0, -80), (t_then, -80), (t_then + 0.8, MB + 3), (t_free - 0.1, MB + 5), (t_free + 0.15, -80), (DUR, -80)], T)[:, None]
    musq += nappe([329.63, 440.0, 554.37, 659.26], 4) * courbe([(0, -80), (t_door, -80), (t_wave + 0.3, MB + 9), (DUR - 0.3, MB + 9), (DUR, -90)], T)[:, None]
    # ---- voix (si une prise existe ; sinon le film sort en sous-titres)
    fv = f"{H}/voix/voix_montee.wav"
    if os.path.exists(fv):
        vx = lire(fv, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx))); ducking(amb, fx, vx, amb_db=-4, fx_db=-3)
        voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    else: voixm = np.zeros((N, 2)); print("sans narratrice : voix/voix_montee.wav absent, mix de bruitages et de nappe", file=sys.stderr)
    amb = bande(amb, 170, None); fx = bande(fx, 150, None)                                     # sous 150 Hz un téléphone ne joue rien : ce grave ne ferait que manger le niveau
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
