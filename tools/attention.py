#!/usr/bin/env python3
"""Contrôle d'attention (R26, h 25/11) : à chaque instant du Reel, quelque chose d'utile à entendre ou à voir.

  python3 tools/attention.py film.mp4                 # vidéo avec son
  python3 tools/attention.py muet.mp4 --son mix.wav   # avant export
  python3 tools/attention.py muet.mp4 --son mix.wav --pauses essais/<nom>/timeline.json   # ainsi l'appelle le verrou (R26)
  python3 tools/attention.py --essai                  # preuve sur des films de synthèse : pause tenue, trop longue, figée

Mesures sur la bande « téléphone » (passe-haut 300 Hz : ce que rend un haut-parleur de téléphone ; un grondement
grave seul n'y compte pas), par fenêtres de 0,1 s, comparées aux passages forts (90e centile = la voix).
Bloquant (code de sortie 1), hors des 3 dernières secondes (la fin peut respirer) :
- PASSAGE CALME : plus de 1,2 s à 15 dB ou plus sous les passages forts = ni voix ni son net. Une ambiance
  discrète ne suffit pas, une caméra qui glisse non plus (cas mesuré ci-dessous).
- TROU DE SON : plus de 1,0 s à 30 dB ou plus sous les passages forts.
- IMAGE FIGÉE : plus de 1,0 s où rien ne bouge (différence moyenne entre images < 0,15 sur 0-255, gris 90×160).
Avertissement : passage calme dans les 3 dernières secondes, image figée de 0,5 à 1,0 s.

Pauses déclarées (recette V2, h 8/12/2026 ; R26). Le film peut déclarer dans son timeline.json une « pause_prediction »
{t, fin} de 0,5 à 1,0 s, finie avant l'événement « payoff », et une « pause_payoff » {t, fin} de 1,0 s au plus, après
lui. Le temps d'une pause déclarée ne compte pas dans le passage calme ni dans le trou qui la contient : c'est le reste
qui se compare à 1,2 s et à 1,0 s. En échange l'image doit bouger pendant la pause (le regard, le geste du
personnage) : plus de la moitié de la pause sans mouvement bloque. Une pause hors de ces bornes, en double ou sans
« payoff » bloque aussi. Sans --pauses, rien n'est excusé.
Une pause que ces bornes ne couvrent pas se défend par « accord de h », daté, sur la ligne R26 de CONTROLE.md
(tools/verrou_regles.py le lit et le note dans mesures/passages_outre.csv) ; ATTENTION_OK n'existe plus.

Pourquoi : « 20 ou 30 » (en_ep103, 25/11), version publiée : pause du pari 7,4-10,0 s avec une ambiance à
−32/−37 dB au téléphone (≈ 20 dB sous la voix) et des voitures qui roulent ; la rétention Instagram a perdu
13 points (53 % → 40 %) pendant ces 2,6 s, puis est restée plate jusqu'à 21 s. h 25/11 13:07 : « il faut toujours
quelque chose de pertinent à entendre ou voir sinon le consommateur passe au suivant ».
Étalonnage (exports publiés) : 20 ou 30 → bloque 7,4-10,0 s ; buée, compteur, rétro dégivrage v1, passager v4 →
0 bloquant. Leur pause « devine » est un 3-2-1 : un bip et un chiffre chaque seconde, blancs de 0,6-0,9 s entre
deux (d'où TROU_MAX = 1,0 s) ; la fin calme du passager (27,8-30,6 s) reste un avertissement.
Ce contrôle mesure l'absence ; il ne dit pas si ce qu'on entend ou voit est pertinent (ça reste au relecteur).
Dépendances : ffmpeg, numpy.
"""
import argparse, json, os, subprocess, sys, tempfile, wave
import numpy as np

