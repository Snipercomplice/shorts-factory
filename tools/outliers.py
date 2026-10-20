#!/usr/bin/env python3
"""Trouve les Shorts qui ont battu leur propre chaîne (« outliers »), pour choisir les sujets et les
accroches sur une mesure plutôt qu'une intuition. À lancer sur le Mac (le cloud n'accède pas à YouTube).
Il faut yt-dlp (`brew install yt-dlp` ou `pip install yt-dlp`).

  python3 tools/outliers.py chaines.txt                     # tableau dans le terminal
  python3 tools/outliers.py chaines.txt --out recherche/outliers.md --subs 10

chaines.txt : une chaîne par ligne (`@handle` ou URL), suivie si on veut d'une étiquette
(directe / voisine / grosse). Les lignes qui commencent par # sont ignorées. Viser 10 à 12 chaînes :
4 directes (même sujet), 4 voisines (même public, autre sujet), 2 à 4 très grosses (format seulement).

Méthode (Melvynx/video-agent-skills, MIT, et instagram-agent-skill, MIT) :
  - 30 derniers Shorts par chaîne, en gardant ceux publiés il y a 7 à 180 jours (les plus récents
    montent encore, les plus vieux datent d'une autre époque de la chaîne) ; si yt-dlp ne donne pas
    les dates, on ignore simplement les 3 plus récents ;
  - sponsorisés exclus (#ad, sponsored, paid partnership dans le titre) : leurs vues sont achetées ;
  - référence = médiane des vues des 12 Shorts retenus les plus récents (au moins 6, sinon la
    chaîne est ignorée) ;
  - multiple = vues ÷ référence ; 3x ou plus = signal, moins de 1,5x = journée normale ;
  - une même formule à 3x ou plus, deux fois ou plus, est marquée « recette » : à refaire ;
    un succès isolé reste un pari ;
  - ne pas comparer ces multiples à ceux de TikTok, beaucoup plus dispersés ;
  - avec --subs N, lit les 3 premières secondes des sous-titres auto des N meilleurs (l'accroche
    réellement dite) et nomme la formule d'accroche (third_party/instagram-agent-skill/hooks.json).
On copie la formule (forme de l'accroche, structure, durée), jamais la vidéo ni le texte."""
import argparse, glob, json, os, re, statistics, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOOKS = os.path.join(ROOT, "third_party", "instagram-agent-skill", "hooks.json")
N_LAST, SKIP, BASE, MIN_BASE = 30, 3, 12, 6
DAYS = (7, 180)
SPONSORED = re.compile(r"#ad\b|#sponsored|sponsor|paid partnership|partenariat|#pub\b", re.I)


def ytdlp(*args):
    r = subprocess.run(["yt-dlp", "--no-warnings", *args], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "yt-dlp a échoué")
    return r.stdout


def channel_url(c):
    c = c.strip()
    if not c.startswith("http"):
        c = "https://www.youtube.com/" + (c if c.startswith("@") else "@" + c)
    return c.rstrip("/").removesuffix("/shorts") + "/shorts"


def shorts(channel):
    data = json.loads(ytdlp("--flat-playlist", "--playlist-end", str(N_LAST), "--extractor-args",
                            "youtubetab:approximate_date", "-J", channel_url(channel)))
    return data.get("channel") or data.get("uploader") or channel, [
        {"id": e["id"], "title": e.get("title") or "", "views": e.get("view_count"), "ts": e.get("timestamp")}
        for e in data.get("entries") or [] if e.get("id")]


def keep(vids):
    """Shorts comparables : non sponsorisés, publiés il y a 7 à 180 jours (ou sans les 3 plus récents)."""
    vids = [v for v in vids if v["views"] and not SPONSORED.search(v["title"])]
    if vids and all(v["ts"] for v in vids):
        now = time.time()
        return [v for v in vids if DAYS[0] <= (now - v["ts"]) / 86400 <= DAYS[1]]
    return vids[SKIP:]


