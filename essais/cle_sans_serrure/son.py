#!/usr/bin/env python3
"""Bande-son du Reel « la clé morte et la poignée sans serrure » (essais/cle_sans_serrure, en_ep151_nokeyhole).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (tools/sons_mixkit.py, provenance dans
episodes/en_ep151_nokeyhole/sons.json, fichiers dans /mnt/project-files/son/en_ep151_nokeyhole/). Ici on coupe, filtre, pose, mixe.
Partition, calée sur les événements du film (window.timeline) :
  dehors, un matin de givre : des oiseaux, un peu de vent ; chaque appui sur la télécommande est un clic sec, sans réponse ; on la secoue (le trousseau) ;
  on la retourne, la lentille passe (un souffle), le poussoir, la lame qui sort (du métal qui glisse) ;
  le doigt tapote la poignée lisse ; la capuche (du tissu) ; le cache : la lame entre, il saute (un pop), il retombe (du plastique) ;
  la clé entre et tourne dans la serrure ; la portière ; l'alarme : le klaxon à chaque éclat des clignotants, les oiseaux s'envolent ;
  sur « a thief » et dans la voiture le klaxon est étouffé et ne tombe qu'entre les mots ; le bouton enfoncé pour rien ; la clé contre le bouton, un bourdonnement électrique qui monte ;
  le moteur démarre, l'alarme se tait ; le « ding » du message ; le ralenti ; sur le carton de fin la voix dit la phrase à envoyer.
  node tools/rendu_html.mjs essais/cle_sans_serrure/film.html muet.mp4 --timeline tl.json
  python3 essais/cle_sans_serrure/son.py tl.json mix.wav"""
import sys, os, json, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import SR, lire, bande, ss, rms, db, boucle, poser, ducking, courbe

H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(sys.argv[1])); DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
EV = {e["name"]: e["t"] for e in TL["events"]}
SON = "/mnt/project-files/son/en_ep151_nokeyhole"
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


