#!/usr/bin/env python3
"""Contrôle vidéo automatique avant export (h 24/11 « pixel perfect tout le temps ») : regarde le film rendu, mesure, et BLOQUE.
Remplace le « c'est au niveau » à l'œil sur des images fixes, qui a laissé partir le 24/11 un Reel sans sous-titres, des
sauts de 70 px par image sans flou et un mouvement de pantin. Appelé par tools/export.sh avant tout encodage.

Usage :
  python3 tools/controle_video.py muet.mp4 --film essais/<nom>          # 0 = tout passe ; 1 = au moins un point bloquant
  python3 tools/controle_video.py film.mp4 --script episodes/<id>/script.json   # hors export (sous-titres seulement si --script)
  python3 tools/controle_video.py film.mp4 --sans-voix                  # film muet : pas de contrôle des sous-titres
Options : --json rapport.json (défaut : essais/<nom>/controle_video.json) ; --planches dossier (défaut : build/controle_video/<nom>/).

Quatre contrôles, chacun calibré sur nos films et sur les gagnants (tableau en fin de fichier) :
  1. SOUS-TITRES (Reel avec voix, h 24/11 « obligatoires, mot à mot ») : la vidéo est lue par OCR (tesseract, 4 images/s) et
     comparée aux mots dits (episodes/<id>/script.json dont "pitch" ou "sources" pointe vers essais/<nom>, sinon dans
     essais/<nom>/ : voix*/reperes.json, mots_bruts.json, mots_*.txt ou script.json). Bloquant si moins de 75 % des mots du script (3 lettres et plus) sont lus à l'écran.
     Film muet : écrire « Sans voix : <raison> » dans essais/<nom>/CONTROLE.md.
  2. À-COUPS (tools/oeil.py : une image qui change d'un coup quand ses voisines bougent peu ; apparition sèche, saut, coupe) :
     chaque à-coup doit être déclaré voulu dans CONTROLE.md par une ligne « À-coup voulu : 8,2 s (choc de l'airbag) » ou
     « Coupe voulue : 6,9 s (saut de temps) » (± 0,25 s). Bloquant : un à-coup non déclaré, ou plus d'un déclaré par 5 s.
  3. SAUTS SANS FLOU : la vitesse de chaque morceau d'image est MESURÉE (corrélation de phase par tuiles de 80 px) ; toute
     image où un morceau avance de plus de 36 px par image (à 1080 de large, 30 i/s ; image de coupe exclue) doit tomber dans une plage de flou de
     mouvement DÉCLARÉE par le film (window.timeline() → "flou": [[t0, t1]], posée là où Mouvement.flou est actif ;
     tools/mouvement.js). Bloquant : plus de 3 images rapides hors de ces plages. Le flou lui-même n'est pas mesurable de
     façon sûre sur la vidéo (essai du 24/11 sur l'impact main à midi rendu flou et net : les mesures d'étalement se
     recouvrent) ; d'où ce croisement vitesse mesurée × flou déclaré, qui attrape l'oubli, pas la tricherie.
  4. PLAGES FIGÉES (h 24/11 « un ralenti qui ne s'arrête jamais ») : aucune plage de plus de 1,0 s où rien ne bouge
     (différence moyenne < 0,08 entre images, gris 180×320) ; une image tenue respire (poussée lente, poussière, lumière).
     Le carton final ne fait pas exception. 0,5 à 1,0 s : avertissement.
Rien ne lève un blocage sauf « accord de h : <contrôle> » écrit dans CONTROLE.md (lecons A2 : seul h lève un blocage).
Dépendances : ffmpeg, numpy, Pillow, tesseract (cloud : apt-get install -y tesseract-ocr ; Mac : brew install tesseract).
"""
import argparse, glob, json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oeil

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEUIL_SOUS_TITRES = 0.75
VITESSE_RAPIDE = 36          # px par image à 1080 de large (calibré 24/11 : main v3 jusqu'à 146, pano de la pince 44, grattoir du rétro 27)
MAX_SOUS_FLOUTEES = 3
FIGE_DIFF, FIGE_ALERTE, FIGE_ATTENTION = 0.08, 1.0, 0.5
NOMBRES = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven", "8": "eight",
           "9": "nine", "10": "ten", "20th": "twentieth", "12": "twelve", "100": "hundred"}


def probe(f):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                            "stream=width,height,r_frame_rate:format=duration", "-of", "json", f]))
    a, b = j["streams"][0]["r_frame_rate"].split("/")
    return int(j["streams"][0]["width"]), int(j["streams"][0]["height"]), int(a) / int(b), float(j["format"]["duration"])


def images(f, w, h, fps=30):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"fps={fps},scale={w}:{h},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w)


