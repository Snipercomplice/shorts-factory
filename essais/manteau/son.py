#!/usr/bin/env python3
"""Bande-son du Reel « le manteau dans le siège auto » (essais/manteau, en_ep153_puffycoat), même code que le film 7.
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (tools/sons_mixkit.py, provenance dans
episodes/en_ep153_puffycoat/sons.json, fichiers dans /mnt/project-files/son/en_ep153_puffycoat/). Ici on coupe, filtre, pose, mixe.
Partition, calée sur les événements du film (window.timeline) :
  dehors, le matin devant la crèche : le vent, des enfants au loin, les pas dans la neige ; mon souffle avant de parler ;
  dans la voiture (le dehors étouffé) : le clic de la boucle, la sangle qu'on tire, le manteau qui tombe en froissant ;
  le souvenir : un souffle grave ; je tire la sangle, la pince ; la transparence : un souffle ; le choc : un coup sourd ;
  l'air qui sort du duvet : un long souffle ralenti ; les sangles qui se détendent : un froissement ;
  le soir, au garage : le bourdonnement de la pièce, clic, déclic, clic, ma main sous la sangle ;
  ma voiture : j'enlève sa doudoune, clic, je serre, je la pose par-dessus ; le carton de fin, la voix dit la phrase à envoyer.
  node tools/rendu_html.mjs essais/manteau/film.html muet.mp4 --timeline tl.json
  python3 essais/manteau/son.py tl.json mix.wav"""
import sys, os, json, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import SR, lire, bande, ss, rms, db, boucle, poser, ducking, courbe

H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(sys.argv[1])); DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
EV = {e["name"]: e["t"] for e in TL["events"]}
SON = "/mnt/project-files/son/en_ep153_puffycoat"
VOIX = f"{H}/voix/voix_montee.wav"; VOIX_DB = -15
MOTS = json.load(open(f"{H}/voix/mots.json"))["mots"]
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y
rec = lambda nom: st(lire(f"{SON}/{nom}.wav"))
crete = lambda x: x / (np.abs(x).max() or 1)


def debut(x, seuil=0.12):
    """seconde où le son commence vraiment (pour poser l'attaque sur l'image)"""
    m = np.abs(x).max(1); return int(np.argmax(m > seuil * m.max())) / SR


def sommet(x):
    """seconde où le son est le plus fort (moyenne sur 50 ms)"""
    m = np.abs(x).max(1); f = SR // 20; n = len(m) // f; return (int(np.argmax(m[:n * f].reshape(n, f).mean(1))) + 0.5) * f / SR


def coup(piste, nom, t, gain, lo=None, hi=None, vitesse=1.0, fi=0.004, fo=0.08, dur=None, a=None):
    """pose l'attaque du son sur t ; a : seconde de départ dans le fichier (sinon son vrai début)"""
    x = crete(bande(rec(nom), lo, hi) if (lo or hi) else rec(nom)); d = debut(x) if a is None else a
    poser(piste, x, max(0, t - 0.01), max(0, d - 0.01), None if dur is None else d + dur, gain, fi=fi, fo=fo, vitesse=vitesse)



def T_MOT(mot):
    return next(a for a, b, w in MOTS if w == mot)