SR = 16000
FEN = 0.1          # s
ECART_DB = 30.0    # sous le 90e centile = trou
TROU_MAX = 1.0     # s (le 3-2-1 du rétro et du passager laisse des blancs de 0,6-0,9 s entre les bips)
CALME_DB = 15.0    # sous le 90e centile = ni voix ni son net
CALME_MAX = 1.2    # s
FIN_LIBRE = 3.0    # s
FIGE_MAX = 1.0     # s
FIGE_AVERT = 0.5   # s
SEUIL_MVT = 0.15
PAUSES = {"pause_prediction": (0.5, 1.0), "pause_payoff": (0.0, 1.0)}   # durée permise d'une pause déclarée, s
PAUSE_FIGEE = 0.5  # part de la pause sans mouvement à partir de laquelle elle bloque


def bande_telephone(src):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", src, "-vn", "-ac", "1", "-ar", str(SR),
                                   "-af", "highpass=f=300,highpass=f=300", "-f", "f32le", "-"])
    return np.frombuffer(raw, np.float32)


def niveaux(x):
    n = int(SR * FEN)
    k = len(x) // n
    if k == 0:
        return None, None
    rms = np.sqrt(np.mean(x[:k * n].reshape(k, n) ** 2, axis=1) + 1e-12)
    db = 20 * np.log10(rms)
    return db, float(np.percentile(db, 90))


def plages_sous(db, seuil, duree_min):
    out, debut = [], None
    for i, b in enumerate(list(db < seuil) + [False]):
        if b and debut is None:
            debut = i
        elif not b and debut is not None:
            if (i - debut) * FEN > duree_min:
                out.append((debut * FEN, i * FEN, float(np.mean(db[debut:i]))))
            debut = None
    return out


def mouvement(video):
    """→ (différence moyenne entre images successives, images par seconde, durée)."""
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                            "stream=r_frame_rate", "-of", "json", video]))["streams"][0]
    a, b = j["r_frame_rate"].split("/"); fps = int(a) / int(b)
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", video, "-vf", "scale=90:160,format=gray",
                                   "-f", "rawvideo", "-"])
    g = np.frombuffer(raw, np.uint8).reshape(-1, 160, 90).astype(np.float32)
    return np.abs(np.diff(g, axis=0)).mean(axis=(1, 2)), fps, len(g) / fps


def figes(video, serie=None):
    d, fps, duree = serie or mouvement(video)
    plages, run = [], 0
    for i, v in enumerate(list(d) + [1e9]):
        if v < SEUIL_MVT:
            run += 1
        else:
            if run / fps > FIGE_AVERT:
                plages.append(((i - run) / fps, i / fps))
            run = 0
    return plages, duree


def pauses_declarees(chemin):
    """→ (pauses [(nom, t, fin)], bloquants). Lit pause_prediction et pause_payoff dans le timeline.json du film."""
    try:
        tl = json.load(open(chemin, encoding="utf-8"))
    except (OSError, ValueError) as e:
        return [], [f"PAUSES : {chemin} illisible ({e})"]
    ev = [e for e in (tl.get("events") if isinstance(tl, dict) else tl) or [] if isinstance(e, dict)]
    payoff = sorted(e["t"] for e in ev if e.get("name") == "payoff" and isinstance(e.get("t"), (int, float)))
    pauses, bloquants = [], []
    for nom, (mini, maxi) in PAUSES.items():
        les = [e for e in ev if e.get("name") == nom]
        if len(les) > 1:
            bloquants.append(f"PAUSES : {len(les)} événements {nom} (un seul permis)")
        for e in les[:1]:
            t, fin = e.get("t"), e.get("fin")
            if not isinstance(t, (int, float)) or not isinstance(fin, (int, float)) or fin <= t:
                bloquants.append(f"PAUSES : {nom} sans « t » et « fin »")
            elif not mini - 1e-6 <= fin - t <= maxi + 1e-6:
                bloquants.append(f"PAUSES : {nom} de {fin - t:.2f} s (permis : {mini} à {maxi} s)")
            elif not payoff:
                bloquants.append(f"PAUSES : {nom} déclarée sans événement payoff")
            elif nom == "pause_prediction" and fin > payoff[0] + 0.2:
                bloquants.append(f"PAUSES : pause_prediction finie à {fin:.2f} s, après le payoff ({payoff[0]:.2f} s)")
            elif nom == "pause_payoff" and t < payoff[0]:
                bloquants.append(f"PAUSES : pause_payoff à {t:.2f} s, avant le payoff ({payoff[0]:.2f} s)")
            else:
                pauses.append((nom, float(t), float(fin)))
    return pauses, bloquants