# ---------------------------------------------------------------- 1. sous-titres
def norm(m):
    m = m.lower().replace("’", "'")
    m = re.sub(r"[^a-z0-9'àâçéèêëîïôûùüÿœ]", "", m)
    return NOMBRES.get(m, m)


def _texte(chemin):
    """Mots d'un fichier de script ou de repères : script.json ("lines"), reperes.json ("mots"), mots_bruts.json, mots_*.txt."""
    if chemin.endswith(".txt"):
        return re.sub(r"\[[^\]]*\]", " ", open(chemin).read())
    j = json.load(open(chemin))
    if isinstance(j, dict) and "lines" in j:
        return " ".join(l.get("text", "") for l in j["lines"])
    mots = j.get("mots", []) if isinstance(j, dict) else j
    return " ".join(m.get("w", "") for m in mots if isinstance(m, dict))


def mots_du_script(film, script):
    """Ce que la voix dit. Ordre : --script ; episodes/<id>/script.json qui pointe vers essais/<nom>/ ; dans essais/<nom>/ :
    voix*/reperes.json, voix*/mots_bruts.json, voix*/mots_*.txt (le plus récent), voix*/script.json."""
    if script:
        return _texte(script), script
    if not film:
        return None, None
    nom = os.path.basename(os.path.normpath(film))
    for s in sorted(glob.glob(os.path.join(RACINE, "episodes/*/script.json"))):
        try:
            j = json.load(open(s))
        except Exception:
            continue
        if any(f"essais/{nom}/" in str(j.get(k, "")) for k in ("pitch", "sources", "film")):
            return _texte(s), os.path.relpath(s, RACINE)
    for motif in ("voix*/reperes.json", "voix*/mots_bruts.json", "voix*/mots_*.txt", "voix*/script.json"):
        trouves = sorted(glob.glob(os.path.join(film, motif)), key=os.path.getmtime, reverse=True)
        if trouves:
            return _texte(trouves[0]), os.path.relpath(trouves[0], RACINE)
    return None, None


def ocr_film(video, dur, dossier):
    if not shutil.which("tesseract"):
        if sys.platform.startswith("linux") and os.geteuid() == 0:
            print("  tesseract absent : installation (apt-get install -y tesseract-ocr)…")
            subprocess.run("apt-get install -y -q tesseract-ocr >/dev/null 2>&1 || (apt-get update -q >/dev/null 2>&1 && "
                           "apt-get install -y -q tesseract-ocr >/dev/null 2>&1)", shell=True)
        if not shutil.which("tesseract"):
            return None
    os.makedirs(dossier, exist_ok=True)
    for p in glob.glob(os.path.join(dossier, "o_*.png")):
        os.remove(p)
    subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", "fps=4,scale=540:-2", os.path.join(dossier, "o_%04d.png")], check=True)
    pngs = sorted(glob.glob(os.path.join(dossier, "o_*.png")))
    def lire(p):
        r = subprocess.run(["tesseract", p, "-", "--psm", "11"], capture_output=True, text=True,
                           env={**os.environ, "OMP_THREAD_LIMIT": "1"})   # sans cette limite : 20 s par image au lieu de 0,1 s
        return [norm(m) for m in r.stdout.split() if norm(m)]
    with ThreadPoolExecutor(max(2, os.cpu_count() or 2)) as ex:
        lus = list(ex.map(lire, pngs))
    for p in pngs:
        os.remove(p)
    return lus   # une liste de mots par quart de seconde


def controle_sous_titres(video, dur, film, script, dossier):
    texte, source = mots_du_script(film, script)
    if not texte:
        return {"ok": False, "detail": "script introuvable : donner --script, ou episodes/<id>/script.json avec \"pitch\" vers "
                "essais/<nom>/, ou écrire « Sans voix : … » dans CONTROLE.md"}
    attendus = [norm(m) for m in texte.split()]
    attendus = [m for m in attendus if len(m) >= 3]
    lus = ocr_film(video, dur, dossier)
    if lus is None:
        return {"ok": False, "detail": "tesseract absent (cloud : apt-get install -y tesseract-ocr ; Mac : brew install tesseract)"}
    vus = set(m for q in lus for m in q)
    trouves = [m for m in attendus if m in vus]
    manquants = sorted(set(attendus) - vus)
    taux = len(trouves) / max(1, len(attendus))
    # plus longue plage sans aucun mot du script à l'écran, entre le premier et le dernier mot lu
    idx = [i for i, q in enumerate(lus) if set(q) & set(attendus)]
    trou = max((b - a for a, b in zip(idx, idx[1:])), default=0) / 4
    return {"ok": taux >= SEUIL_SOUS_TITRES, "taux": round(taux, 2), "script": source, "mots_attendus": len(attendus),
            "manquants": manquants[:30], "plus_long_trou_s": trou,
            "detail": f"{taux:.0%} des mots du script lus à l'écran (seuil {SEUIL_SOUS_TITRES:.0%}) ; plus long trou entre deux "
                      f"mots lus {trou:.1f} s"}


