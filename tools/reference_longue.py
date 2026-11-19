#!/usr/bin/env python3
"""Mesure des vidéos longues de référence (YouTube) et de nos propres épisodes, avec les MÊMES règles de calcul,
pour comparer chiffre contre chiffre au lieu d'impressions. Chaîne FR longue (16:9, 12-20 min, sans visage).

  python3 tools/reference_longue.py ids.txt --out recherche/ref/      # mesure les vidéos de la liste
  python3 tools/reference_longue.py --notre exports/<id>/<id>_16x9.mp4 --srt videos/<id>/sous_titres.srt --out …
  python3 tools/reference_longue.py --tableau recherche/ref/            # tableau Markdown de tous les .json mesurés

ids.txt : un identifiant de vidéo YouTube par ligne (11 caractères), suivi si on veut d'une étiquette ; # = commentaire.
Il faut yt-dlp (`pip install yt-dlp`) ; dans le cloud, le client `web_embedded` donne métadonnées, sous-titres auto,
carte « moments les plus revus » et planches d'images, jamais la vidéo elle-même. Pillow + numpy pour les images.

Ce qui est mesuré (une ligne par vidéo, fichier <id>.json) :
  - emballage : vues, abonnés, multiple = vues ÷ médiane des 40 dernières vidéos longues de la chaîne, titre (longueur,
    tutoiement, nombre, « chaque / expliqué / en N minutes », points de suspension, majuscules) ;
  - voix (sous-titres auto `fr-orig`) : mots, débit global et par minute (mots ÷ durée parlée), mots dits avant 30 s,
    « tu » contre « vous » pour 1 000 mots, adresses directes (« imagine », « toi », « regarde », « essaie ») ;
  - moments revus : bosses de la carte (hors 1re case) au-dessus de 1,5 × la médiane, en secondes ;
  - image (planches YouTube, ~1 vignette toutes les 2-10 s, 160 × 90) : part des vignettes qui changent par rapport
    à la précédente (écart moyen > 12/255), couleurs distinctes (5 bits par canal), part du fond dominant (pixels dans
    la couleur la plus fréquente : un écran de pictogrammes sur papier ≈ 0,5-0,7, une scène dense ≈ 0,1-0,2).
  Nos vidéos passent par le même calcul : vignettes 160 × 90 prises au même pas (--pas, 5 s par défaut), débit tiré
  du SRT. Limite : une planche à 5-10 s sous-estime le rythme réel des coupes ; on compare des pas égaux.
  --juge : en plus, Gemini regarde 3 extraits de chaque vidéo déjà mesurée (0-75 s, 60 s au milieu, 60 dernières s,
  lecture YouTube native, basse résolution) et répond par questions fermées : coupes comptées, part des plans avec un
  personnage expressif, texte à l'écran, bruitages, musique, pauses, adresses au spectateur, accroche, fin. ESTIMATIONS
  d'un juge (instables, cf. DEMARRAGE §2 Juges) : seuls les écarts nets et répétés sur plusieurs vidéos comptent.
  python3 tools/reference_longue.py --juge recherche/ref/        # complète chaque <id>.json d'un champ "juge"
Doc : docs/chaine_fr/percer_longue_fr_2026-11-19.md."""
import argparse, glob, io, json, os, re, statistics, subprocess, sys, tempfile, urllib.error, urllib.request

YT = ["yt-dlp", "--extractor-args", "youtube:player_client=web_embedded", "--ignore-no-formats-error", "--no-warnings"]
ADRESSES = ["imagine", "toi", "regarde", "essaie", "écoute", "avoue", "devine", "réfléchis"]


def sh(args, timeout=180):
    r = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
    return r.stdout


def mots(txt):
    return re.findall(r"[a-zàâäéèêëîïôöùûüç0-9'’-]+", txt.lower())


def meta(vid):
    out = sh(YT + ["-J", f"https://www.youtube.com/watch?v={vid}"])
    return json.loads(out) if out.strip() else None


def sous_titres(vid, tmp):
    sh(YT + ["--skip-download", "--write-auto-subs", "--sub-langs", "fr-orig,fr", "--sub-format", "json3",
             "-o", os.path.join(tmp, "%(id)s.%(ext)s"), f"https://www.youtube.com/watch?v={vid}"])
    for lang in ("fr-orig", "fr"):
        p = os.path.join(tmp, f"{vid}.{lang}.json3")
        if os.path.exists(p):
            ev = json.load(open(p)).get("events", [])
            segs = []
            for e in ev:
                t = e.get("tStartMs", 0) / 1000
                for s in e.get("segs") or []:
                    w = s.get("utf8", "").strip()
                    if w and w != "\n":
                        segs.append((t + s.get("tOffsetMs", 0) / 1000, w))
            return segs
    return []


