#!/usr/bin/env python3
"""Bande-son du Reel « le ciel qui se vide » (essais/ciel, en_ep154_emptysky).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (tools/sons_mixkit.py, provenance dans
episodes/en_ep154_emptysky/sons.json, fichiers dans /mnt/project-files/son/en_ep154_emptysky/). Ici on coupe, filtre, pose, mixe.
Partition, calée sur les événements du film (window.timeline) :
  la nuit au bord de l'étang, tout du long ; un piano seul (Mixkit « Piano Reflections ») ;
  la pluie d'étoiles : un carillon et des éclats de verre posés par dizaines, d'autant plus serrés qu'il tombe d'étoiles ;
  « Then you move out. » : l'interrupteur, le carillon se tait, le piano s'efface deux secondes ;
  chaque visite : une cloche claire quand l'étoile entre dans la maison ;
  la dernière étoile : un éclat quand elle se détache, une cloche grave et une harpe quand la chambre se rallume.
  node tools/rendu_html.mjs essais/ciel/film.html muet.mp4 --timeline tl.json
  python3 essais/ciel/son.py tl.json mix.wav"""
import sys, os, json, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import SR, lire, bande, ss, rms, db, boucle, poser, ducking, courbe

H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(sys.argv[1])); DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
EV = {e["name"]: e["t"] for e in TL["events"]}
SON = "/mnt/project-files/son/en_ep154_emptysky"
VOIX = f"{H}/voix/voix_montee.wav"; VOIX_DB = -15
MUSIQUE_A = float(os.environ.get("MUSIQUE_A", "0"))      # seconde du morceau où l'on entre
MUSIQUE_T = float(os.environ.get("MUSIQUE_T", "0.4"))    # seconde du film où le morceau commence
rec = lambda nom: lire(f"{SON}/{nom}.wav")
crete = lambda x: x / (np.abs(x).max() or 1)


def debut(x, seuil=0.12):
    """seconde où le son commence vraiment (pour poser l'attaque sur l'image)"""
    m = np.abs(x).max(1); return int(np.argmax(m > seuil * m.max())) / SR


def coup(piste, x, t, gain, vitesse=1.0, fi=0.004, fo=0.3, dur=None):
    d = debut(x); poser(piste, x, max(0, t - 0.01), max(0, d - 0.01), None if dur is None else d + dur, gain, fi=fi, fo=fo, vitesse=vitesse)