# ---------------------------------------------------------------- 2. à-coups
def lignes_controle(film):
    p = os.path.join(film, "CONTROLE.md") if film else ""
    return open(p).read() if p and os.path.exists(p) else ""


def temps_declares(texte):
    t = []
    for m in re.finditer(r"(?:à-coup|a-coup|coupe)s?\s+voulu(?:e)?s?\s*:\s*([^\n|]+)", texte, re.I):
        t += [float(x.replace(",", ".")) for x in re.findall(r"(\d+(?:[.,]\d+)?)\s*s\b", m.group(1))]
    return t


def controle_acoups(video, dur, declares):
    _, acoups, sauts, v95 = oeil.mesure(video)
    libres = [a for a in acoups if not any(abs(a - d) <= 0.25 for d in declares)]
    trop = len(declares) > max(1, dur / 5)
    return {"ok": not libres and not trop, "a_coups_s": [round(a, 2) for a in acoups], "non_declares_s": [round(a, 2) for a in libres],
            "declares_s": declares, "sauts_de_regard_par_10s": round(len(sauts) / dur * 10, 1), "vitesse_regard_p95": round(float(v95), 1),
            "detail": f"{len(acoups)} à-coup(s), {len(libres)} non déclaré(s)" + (f" ; {len(declares)} déclarés, plus d'un par 5 s" if trop else "")}