def main():
    sortie = sys.argv[2] if len(sys.argv) > 2 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2)); e = EV.get
    carton, dedans, soir, depart = e("carton"), e("plan_siege"), e("plan_soir"), e("plan_fin")
    # --- dehors : le vent ; dans la voiture, étouffé ; au garage, rien ; dehors à nouveau
    ve = crete(bande(rec("vent"), 120, 5000)); amb += boucle(ve, 0.5, 12.5, N, xf=1.0)[:N] * courbe([(0, -26), (dedans - 0.1, -26), (dedans + 0.1, -38), (soir, -38), (soir + 0.2, -60), (depart - 0.2, -60), (depart, -38), (carton, -38), (carton + 0.6, -50), (DUR, -55)], T)[:, None]
    en = crete(bande(rec("enfants"), 250, 4000)); amb += boucle(en, 3.0, 50.0, N, xf=1.0)[:N] * courbe([(0, -38), (dedans - 0.1, -38), (dedans + 0.1, -55), (e("plan_souvenir"), -70), (depart - 0.2, -70), (depart, -55), (carton, -55), (carton + 0.6, -70), (DUR, -70)], T)[:, None]
    ga = crete(bande(rec("garage"), 60, 3000)); amb += boucle(ga, 0.5, 11.5, N, xf=1.0)[:N] * courbe([(0, -80), (soir - 0.1, -80), (soir + 0.2, -33), (depart - 0.2, -33), (depart, -80), (DUR, -80)], T)[:, None]
    pn = crete(bande(rec("pas_neige"), 150, 7000)); poser(fx, pn, 0.0, 0.3, 0.3 + e("plan_siege"), -25, fi=0.05, fo=0.3)
    coup(fx, "air_sort", e("souffle") - 0.05, -30, lo=300, hi=5000, dur=0.9, fo=0.4)
    # --- les changements de plan
    for k in ("plan_moi", "plan_siege", "plan_soir", "plan_fin"): coup(fx, "transition", e(k) - 0.18, -27, lo=400, dur=0.9, fo=0.4)
    coup(fx, "souffle", e("plan_souvenir") - 0.25, -20, lo=120, dur=2.4, fo=0.8)
    # --- elle l'attache : clic, la sangle tirée, le manteau qui tombe
    coup(fx, "clic_boucle", e("clic"), -15, dur=0.35)
    coup(fx, "tissu", e("serre"), -21, dur=0.6, fo=0.2)
    coup(fx, "tissu", e("manteau_tombe"), -23, dur=1.0, fo=0.4, vitesse=0.75)
    # --- le souvenir : je serre fort
    coup(fx, "tissu", e("tire"), -21, dur=0.6, fo=0.2); coup(fx, "clic_pince", e("serre_fort"), -21, dur=0.3)
    # --- la doudoune, c'est de l'air ; le choc ; l'air qui sort ; les sangles lâchent
    coup(fx, "souffle", e("transparence"), -26, lo=300, dur=2.0, fo=0.8)
    coup(fx, "choc", e("choc"), -13, dur=1.6, fo=0.8)
    coup(fx, "air_sort", e("air_sort"), -17, lo=150, dur=2.2, fo=0.9, vitesse=0.7)
    coup(fx, "tissu", e("sangles_lache"), -25, dur=0.9, fo=0.4, vitesse=0.8)
    # --- le soir : serré, débouclé, rebouclé, ma main sous la sangle
    coup(fx, "clic_pince", e("serre_soir"), -22, dur=0.3); coup(fx, "clic_boucle", e("deboucle"), -19, dur=0.3); coup(fx, "tissu", e("deboucle") + 0.1, -24, dur=0.5, fo=0.2)
    coup(fx, "clic_boucle", e("reboucle"), -17, dur=0.3); coup(fx, "tissu", e("pince"), -25, dur=0.6, fo=0.3, vitesse=1.2)
    # --- ma voiture : j'enlève sa doudoune, je reboucle, je serre, je la pose par-dessus
    coup(fx, "clic_boucle", e("fin_deboucle"), -19, dur=0.3); coup(fx, "tissu", e("fin_deboucle") + 0.12, -23, dur=0.5, fo=0.2)
    coup(fx, "clic_boucle", e("fin_boucle"), -17, dur=0.3); coup(fx, "tissu", e("fin_serre"), -22, dur=0.5, fo=0.2); coup(fx, "tissu", e("fin_couv"), -23, dur=0.9, fo=0.4, vitesse=0.75)
    # --- le carton de fin : le logo arrive, le clin d'œil
    coup(fx, "pop", carton + 0.30, -15, dur=0.2, vitesse=0.75); coup(fx, "clic", e("clin"), -18, dur=0.12)

    vx = lire(VOIX, mono=True); vx = np.pad(vx[:N], (0, max(0, N - len(vx))))
    ducking(amb, fx, vx, amb_db=-6, fx_db=-5)
    mix = amb + fx + np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    mix = mix / np.abs(mix).max() * db(-1.5)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    lufs = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={-14 - lufs}dB,aresample=192000,alimiter=limit=0.61:attack=0.5:release=40:level=disabled,aresample=48000", sortie], check=True)
    os.remove(tmp); print(sortie, f"(gain {-14 - lufs:+.1f} dB)")
    # le codage AAC peut faire dépasser une crête que le limiteur avait tenue (0,9 s, un mot de la voix) : on code, on écoute, et on baisse le WAV à cet endroit seulement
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