def first_seconds(video_id, secs=3.0):
    """Texte des sous-titres auto qui commencent avant `secs` secondes."""
    with tempfile.TemporaryDirectory() as d:
        try:
            ytdlp("--skip-download", "--write-auto-subs", "--sub-langs", "en.*,fr.*", "--sub-format", "vtt",
                  "-o", os.path.join(d, "%(id)s.%(ext)s"), "https://www.youtube.com/shorts/" + video_id)
        except RuntimeError:
            return ""
        files = sorted(glob.glob(os.path.join(d, "*.vtt")))
        if not files:
            return ""
        out, seen = [], set()
        for block in open(files[0], encoding="utf-8").read().split("\n\n"):
            m = re.search(r"(\d+):(\d+):(\d+)\.(\d+) -->", block)
            if not m:
                continue
            start = int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3]) + int(m[4]) / 1000
            if start >= secs:
                break
            for line in block.split("\n")[1:]:
                text = re.sub(r"<[^>]+>", "", line).strip()   # balises de minutage mot à mot
                if text and "-->" not in text and text not in seen:
                    seen.add(text)
                    out.append(text)
        return " ".join(out)


def load_formulas():
    try:
        d = json.load(open(HOOKS, encoding="utf-8"))
    except OSError:
        return []
    by_id = {h["id"]: h for h in d["hooks"]}
    return [(by_id[i]["name"], re.compile(by_id[i]["match"], re.I)) for i in d.get("classify_order") or by_id if i in by_id]


def main():
    ap = argparse.ArgumentParser(description="Shorts qui battent leur propre chaîne.")
    ap.add_argument("channels", help="fichier : une chaîne par ligne, étiquette facultative")
    ap.add_argument("--min", type=float, default=3.0, help="multiple minimal affiché (3 par défaut)")
    ap.add_argument("--subs", type=int, default=0, help="lire l'accroche des N meilleurs")
    ap.add_argument("--out", help="écrire aussi le tableau en Markdown ici")
    args = ap.parse_args()

    rows = []
    for raw in open(args.channels, encoding="utf-8"):
        raw = raw.split("#", 1)[0].strip()
        if not raw:
            continue
        handle, *tag = raw.split(None, 1)
        try:
            name, vids = shorts(handle)
        except RuntimeError as e:
            print(f"{handle} : ignorée ({e})", file=sys.stderr)
            continue
        kept = keep(vids)
        base = [v["views"] for v in kept[:BASE]]
        if len(base) < MIN_BASE:
            print(f"{handle} : ignorée (seulement {len(base)} Shorts comparables)", file=sys.stderr)
            continue
        med = statistics.median(base)
        print(f"{handle} : {len(kept)} Shorts comparables sur {len(vids)}, médiane {med:,.0f} vues", file=sys.stderr)
        for v in kept:
            if med:
                rows.append({**v, "channel": name, "tag": tag[0] if tag else "", "median": med, "x": v["views"] / med})

    rows = sorted((r for r in rows if r["x"] >= args.min), key=lambda r: -r["x"])
    formulas = load_formulas()
    for r in rows[:args.subs]:
        r["hook"] = first_seconds(r["id"])
        r["formula"] = next((n for n, p in formulas if r["hook"] and p.search(r["hook"])), "")

    counts = {}
    for r in rows:
        if r.get("formula"):
            counts[r["formula"]] = counts.get(r["formula"], 0) + 1
    for r in rows:
        if counts.get(r.get("formula"), 0) >= 2:
            r["formula"] += " (recette)"

    head = "| × | vues | chaîne | titre | accroche (3 premières s) | formule |\n|---|---|---|---|---|---|"
    lines = [head] + [
        f"| {r['x']:.1f} | {r['views']:,} | {r['channel']}{' (' + r['tag'] + ')' if r['tag'] else ''} | "
        f"[{r['title'].replace('|', '/')}](https://www.youtube.com/shorts/{r['id']}) | "
        f"{r.get('hook', '').replace('|', '/')} | {r.get('formula', '')} |" for r in rows]
    table = "\n".join(lines)
    print(table if rows else f"Aucun Short à {args.min}x ou plus.")
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(f"# Outliers (≥ {args.min}x la médiane de la chaîne)\n\n{table}\n")


if __name__ == "__main__":
    main()
