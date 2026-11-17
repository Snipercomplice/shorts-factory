#!/usr/bin/env python3
"""Bande-son du Reel muet à compteur « 5 secondes sur ton téléphone » (film.html). Instants = timeline.json exportée par la scène.
Forme de la référence aimée de h (muet à compteur) : pas de voix ; une pulsation à 120 BPM dès 0 s (un tic d'horloge réel par
demi-seconde : 10 tics = les 5 s yeux hors de la route) ; une note qui monte par palier (sonnette réelle à la fin du 1er palier,
transposée d'une quarte au 2e) ; au 3e palier, le moteur monte, les tics s'arrêtent à 4,0 s : une seconde de silence, puis le
gros coup (choc + verre) quand le raton relève les yeux.
Uniquement des enregistrements Mixkit réels (Mixkit Sound Effects Free License, sans crédit), pris dans la banque mesurée
(production/banque_sons_mixkit.json, tools/banque_sons.py), chacun calé sur son ATTAQUE mesurée. Aucune synthèse.
Transposer = rééchantillonner l'enregistrement (poser(..., vitesse=…)).
  python3 essais/compteur_texto/son.py sortie.wav"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

H = os.path.dirname(os.path.abspath(__file__))
BANQUE = json.load(open(os.path.join(H, "..", "..", "production", "banque_sons_mixkit.json")))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
UTILISES = []


def son(n):
    UTILISES.append(n); x = lire(BANQUE[n]["fichier"]); return x / (np.abs(x).max() or 1)


def poser2(piste, x, at, a=0.0, b=None, gain_db=0.0, vitesse=1.0, **k):
    """poser() qui accepte un instant négatif (le début de l'enregistrement tombe avant 0 s : on le coupe)."""
    if at < 0: a += -at * vitesse; at = 0.0
    poser(piste, x, at, a, b, gain_db, vitesse=vitesse, **k)


def att(n): return BANQUE[n]["attaques_s"][0] if BANQUE[n]["attaques_s"] else BANQUE[n]["pic_s"]


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    C = e("C")
    R = [e(f"start{k}") for k in range(3)]
    # 1. moteur : nappe réelle qui monte d'un cran par palier (rééchantillonnée 1,0 / 1,18 / 1,36), coupée 0,9 s avant le choc
    mot = bande(son("moteur"), 120, None)
    for k in range(3):
        a, b = e(f"entry{k}"), (R[k] + 5.6 if k < 2 else C - 0.55)
        seg = np.zeros((N, 2)); poser(seg, mot, a, 20.0, 20.0 + (b - a + 0.5) * (1 + 0.18 * k), 0, vitesse=1 + 0.18 * k, fi=0.25, fo=0.01)
        env = courbe(([(0, -90), (a, -90)] if a > 0.01 else [(0, -90)]) + [(a + 0.3, -24 + 3 * k), (b - (0.35 if k == 2 else 0.6), -24 + 3 * k + (3 if k == 2 else 0)), (b, -90), (DUR, -90)], T)
        amb += seg * env[:, None]
    # 2. entrée de la voiture (souffle de vitesse, pic à 0,59 s)
    sw = son("speeding_swoosh")
    for k in range(3):
        poser2(fx, sw, e(f"entry{k}") + 0.35 - 0.59, 0, 1.6, -15 + 2 * k, fi=0.05, fo=0.3)
    # 3. pulsation : un tic d'horloge réel par demi-seconde (attaque 0,18 s), premier tic de chaque palier accentué
    tk = bande(son("clock_tick"), 500, None)[:int(0.42 * SR)]          # un seul tic (1er tic du fichier, attaque 0,10 s)
    for t in EV["tick"]:
        k = 0 if t < R[1] - 0.6 else 1 if t < R[2] - 0.6 else 2
        first = any(abs(t - r) < 0.01 for r in R)
        poser2(fx, tk, t - att("clock_tick"), 0, 0.42, -14 + 2 * k + (3 if first else 0), fi=0.0005, fo=0.08)
    # battement de cœur sous les tics du 3e palier (corps au casque ; presque rien au téléphone, les tics portent)
    hb = son("heartbeat")
    for i, t in enumerate([x for x in EV["tick"] if x >= R[2] - 0.01]):
        poser(fx, hb, t - att("heartbeat"), 0, 0.45, -22 + 0.8 * i, fi=0.0005, fo=0.08)
    # 4. la note qui monte : sonnette réelle à la fin des paliers 1 et 2 (+5 demi-tons au 2e)
    cb = bande(son("service_bell"), 300, None)
    for k in range(2): poser(fx, cb, e(f"end{k}") - att("service_bell") / (2 ** (5 * k / 12)), 0, 1.15, -12, vitesse=2 ** (5 * k / 12), fi=0.0005, fo=0.4)
    # 5. silence (tics arrêtés à 4,0 s, moteur coupé à 4,45 s), puis le gros coup : choc, éclat de verre, vitre, grave, débris
    poser(fx, bande(son("impact_blow"), 150, None), C - 0.02, att("impact_blow") - 0.02, None, 2, fi=0.0005, fo=0.1)
    poser(fx, son("shatter_shot"), C - att("shatter_shot"), 0, 2.2, 4, fi=0.0005, fo=0.5)
    poser(fx, son("vitre_casse"), C - att("vitre_casse") + 0.02, 0, 2.0, 1, fi=0.0005, fo=0.5)
    poser(fx, son("explosion_hit"), C - att("explosion_hit"), 0, 2.0, -14, fi=0.0005, fo=0.8)
    # claquement net (tôle, pop sec) : l'attaque du choc en moins de 10 ms, audible au téléphone
    poser(fx, bande(son("gear_lock"), 600, None), C, 0, 0.5, 4, fi=0.0002, fo=0.08)
    poser(fx, bande(son("hard_pop"), 500, None), C, 0, 0.3, -1, fi=0.0002, fo=0.05)
    poser(fx, son("debris_verre"), C + 0.35 - 0.41, 0, 2.6, -12, fi=0.01, fo=0.6)
    # 6. carton final : souffle doux, puis un dernier tic (la boucle repart)
    fw = son("fast_whoosh"); poser(fx, fw, e("send") - 0.72 + 0.1, 0.4, 1.3, -18, fi=0.02, fo=0.2)
    poser(fx, tk, DUR - 0.5 - att("clock_tick"), 0, 0.42, -14, fi=0.0005, fo=0.08)
    mix = amb + fx
    mix[:int(0.03 * SR)] *= np.linspace(0.3, 1, int(0.03 * SR))[:, None]
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    ecrire(mix, sortie)
    json.dump({n: {"fichier": BANQUE[n]["fichier"], "mixkit_id": BANQUE[n]["mixkit_id"], "licence": BANQUE[n]["licence"]} for n in sorted(set(UTILISES))},
              open(f"{H}/sons_utilises.json", "w"), ensure_ascii=False, indent=1)
    print(sortie, "·", len(set(UTILISES)), "enregistrements")


if __name__ == "__main__":
    main()
