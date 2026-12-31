#!/usr/bin/env python3
"""Bande-son du Reel « le ciel qui se vide » (essais/ciel, en_ep154_emptysky).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (tools/sons_mixkit.py, provenance dans
episodes/en_ep154_emptysky/sons.json, fichiers dans /mnt/project-files/son/en_ep154_emptysky/). Ici on coupe, filtre, pose, mixe.
Partition v7 (texte au « je », h 17/12 18:41 ; souvenirs en ombres, voiture, fin sans phrase), calée sur les événements du film (window.timeline) :
  la nuit au bord de l'étang, sourde tant que la maison vit ; un piano seul (Mixkit « Piano Reflections », pris après son introduction aiguë),
  une mesure sur l'interrupteur ;
  la pluie d'étoiles : un souffle d'air (vent enregistré) qui monte avec le débit et se coupe net quand la chambre s'éteint ;
  « Then I moved out. » : l'interrupteur, puis l'étang ; « were already gone » : un grave qui gonfle et retombe ;
  « Now I'm home » : l'interrupteur, doux, la chambre se rallume ; « every time I leave » : il s'éteint ;
  les souvenirs, entendus à travers la vitre : le grille-pain qui saute, la porte qui claque à l'étage, le rire du père ;
  la voiture : le moteur qui démarre et s'éloigne à chaque départ, qui approche à chaque retour ;
  entre « just a habit. » et « They were counting. » : tout se retire, la voix est presque seule ; le silence tient sur la main arrêtée ;
  puis on entend la voiture revenir, le piano rentre quand elle s'arrête et monte jusqu'à ce que la chambre se rallume.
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
MUSIQUE_A = float(os.environ.get("MUSIQUE_A", "8"))      # seconde du morceau où l'on entre : après l'introduction dans l'aigu (boîte à musique), quand la main gauche arrive ; un multiple de 4 s garde les mesures
MUSIQUE_T = float(os.environ.get("MUSIQUE_T", "-1"))    # -1 : calé sur l'interrupteur    # seconde du film où le morceau commence
rec = lambda nom: lire(f"{SON}/{nom}.wav")
crete = lambda x: x / (np.abs(x).max() or 1)


def debut(x, seuil=0.12):
    """seconde où le son commence vraiment (pour poser l'attaque sur l'image)"""
    m = np.abs(x).max(1); return int(np.argmax(m > seuil * m.max())) / SR


def coup(piste, x, t, gain, vitesse=1.0, fi=0.004, fo=0.3, dur=None):
    d = debut(x); poser(piste, x, max(0, t - 0.01), max(0, d - 0.01), None if dur is None else d + dur, gain, fi=fi, fo=fo, vitesse=vitesse)


def frappe(piste, x, t, gain, avant=0.4, fo=0.3, dur=None):
    """pose le son pour que sa crête tombe à l'instant t (une porte qui claque : la crête, pas le début)"""
    p = int(np.argmax(np.abs(x).max(1))) / SR; a = max(0, p - avant); poser(piste, x, max(0, t - (p - a)), a, None if dur is None else p + dur, gain, fi=0.01, fo=fo)