def main():
    sortie = sys.argv[2] if len(sys.argv) > 2 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); mus = np.zeros((N, 2)); fx = np.zeros((N, 2)); e = EV.get
    eteint, seule, retour = e("eteint"), e("seule_part"), e("seule_arrive")
    rng = np.random.default_rng(154)

    # --- la nuit au bord de l'étang : plus présente quand le ciel est vide
    et = crete(bande(rec("etang"), 150, 9000))
    amb += boucle(et, 4.0, 60.0, N, xf=1.5)[:N] * courbe([(0, -33), (eteint - 0.3, -33), (eteint + 0.4, -27), (seule, -27), (retour + 1.0, -31), (DUR, -40)], T)[:, None]

    # --- le piano
    # (mi mineur, 60 à la noire, mesures de 4 s : posé 0,4 s après le début pour que la mesure tombe sur l'interrupteur et sur le retour)
    p = lire(f"{SON}/m_reflections.mp3", ss=MUSIQUE_A or None); d0 = int(MUSIQUE_T * SR); p = np.pad(p, ((d0, 0), (0, 0)))[:N]; p = np.pad(p, ((0, max(0, N - len(p))), (0, 0)))
    p = p / rms(p[np.abs(p).max(1) > 0.005])
    mus += p * courbe([(0, -29), (eteint - 0.4, -29), (eteint + 0.1, -33), (eteint + 2.0, -33), (eteint + 4.0, -29), (seule, -29), (retour, -24), (DUR - 1.3, -24), (DUR - 0.1, -70)], T)[:, None]

    # --- la pluie d'étoiles : carillon, éclats, paillettes, d'autant plus serrés qu'il en tombe
    grains = {k: crete(bande(rec(k), 500, 12000)) for k in ("carillon", "paillettes", "particules", "lueur")}
    pluie = np.array(TL["pluie"], float); pluie /= pluie.max() or 1
    t = -0.4
    while t < eteint - 0.2:
        d = pluie[min(len(pluie) - 1, max(0, int(t * 10)))]
        if rng.random() < 0.25 + 0.75 * d:
            k = ("carillon", "paillettes", "particules", "lueur")[rng.choice(4, p=[0.4, 0.25, 0.15, 0.2])]; x = grains[k]
            a = rng.random() * max(0.0, len(x) / SR - 1.6)
            poser(fx, x, max(0, t), a, a + 1.5, -35 + 4 * d + rng.normal(0, 1.5), fi=0.25, fo=0.7, vitesse=float(rng.choice([0.75, 0.84, 1.0, 1.12, 1.26])))
        t += 0.22 + 0.2 * rng.random()
    fx *= (1 - ss(eteint - 0.25, eteint + 0.02, T))[:, None]      # tout se tait quand la chambre s'éteint

    # --- « Then you move out. » : l'interrupteur
    coup(fx, crete(rec("interrupteur")), eteint, -15, fo=0.05)

    # --- les visites : une cloche claire (sol) quand l'étoile entre, de plus en plus grave à mesure que les années passent
    cl_ = crete(rec("cloche")); n = 0
    while e(f"visite_{n}") is not None:
        coup(fx, grains["paillettes"], e(f"visite_part_{n}"), -36, vitesse=0.84, fi=0.2, fo=0.8, dur=1.4)
        coup(fx, cl_, e(f"visite_{n}"), -28, vitesse=(1.498, 1.26, 1.122, 1.0, 0.841, 0.749)[n % 6], fo=0.9); n += 1      # ré, si, la, sol, mi, ré : la gamme du piano

    # --- la dernière : elle se détache, elle descend, la chambre se rallume
    coup(fx, crete(rec("cristal")), seule, -29, vitesse=0.841, fo=1.0)      # la dièse ramené à sol
    poser(fx, grains["lueur"], retour - 3.2, 0.0, None, -33, fi=1.5, fo=1.2, vitesse=0.63)
    coup(fx, crete(rec("interrupteur")), retour + 0.1, -21, fo=0.05)
    coup(fx, cl_, retour, -23, vitesse=0.5, fo=1.8)      # sol, une octave plus bas
    coup(fx, crete(bande(rec("harpe"), 200, 9000)), retour + 0.05, -33, fo=2.0, dur=3.2)

    vx = lire(VOIX, mono=True); vx = np.pad(vx[:N], (0, max(0, N - len(vx))))
    ducking(amb, fx, vx, amb_db=-4, fx_db=-5); ducking(mus, np.zeros((N, 2)), vx, amb_db=-6)
    mix = amb + mus + fx + np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    mix = mix / np.abs(mix).max() * db(-1.5)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    lufs = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={-14 - lufs}dB,aresample=192000,alimiter=limit=0.61:attack=0.5:release=40:level=disabled,aresample=48000", sortie], check=True)
    os.remove(tmp); print(sortie, f"(gain {-14 - lufs:+.1f} dB)")
    # le codage AAC peut faire dépasser une crête que le limiteur avait tenue : on code, on écoute, et on baisse le WAV à cet endroit seulement
    dec = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, dtype=np.float32).reshape(-1, 2).astype(np.float64)
    m4a = sortie + ".essai.m4a"
    for tour in range(6):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-c:a", "aac", "-b:a", "200k", m4a], check=True)
        w, c = dec(sortie), np.abs(dec(m4a)).max(1); haut = np.where(c > 0.72)[0]
        if not len(haut): break
        gain = np.ones(len(w)); debuts = [haut[0]] + [haut[i] for i in range(1, len(haut)) if haut[i] - haut[i - 1] > SR // 10]
        for d in debuts:
            f = haut[haut < d + SR // 10].max(); pic = c[d:f + 1].max(); a0, a1 = max(0, d - int(0.045 * SR)), min(len(w), f + int(0.045 * SR)); r = int(0.02 * SR)
            env = np.ones(a1 - a0); env[:r] = 0.5 + 0.5 * np.cos(np.linspace(np.pi, 0, r)); env[-r:] = 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, r)); gain[a0:a1] = np.minimum(gain[a0:a1], 1 - (1 - 0.66 / pic) * env)
            print(f"  crête AAC {pic:.2f} à {d / SR:.2f} s : le WAV baisse de {20 * np.log10(0.66 / pic):.1f} dB sur {(a1 - a0) / SR * 1000:.0f} ms")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", sortie], input=(w * gain[:, None]).tobytes(), check=True)
    if os.path.exists(m4a): os.remove(m4a)


if __name__ == "__main__":
    main()