# ---------------------------------------------------------------- 3. sauts sans flou
def decalage(a, b):
    """Décalage (dy, dx) de a vers b par corrélation de phase, et netteté du pic (0-1)."""
    A, B = np.fft.fft2(a - a.mean()), np.fft.fft2(b - b.mean())
    R = A.conj() * B
    R /= np.abs(R) + 1e-6
    r = np.fft.ifft2(R).real
    i = np.unravel_index(np.argmax(r), r.shape)
    d = [(i[k] + r.shape[k] // 2) % r.shape[k] - r.shape[k] // 2 for k in (0, 1)]
    return d[0], d[1], float(r.max())


def vitesses(F, W):
    """Vitesse maximale (px vidéo par image, ramenée à 1080 de large) d'un morceau d'image, pour chaque paire d'images.
    F : gris 360×640. Tuiles de 80 px ; une tuile compte si elle change vraiment (≥ 80 px qui bougent de plus de 40 niveaux)."""
    T = 80; H, L = F.shape[1:]; fen = np.outer(np.hanning(T), np.hanning(T)); ech = 1080 / L
    v = np.zeros(len(F))
    for i in range(1, len(F)):
        a, b = F[i - 1].astype(np.float32), F[i].astype(np.float32)
        if np.abs(b - a).mean() < 0.4:
            continue
        for y in range(0, H - T + 1, T):
            for x in range(0, L - T + 1, T):
                ta, tb = a[y:y + T, x:x + T], b[y:y + T, x:x + T]
                if (np.abs(tb - ta) > 40).sum() < 80:
                    continue
                dy, dx, pic = decalage(ta * fen, tb * fen)
                if pic >= 0.08:
                    v[i] = max(v[i], np.hypot(dx, dy) * ech)
    return v


def plages_flou(film):
    """Plages de flou déclarées par le film : timeline.json → "flou": [[t0, t1], …] (window.timeline() du film, écrit par
    tools/rendu_html.mjs --timeline). Mouvement.flou n'est pas visible à coup sûr sur la vidéo (mesuré le 24/11 : flou et net
    se recouvrent sur les mesures d'étalement), donc on croise la vitesse MESURÉE avec le flou DÉCLARÉ."""
    tl = sorted(glob.glob(os.path.join(film, "timeline*.json")), key=os.path.getmtime, reverse=True) if film else []
    if not tl:
        return []
    p = tl[0]   # la plus récente (main à midi v4 : timeline4.json)
    try:
        j = json.load(open(p))
    except Exception:
        return []
    return [tuple(x) for x in j.get("flou", [])]


def controle_flou(F, W, film, coupes=(), fps=30):
    v = vitesses(F, W)
    for c in coupes:   # une coupe donne un faux décalage : l'image de la coupe et la suivante ne comptent pas
        for i in (round(c * fps), round(c * fps) + 1):
            if 0 <= i < len(v): v[i] = 0
    plages = plages_flou(film)
    rapides = [i for i in range(len(v)) if v[i] > VITESSE_RAPIDE]
    sans = [i for i in rapides if not any(a - 0.05 <= i / fps <= b + 0.05 for a, b in plages)]
    return {"ok": len(sans) <= MAX_SOUS_FLOUTEES, "images_rapides": len(rapides), "plages_flou": plages,
            "sous_floutees": [{"t": round(i / fps, 2), "px_par_image": int(v[i])} for i in sans][:20],
            "vitesse_max_px": int(v.max()) if len(v) else 0,
            "detail": f"{len(rapides)} image(s) rapides (> {VITESSE_RAPIDE} px/image, max {int(v.max()) if len(v) else 0}), dont "
                      f"{len(sans)} hors des plages de flou déclarées dans timeline.json (tolérance {MAX_SOUS_FLOUTEES})"}


# ---------------------------------------------------------------- 4. plages figées
def controle_fige(F):
    d = np.abs(np.diff(F.astype(np.float32), axis=0)).mean(axis=(1, 2))
    plages, debut = [], None
    for i, v in enumerate(np.r_[d, 99]):
        if v < FIGE_DIFF and debut is None:
            debut = i
        elif v >= FIGE_DIFF and debut is not None:
            if (i - debut) / 30 >= FIGE_ATTENTION:
                plages.append((round(debut / 30, 2), round((i - debut) / 30, 2)))
            debut = None
    graves = [p for p in plages if p[1] >= FIGE_ALERTE]
    return {"ok": not graves, "plages": [{"t": a, "duree_s": b} for a, b in plages],
            "detail": f"{len(graves)} plage(s) figée(s) ≥ {FIGE_ALERTE} s, {len(plages) - len(graves)} entre {FIGE_ATTENTION} et {FIGE_ALERTE} s"}


# ---------------------------------------------------------------- planches à l'instant fautif
def planche(video, t, sortie):
    os.makedirs(os.path.dirname(sortie), exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, t - 0.2):.2f}", "-i", video, "-vf",
                    "fps=10,scale=216:-2,tile=5x1", "-frames:v", "1", sortie])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--film"); ap.add_argument("--script"); ap.add_argument("--sans-voix", action="store_true")
    ap.add_argument("--json"); ap.add_argument("--planches")
    ap.add_argument("--seulement", help="liste de contrôles séparés par des virgules : sous_titres,a_coups,flou,fige")
    a = ap.parse_args()
    W, H, fps, dur = probe(a.video)
    nom = os.path.basename(os.path.normpath(a.film)) if a.film else os.path.splitext(os.path.basename(a.video))[0]
    dossier = a.planches or os.path.join(RACINE, "build", "controle_video", nom)
    texte = lignes_controle(a.film)
    accords = {m.strip().lower() for m in re.findall(r"accord de h\s*:\s*([a-z_\-]+)", texte, re.I)}
    sans_voix = a.sans_voix or bool(re.search(r"sans voix\s*:\s*\S.{5,}", texte, re.I))
    faire = set((a.seulement or "sous_titres,a_coups,flou,fige").split(","))
    print(f"Contrôle vidéo : {a.video} ({W}×{H}, {fps:.0f} i/s, {dur:.1f} s)")
    R = {}
    if "sous_titres" in faire:
        R["sous_titres"] = {"ok": True, "detail": "film muet (« Sans voix » dans CONTROLE.md ou --sans-voix)"} if sans_voix \
            else controle_sous_titres(a.video, dur, a.film, a.script, dossier)
    if "a_coups" in faire:
        R["a_coups"] = controle_acoups(a.video, dur, temps_declares(texte))
    if "flou" in faire or "fige" in faire:
        F = images(a.video, 360, 640)
        if "flou" in faire:
            R["flou"] = controle_flou(F, W, a.film, R.get("a_coups", {}).get("a_coups_s", []))
        if "fige" in faire:
            R["fige"] = controle_fige(F)
    bloque = False
    for k, r in R.items():
        leve = (not r["ok"]) and k in accords
        r["accord_de_h"] = leve
        etat = "ok" if r["ok"] else ("LEVÉ (accord de h)" if leve else "BLOQUANT")
        bloque |= (not r["ok"]) and not leve
        print(f"  {etat:<20} {k:<12} {r['detail']}")
        instants = r.get("non_declares_s") or [s["t"] for s in r.get("sous_floutees", [])] or [p["t"] for p in r.get("plages", []) if p["duree_s"] >= FIGE_ALERTE]
        if not r["ok"]:
            for t in instants[:4]:
                p = os.path.join(dossier, f"{k}_{t:05.2f}.jpg"); planche(a.video, t, p); print(f"      regarder : {p}")
    rapport = {"video": a.video, "duree_s": round(dur, 2), "ok": not bloque, "controles": R}
    sortie = a.json or (os.path.join(a.film, "controle_video.json") if a.film else None)
    if sortie:
        json.dump(rapport, open(sortie, "w"), ensure_ascii=False, indent=1)
        print(f"  rapport : {sortie}")
    print("CONTRÔLE VIDÉO : " + ("tout passe" if not bloque else "BLOQUÉ, rien n'est encodé"))
    sys.exit(1 if bloque else 0)


if __name__ == "__main__":
    main()
