#!/usr/bin/env python3
"""Bande-son du Reel « le pot d'échappement sous la neige » (essais/pot_pelle/film.html, en_ep123_shovelco).
Règle de h du 3/12 : aucun son de synthèse ; enregistrements Mixkit seulement (tools/sons_mixkit.py → /mnt/project-files/son/en_ep123_shovelco/,
provenance episodes/en_ep123_shovelco/sons.json). Nappe : vent d'hiver, musique tendue très basse (Silent Descent). Gestes : le chasse-neige la nuit, le grattoir sur le pare-brise, les portières, la pelle sur le pot, le contact et le ralenti, le ventilateur du chauffage, le feu de cheminée, un cœur lent quand les enfants
s'endorment, le papier du rapport, une note par case cochée, un souffle à chaque coupe.
  python3 essais/pot_pelle/voix/montage.py B && node tools/rendu_html.mjs … --timeline essais/pot_pelle/timeline.json && python3 essais/pot_pelle/son.py <sortie.wav>"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep123_shovelco"
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y


def rec(nom, mono=False): return lire(f"{SON}/{nom}", mono=mono)


def attaque(x, seuil=0.15):
    m = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    return int(np.argmax(m > seuil * m.max())) / SR


def choc(piste, nom, t, gain, dur=None, lo=None, hi=None):
    x = rec(nom); a = attaque(x)
    if lo or hi: x = bande(x, lo, hi)
    poser(piste, x, t - 0.005, a, a + dur if dur else None, gain, fi=0.001, fo=0.08)


def plein(x):
    x = st(x)
    return boucle(x, 0.3, len(x) / SR - 0.3, N) if len(x) < N + int(0.6 * SR) else x[:N]


def nappe(nom, lo, hi, gdb, env, skip=0.0):
    x = bande(plein(rec(nom)[int(skip * SR):]), lo, hi); x /= rms(x)
    return x * (db(gdb - 6) * env)[:, None]


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    dedans = lambda a, b: ss(a - 0.05, a + 0.1, T) * (1 - ss(b - 0.1, b + 0.05, T))
    # ---- vent d'hiver tout le film (plus bas dans les plans rapprochés)
    proche = dedans(e("cut", 1), e("cut", 2)) + dedans(e("cut", 5), e("cut", 6)) + dedans(e("cut", 6), e("cut", 7)) + dedans(e("cut", 9), e("cut", 10))
    amb += nappe("vent_hiver.wav", 80, 5000, -29, 1 - 0.5 * proche)
    # ---- musique tendue, très basse, qui monte un peu au chiffre puis s'efface avant la boucle
    amb += nappe("musique.mp3", 40, 12000, -31, (1 + 0.5 * dedans(e("after"), e("never"))) * (1 - ss(DUR - 1.5, DUR, T)), skip=2)
    # ---- le chasse-neige qui passe la nuit (début) et revient (fin, boucle)
    cam = nappe("camion.wav", 40, 7000, -24, ss(0, 0.4, T) * (1 - ss(e("cut") - 1.2, e("cut") + 0.2, T)) + ss(e("plowEnd") + 1.2, DUR - 0.3, T) * 0.8, skip=1)
    amb += cam
    for t0 in (0.9, 1.9, 2.8):
        x = bande(rec("pas_neige.wav"), 100, 6000); a = attaque(x); poser(fx, x, t0, a, a + 0.5, -21, fi=0.01, fo=0.2)
    # ---- contact et ralenti ; étouffé dans les plans rapprochés ; coupé à la fin
    choc(fx, "contact.wav", e("start") - 0.15, -17, 1.2)
    on = ss(e("start"), e("start") + 0.5, T) * (1 - ss(e("plowEnd"), e("plowEnd") + 0.8, T))
    amb += nappe("moteur_ralenti.wav", 35, 900, -29, on * (1 - 0.6 * proche), skip=2)
    amb += nappe("ventilo.wav", 150, 6000, -34, ss(e("crank") - 0.2, e("crank") + 0.4, T) * (1 - ss(e("plowEnd"), e("plowEnd") + 0.5, T)) * (0.4 + 0.6 * proche), skip=1)
    # ---- les portières : les enfants montent, puis ressortent
    choc(fx, "portiere.wav", e("kids") - 0.25, -19, 0.6)
    choc(fx, "portiere.wav", e("never") - 0.1, -20, 0.6)
    # ---- le grattoir sur le pare-brise (fort en gros plan, lointain ensuite)
    for k, t0 in enumerate(EV["scrape"]):
        x = bande(rec("grattoir.wav" if k % 2 else "grattoir_plastique.wav"), 900, 9000); a = attaque(x); poser(fx, x, t0, a, a + 0.24, -18, fi=0.01, fo=0.06)
    for k, t0 in enumerate(EV["scrapeFar"]):
        x = bande(rec("grattoir.wav" if k % 2 else "grattoir_plastique.wav"), 1200, 6000); a = attaque(x); poser(fx, x, t0, a, a + 0.22, -28, fi=0.01, fo=0.06)
    # ---- le gaz qui passe par les joints : un souffle sourd
    choc(fx, "whoosh_leger.wav", e("gaps") - 0.1, -24, lo=150, hi=2500)
    # ---- un cœur lent quand les enfants s'endorment
    amb += nappe("coeur_lent.wav", 30, 400, -26, ss(e("headache"), e("sleepy"), T) * (1 - ss(e("after") - 0.4, e("after"), T)))
    # ---- le rapport qui tombe sur l'écran
    choc(fx, "papier.wav", e("after") + 0.05, -19, 0.6)
    # ---- le pot dégagé à la main, la bouffée qui ressort
    for k in range(4):
        x = bande(rec("pelle.wav"), 300, 8000); a = attaque(x); poser(fx, x, e("clear") - 0.1 + k * 0.28, a, a + 0.3, -23, fi=0.005, fo=0.08)
    choc(fx, "whoosh.wav", e("freed") - 0.15, -22, lo=200)
    # ---- une note par case cochée
    for k in ("pipe", "engine2", "kids2"):
        choc(fx, "confirmation.wav", e(k) + 0.02, -23)
    # ---- un souffle à chaque coupe
    for k, t0 in enumerate(EV["cut"]):
        choc(fx, "whoosh.wav" if k in (1, 6, 7, 9) else "whoosh_leger.wav", t0 - 0.18, -22 if k in (1, 6, 7, 9) else -26)
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx, amb_db=-5, fx_db=-2)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = amb + fx + voixm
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