def srt_segs(path):
    """Mots d'un SRT, chacun daté par interpolation linéaire dans son sous-titre (début → fin)."""
    segs, cue = [], None
    def vider():
        if cue and cue[2]:
            a, b, ws = cue
            segs.extend((a + (b - a) * (i + 0.5) / len(ws), w) for i, w in enumerate(ws))
    for line in open(path, encoding="utf-8"):
        m = re.match(r"(\d+):(\d+):(\d+)[,.](\d+) --> (\d+):(\d+):(\d+)[,.](\d+)", line)
        if m:
            vider()
            g = list(map(int, m.groups()))
            cue = (g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000, g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000, [])
        elif line.strip() and not line.strip().isdigit() and cue is not None:
            cue[2].extend(mots(line))
    vider()
    return segs


def voix(segs, duree):
    toks = [(t, w) for t, txt in segs for w in mots(txt)]
    if not toks:
        return {}
    n = len(toks)
    par_min = {}
    for t, _ in toks:
        par_min[int(t // 60)] = par_min.get(int(t // 60), 0) + 1
    pleines = [v / 60 for k, v in par_min.items() if (k + 1) * 60 <= toks[-1][0]]
    ws = [w for _, w in toks]
    def per1k(f):
        return round(1000 * sum(1 for w in ws if f(w)) / n, 1)
    return {
        "mots": n,
        "debit": round(n / max(1, toks[-1][0] - toks[0][0]), 2),
        "debit_min_med": round(statistics.median(pleines), 2) if pleines else None,
        "debit_min_min": round(min(pleines), 2) if pleines else None,
        "debit_0_60": round(sum(1 for t, _ in toks if t < 60) / 60, 2),
        "texte_30s": " ".join(w for t, w in toks if t < 30),
        "tu_1k": per1k(lambda w: w in ("tu", "t'", "ton", "ta", "tes", "toi", "te")),
        "vous_1k": per1k(lambda w: w in ("vous", "votre", "vos")),
        "adresses_1k": per1k(lambda w: w in ADRESSES),
        "fin_texte": " ".join(w for t, w in toks if t > toks[-1][0] - 25),
    }


def bosses(hm):
    if not hm:
        return []
    v = [h["value"] for h in hm]
    med = statistics.median(v[1:])
    return [round(hm[i]["start_time"]) for i in range(2, len(v) - 1)
            if v[i] > 1.5 * med and v[i] >= v[i - 1] and v[i] >= v[i + 1]]


def mesures_images(vignettes):
    import numpy as np
    if len(vignettes) < 3:
        return {}
    chg, coul, fond = [], [], []
    prev = None
    for im in vignettes:
        a = np.asarray(im.convert("RGB").resize((160, 90)), dtype=np.int16)
        q = (a >> 3)
        keys = (q[..., 0] << 10) | (q[..., 1] << 5) | q[..., 2]
        u, c = np.unique(keys, return_counts=True)
        coul.append(len(u))
        fond.append(c.max() / keys.size)
        if prev is not None:
            chg.append(float(np.abs(a - prev).mean()) > 12)
        prev = a
    return {"vignettes": len(vignettes), "part_changent": round(sum(chg) / len(chg), 2),
            "couleurs_med": int(statistics.median(coul)), "fond_dominant_med": round(statistics.median(fond), 2)}


def planches(d):
    from PIL import Image
    fmts = [f for f in d.get("formats", []) if f.get("format_id", "").startswith("sb")]
    if not fmts:
        return [], None
    f = max(fmts, key=lambda f: f.get("width") or 0)
    cols, rows, w, h = f.get("columns", 5), f.get("rows", 5), f["width"], f["height"]
    ims, pas = [], None
    for fr in f.get("fragments", []):
        url = fr.get("url") or (f.get("fragment_base_url", "") + fr.get("path", ""))
        try:
            data = urllib.request.urlopen(url, timeout=30).read()
        except Exception:
            continue
        sheet = Image.open(io.BytesIO(data))
        n = cols * rows
        if fr.get("duration"):
            pas = fr["duration"] / n
        for i in range(n):
            x, y = (i % cols) * w, (i // cols) * h
            if y + h <= sheet.height and x + w <= sheet.width:
                ims.append(sheet.crop((x, y, x + w, y + h)))
    if pas:
        ims = ims[: int(d.get("duration", 0) / pas) + 1]
    return ims, pas


def mediane_chaine(cid):
    out = sh(YT + ["--flat-playlist", "--playlist-end", "40", "-J", f"https://www.youtube.com/channel/{cid}/videos"], 240)
    try:
        e = json.loads(out).get("entries", [])
    except Exception:
        return None, 0
    v = [x.get("view_count") for x in e if x.get("view_count")]
    return (int(statistics.median(v)) if v else None), len(v)


def titre(t):
    tl = t.lower()
    lettres = [c for c in t if c.isalpha()]
    return {"car": len(t), "tutoie": bool(re.search(r"\b(tu|ton|ta|tes|toi|t')\b", tl)),
            "vouvoie": bool(re.search(r"\b(vous|votre|vos)\b", tl)), "nombre": bool(re.search(r"\d", t)),
            "liste_ou_tout": bool(re.search(r"\bchaque\b|\btous les\b|\btoutes les\b|expliqu|en \d+ min", tl)),
            "suspension": "…" in t or "..." in t,
            "majuscules": round(sum(c.isupper() for c in lettres) / max(1, len(lettres)), 2)}


def mesurer(vid, etiquette=""):
    d = meta(vid)
    if not d:
        return None
    with tempfile.TemporaryDirectory() as tmp:
        segs = sous_titres(vid, tmp)
    med, n = mediane_chaine(d.get("channel_id")) if d.get("channel_id") else (None, 0)
    ims, pas = planches(d)
    return {"id": vid, "etiquette": etiquette, "titre": d.get("title"), "chaine": d.get("channel"),
            "abonnes": d.get("channel_follower_count"), "vues": d.get("view_count"),
            "date": d.get("upload_date"), "duree": d.get("duration"),
            "likes_pct": round(100 * (d.get("like_count") or 0) / max(1, d.get("view_count") or 1), 2),
            "com_1k": round(1000 * (d.get("comment_count") or 0) / max(1, d.get("view_count") or 1), 2),
            "chapitres": len(d.get("chapters") or []), "mediane_chaine": med, "videos_chaine": n,
            "multiple": round(d["view_count"] / med, 1) if med else None,
            "titre_m": titre(d.get("title", "")), "voix": voix(segs, d.get("duration")),
            "bosses": bosses(d.get("heatmap")), "pas_planche": round(pas, 1) if pas else None,
            "image": mesures_images(ims), "description_debut": (d.get("description") or "")[:400]}


def notre(video, srt, pas):
    from PIL import Image
    dur = float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video]).strip())
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", f"fps=1/{pas},scale=160:90",
                        os.path.join(tmp, "f%05d.png")], check=True)
        ims = [Image.open(p).copy() for p in sorted(glob.glob(os.path.join(tmp, "*.png")))]
    segs = srt_segs(srt) if srt else []
    return {"id": os.path.basename(video), "etiquette": "nous", "titre": "", "duree": round(dur),
            "voix": voix([(t, w) for t, w in segs], dur), "pas_planche": pas, "image": mesures_images(ims)}