def main():
    sortie = sys.argv[2] if len(sys.argv) > 2 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); mus = np.zeros((N, 2)); fx = np.zeros((N, 2)); e = EV.get
    eteint, seule, retour = e("eteint"), e("seule_part"), e("seule_arrive")
    global MUSIQUE_T
    if MUSIQUE_T < 0: MUSIQUE_T = (eteint - 0.39) % 4.0      # les mesures du morceau tombent à 0,39 s + 4 k

    noir, habit, compte, part2, auto_r = e("noir"), e("habit"), e("compte"), e("part2"), e("auto_retour")      # le retrait : entre « just a habit. » et la fin de « They were counting. », la voix est presque seule
    # --- la nuit au bord de l'étang : à peine là tant que la maison vit (le juge entendait un scintillement de banque de sons à l'ouverture), présente quand elle s'est tue
    brut = rec("etang"); et = crete(bande(brut, 150, 9000)); sourd = bande(brut, 150, 2600); sourd = sourd / (np.abs(bande(brut, 150, 9000)).max() or 1)
    niveau = courbe([(0, -41), (3.0, -37), (eteint - 0.3, -37), (eteint + 0.4, -26), (noir, -26), (noir + 1.2, -30), (habit, -30), (habit + 0.5, -42), (auto_r - 0.8, -42), (auto_r + 0.6, -35), (DUR, -35)], T)
    ouvert = ss(eteint - 0.3, eteint + 0.4, T)      # tant que la maison vit, les grillons restent sourds (plus d'aigu cristallin à l'ouverture)
    amb += (boucle(sourd, 4.0, 60.0, N, xf=1.5)[:N] * (1 - ouvert)[:, None] + boucle(et, 4.0, 60.0, N, xf=1.5)[:N] * ouvert[:, None]) * niveau[:, None]

    # --- le piano (mi mineur, 60 à la noire, mesures de 4 s : posé pour qu'une mesure tombe sur l'interrupteur, la suivante sur la nuit)
    p = lire(f"{SON}/m_reflections.mp3", ss=MUSIQUE_A or None); d0 = int(MUSIQUE_T * SR); p = np.pad(p, ((d0, 0), (0, 0)))[:N]; p = np.pad(p, ((0, max(0, N - len(p))), (0, 0)))
    p = p / rms(p[np.abs(p).max(1) > 0.005]); p *= ss(MUSIQUE_T, MUSIQUE_T + 0.35, T)[:, None]
    mus += p * db(-2) * courbe([(0, -28), (eteint - 0.4, -28), (eteint + 0.1, -34), (noir - 0.3, -34), (noir + 0.4, -29), (habit, -29), (habit + 0.5, -47), (auto_r + 0.7, -47), (auto_r + 1.9, -27), (retour - 0.3, -24), (retour + 0.4, -20.5), (DUR, -20.5)], T)[:, None]

    # --- la pluie d'étoiles : un souffle d'air qui monte avec le débit, coupé net à l'interrupteur
    pluie = np.array(TL["pluie"], float); pluie /= pluie.max() or 1
    k = np.ones(9) / 9; debit = np.interp(T, np.arange(len(pluie)) * 0.1, np.convolve(pluie, k, "same"))
    air = crete(bande(rec("vent"), 260, 5000)); air = boucle(air, 4.0, 50.0, N, xf=2.0)[:N]
    fx += air * (db(-29) * debit ** 0.7 * (1 - ss(eteint - 0.12, eteint + 0.02, T)))[:, None]

    # --- les souvenirs, à travers la vitre : mats, sans aigu
    dedans = lambda nom, hi: crete(bande(rec(nom), 90, hi))
    coup(fx, dedans("grille_pain", 2200), e("toast"), -25, fo=0.15)
    frappe(fx, dedans("porte_claque", 1500), e("clac"), -16, avant=0.12, fo=0.5)
    # pas de rire enregistré sous les blagues du père : le juge l'entendait « artificiel, forcé » (v7) ; l'image suffit

    # --- la voiture : elle démarre et s'éloigne ; elle revient
    moteur = dedans("moteur_demarre", 2200); passe = crete(bande(rec("auto_passe"), 80, 2400)); vient = crete(bande(rec("auto_arrive"), 80, 2600))
    pp = int(np.argmax(np.abs(passe).max(1))) / SR
    for nom, g in (("auto_part", -23), ("auto_part2", -24)):
        coup(fx, moteur, e(nom), g, fo=0.6, dur=1.3); poser(fx, passe, e(nom) + 0.55, pp, pp + 2.6, g - 1, fi=0.5, fo=2.0)
    arret = 9.0      # seconde de l'enregistrement où la voiture s'arrête ; avant, le moteur monte (4 à 8,6 s) ; après, le frein à main (9,75 s) et la portière (10,25 s)
    poser(fx, vient, e("auto_visite") - 1.7, arret - 1.7, arret + 0.4, -25, fi=1.2, fo=0.3)
    # la fin : dans le silence, après la main arrêtée, un moteur qui MONTE et s'arrête (le juge v7 entendait une voiture qui s'éloigne : on jouait la décrue), puis la portière
    plein = arret - 0.4      # dernière seconde où le moteur est encore à plein régime dans l'enregistrement (ensuite il ralentit : en fondu, ça s'entend comme un moteur qui s'éloigne, tampon du juge sur la v9)
    monte = vient * courbe([(0, -9), (plein - 2.9, -9), (plein - 0.4, 0), (20, 0)], np.arange(len(vient)) / SR)[:, None]
    poser(fx, monte, auto_r - 2.9, plein - 2.9, plein, -15, fi=1.2, fo=0.07)      # coupé net quand la voiture s'arrête : le contact, pas un fondu ; 0,8 s de silence avant la portière      # coupé juste après l'arrêt : la suite de l'enregistrement (un bip, une portière tardive) se lisait comme un départ (juge v8)
    # puis, dans l'ordre : la portière qui se ferme quand je descends, quelques pas sur le gravier jusqu'à eux ; rien ne roule après
    coup(fx, dedans("portiere_claque", 2500), e("descend") + 0.05, -20, fo=0.2)
    pas = crete(bande(rec("pas_gravier"), 120, 3200)); poser(fx, pas, e("descend") + 0.3, 0.45, 0.45 + (e("bras") - e("descend") - 0.35), -27, fi=0.15, fo=0.5)

    # --- « Then you move out. » : l'interrupteur
    clic = crete(rec("interrupteur")); doux = crete(bande(rec("interrupteur"), None, 3000))      # de loin, un interrupteur est mat
    coup(fx, clic, eteint, -15, fo=0.05)

    # --- « are already gone » : le grave sous la perte (tenu au-dessus de 55 Hz : un téléphone ne rend rien en dessous)
    coup(fx, crete(bande(rec("grave"), 55, 240)), noir - 0.1, -19, fi=0.5, fo=1.5, dur=2.7)      # retombé avant « Now I'm home »

    # --- les visites : la chambre se rallume, on entend l'interrupteur de loin
    n = 0
    while e(f"visite_{n}") is not None:
        coup(fx, doux, e(f"visite_{n}"), -22, fo=0.05); n += 1

    coup(fx, doux, part2, -21, fo=0.05)      # « every time I leave » : la chambre s'éteint

    # --- la dernière : la chambre se rallume pour de bon
    coup(fx, doux, retour, -16, fo=0.05)

    vx = lire(VOIX, mono=True); vx = np.pad(vx[:N], (0, max(0, N - len(vx))))
    ducking(amb, fx, vx, amb_db=-4, fx_db=-6); ducking(mus, np.zeros((N, 2)), vx, amb_db=-5)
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