def hors_pauses(t0, t1, pauses):
    """Durée de la plage une fois retiré le temps des pauses déclarées qu'elle recouvre."""
    return (t1 - t0) - sum(max(0.0, min(t1, f) - max(t0, t)) for _, t, f in pauses)


def mesurer(video, son=None, pauses_tl=None):
    """→ (bloquants, lignes à imprimer). Ce que fait la commande, sans imprimer ni sortir."""
    bloquants, lignes = [], []
    pauses, b = pauses_declarees(pauses_tl) if pauses_tl else ([], [])
    bloquants += b
    serie = mouvement(video)
    plages, duree = figes(video, serie)
    fin = duree - FIN_LIBRE
    db, ref = niveaux(bande_telephone(son or video))
    if ref is None:
        bloquants.append("aucun son")
    else:
        lignes.append(f"  bande téléphone (> 300 Hz) : passages forts {ref:.1f} dB ; calme = sous {ref - CALME_DB:.1f} dB ;"
                      f" trou = sous {ref - ECART_DB:.1f} dB")
        for nom, seuil, limite in (("PASSAGE CALME", ref - CALME_DB, CALME_MAX), ("TROU DE SON", ref - ECART_DB, TROU_MAX)):
            for t0, t1, m in plages_sous(db, seuil, limite):
                reste = hors_pauses(t0, t1, pauses)
                if reste <= limite + 1e-6:
                    lignes.append(f"  pause déclarée : {nom.lower()} {t0:.1f}-{t1:.1f} s, {reste:.1f} s hors pause (permis)")
                    continue
                txt = f"{nom} {t0:.1f}-{t1:.1f} s ({t1 - t0:.1f} s" + (f", dont {reste:.1f} s hors pause déclarée" if reste < t1 - t0 else "") \
                      + f", {m:.1f} dB au téléphone" + (" : ni voix ni son net)" if nom == "PASSAGE CALME" else ")")
                (bloquants.append(txt) if t0 < fin else lignes.append("  avertissement (fin) : " + txt))
    d, fps, _ = serie
    for nom, t, f in pauses:
        tranche = d[int(round(t * fps)):max(int(round(t * fps)) + 1, int(round(f * fps)))]
        if len(tranche) and float((tranche < SEUIL_MVT).mean()) > PAUSE_FIGEE:
            bloquants.append(f"IMAGE FIGÉE pendant {nom} ({t:.2f}-{f:.2f} s) : la pause se remplit par le regard et le geste")
        else:
            lignes.append(f"  {nom} {t:.2f}-{f:.2f} s : l'image bouge")
    for t0, t1 in plages:
        if t0 >= fin:
            continue
        if t1 - t0 > FIGE_MAX:
            bloquants.append(f"IMAGE FIGÉE {t0:.2f}-{t1:.2f} s ({t1 - t0:.2f} s)")
        else:
            lignes.append(f"  avertissement : image figée {t0:.2f}-{t1:.2f} s ({t1 - t0:.2f} s)")
    return bloquants, lignes


def _film_essai(dossier, nom, duree, silences, fige=None, fps=10):
    """Film de synthèse : bruit blanc (la « voix ») sauf pendant les silences, image qui bouge sauf pendant « fige »."""
    rng = np.random.default_rng(7)
    x = rng.uniform(-0.3, 0.3, int(SR * duree)).astype(np.float32)
    for a, b in silences:
        x[int(a * SR):int(b * SR)] = 0
    son = os.path.join(dossier, nom + ".wav")
    with wave.open(son, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
    images = rng.integers(0, 255, (int(duree * fps), 160, 90), dtype=np.uint8)
    if fige:
        a, b = int(fige[0] * fps), int(fige[1] * fps)
        images[a:b] = images[a]
    video = os.path.join(dossier, nom + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "90x160", "-r", str(fps), "-i", "-",
                    "-c:v", "libx264", "-qp", "0", "-pix_fmt", "yuv420p", video], input=images.tobytes(), check=True)
    return video, son