MODELES = os.environ.get("JUGE_MODELES", "gemini-3.6-flash,gemini-3.5-flash,gemini-3-flash-preview,gemini-3.8-flash,"
                         "gemini-3.7-flash,gemini-flash-latest").split(",")
CONSIGNE_JUGE = """You watch 3 clips of a French faceless explainer video on YouTube (clip 1 = opening 0-75 s, clip 2 = 60 s
from the middle, clip 3 = last 60 s). Measure like a video editor. Answer ONLY with JSON in French. Count, do not guess:
if unsure write null. Schema:
{"clips": [{"clip": 1, "coupes": <number of visual cuts or full image changes you counted>,
  "part_plans_personnage_expressif": <0-1, share of shots showing a character/person whose face shows an emotion>,
  "part_plans_scene_humaine": <0-1, share of shots showing a human situation (someone doing something) vs objects/diagrams/text>,
  "part_temps_texte_ecran": <0-1, share of time with a keyword or text on screen>,
  "bruitages": <number of distinct sound effects heard>, "musique": "aucune|discrete|presente|forte",
  "pauses_voix_plus_1s": <number>, "adresses_spectateur": ["<exact French words where the narrator asks the viewer to do, guess or answer something>"],
  "style_image": "<max 12 words>"}],
 "accroche_5s": "<what is seen and said in the first 5 seconds, max 25 words>",
 "accroche_30s": "<how the first 30 s create a question or promise, max 30 words>",
 "repere_structure": "<how the viewer knows where he is in the video (numbering, list, chapters…), max 20 words>",
 "fin": "<what the last 30 s do: summary, question to comment, subscribe call, teaser of another video, end screen; max 30 words>",
 "personnage_recurrent": "oui|non", "voix": "humaine|synthetique|incertain", "ton_voix": "<max 8 words>"}"""


