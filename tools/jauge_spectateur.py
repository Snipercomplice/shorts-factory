#!/usr/bin/env python3
"""Jauge « spectateur » : Gemini regarde un Reel (image ET son) comme un spectateur ordinaire qui fait défiler son fil,
à l'aveugle (nom de fichier neutre, rien sur la chaîne ni sur nos règles), et dit à quelle seconde il décrocherait.
Demande de h, 6/12/2026 02:18 : « quelque chose qui te ferait regarder le reel comme un vrai potentiel spectateur et que tu
aies comme une jauge pour voir si c'est regardable ou pas ».

La jauge ne vaut rien tant qu'elle n'est pas calée sur nos vrais chiffres : `calage` la passe sur des Reels publiés et
compare son classement au classement réel (vues Instagram, durée moyenne regardée, mesures/stats_reels.csv).
Les études lues le 6/12 (arXiv 2606.07541, 2609.25010) : un prompt de spectateur ordinaire bat les personas ; accord
faible avec les humains. Nos juges Gemini ont déjà dit « compréhensible » à des films que h n'a pas compris (4/12).

Usage :
  python3 tools/jauge_spectateur.py film.mp4 [--fois 2]            → verdict(s) JSON sur la sortie standard
  python3 tools/jauge_spectateur.py calage dossier_mp4/ [--json sortie.json] [--fois 1]
      → chaque <episode>.mp4 du dossier est jugé, puis Spearman entre la jauge et les vues / la durée moyenne réelles.
  python3 tools/jauge_spectateur.py duels prefere.mp4,autre.mp4 … [--json sortie.json]
      → choix forcé entre deux Reels (joué dans les deux ordres) ; le premier de chaque paire est celui que le public ou h
        a préféré ; dit combien de duels la jauge tranche comme eux.
RÉSULTAT DU CALAGE (6/12/2026, gemini-3.8-flash surtout) : la jauge NE TIENT PAS, ne pas s'en servir comme filtre.
  - notes absolues : 8 ou 9/10 pour tous, aucun décrochage déclaré ; le pot sous la neige (supprimé par h) = 9, comme les
    câbles (158 k vues) ; ABS et plein (« rien compris » pour h) = 8, « aucun moment confus ». Spearman note/vues +0,77 sur
    12 Reels, mais seulement par l'écart 8/9 (ex aequo), un seul passage.
  - duels : 8/12 justes, mais la vidéo montrée en premier gagne 10 fois sur 12 ; seules 2 paires sur 6 donnent la même
    réponse dans les deux ordres (justes toutes deux).
  La vraie jauge proposée à h : les Reels d'essai d'Instagram (trial_params, montrés d'abord à des non-abonnés) et leur
  taux de passage (reels_skip_rate) et durée moyenne regardée.
Réseau : generativelanguage.googleapis.com (clé injectée par le proxy dans le cloud, ~/.config/shorts-factory sur le Mac).
Quota gratuit : ≈ 20 requêtes par jour et par modèle ; le script bascule de modèle en modèle."""
import csv, json, os, random, shutil, subprocess, sys, tempfile, time, urllib.request, urllib.error

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = "https://generativelanguage.googleapis.com"
CLE = os.environ.get("GEMINI_API_KEY") or "cle-injectee-par-le-proxy"
MODELES = ["gemini-3.8-flash", "gemini-3.5-flash", "gemini-3-flash-preview", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]

PROMPT = """You are an ordinary person scrolling Instagram Reels late in the evening. You did not choose this video; it just
appeared in your feed between other Reels. Watch it with the sound on, exactly as you would on your phone.
Be honest: most Reels get swiped away within the first 3 seconds, and only a few are watched to the end.

Answer in JSON only:
{
 "swipe_second": <the second at which you would swipe away, or null if you would watch to the end>,
 "why_swipe_or_stay": "<one sentence, in your own casual words>",
 "what_it_is_about": "<one sentence: what you understood the video shows and says>",
 "confusing_moments": ["<second: what was unclear>", ...],
 "felt": "<one or two words: e.g. bored, curious, amused, cringe, hooked, lost>",
 "watchable": <0-10, how watchable it felt compared with the other Reels in your feed>,
 "would_share_or_save": <true/false>
}"""


def req(url, data=None, headers={}):
    r = urllib.request.Request(url, data=data, headers={"x-goog-api-key": CLE, **headers})
    with urllib.request.urlopen(r, timeout=240) as resp:
        return resp.headers, resp.read()


