#!/usr/bin/env python3
"""Bande-son du Reel « les phares ternis » (film.html, en_ep144_cloudylights). Instants = timeline.json exportée par la scène
(node tools/rendu_html.mjs essais/cloudylights/film.html muet.mp4 --timeline essais/cloudylights/timeline.json).
Recette V2 : la voix au-dessus de tout ; musique de 0 à 3 s, puis fondu réel jusqu'au silence ; un sting d'une seconde au
plus à la réponse ; des bruitages qui informent seulement. Tout vient de Mixkit (episodes/en_ep144_cloudylights/sons.json),
aucun son fabriqué ici.
  - ambiance : la bruine sur l'allée (2393) et la ville la nuit, loin (2678) ; elle recule pendant l'accéléré ;
  - le contact : un interrupteur (2585) à chaque fois que les phares s'allument (0 s, la voiture de face, la réponse), un clic
    plus court (2582) quand ils s'éteignent ;
  - 0 à 3 s : la patte tapote le plastique, deux fois (3204) ;
  - la boîte : un carton qu'on remue (2380) quand il la montre, le même plus grave quand elle retombe ;
  - l'accéléré : une horloge qui s'emballe (1063), le temps des trois jours ;
  - la réponse : l'interrupteur et un coup grave (2299) dans la piste de musique, déclaré « sting » ;
  - il s'en va : trois pas dans une flaque (536), bas.
Musique du hook : « Staring at the Night Sky » (Mixkit 168), depuis sa 8e seconde.
  python3 essais/cloudylights/son.py sortie.wav      → sortie.wav + essais/cloudylights/musique.wav (R12)"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son/en_ep144_cloudylights"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
FIN = {x["name"]: x.get("fin") for x in TL["events"] if x.get("fin")}
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
def st(x): return np.stack([x, x], 1)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    # ---- ambiance : bruine et ville lointaine ; l'accéléré la fait reculer (on n'est plus dans cette nuit-là)
    pluie = bande(lire(f"{S}/bruine.wav"), 250, 9000); pluie = boucle(pluie, 0.5, 14.5, N, xf=0.8); pluie /= rms(pluie)
    ville = bande(lire(f"{S}/ville_nuit.wav", ss=20), 60, 2500)[:int(60 * SR)]; ville = boucle(ville, 1.0, 40.0, N, xf=0.8); ville /= rms(ville)
    j0, j1 = e("jour", 0), e("jour", 2) + (e("jour", 1) - e("jour", 0))
    recul = courbe([(0, 0), (j0 - 0.2, 0), (j0 + 0.3, -9), (j1 - 0.2, -9), (j1 + 0.4, 0), (DUR, 0)], T)
    pp0, pp1 = e("pause_prediction"), FIN["pause_prediction"]      # la pause avant la réponse : la bruine retient son souffle (silence voulu, 15 dB au moins sous le film)
    creux = courbe([(0, 0), (pp0 - 0.25, 0), (pp0 + 0.02, -16), (pp1 - 0.07, -16), (pp1, 0), (DUR, 0)], T)
    amb += (pluie * db(VOIX_DB - 22) + ville * db(VOIX_DB - 27)) * (recul * creux * ss(0, 0.03, T) * (1 - ss(DUR - 0.05, DUR, T)))[:, None]
    # ---- le contact : interrupteur quand ça s'allume, clic court quand ça s'éteint
    inter = lire(f"{S}/interrupteur.wav"); clic = lire(f"{S}/clic_court.wav")
    for i, g_ in enumerate([-5, -8, -4.5]): poser(fx, inter, e("contact", i) + (0.033 if i == 0 else 0), 0, 0.5, g_, fi=0.0003, fo=0.2)      # à 0 s : une image de retard, sinon le premier échantillon du film avale l'attaque
    for i, g_ in enumerate([-10, -8, -10]): poser(fx, clic, e("contact_coupe", i), 0, 0.4, g_, fi=0.0003, fo=0.15)
    poser(fx, clic, e("payoff"), 0, 0.4, -6.5, fi=0.0003, fo=0.15)      # la réponse : le clic par-dessus l'interrupteur, une attaque claire que le téléphone entend
    # ---- la patte tapote le plastique (attaque de l'enregistrement à 0,12 s)
    toc = bande(lire(f"{S}/toc_plastique.wav"), 180, None)
    poser(fx, toc, e("toc", 0) - 0.12, 0.0, 0.7, 3, fi=0.002, fo=0.25)
    poser(fx, toc, e("toc", 1) - 0.12 / 1.07, 0.0, 0.7, 1, fi=0.002, fo=0.25, vitesse=1.07)
    # ---- la boîte : il la montre, puis elle retombe (pic de l'enregistrement à 0,42 s)
    carton = lire(f"{S}/carton.wav")
    poser(fx, carton, e("boite_levee") - 0.25, 0, 0.9, -9, fi=0.01, fo=0.2)
    poser(fx, carton, e("erreur") + 0.3 - 0.42 / 0.8, 0, 0.9, 0, fi=0.01, fo=0.25, vitesse=0.8)
    # ---- l'accéléré : une horloge qui s'emballe, le temps des trois jours
    hor = lire(f"{S}/horloge_rapide.wav"); hor = boucle(hor, 0.3, 2.3, N, xf=0.05); hor /= rms(hor)
    horl = hor * (db(VOIX_DB - 17) * ss(j0 - 0.1, j0 + 0.35, T) * (1 - ss(j1 - 0.5, j1 + 0.1, T)))[:, None]      # piste à part : elle plonge plus que les autres bruitages sous la voix
    # ---- il s'en va : trois pas dans une flaque (premier pas de l'enregistrement à 0,6 s)
    poser(fx, bande(lire(f"{S}/pas_flaque.wav"), 200, 8000), e("sortie_raton") + 0.15 - 0.6, 0.3, 2.4, -4, fi=0.05, fo=0.5)
    # ---- musique : 0 à 3 s, fondu jusqu'au silence ; le coup grave de la réponse (sting, 1 s au plus)
    mus = lire(f"{S}/musique_ciel_nuit.mp3")
    musq = musique_hook(mus, N, gain_db=VOIX_DB - 23, a=8.0, lo=140)          # ≈ 20 dB sous la voix, sans son grave : elle porte les trois premières secondes sans couvrir la phrase ni le toc
    t_st = [x["t"] for x in TL["events"] if x["name"] == "sting"][0]; d_st = FIN["sting"] - t_st
    musq += sting_payoff(lire(f"{S}/coup_grave.wav"), N, t_st, gain_db=-24, a=0.0, dur=d_st)       # grave pur (rien au-dessus de 300 Hz) : le téléphone entend l'interrupteur, le casque ce coup
    ecrire_musique(musq, H)
    # ---- voix (voix_montee.wav part à 0 s, mêmes temps que le film)
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx, amb_db=-5, fx_db=-3)
    ducking(np.zeros_like(amb), horl, vx, fx_db=-7); fx += horl
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.03 * SR):] *= np.linspace(1, 0, int(0.03 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("contact 0 s", 0, 0.15), ("toc 1", e("toc", 0), e("toc", 0) + 0.15), ("musique 0-3 s", 0.3, 3.0), ("musique 4-20 s", 4.0, 20.0),
                        ("boîte levée", e("boite_levee"), e("boite_levee") + 0.5), ("accéléré", j0 + 0.5, j1 - 0.6),
                        ("pause avant la réponse", FIN["pause_prediction"] - 0.5, FIN["pause_prediction"] - 0.05),
                        ("réponse", e("payoff"), e("payoff") + 0.2), ("pas", e("sortie_raton") + 0.1, e("sortie_raton") + 1.6)]:
        print(f"  {nom:24s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    cr = lambda a0, a1: 20 * np.log10(np.abs(mix[int(a0 * SR):int(a1 * SR)]).max() + 1e-9)
    print(f"  crête avant limiteur (plafond {20 * np.log10(0.6):.1f} dBFS) : film {cr(0, DUR):.1f} dBFS · 0 s {cr(0, 0.2):.1f} · réponse {cr(e('payoff') - 0.05, e('payoff') + 0.4):.1f}")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


if __name__ == "__main__":
    main()