def essai():
    """Chaque cas dit ce que le contrôle doit rendre ; code 1 si un seul ne le rend pas."""
    cas = [  # nom, silences, image figée, événements du timeline, attendu (mot dans un bloquant, ou None = accepté)
        ("son et image partout", [], None, None, None),
        ("calme de 1,6 s sans pause déclarée", [(5.0, 6.6)], None, None, "PASSAGE CALME"),
        ("calme de 1,6 s avec une pause de prédiction de 0,8 s déclarée", [(5.0, 6.6)], None,
         [{"name": "pause_prediction", "t": 5.4, "fin": 6.2}, {"name": "payoff", "t": 6.6}], None),
        ("pause de prédiction de 1,4 s déclarée", [(5.0, 6.4)], None,
         [{"name": "pause_prediction", "t": 5.0, "fin": 6.4}, {"name": "payoff", "t": 6.6}], "PAUSES"),
        ("pause déclarée, image figée pendant la pause", [(5.0, 6.6)], (5.4, 6.2),
         [{"name": "pause_prediction", "t": 5.4, "fin": 6.2}, {"name": "payoff", "t": 6.6}], "IMAGE FIGÉE pendant"),
        ("calme de 2,6 s autour d'une pause de 0,8 s", [(4.6, 7.2)], None,
         [{"name": "pause_prediction", "t": 5.4, "fin": 6.2}, {"name": "payoff", "t": 7.2}], "PASSAGE CALME"),
        ("pause après le payoff de 0,9 s dans un calme de 1,7 s", [(6.0, 7.7)], None,
         [{"name": "payoff", "t": 6.0}, {"name": "pause_payoff", "t": 6.4, "fin": 7.3}], None),
        ("pause de prédiction placée après le payoff", [(5.0, 6.6)], None,
         [{"name": "payoff", "t": 4.0}, {"name": "pause_prediction", "t": 5.4, "fin": 6.2}], "PAUSES"),
    ]
    rate = 0
    with tempfile.TemporaryDirectory() as d:
        for i, (nom, silences, fige, ev, attendu) in enumerate(cas):
            video, son = _film_essai(d, f"cas{i}", 12.0, silences, fige)
            tl = None
            if ev is not None:
                tl = os.path.join(d, f"cas{i}.json")
                json.dump({"events": ev}, open(tl, "w"))
            bloquants, _ = mesurer(video, son, tl)
            ok = (not bloquants) if attendu is None else any(attendu in b for b in bloquants)
            rate += not ok
            print(f"  {'ok ' if ok else 'RATÉ'} {nom} : attendu {'accepté' if attendu is None else attendu}, "
                  f"rendu {'accepté' if not bloquants else ' ; '.join(bloquants)}")
    print(f"== essai de tools/attention.py : {len(cas) - rate} sur {len(cas)}")
    return 1 if rate else 0


def main():
    if sys.argv[1:2] == ["--essai"]:
        sys.exit(essai())
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--son", help="piste son séparée (sinon le son de la vidéo)")
    ap.add_argument("--pauses", help="timeline.json du film : pauses déclarées (pause_prediction, pause_payoff)")
    a = ap.parse_args()
    print(f"== attention : {a.video}" + (f" + {a.son}" if a.son else "") + (f" ; pauses de {a.pauses}" if a.pauses else ""))
    bloquants, lignes = mesurer(a.video, a.son, a.pauses)
    print("\n".join(lignes))
    for b in bloquants:
        print("  BLOQUANT : " + b)
    print(f"== {len(bloquants)} bloquant(s)" + ("" if bloquants else " : quelque chose à entendre et à voir partout"))
    sys.exit(1 if bloquants else 0)


if __name__ == "__main__":
    main()
