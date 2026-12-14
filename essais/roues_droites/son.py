#!/usr/bin/env python3
"""Bande-son du Reel « attendre de tourner à gauche, roues droites » (essais/roues_droites, en_ep149_leftwait).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (tools/sons_mixkit.py, provenance dans
episodes/en_ep149_leftwait/sons.json, fichiers dans /mnt/project-files/son/en_ep149_leftwait/). Ici on coupe, filtre, pose, mixe.
Partition, calée sur les événements du film (window.timeline) :
  la pluie d'un bout à l'autre ; le clignotant bat la mesure (tic, tac), plus près de l'oreille dans les gros plans ;
  la voiture qui arrive derrière (un moteur qui monte), le choc (tôle, verre, un coup grave), les débris sur l'asphalte ;
  dès le choc, le camion d'en face : son klaxon, son moteur qui grossit, coupés net par le retour au calme du plan 2 ;
  le même choc revu de près sur la coupe du plan 2 ; le klaxon du camion dès que la voiture est poussée, tenu jusqu'à son
  passage (plus grave une fois passé), ses freins ;
  vu du dessus : une bande qu'on rembobine, un interrupteur quand les pneus s'allument, le clignotant qui pose chaque tiret,
  un verrou quand les roues se redressent ; le choc rejoué (plus sourd, sans verre), le camion qui passe sans klaxonner ;
  à la fin, une voiture qui arrive derrière et s'arrête ; sur le carton de fin (fond noir, logo du raton), la pluie recule, le clignotant bat encore doucement et la voix dit la phrase à envoyer.
  node tools/rendu_html.mjs essais/roues_droites/film.html muet.mp4 --timeline tl.json
  python3 essais/roues_droites/son.py tl.json mix.wav"""
import sys, os, json, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import SR, lire, bande, ss, rms, db, boucle, poser, ducking, courbe

H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(sys.argv[1])); DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
EV = {e["name"]: e["t"] for e in TL["events"]}
SON = "/mnt/project-files/son/en_ep149_leftwait"
VOIX = f"{H}/voix/voix_montee.wav"; VOIX_DB = -15
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y
rec = lambda nom: st(lire(f"{SON}/{nom}.wav"))
crete = lambda x: x / (np.abs(x).max() or 1)


def debut(x, seuil=0.12):
    """seconde où le son commence vraiment (pour poser l'attaque sur l'image)"""
    m = np.abs(x).max(1); return int(np.argmax(m > seuil * m.max())) / SR


def coup(piste, nom, t, gain, lo=None, hi=None, vitesse=1.0, fi=0.004, fo=0.08, dur=None):
    x = crete(bande(rec(nom), lo, hi) if (lo or hi) else rec(nom)); d = debut(x)
    poser(piste, x, max(0, t - 0.01), max(0, d - 0.01), None if dur is None else d + dur, gain, fi=fi, fo=fo, vitesse=vitesse)


