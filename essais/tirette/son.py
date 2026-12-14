#!/usr/bin/env python3
"""Bande-son du Reel « la tirette » (essais/tirette, en_ep150_zippermerge).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (tools/sons_mixkit.py, provenance dans
episodes/en_ep150_zippermerge/sons.json, fichiers dans /mnt/project-files/son/en_ep150_zippermerge/). Ici on coupe, filtre, pose, mixe.
Partition, calée sur les événements du film (window.timeline) :
  le soir : la circulation au ralenti, la voiture rouge qui passe au ras de l'oreille, le klaxon de celui à qui elle fait la queue de poisson ;
  la nuit passe (un souffle) ; le matin : des oiseaux sous la circulation, le déboîtement, les klaxons de ceux qui restent bloqués derrière
  (étouffés quand on est dans la voiture, avec le raton content) ; un souffle à chaque panneau ;
  la grue : un souffle qui monte, la voie vide qui s'éclaire, un « pop » par balise et la voiture qui devient barrière ;
  vu du dessus : la circulation recule, la route devient toile (un souffle), puis la fermeture éclair : le clic d'un enregistrement
  répété de plus en plus vite sur un tissu qui glisse, et un verrou au bout ;
  chacun son tour : la voiture rouge démarre, son clignotant dit merci (quatre tics) ; sur le carton de fin la circulation s'éloigne et la voix dit la phrase à envoyer.
  node tools/rendu_html.mjs essais/tirette/film.html muet.mp4 --timeline tl.json
  python3 essais/tirette/son.py tl.json mix.wav"""
import sys, os, json, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import SR, lire, bande, ss, rms, db, boucle, poser, ducking, courbe

H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(sys.argv[1])); DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
EV = {e["name"]: e["t"] for e in TL["events"]}
SON = "/mnt/project-files/son/en_ep150_zippermerge"
VOIX = f"{H}/voix/voix_montee.wav"; VOIX_DB = -15
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y
rec = lambda nom: st(lire(f"{SON}/{nom}.wav"))
crete = lambda x: x / (np.abs(x).max() or 1)


def debut(x, seuil=0.12):
    """seconde où le son commence vraiment (pour poser l'attaque sur l'image)"""
    m = np.abs(x).max(1); return int(np.argmax(m > seuil * m.max())) / SR


def sommet(x):
    """seconde où le son est le plus fort (moyenne sur 50 ms) : le passage d'une voiture se pose par son sommet"""
    m = np.abs(x).max(1); f = SR // 20; n = len(m) // f; return (int(np.argmax(m[:n * f].reshape(n, f).mean(1))) + 0.5) * f / SR


def coup(piste, nom, t, gain, lo=None, hi=None, vitesse=1.0, fi=0.004, fo=0.08, dur=None):
    x = crete(bande(rec(nom), lo, hi) if (lo or hi) else rec(nom)); d = debut(x)
    poser(piste, x, max(0, t - 0.01), max(0, d - 0.01), None if dur is None else d + dur, gain, fi=fi, fo=fo, vitesse=vitesse)