def envoyer(chemin):
    taille = os.path.getsize(chemin)
    hd, _ = req(B + "/upload/v1beta/files", json.dumps({"file": {"display_name": "reel.mp4"}}).encode(),
                {"X-Goog-Upload-Protocol": "resumable", "X-Goog-Upload-Command": "start",
                 "X-Goog-Upload-Header-Content-Length": str(taille), "X-Goog-Upload-Header-Content-Type": "video/mp4",
                 "Content-Type": "application/json"})
    _, b = req(hd["X-Goog-Upload-URL"], open(chemin, "rb").read(),
               {"X-Goog-Upload-Offset": "0", "X-Goog-Upload-Command": "upload, finalize", "Content-Length": str(taille)})
    f = json.loads(b)["file"]
    for _ in range(80):
        if f.get("state") == "ACTIVE": return f
        time.sleep(3); _, b = req(B + "/v1beta/" + f["name"]); f = json.loads(b)
    raise RuntimeError("fichier jamais actif")


def demander(f, temp=0.7):
    corps = {"contents": [{"parts": [{"file_data": {"mime_type": "video/mp4", "file_uri": f["uri"]}}, {"text": PROMPT}]}],
             "generationConfig": {"temperature": temp, "responseMimeType": "application/json"}}
    derniere = None
    for m in MODELES:
        try:
            _, b = req(f"{B}/v1beta/models/{m}:generateContent", json.dumps(corps).encode(), {"Content-Type": "application/json"})
            d = json.loads(json.loads(b)["candidates"][0]["content"]["parts"][-1]["text"])
            d["modele"] = m; return d
        except urllib.error.HTTPError as e:
            derniere = f"{m}: {e.code}"; time.sleep(2)
        except Exception as e:
            derniere = f"{m}: {e}"; time.sleep(2)
    raise RuntimeError(derniere)


DUEL = """You are an ordinary person scrolling Instagram Reels late in the evening, sound on. Two Reels appeared in your
feed, VIDEO 1 then VIDEO 2. You only have time to watch one of them to the end; the other you would swipe away.
Be decisive and honest, judge only what you see and hear.
Answer in JSON only: {"keep": 1 or 2, "why": "<one casual sentence>", "swipe_second_of_the_other": <second at which you would swipe the other one>}"""


def duel(f1, f2):
    corps = {"contents": [{"parts": [{"text": "VIDEO 1:"}, {"file_data": {"mime_type": "video/mp4", "file_uri": f1["uri"]}},
                                     {"text": "VIDEO 2:"}, {"file_data": {"mime_type": "video/mp4", "file_uri": f2["uri"]}},
                                     {"text": DUEL}]}],
             "generationConfig": {"temperature": 0.7, "responseMimeType": "application/json"}}
    derniere = None
    for m in MODELES:
        try:
            _, b = req(f"{B}/v1beta/models/{m}:generateContent", json.dumps(corps).encode(), {"Content-Type": "application/json"})
            d = json.loads(json.loads(b)["candidates"][0]["content"]["parts"][-1]["text"]); d["modele"] = m; return d
        except Exception as e:
            derniere = f"{m}: {e}"; time.sleep(2)
    raise RuntimeError(derniere)


def duels(paires, sortie=None):
    """paires : liste (a.mp4, b.mp4) où a est celui que le public (ou h) a préféré. Chaque paire est jouée dans les deux
    ordres pour annuler la préférence de position ; score = part des duels gagnés par le préféré."""
    cache, res = {}, []
    def fichier(c):
        if c not in cache:
            d = tempfile.mkdtemp(); n = os.path.join(d, "reel.mp4"); shutil.copy(c, n); cache[c] = envoyer(n); shutil.rmtree(d)
        return cache[c]
    for a, b in paires:
        for ordre in ((a, b), (b, a)):
            try: v = duel(fichier(ordre[0]), fichier(ordre[1]))
            except Exception as e: print(f"{os.path.basename(a)} / {os.path.basename(b)} : {e}", file=sys.stderr); continue
            gagnant = ordre[v.get("keep", 0) - 1] if v.get("keep") in (1, 2) else None
            res.append({"prefere": os.path.basename(a), "autre": os.path.basename(b), "ordre": [os.path.basename(x) for x in ordre],
                        "juste": gagnant == a, **v})
            print(("JUSTE " if gagnant == a else "FAUX  ") + f"{os.path.basename(a)} contre {os.path.basename(b)} (ordre {os.path.basename(ordre[0])} d'abord) : {v.get('why')}", file=sys.stderr)
            if sortie: json.dump(res, open(sortie, "w"), ensure_ascii=False, indent=1)
    n = len(res); j = sum(r["juste"] for r in res)
    print(f"duels justes : {j}/{n}" + (f" ({100 * j / n:.0f} %)" if n else ""))
    return res