def main():
    sortie = sys.argv[2] if len(sys.argv) > 2 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2)); e = EV.get
    poignee, raton, cache, porte, voleur, bouton, cle, tableau, mois, carton = (e(k) for k in ("plan_poignee", "plan_raton", "plan_cache", "plan_porte", "plan_voleur", "plan_bouton", "plan_cle", "plan_tableau", "plan_mois", "carton"))
    alarme, demarre = e("alarme"), e("demarre")
    # --- dehors : les oiseaux du matin (ils se taisent quand l'alarme part), un peu de vent ; dans la voiture, presque plus rien
    oi = crete(bande(rec("oiseaux"), 1200, 9000))
    amb += boucle(oi, 4.0, 60.0, N, xf=1.0)[:N] * courbe([(0, -24), (alarme, -24), (alarme + 0.3, -50), (bouton, -50), (demarre, -60), (DUR, -60)], T)[:, None]
    ve = crete(bande(rec("vent"), 150, 5000))
    amb += boucle(ve, 0.5, 12.5, N, xf=1.0)[:N] * courbe([(0, -27), (bouton - 0.02, -27), (bouton + 0.05, -42), (DUR, -46)], T)[:, None]
    # --- la télécommande : des clics secs, et rien ; on la secoue ; on la retourne
    k = 0
    while e(f"clic{k}") is not None:
        dernier = e(f"clic{k + 1}") is None
        coup(fx, "clic", e(f"clic{k}"), -11 if dernier else -13 - (k % 2), hi=9000, dur=0.18, vitesse=0.82 if dernier else 1.0 + 0.03 * (k % 3)); k += 1      # plus fort, le codage AAC fait dépasser la crête
    coup(fx, "trousseau", e("secoue"), -13, dur=0.9, fo=0.2)
    coup(fx, "trousseau", e("retourne") - 0.05, -16, dur=0.6, fo=0.2, vitesse=1.12); coup(fx, "swoosh", e("retourne") - 0.1, -19, lo=500, dur=0.6, fo=0.3, a=0.25)
    coup(fx, "swoosh", e("lentille1") - 0.08, -18, lo=900, dur=0.7, fo=0.4, a=0.25, vitesse=1.25)
    coup(fx, "clic2", e("poussoir"), -12, dur=0.2)
    la = crete(bande(rec("lame"), 700, 12000)); poser(fx, la, e("lame") + 0.02, max(0, sommet(la) - 0.10), None, -11, fi=0.01, fo=0.3, vitesse=1.1)
    # --- la poignée lisse : le doigt tapote là où il devrait y avoir une serrure
    for k in range(3): coup(fx, "tap", e(f"tap{k}"), -11 - k, dur=0.16, vitesse=1.0 + 0.04 * k)
    # --- la capuche
    ti = crete(bande(rec("tissu"), 400, 9000)); poser(fx, ti, e("capuche"), max(0, sommet(ti) - 0.22), None, -12, fi=0.03, fo=0.15)
    # --- le cache : le doigt, la lame qui entre, le pop, le plastique qui retombe, puis la clé dans la serrure
    coup(fx, "tap", e("tap_cache"), -12, dur=0.16, vitesse=1.08)
    coup(fx, "loquet", e("lame_entre"), -17, dur=0.12, hi=6000)
    coup(fx, "pop", e("pop"), -5, dur=0.22); coup(fx, "clic", e("pop"), -9, dur=0.15, vitesse=0.9)
    coup(fx, "plastique", e("cache_tombe"), -12, dur=0.7, fo=0.2)
    se = crete(rec("serrure")); sm = sommet(se)
    poser(fx, se, e("cle_entre"), 0.35, 0.95, -12, fi=0.01, fo=0.08)
    poser(fx, se, max(0, e("cle_tourne") - 0.12), sm - 0.22, sm + 0.45, -8, fi=0.02, fo=0.12)
    # --- la portière s'ouvre ; l'alarme : le klaxon à chaque éclat, les oiseaux s'envolent
    coup(fx, "loquet", e("porte"), -11, dur=0.3); coup(fx, "portiere", e("porte") + 0.05, -15, hi=1800, dur=0.35, fo=0.15)
    en = crete(bande(rec("envol"), 500, 9000)); poser(fx, en, alarme + 0.06, 0.35, 1.9, -11, fi=0.03, fo=0.4)
    k = 0
    while e(f"klaxon{k}") is not None:
        t = e(f"klaxon{k}")
        dit = any(a < t + 0.24 and b > t - 0.04 for a, b, _ in MOTS)      # un mot est dit pendant ce coup de klaxon
        if t < voleur: coup(fx, "klaxon", t, -11, dur=0.26, fo=0.05)      # les premiers coups, francs : c'est eux qui disent « alarme »
        elif t < bouton: coup(fx, "klaxon", t, -25 if dit else -15, hi=2200 if dit else None, dur=0.24, fo=0.05)      # « a thief » : le mot passe devant
        elif not dit: coup(fx, "klaxon", t, -25, hi=1000, dur=0.24, fo=0.05)      # dans la voiture, portière refermée : étouffé, et seulement entre les mots (l'image garde les clignotants)
        k += 1
    coup(fx, "swoosh", e("pattes") - 0.05, -21, lo=600, dur=0.5, fo=0.3, a=0.25, vitesse=1.2)
    # --- le bouton de démarrage : enfoncé pour rien
    k = 0
    while e(f"appui{k}") is not None: coup(fx, "bouton", e(f"appui{k}"), -9 - (0 if k == 2 else 1), dur=0.3, vitesse=0.9 if k == 2 else 1.0); k += 1
    # --- la clé contre le bouton : la bobine, le courant qui passe, puis le moteur
    coup(fx, "bouton", e("cle_bouton"), -9, dur=0.3); coup(fx, "clic", e("cle_bouton") + 0.02, -13, dur=0.15, vitesse=0.8)
    coup(fx, "swoosh", e("lentille2") - 0.08, -17, lo=700, dur=0.7, fo=0.4, a=0.25, vitesse=1.2)
    al = crete(bande(rec("allume"), 120, 6000)); g = courbe([(0, -80), (e("lentille2"), -80), (e("lentille2") + 0.4, -26), (e("charge") + 1.2, -19), (demarre - 0.1, -18), (demarre + 0.15, -80), (DUR, -80)], T)
    pa = np.zeros((N, 2)); poser(pa, al, e("lentille2"), 0.4, 0.4 + demarre - e("lentille2") + 0.3, 0, fi=0.2, fo=0.2); fx += pa * g[:, None]
    ch = crete(rec("charge")); poser(fx, ch, max(0, e("charge") + 0.9 - sommet(ch)), 0, None, -15, fi=0.05, fo=0.3)
    dm = crete(bande(rec("demarre"), 60, 8000)); pd = np.zeros((N, 2)); poser(pd, dm, demarre - 0.05, max(0, debut(dm) - 0.02), None, -7, fi=0.01, fo=0.5)
    its = next(a for a, b, w in MOTS if w == "It"); fx += pd * courbe([(0, 0), (its - 0.16, 0), (its - 0.02, -11), (its + 0.9, -11), (its + 1.3, -6), (DUR, -6)], T)[:, None]      # le démarreur passe sous « It started »
    # --- le ralenti, le « ding » du message
    ra = crete(bande(rec("ralenti"), 50, 900))
    amb += boucle(ra, 0.5, min(6.0, len(ra) / SR - 0.5), N, xf=0.5)[:N] * courbe([(0, -80), (demarre + 0.8, -80), (demarre + 1.8, -27), (carton, -27), (carton + 0.6, -40), (DUR, -46)], T)[:, None]
    coup(fx, "ding", e("message"), -9, fo=0.4)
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