def main():
    sortie = sys.argv[2] if len(sys.argv) > 2 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2)); e = EV.get
    tete, raton, nuit, matin, content = e("plan_tete"), e("plan_raton"), e("nuit"), e("matin"), e("plan_content")
    pan1, pan2, grue, dessus, morph, tour, derriere, carton = e("plan_panneau1"), e("plan_panneau2"), e("plan_grue"), e("plan_dessus"), e("morph"), e("plan_tour"), e("plan_derriere"), e("carton")
    # --- la circulation : au ralenti le soir, plus loin dans les habitacles, presque rien sur la fermeture éclair
    tr = crete(bande(rec("trafic"), 90, 7000))
    amb += boucle(tr, 3.0, 60.0, N, xf=1.0)[:N] * courbe([(0, -17), (tete - 0.02, -17), (tete + 0.05, -19), (raton - 0.02, -19), (raton + 0.05, -25), (nuit, -25), (nuit + 0.45, -40), (matin, -24), (content - 0.02, -22), (content + 0.05, -29),
        (pan1 - 0.02, -29), (pan1 + 0.05, -27), (grue, -27), (grue + 1.2, -22), (dessus - 0.02, -22), (dessus + 0.1, -25), (morph, -26), (morph + 0.6, -42), (tour - 0.02, -42), (tour + 0.05, -29), (derriere - 0.02, -29), (derriere + 0.05, -21), (carton, -21), (carton + 0.5, -34), (DUR, -40)], T)[:, None]
    oi = crete(bande(rec("oiseaux"), 1200, 9000))
    amb += boucle(oi, 4.0, 60.0, N, xf=1.0)[:N] * courbe([(0, -80), (nuit + 0.5, -80), (matin + 0.2, -25), (content, -25), (content + 0.05, -34), (pan1, -31), (grue + 1.0, -27), (morph, -30), (morph + 0.6, -60), (tour, -60), (derriere, -32), (derriere + 0.1, -27), (carton + 0.5, -45), (DUR, -60)], T)[:, None]
    # --- la voiture rouge : elle passe au ras de l'oreille dès la première demi-seconde
    pa = crete(bande(rec("passe"), 120, 8000)); poser(fx, pa, max(0, e("passe") - sommet(pa)), 0 if e("passe") >= sommet(pa) else sommet(pa) - e("passe"), None, -4, fi=0.05, fo=0.4)
    coup(fx, "swoosh", 0.02, -13, lo=300, dur=1.3, fo=0.5)
    # --- la queue de poisson : celui de devant klaxonne
    poser(fx, pa, max(tete, e("frein") - sommet(pa) + 0.25), sommet(pa) - 0.9, sommet(pa) + 0.5, -12, fi=0.3, fo=0.3, vitesse=0.9)
    coup(fx, "klaxon", e("klaxon_tete"), -11, dur=0.5, fo=0.1); coup(fx, "klaxon", e("klaxon_tete") + 0.75, -12, dur=0.3, fo=0.1)
    # --- la nuit passe ; le lendemain, le déboîtement, puis ceux qui restent bloqués derrière
    coup(fx, "transition", nuit - 0.05, -10, fo=0.4)
    coup(fx, "accent", e("deboite"), -17, dur=0.7, fo=0.3)
    coup(fx, "klaxon_camion", e("klaxon0"), -12, fo=0.15); coup(fx, "klaxon_double", e("klaxon1"), -14, fo=0.15); coup(fx, "klaxon_petit", e("klaxon2"), -15, fo=0.12)
    for dt, nom, g in [(0.45, "klaxon_camion", -17), (1.25, "klaxon_double", -20), (1.85, "klaxon_petit", -21)]:      # dans la voiture, vitres fermées : les mêmes, étouffés
        if content + dt < pan1 - 0.3: coup(fx, nom, content + dt, g, hi=1300, fo=0.15)
    coup(fx, "glisse", pan1 - 0.04, -17, fo=0.2); coup(fx, "glisse", pan2 - 0.04, -17, fo=0.2)
    # --- la grue : la caméra monte, la voie vide s'éclaire, la voiture devient barrière
    coup(fx, "swoosh", grue + 0.45, -14, lo=200, hi=5000, dur=1.6, fi=0.3, fo=0.8)
    coup(fx, "accent", e("balai"), -15, lo=600, dur=0.9, fo=0.5, vitesse=0.8)
    for k in range(5): coup(fx, "pop", e(f"fut{k}"), -9 - 0.5 * k, dur=0.18, vitesse=0.92 + 0.07 * k)
    coup(fx, "verrou", e("hachures") + 0.62, -12, dur=0.5)
    # --- la fermeture éclair : la route devient toile, puis le curseur descend
    coup(fx, "transition", morph - 0.05, -10, fo=0.4); coup(fx, "pop", morph + 0.42, -11, dur=0.2, vitesse=0.8)
    z0, z1 = e("zip"), e("zip_fin"); tic = crete(bande(rec("tic"), 1500, 10000)); d = debut(tic); grain = tic[int(d * SR):int((d + 0.014) * SR)].copy(); n = len(grain); grain[-n // 2:] *= np.linspace(1, 0, n // 2)[:, None]
    rng = np.random.default_rng(5); t = z0; k = 0
    while t < z1:
        u = (t - z0) / (z1 - z0); cad = 42 + 85 * ss(0, 0.55, u) - 30 * ss(0.8, 1, u); poser(fx, grain, t, 0, None, -15 + 5 * np.sin(np.pi * u) + (0 if k % 2 else -2.5) + rng.uniform(-1.5, 1.5), fi=0.0005, fo=0.004, vitesse=0.85 + 0.55 * u)
        t += 1 / cad; k += 1
    ti = crete(bande(rec("tissu"), 500, 9000)); dti = len(ti) / SR - debut(ti); poser(fx, ti, z0, debut(ti), None, -12, fi=0.05, fo=0.2, vitesse=max(0.5, dti / (z1 - z0 + 0.2)))
    coup(fx, "verrou", z1, -8, dur=0.5)
    # --- chacun son tour : la rouge démarre, son clignotant dit merci
    vp = crete(bande(rec("voiture_passe"), 120, 6000)); poser(fx, vp, e("part"), max(0, sommet(vp) - 1.6), sommet(vp) + 1.6, -15, fi=0.5, fo=1.0)
    for k in range(4): coup(fx, "tic", e("merci") + 0.03 + k * 0.385 / 2 * 2 * 0.5, -11 - (3 if k % 2 else 0), hi=4200 if k % 2 == 0 else 2800, dur=0.08, vitesse=1.0 if k % 2 == 0 else 0.88)
    # --- le carton de fin : le logo arrive, le clin d'œil
    coup(fx, "pop", carton + 0.30, -15, dur=0.2, vitesse=0.75); coup(fx, "tic", e("clin"), -17, hi=4200, dur=0.08)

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
