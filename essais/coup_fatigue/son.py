#!/usr/bin/env python3
"""Bande-son du Reel « coup de fatigue : la vitre ouverte ne réveille pas » (essais/coup_fatigue/film.html, en_ep113_drowsy).
Règle du 3/12 (h, après le pot : « Les bruitages sont horribles ») : aucun son de synthèse. Tout vient d'enregistrements Mixkit
(Mixkit Sound Effects / Stock Music Free License, sans crédit), pris par tools/sons_mixkit.py dans /mnt/project-files/son/en_ep113_drowsy/,
provenance dans episodes/en_ep113_drowsy/sons.json. Ici on ne fait que poser, filtrer, boucler et mixer.
Partition, lue dans timeline.json : l'autoroute (camion qui roule, filtré comme entendu de l'habitacle) ; le clic de la commande et le
moteur de vitre (window), puis l'air froid jusqu'à l'aire ; la radio (« The Long Road », Mixkit) basse puis montée d'un coup (radio) ;
quand les paupières se ferment (shut) tout s'étouffe, un battement de cœur ; la bande rugueuse (rumble) : le moteur de quad haché à
80 Hz et le roulement d'un coup plus fort ; souffles de la vue d'en haut (aerial, back) ; le clignotant (tic d'horloge, blink) ;
l'aire (park) : plus de route, le gobelet, le doigt sur l'écran, le réveil du minuteur (ring).
  node tools/rendu_html.mjs essais/coup_fatigue/film.html /tmp/x.mp4 --timeline essais/coup_fatigue/timeline.json --frames 0 --out /tmp/f
  python3 essais/coup_fatigue/voix/montage.py D && python3 essais/coup_fatigue/son.py essais/coup_fatigue/mix.wav"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = e("end"); N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y


SON = "/mnt/project-files/son/en_ep113_drowsy"
def rec(nom, mono=False): return lire(f"{SON}/{nom}", mono=mono)


def boucle_n(x, n):
    x = st(x) if x.ndim == 1 else x
    return boucle(x, 0.2, len(x) / SR - 0.2, n) if len(x) < n + int(0.5 * SR) else x[:n]


def etouffe(x, k):
    """Étouffe progressivement (k de 0 à 1) : passe-bas qui descend, comme quand on s'endort."""
    lo = bande(x, None, 450); return x * (1 - k)[:, None] + lo * k[:, None]


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    t_win, t_rad, t_shut, t_rum, t_aer, t_back, t_blink, t_park = e("window"), e("radio"), e("shut"), e("rumble"), e("aerial"), e("back"), e("blink"), e("park")
    t_cup, t_tap, t_ring = e("cup"), e("tap"), e("ring")
    roule = 1 - ss(t_park - 0.25, t_park + 0.15, T)                                       # on roule jusqu'à l'aire
    sommeil = ss(t_shut - 0.5, t_shut + 0.2, T) * (1 - ss(t_rum - 0.02, t_rum, T))        # le noir : tout s'étouffe
    # ---- l'autoroute, entendue de l'habitacle : le camion qui roule, sans ses aigus
    route = bande(boucle_n(rec("route_camion.wav"), N), 50, 1600); route /= rms(route)
    route *= (db(-27) * roule * (1 - 0.5 * sommeil))[:, None]
    # ---- l'air froid par la vitre ouverte
    air = boucle_n(rec("vent_froid_interieur.wav"), N); air = bande(air, 120, 9000); air /= rms(air)
    air *= (db(-26) * ss(t_win + 0.1, t_win + 0.8, T) * roule * (1 - 0.6 * sommeil))[:, None]
    # ---- la radio : basse au début, montée d'un coup, étouffée dans le noir, coupée à l'aire ; on l'entend par le haut-parleur de la portière
    rad_ = rec("radio_long_road.mp3")[int(8 * SR):int(8 * SR) + N]; rad_ = bande(rad_, 140, 7000); rad_ /= rms(rad_)
    rad_ *= (courbe([(0, -40), (t_rad, -40), (t_rad + 0.45, -21), (DUR, -21)], T) * db(-8 * sommeil) * roule)[:, None]
    amb += etouffe(route + air + rad_, sommeil)
    poser(fx, rec("commande_clic.wav"), t_win - 0.06, 0, 0.3, -14, fi=0.0005, fo=0.05)
    poser(fx, rec("vitre_moteur.wav"), t_win - 0.1, 0.1, 1.0, -20, fi=0.01, fo=0.15)
    poser(fx, rec("commande_clic.wav"), t_rad, 0, 0.3, -18, fi=0.0005, fo=0.05)
    # ---- dans le noir : un battement de cœur, deux fois
    for k in range(2): poser(fx, rec("battement.wav"), t_shut + 0.3 + k * 0.85, 0, None, -10)
    # ---- la bande rugueuse : le moteur de quad haché à 80 Hz (les rainures), et le roulement qui éclate
    q = rec("moteur_atv.wav")[int(10 * SR):int(11.2 * SR)]; u = np.arange(len(q)) / SR
    q = q * (0.35 + 0.65 * (np.sin(2 * np.pi * 80 * u) > 0))[:, None] * (ss(0, 0.02, u) * (1 - ss(0.75, 1.15, u)))[:, None]
    q = bande(q, 40, 3000); poser(fx, q / rms(q), t_rum - 0.02, 0, None, -9, fi=0.002, fo=0.2)
    poser(fx, bande(rec("route_camion.wav")[int(2 * SR):int(3.2 * SR)], 40, 2500) * 3, t_rum - 0.02, 0, None, -6, fi=0.002, fo=0.3)
    # ---- la vue d'en haut : souffles d'entrée et de sortie
    poser(fx, rec("souffle_tournant.wav"), t_aer - 1.0, 0, None, -12)
    poser(fx, rec("souffle_grave.wav"), t_back - 0.6, 2.8, 4.4, -14, fi=0.2, fo=0.4)
    # ---- le clignotant : le tic de l'horloge, à son rythme
    tic = rec("tic_horloge.wav")[int(0.08 * SR):int(0.3 * SR)]
    tk = t_blink
    while tk < t_park - 0.05: poser(fx, tic, tk, 0, None, -12 if int((tk - t_blink) / 0.38) % 2 == 0 else -15, fi=0.001, fo=0.03); tk += 0.38
    # ---- l'aire : le gobelet, l'écran, le réveil
    poser(fx, rec("plastique_coup.wav"), t_cup - 0.07, 0, None, -4)
    poser(fx, rec("ecran_clic.wav"), t_tap, 0, 0.3, -14)
    poser(fx, rec("reveil_bip.wav"), t_ring, 0, DUR - t_ring, -14, fi=0.001, fo=0.1)
    calme = bande(boucle_n(rec("vent_froid_interieur.wav"), N), 100, 900); calme /= rms(calme)
    amb += calme * (db(-46) * ss(t_park, t_park + 0.4, T))[:, None]
    musq = np.zeros((N, 2))
    # ---- voix
    fv = f"{H}/voix/voix_montee.wav"
    vx = lire(fv, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx, amb_db=-5, fx_db=-2)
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