def duree(chemin):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", chemin],
                                capture_output=True, text=True).stdout)


def juger(chemin, fois=1):
    # copie sous un nom neutre : rien dans le nom ne trahit l'épisode
    d = tempfile.mkdtemp(); neutre = os.path.join(d, "reel.mp4"); shutil.copy(chemin, neutre)
    f = envoyer(neutre); D = duree(chemin); out = []
    for _ in range(fois):
        v = demander(f); s = v.get("swipe_second")
        v["part_regardee"] = round(min(1.0, (s if isinstance(s, (int, float)) else D) / D), 3); v["duree"] = round(D, 1)
        out.append(v)
    shutil.rmtree(d); return out


def spearman(x, y):
    def rangs(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v); i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
            for k in range(i, j + 1): r[o[k]] = (i + j) / 2
            i = j + 1
        return r
    a, b = rangs(x), rangs(y); n = len(a); ma, mb = sum(a) / n, sum(b) / n
    num = sum((p - ma) * (q - mb) for p, q in zip(a, b)); den = (sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b)) ** 0.5
    return num / den if den else 0.0


def reel_ig():
    last = {}
    for r in csv.DictReader(open(os.path.join(RACINE, "mesures", "stats_reels.csv"))):
        if r["plateforme"] != "instagram" or not r["vues"] or r["erreur"]: continue
        if r["episode"] not in last or float(r["heures"] or 0) > float(last[r["episode"]]["heures"] or 0): last[r["episode"]] = r
    return last


def calage(dossier, sortie=None, fois=1):
    vrai = reel_ig(); res = {}
    if sortie and os.path.exists(sortie): res = json.load(open(sortie))
    fichiers = sorted(x for x in os.listdir(dossier) if x.endswith(".mp4")); random.shuffle(fichiers)
    for x in fichiers:
        e = x[:-4]
        if e in res: continue
        try: res[e] = juger(os.path.join(dossier, x), fois)
        except Exception as err: print(f"{e} : {err}", file=sys.stderr); continue
        print(e, json.dumps(res[e], ensure_ascii=False)[:300], file=sys.stderr)
        if sortie: json.dump(res, open(sortie, "w"), ensure_ascii=False, indent=1)
    lignes = []
    for e, vs in res.items():
        if e not in vrai: continue
        r = vrai[e]
        lignes.append((e, sum(v["watchable"] for v in vs) / len(vs), sum(v["part_regardee"] for v in vs) / len(vs),
                       int(float(r["vues"])), float(r["duree_moy_s"] or 0) / vs[0]["duree"]))
    lignes.sort(key=lambda l: -l[3])
    print(f"{'épisode':28} {'jauge/10':>8} {'part jauge':>10} {'vues IG':>8} {'part réelle':>11}")
    for l in lignes: print(f"{l[0]:28} {l[1]:8.1f} {l[2]:10.2f} {l[3]:8d} {l[4]:11.2f}")
    if len(lignes) >= 4:
        for nom, i in (("note /10", 1), ("part regardée selon la jauge", 2)):
            print(f"Spearman {nom} : vues {spearman([l[i] for l in lignes], [l[3] for l in lignes]):+.2f}, "
                  f"part réellement regardée {spearman([l[i] for l in lignes], [l[4] for l in lignes]):+.2f} (n = {len(lignes)})")


if __name__ == "__main__":
    a = sys.argv[1:]
    fois = int(a[a.index("--fois") + 1]) if "--fois" in a else 1
    if a and a[0] == "duels":
        duels([x.split(",") for x in a[1:] if "," in x], a[a.index("--json") + 1] if "--json" in a else None)
    elif a and a[0] == "calage":
        calage(a[1], a[a.index("--json") + 1] if "--json" in a else None, fois)
    elif a:
        print(json.dumps(juger(a[0], fois), ensure_ascii=False, indent=1))
    else:
        print(__doc__)
