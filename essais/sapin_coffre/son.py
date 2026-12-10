#!/usr/bin/env python3
"""Bande-son du Reel « le sapin et le coffre ouvert » (essais/sapin_coffre/film.html, en_ep146_treetrunk).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (Mixkit Sound Effects Free License, sans crédit ;
musique : Mixkit Stock Music Free License), pris par tools/sons_mixkit.py dans /mnt/project-files/son/en_ep146_treetrunk/,
provenance dans episodes/en_ep146_treetrunk/sons.json. Ici on ne fait que couper, filtrer, boucler, poser et mixer.
Partition (instants lus dans timeline.json, écrit par le rendu) :
  1 dehors : vent d'hiver, la route, le moteur ; la musique de nuit entre dès 0 s, sous la voix.
  2-3 dedans : la même route, étouffée ; le cœur qui cogne sur « head » et « pounding » ; la boule de Noël qui tombe.
  4 arrêt sur image : tout se tait d'un coup (musique comprise) ; le balayage monte sur un souffle.
  5 la coupe : le vent relatif ; deux tourbillons sur « swirls » et « swirled » ; le grondement du pot ; sur « No color » le vent s'éteint.
  6-8 dedans, calme : la page de la notice ; le clic de l'air extérieur, le cran de la molette, la soufflerie qui monte.
  9-10 la portière à la maison, les pas dans la neige, la musique revient ; dehors à nouveau, l'an prochain.
  python3 essais/sapin_coffre/voix/montage.py A107 && node tools/rendu_html.mjs ... --timeline essais/sapin_coffre/timeline.json \
    && python3 essais/sapin_coffre/son.py essais/sapin_coffre/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep146_treetrunk"
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y


def rec(nom, mono=False): return lire(f"{SON}/{nom}", mono=mono)


def attaque(x, seuil=0.15):
    m = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    return int(np.argmax(m > seuil * m.max())) / SR


def choc(piste, nom, t, gain, dur=None, lo=None, hi=None):
    x = rec(nom); a = attaque(x)
    if lo or hi: x = bande(x, lo, hi)
    poser(piste, x, t - 0.005, a, a + dur if dur else None, gain, fi=0.001, fo=0.08)


def lit(x, n, depuis=0.0):
    """Une piste continue de n échantillons : bouclée si l'enregistrement est trop court, normalisée en RMS."""
    x = st(x)[int(depuis * SR):]
    x = boucle(x, 0.2, len(x) / SR - 0.2, n) if len(x) < n + int(0.5 * SR) else x[:n]
    x = np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n]
    return x / rms(x)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2)); mus = np.zeros((N, 2))
    s2, frz, sc0, sc1, s5, s6, s7, s8, s9, s10 = (e(k) for k in ("s2", "frz", "scan0", "scan1", "s5", "s6", "s7", "s8", "s9", "s10"))
    dehors = (1 - ss(s2 - 0.3, s2 + 0.1, T)) + ss(s10 - 0.1, s10 + 0.2, T)
    dedans = ss(s2 - 0.1, s2 + 0.3, T) * (1 - ss(frz - 0.02, frz + 0.03, T)) + ss(s6 - 0.05, s6 + 0.2, T) * (1 - ss(s9 - 0.1, s9 + 0.1, T))
    coupe = ss(s5 - 0.1, s5 + 0.3, T) * (1 - ss(s6 - 0.1, s6, T))
    maison = ss(s9, s9 + 0.2, T) * (1 - ss(s10 - 0.1, s10 + 0.1, T))
    # ---- la route et le moteur : clairs dehors, étouffés dedans
    route = lit(rec("route.wav"), N)
    amb += bande(route, 60, 4000) * (db(-34) * dehors)[:, None] + bande(route, 40, 500) * (db(-31) * dedans)[:, None]
    mot = lit(bande(rec("moteur.wav"), 35, 300), N, 2.0)
    amb += mot * (db(-40) * (dehors + dedans))[:, None]
    # ---- le vent d'hiver dehors, et le vent relatif de la coupe (il s'éteint sur « No color »)
    vent = lit(rec("vent_hiver.wav"), N)
    sans_couleur = 1 - 0.85 * ss(e("w_nocolor") - 0.1, e("w_nocolor") + 0.6, T)
    amb += vent * (db(-33) * dehors + db(-29) * coupe * sans_couleur + db(-38) * maison)[:, None]
    amb += bande(vent, 200, 2500) * (db(-30) * ss(sc0, sc1, T) * (1 - ss(s5 + 0.2, s5 + 0.6, T)))[:, None]   # le balayage
    # ---- la musique de nuit : de 0 s jusqu'à l'arrêt sur image (coupée net), puis de retour à la maison
    m = lit(rec("musique_nuit.mp3"), N)
    m_env = db(-30) * (1 - ss(frz - 0.01, frz + 0.02, T)) * (1 - 0.4 * dedans) + db(-31) * ss(s9 - 0.05, s9 + 0.6, T)
    mus += m * m_env[:, None]
    # ---- 1 : le tintement du début (le crépuscule de Noël)
    choc(fx, "noel_tons.wav", 0.02, -29, 2.5)
    # ---- 2 : le cœur qui cogne
    th = EV["thump"]
    for k, t in enumerate(th): choc(fx, "coeur_lent.wav", t + 0.05, -12 - 2 * k, 0.55, hi=900)
    # ---- 3 : la boule de Noël tombe et rebondit au sol
    choc(fx, "cloche_noel.wav", e("orn_drop") + 0.45, -19, 0.45)
    # ---- 5 : les tourbillons, le grondement du pot quand les gaz partent
    choc(fx, "tourbillon.wav", e("w_swirls") - 0.1, -17, 1.6)
    choc(fx, "tourbillon.wav", e("w_swirled") - 0.15, -16, 1.8)
    poser(fx, bande(rec("moteur.wav"), 40, 220), e("w_exhaust") - 0.2, 3.0, 6.0, -22, fi=0.3, fo=0.8)
    # ---- 7 : la page de la notice
    choc(fx, "page.wav", s7 + 0.08, -11, 0.8)
    # ---- 8 : l'air extérieur, la molette, la soufflerie qui monte
    choc(fx, "clic.wav", e("press") + 0.11, -7, 0.3)
    choc(fx, "clac.wav", e("knob") + 0.05, -10, 0.3)
    choc(fx, "clac.wav", e("knob1") - 0.1, -12, 0.3)
    ven = lit(rec("ventilation.wav"), N, 1.0)
    souffle = (db(-40) + (db(-27) - db(-40)) * ss(e("knob"), e("knob1"), T)) * ss(e("press") - 0.05, e("press") + 0.3, T) * (1 - ss(s9 - 0.15, s9, T))
    amb += bande(ven, 150, 6000) * souffle[:, None]
    # ---- 9 : la portière, les pas dans la neige
    choc(fx, "portiere_ferme.wav", s9 + 0.02, -17, 1.0)
    poser(fx, rec("pas_neige.wav"), s9 + 0.35, 0.3, 0.3 + (s10 - s9) - 0.3, -23, fi=0.05, fo=0.2)
    # ---- voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ecrire_musique(mus, H)
    amb += mus
    ducking(amb, fx, vx, amb_db=-8, fx_db=-4)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = amb + fx + voixm
    mix[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    mix = mix / np.abs(mix).max() * db(-1.5)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    lufs = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    gain = -14 - lufs
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={gain}dB,aresample=192000,alimiter=limit=0.70:attack=0.5:release=40:level=disabled,aresample=48000", sortie], check=True)
    os.remove(tmp); print(sortie, f"(gain {gain:+.1f} dB)")


if __name__ == "__main__":
    main()