def main():
    sortie = sys.argv[2] if len(sys.argv) > 2 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2)); e = EV.get
    choc, coin, plan3, passage, raton = e("choc", 1.5), e("plan_coin", 4.2), e("plan_camion", 7.5), e("plan_passage", 10.9), e("plan_raton", 13.1)
    dessus, rejoue, retro = e("plan_dessus", DUR + 9), e("plan_rejoue", DUR + 9), e("plan_retro", DUR + 9)
    carton = e("carton", DUR + 9)      # le carton de fin : l'image passe au noir, la pluie recule, le clignotant bat encore doucement (l'anneau du logo bat avec lui)
    # --- la pluie : d'un bout à l'autre, un peu plus près dans les gros plans
    p = crete(bande(rec("pluie"), 150, 9000))
    amb += boucle(p, 2.0, 50.0, N, xf=1.0)[:N] * courbe([(0, -21), (coin - 0.02, -21), (coin + 0.05, -18), (plan3 - 0.02, -18), (plan3 + 0.05, -21), (raton - 0.02, -21), (raton + 0.05, -24), (dessus - 0.02, -24), (dessus + 0.05, -22), (rejoue - 0.02, -22), (rejoue + 0.05, -20), (min(carton, DUR - 0.2), -20), (min(carton + 0.6, DUR - 0.1), -28), (DUR, -28)], T)[:, None]
    # --- le clignotant : tic (allumé), tac (éteint, plus grave) ; au premier plan dans le gros plan du coin avant et dans l'habitacle
    pres = lambda t: -20 if t >= carton + 0.3 else -12 if coin <= t < plan3 else -17 if rejoue <= t < retro else -11 if t >= raton else -17
    for k in range(80):
        if f"tic{k}" not in EV: break
        t1, t2 = EV[f"tic{k}"], EV[f"tac{k}"]
        coup(fx, "tic", t1, pres(t1), hi=4200, dur=0.08); coup(fx, "tic", t2, pres(t2) - 4, hi=2800, vitesse=0.88, dur=0.08)
    # --- celui qui arrive derrière : un moteur qui monte, coupé net par le choc
    cp = crete(bande(rec("camion_passe"), 180, 5000))
    poser(fx, cp, max(0, choc - 1.35), 5.6, 7.62, -13, fi=0.5, fo=0.03, vitesse=1.5)
    # --- le choc : la tôle, le verre du feu, un coup grave ; puis les débris
    coup(fx, "choc_metal", choc, -4, hi=7000, fo=0.3)
    coup(fx, "verre", choc + 0.02, -7, lo=700, fo=0.2)
    coup(fx, "basse", choc, -3, hi=160, fo=0.2)
    coup(fx, "debris", choc + 0.35, -20, lo=900, dur=1.5, fo=0.5)
    # --- le même choc, revu de près à la fin du plan de l'attente : il tombe sur la coupe, juste avant « He shoved me »
    if "choc_b" in EV:
        cb = EV["choc_b"]
        poser(fx, cp, max(coin, cb - 1.35), 5.6, 7.62, -14, fi=0.5, fo=0.03, vitesse=1.5)
        coup(fx, "choc_metal", cb, -9, hi=7000, fo=0.25); coup(fx, "verre", cb + 0.02, -14, lo=700, fo=0.2); coup(fx, "basse", cb, -8, hi=160, fo=0.2)
        coup(fx, "debris", cb + 0.5, -22, lo=900, dur=1.2, fo=0.5)
    # --- le camion : le klaxon tenu (plus aigu en approche, plus grave une fois passé), le passage, les freins
    kx = crete(rec("klaxon_camion"))

    def klaxon(k0, fin, niveaux, tp=None):
        tenu = boucle(kx, 0.12, 0.84, int((fin - k0 + 1) * SR * 1.1), xf=0.08)
        n = int((fin - k0) * SR); u = k0 + np.arange(n) / SR; vit = 1.05 - (0.15 * ss(tp - 0.05, tp + 0.30, u) if tp else 0); idx = np.cumsum(vit * np.ones(n))
        seg = np.stack([np.interp(idx, np.arange(len(tenu)), tenu[:, c]) for c in range(2)], 1) * courbe(niveaux, u)[:, None]
        i = int(k0 * SR); m = min(n, N - i); fx[i:i + m] += seg[:m]

    # --- dès le choc (h 14/12 : « plus de peur au début ») : le camion d'en face klaxonne, son moteur grossit, ses freins ; la coupe du plan 2 tranche tout
    if "klaxon1" in EV:
        k1 = EV["klaxon1"]
        klaxon(k1, coin, [(k1, -70), (k1 + 0.04, -6), (k1 + 0.4, -17), (coin - 0.5, -16), (coin - 0.33, -8), (coin - 0.03, -2), (coin, -70)])
        moteur = np.zeros((N, 2)); poser(moteur, cp, k1, 7.7 - (coin - k1), 7.7, -9, fi=1.0, fo=0.02); fx += moteur * courbe([(0, -6), (coin - 0.5, -6), (coin - 0.3, 0), (DUR, 0)], T)[:, None]      # sous la voix d'abord, plein dans le silence avant la coupe
        coup(fx, "camion_freine", k1 + 0.5, -23, lo=400, dur=coin - k1 - 0.52, fi=0.3, fo=0.02)
    if "klaxon" in EV and "passe" in EV:
        k0, tp = EV["klaxon"], EV["passe"]; fin = tp + 1.5
        klaxon(k0, fin, [(k0, -70), (k0 + 0.05, -24), (tp - 1.6, -20), (tp - 0.6, -17), (tp, -12), (tp + 0.5, -18), (fin - 0.05, -30), (fin, -70)], tp)
        poser(fx, cp, tp + 0.45 - 3.6, 4.4, 13.0, -13, fi=1.2, fo=2.5)
        coup(fx, "camion_freine", tp + 1.0, -23, lo=400, dur=2.2, fi=0.3, fo=1.0)

    # --- vu du dessus : on rembobine, les pneus s'allument, chaque tiret tombe sur un battement, les roues se redressent
    if "retour" in EV:
        coup(fx, "retour", EV["retour"], -13, dur=EV["retour_fin"] - EV["retour"] + 0.1, fo=0.12)
        coup(fx, "interrupteur", EV["pneus"], -9, dur=0.5)
        for k in range(12):
            if f"tiret{k}" in EV: coup(fx, "tic", EV[f"tiret{k}"], -13, lo=1500, vitesse=1.25, dur=0.08)
        poser(fx, cp, EV["fantome"], 4.4, 7.6, -21, fi=1.2, fo=1.5)                 # au loin, celui qui arrive en face
        coup(fx, "verrou", EV["redresse"], -7, dur=0.6)
    # --- le choc rejoué, roues droites : plus sourd, sans verre ; le camion passe à côté, sans klaxon
    if "choc2" in EV:
        c2, tp2 = EV["choc2"], EV["passe2"]
        poser(fx, cp, max(rejoue, c2 - 1.0), 5.9, 7.62, -15, fi=0.3, fo=0.03, vitesse=1.5)
        coup(fx, "choc_metal", c2, -12, hi=4500, fo=0.3); coup(fx, "basse", c2, -9, hi=160, fo=0.2)
        d0 = tp2 + 0.45 - 3.6; poser(fx, cp, d0, 4.4, 4.4 + (retro - d0), -15, fi=1.2, fo=0.25)
    # --- à la fin : une voiture arrive derrière et s'arrête
    if "arrive" in EV:
        poser(fx, crete(bande(rec("voiture_arrive"), 120, 6000)), retro, 6.8, 9.7, -19, fi=0.15, fo=0.6)

    vx = lire(VOIX, mono=True); vx = np.pad(vx[:N], (0, max(0, N - len(vx))))
    ducking(amb, fx, vx, amb_db=-6, fx_db=-5)
    mix = amb + fx + np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    mix = mix / np.abs(mix).max() * db(-1.5)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    lufs = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={-14 - lufs}dB,aresample=192000,alimiter=limit=0.70:attack=0.5:release=40:level=disabled,aresample=48000", sortie], check=True)
    os.remove(tmp); print(sortie, f"(gain {-14 - lufs:+.1f} dB)")


if __name__ == "__main__":
    main()
