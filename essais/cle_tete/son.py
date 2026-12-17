#!/usr/bin/env python3
"""Bande-son du Reel « la clé contre la tête » (essais/cle_tete, en_ep152_fobhead).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (tools/sons_mixkit.py, provenance dans
episodes/en_ep152_fobhead/sons.json, fichiers dans /mnt/project-files/son/en_ep152_fobhead/). Ici on coupe, filtre, pose, mixe.
Partition, calée sur les événements du film (window.timeline) :
  dehors, la nuit, sur le parking : le vent d'hiver, le centre commercial au loin (étouffé), une cloche de Noël sur « Christmas » ;
  la caméra monte (un souffle) ; chaque appui sur la clé est un clic sec ; l'onde de la clé est une nappe de lumière qui s'ouvre ;
  quand une voiture répond : un petit coup de klaxon (le « bip » de verrouillage) et le claquement des serrures ;
  contre la poitrine : un clic, rien ; contre la tempe : l'onde, plus large ; l'eau dans la tête : des bulles ;
  la tête-antenne : un souffle électrique ; la simulation : un carillon ; à la fin, une goutte de lumière et un bip lointain
  pour chaque onde du parking ; le carton de fin, la voix dit la phrase à envoyer.
  node tools/rendu_html.mjs essais/cle_tete/film.html muet.mp4 --timeline tl.json
  python3 essais/cle_tete/son.py tl.json mix.wav"""
import sys, os, json, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import SR, lire, bande, ss, rms, db, boucle, poser, ducking, courbe

H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(sys.argv[1])); DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
EV = {e["name"]: e["t"] for e in TL["events"]}
SON = "/mnt/project-files/son/en_ep152_fobhead"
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
    carton = e("carton")
    # --- dehors, la nuit : le vent, le centre commercial au loin
    ve = crete(bande(rec("vent"), 120, 5000)); amb += boucle(ve, 0.5, 12.5, N, xf=1.0)[:N] * courbe([(0, -25), (e("plan_eau"), -25), (e("plan_eau") + 0.3, -36), (e("plan_cercles"), -27), (carton, -27), (carton + 0.6, -42), (DUR, -48)], T)[:, None]
    ma = crete(bande(rec("mall"), 200, 2200)); amb += boucle(ma, 2.0, 45.0, N, xf=1.0)[:N] * courbe([(0, -33), (e("plan_eau"), -33), (e("plan_eau") + 0.3, -60), (e("plan_cercles"), -36), (carton, -36), (carton + 0.6, -60), (DUR, -60)], T)[:, None]
    coup(fx, "cloche", T_MOT("Christmas.") - 0.05, -21, lo=500, fo=1.5, dur=2.4)
    # --- la caméra monte ; les changements de plan, légers
    coup(fx, "montee", e("montee"), -17, lo=200, dur=2.6, fo=0.8)
    for k in ("plan_haut", "plan_rangee", "plan_trois_rangs", "plan_eau", "plan_cercles", "plan_foule"): coup(fx, "transition", e(k) - 0.18, -26, lo=400, dur=0.9, fo=0.4)
    # --- les appuis sur la clé : un clic sec ; l'onde, une nappe de lumière
    for k, g_ in (("clic0", -12), ("clic1", -13), ("clic_dame", -14), ("clic_poitrine", -12), ("clic_tempe", -11)): coup(fx, "clic", e(k), g_, hi=9000, dur=0.18)
    coup(fx, "onde", e("clic0"), -24, lo=600, dur=0.9, fo=0.5); coup(fx, "onde", e("clic1"), -27, lo=600, dur=0.7, fo=0.4)
    coup(fx, "onde2", e("clic_dame"), -19, lo=300, dur=3.6, fo=1.2)
    coup(fx, "onde2", e("clic_tempe"), -18, lo=300, dur=3.6, fo=1.2)
    # --- les voitures qui répondent : le petit klaxon et les serrures
    for k in ("bip_dame", "bip_moi"):
        coup(fx, "chirp", e(k), -21 if k == "bip_moi" else -17, dur=0.35, fo=0.08); coup(fx, "verrou", e(k) + 0.12, -26 if k == "bip_moi" else -22, hi=6000, dur=0.4)      # « back » : 6 dB plus bas (juge v2)
    # --- contre la poitrine : rien ; contre la tempe, l'eau, l'antenne
    coup(fx, "trousseau", e("plan_poitrine") + 0.25, -24, dur=0.5)
    bu = crete(bande(rec("bulles"), 150, 6000)); poser(fx, bu, e("eau") - 0.6, 0.2, 3.4, -22, fi=0.3, fo=0.6)
    coup(fx, "bulle", e("impulsion"), -18)
    coup(fx, "antenne", e("antenne") - 0.1, -17, lo=200, fo=0.8, dur=2.4)
    coup(fx, "lumiere", e("antenne") + 0.2, -24, lo=300, dur=2.2, fo=0.8)
    # --- quelques longueurs de voiture
    coup(fx, "sparkle", e("longueurs") - 0.05, -25, lo=800, dur=1.2, fo=0.6)
    coup(fx, "onde", e("plan_cercles") + 0.05, -24, lo=600, dur=1.2, fo=0.5)      # v4 : les deux anneaux (main, tête) partent ensemble ; la source s'écrit sans son
    # --- tout le parking : une goutte de lumière pour chaque onde, de plus en plus loin, et des bips lointains
    k = 0
    while e(f"goutte{k}") is not None:
        t = e(f"goutte{k}")
        dit = lambda x, d: any(a0 < x + d and b0 > x - 0.05 for a0, b0, _ in MOTS)      # un mot est dit à ce moment (juge v3 : les bips ne passent qu'entre les mots)
        if t < carton - 0.2: coup(fx, "goutte", t, (-30 if dit(t, 0.4) else -24) - 4 * (k % 3), lo=900, dur=0.9, fo=0.4, vitesse=0.9 + 0.08 * (k % 4))
        if k % 2 == 0 and t + 0.6 < carton and not dit(t + 0.6, 0.3): coup(fx, "chirp", t + 0.6, -33, hi=3000, dur=0.3, fo=0.06, vitesse=0.95 + 0.05 * (k % 3))
        k += 1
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