def juge(r, video=None):
    """r : mesure d'une vidéo YouTube ; video : chemin d'une de nos vidéos (extraits envoyés en ligne, 360p)."""
    import base64
    dur = r.get("duree") or 600
    m = max(80, dur / 2 - 30)
    clips = [(0, 75), (m, m + 60), (max(m + 61, dur - 60), dur)]
    parts = [{"text": CONSIGNE_JUGE}]
    for a, b in clips:
        if video:
            data = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", video, "-vf", "scale=-2:360",
                                   "-c:v", "libx264", "-crf", "32", "-preset", "veryfast", "-c:a", "aac", "-b:a", "64k",
                                   "-movflags", "frag_keyframe+empty_moov", "-f", "mp4", "-"], capture_output=True, check=True).stdout
            parts.append({"inline_data": {"mime_type": "video/mp4", "data": base64.b64encode(data).decode()}})
            continue
        parts.append({"file_data": {"file_uri": f"https://www.youtube.com/watch?v={r['id']}", "mime_type": "video/mp4"},
                      "video_metadata": {"start_offset": f"{int(a)}s", "end_offset": f"{int(b)}s"}})
    body = {"contents": [{"parts": parts}], "generationConfig": {"responseMimeType": "application/json",
                                                                  "mediaResolution": "MEDIA_RESOLUTION_LOW"}}
    for modele in MODELES:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{modele}:generateContent"
        req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={
            "Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
        try:
            rep = json.load(urllib.request.urlopen(req, timeout=300))
            txt = "".join(p.get("text", "") for p in rep["candidates"][0]["content"]["parts"])
            v = json.loads(txt[txt.find("{"): txt.rfind("}") + 1])
            v["_modele"] = modele
            return v
        except urllib.error.HTTPError as e:
            print(r["id"], modele, e.code, e.read()[:160], file=sys.stderr)
        except Exception as e:
            print(r["id"], modele, "réponse illisible", e, file=sys.stderr)
    return None


def tableau(dossier):
    rows = [json.load(open(p)) for p in sorted(glob.glob(os.path.join(dossier, "*.json")))]
    rows.sort(key=lambda r: -(r.get("vues") or 0))
    print("| Vidéo | Chaîne | Vues | × chaîne | Durée | Mots/s | Mots/s (min la + lente) | tu/vous ‰ | Change % | Couleurs | Fond | Bosses |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        v, im = r.get("voix") or {}, r.get("image") or {}
        print(f"| {(r.get('titre') or r['id'])[:60]} | {r.get('chaine') or 'nous'} | {r.get('vues') or ''} | "
              f"{r.get('multiple') or ''} | {round((r.get('duree') or 0) / 60, 1)} | {v.get('debit', '')} | "
              f"{v.get('debit_min_min', '')} | {v.get('tu_1k', '')}/{v.get('vous_1k', '')} | "
              f"{int(100 * im['part_changent']) if im.get('part_changent') is not None else ''} (pas {r.get('pas_planche')} s) | "
              f"{im.get('couleurs_med', '')} | {im.get('fond_dominant_med', '')} | {len(r.get('bosses') or [])} |")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="?")
    ap.add_argument("--out", default="recherche/reference_longue")
    ap.add_argument("--notre")
    ap.add_argument("--srt")
    ap.add_argument("--pas", type=float, default=5.0)
    ap.add_argument("--tableau")
    ap.add_argument("--juge")
    ap.add_argument("--juge-notre", action="store_true", help="avec --notre : même juge sur 3 extraits de notre vidéo")
    a = ap.parse_args()
    if a.juge:
        for p in sorted(glob.glob(os.path.join(a.juge, "*.json"))):
            r = json.load(open(p))
            if r.get("juge") or not r.get("vues"):
                continue
            v = juge(r)
            if v:
                r["juge"] = v
                json.dump(r, open(p, "w"), ensure_ascii=False, indent=1)
                print(r["id"], v.get("_modele"), json.dumps(v, ensure_ascii=False)[:300], flush=True)
        return
    if a.tableau:
        return tableau(a.tableau)
    os.makedirs(a.out, exist_ok=True)
    if a.notre:
        r = notre(a.notre, a.srt, a.pas)
        if a.juge_notre:
            r["juge"] = juge(r, a.notre)
        name = os.path.splitext(os.path.basename(a.notre))[0] + f"_pas{int(a.pas)}"
        json.dump(r, open(os.path.join(a.out, name + ".json"), "w"), ensure_ascii=False, indent=1)
        print(json.dumps(r, ensure_ascii=False)[:600])
        return
    for line in open(a.ids):
        line = line.split("#")[0].strip()
        if not line:
            continue
        vid, *et = line.split(None, 1)
        p = os.path.join(a.out, vid + ".json")
        if os.path.exists(p):
            continue
        r = mesurer(vid, et[0] if et else "")
        if r:
            json.dump(r, open(p, "w"), ensure_ascii=False, indent=1)
            print(vid, r["chaine"], r["vues"], r["multiple"], r["voix"].get("debit"), r["image"], flush=True)
        else:
            print(vid, "ÉCHEC", file=sys.stderr)


if __name__ == "__main__":
    main()
