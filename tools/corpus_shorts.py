#!/usr/bin/env python3
"""Corpus de Shorts voiture classés contre leur propre chaîne (h 18/11 01:44 : « on a un échantillon infini de reels qui
fonctionnent, il y a bien des patterns »). Sert au moteur à scripts (tools/moteur_scripts.py), au moteur à sujets
(tools/moteur_sujets.py) et aux mesures image/son du fil « Voir et entendre » (tools/spectateur.py).

  python3 tools/corpus_shorts.py lister [--dossier D]           # cloud : onglet Shorts des chaînes de config/corpus_chaines.txt
  python3 tools/corpus_shorts.py classer D sortie.csv           # haut / milieu / bas contre la médiane locale de la chaîne
  python3 tools/corpus_shorts.py sous_titres corpus.csv sortie.json [--classes haut,bas]
        # MAC (YouTube demande une connexion depuis l'IP du cloud) : sous-titres automatiques en-orig/en de chaque Short,
        # repris là où il s'est arrêté (sortie.json relu), 2,5 s entre deux vidéos, pause de 60 s au premier 429.

Pourquoi « dans la même chaîne » : regarder seulement les vidéos qui marchent montre ce qu'elles ont, pas ce qui les
sépare des autres (relevé du 17/11 : question d'ouverture et chute drôle aussi fréquentes chez les ratés). La chaîne
garde fixes le public, la voix, le style ; reste le sujet et le script.
Classement : médiane des vues des 10 Shorts voisins de chaque côté dans l'onglet (ordre chronologique), ce qui corrige la
croissance de la chaîne ; les 5 plus récents sont écartés (vues encore en train de monter). haut = ≥ 2x, bas = ≤ 0,5x.
Données publiques (titre, vues, sous-titres) lues sans compte ; on mesure, on ne republie rien.
"""
import argparse, collections, csv, glob, json, os, statistics, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ytdlp(*args, timeout=150):
    return subprocess.run(["yt-dlp", *args], capture_output=True, text=True, timeout=timeout)


def lister(a):
    os.makedirs(a.dossier, exist_ok=True)
    for h in [l.strip() for l in open(os.path.join(ROOT, "config", "corpus_chaines.txt")) if l.strip() and not l.startswith("#")]:
        r = ytdlp("--flat-playlist", "-J", "--playlist-end", "200", f"https://www.youtube.com/{h}/shorts")
        try:
            n = len(json.loads(r.stdout).get("entries") or [])
            open(os.path.join(a.dossier, f"liste_{h.lstrip('@')}.json"), "w").write(r.stdout)
        except ValueError:
            n = "échec"
        print(h, n)


def classer(a):
    rows = []
    for f in sorted(glob.glob(os.path.join(a.dossier, "liste_*.json"))):
        try:
            d = json.load(open(f)) or {}
        except ValueError:
            continue
        E = [e for e in (d.get("entries") or []) if e and e.get("view_count")]
        ch = os.path.basename(f)[6:-5]
        if len(E) < 25:
            continue
        for i, e in enumerate(E):
            if i < 5:
                continue
            vois = [x["view_count"] for x in E[max(5, i - 10):i + 11] if x is not e]
            med = statistics.median(vois)
            r = e["view_count"] / med
            rows.append(dict(id=e["id"], chaine=ch, titre=e.get("title", ""), vues=e["view_count"], mediane_locale=int(med),
                             ratio=round(r, 2), classe="haut" if r >= 2 else "bas" if r <= 0.5 else "milieu"))
    w = csv.DictWriter(open(a.sortie, "w"), fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
    c = collections.Counter((r["chaine"], r["classe"]) for r in rows)
    for ch in sorted({r["chaine"] for r in rows}):
        print(f"{ch:22s} haut {c[(ch, 'haut')]:3d}  bas {c[(ch, 'bas')]:3d}  milieu {c[(ch, 'milieu')]:3d}")
    print(len(rows), "Shorts")


def json3_segments(p):
    d = json.load(open(p))
    out = []
    for ev in d.get("events", []):
        t = "".join(s.get("utf8", "") for s in ev.get("segs", []) or []).strip()
        if t:
            out.append([round(ev.get("tStartMs", 0) / 1000, 2), round(ev.get("dDurationMs", 0) / 1000, 2), t])
    return out


def sous_titres(a):
    classes = set(a.classes.split(","))
    lignes = [r for r in csv.DictReader(open(a.corpus)) if r["classe"] in classes]
    res = json.load(open(a.sortie)) if os.path.exists(a.sortie) else {}
    for k, r in enumerate(lignes, 1):
        if r["id"] in res:
            continue
        with tempfile.TemporaryDirectory() as tmp:
            p = ytdlp("--skip-download", "--write-info-json", "--write-auto-subs", "--write-subs", "--sub-langs", "en-orig,en",
                      "--sub-format", "json3", "-o", os.path.join(tmp, "%(id)s.%(ext)s"), f"https://www.youtube.com/shorts/{r['id']}")
            if "429" in p.stderr:
                print("429 : pause 60 s"); time.sleep(60); continue
            subs = sorted(glob.glob(os.path.join(tmp, "*.json3")), key=lambda x: ("en-orig" not in x, x))
            info = {}
            for f in glob.glob(os.path.join(tmp, "*.info.json")):
                i = json.load(open(f))
                info = {k2: i.get(k2) for k2 in ("duration", "upload_date", "like_count", "comment_count", "description")}
            res[r["id"]] = {"segments": json3_segments(subs[0]) if subs else [], "piste": os.path.basename(subs[0]) if subs else None,
                            **info}
        if k % 20 == 0:
            json.dump(res, open(a.sortie, "w"), ensure_ascii=False)
            print(f"{k}/{len(lignes)}")
        time.sleep(2.5)
    json.dump(res, open(a.sortie, "w"), ensure_ascii=False)
    print(f"{sum(1 for v in res.values() if v['segments'])}/{len(res)} avec sous-titres → {a.sortie}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    l = sp.add_parser("lister"); l.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "corpus_shorts"))
    c = sp.add_parser("classer"); c.add_argument("dossier"); c.add_argument("sortie")
    s = sp.add_parser("sous_titres"); s.add_argument("corpus"); s.add_argument("sortie"); s.add_argument("--classes", default="haut,bas")
    a = ap.parse_args()
    {"lister": lister, "classer": classer, "sous_titres": sous_titres}[a.cmd](a)


if __name__ == "__main__":
    main()
