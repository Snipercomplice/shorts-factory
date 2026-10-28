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
    montent encore, les plus vieux datent d'une autre époque de la chaîne), fenêtre élargie à 365 jours
    pour une chaîne qui publie trop peu ; les dates sont lues Short par Short (l'onglet Shorts n'en
    donne pas) ; si elles manquent malgré tout, on ignore simplement les 3 plus récents ;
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
DAYS_WIDE = 365   # si moins de MIN_BASE Shorts sur 7-180 jours (chaîne qui publie peu)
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
    vids = [{"id": e["id"], "title": e.get("title") or "", "views": e.get("view_count"), "ts": e.get("timestamp")}
            for e in data.get("entries") or [] if e.get("id")]
    if vids and not any(v["ts"] for v in vids):
        add_dates(vids)
    return data.get("channel") or data.get("uploader") or channel, vids


def add_dates(vids):
    """L'onglet Shorts ne donne aucune date (même avec approximate_date) : on lit la page de chaque
    Short, en un seul appel yt-dlp (~1 s par vidéo). Les vues lues là sont exactes, pas arrondies."""
    r = subprocess.run(["yt-dlp", "--no-warnings", "--ignore-errors", "--skip-download",
                        "-O", "%(id)s %(timestamp)s %(view_count)s",
                        *("https://www.youtube.com/shorts/" + v["id"] for v in vids)],
                       capture_output=True, text=True)
    got = {}
    for line in r.stdout.splitlines():
        vid, ts, views = (line.split() + ["NA", "NA"])[:3]
        got[vid] = (int(ts) if ts.isdigit() else None, int(views) if views.isdigit() else None)
    for v in vids:
        ts, views = got.get(v["id"], (None, None))
        v["ts"], v["views"] = ts, views or v["views"]


def keep(vids):
    """Shorts comparables : non sponsorisés, publiés il y a 7 à 180 jours (365 si trop peu), ou sans les
    3 plus récents si aucune date. Renvoie aussi la borne de la fenêtre utilisée (None sans dates)."""
    vids = [v for v in vids if v["views"] and not SPONSORED.search(v["title"])]
    if vids and any(v["ts"] for v in vids):   # un Short dont la date n'a pas pu être lue est écarté
        now = time.time()
        age = lambda v: (now - v["ts"]) / 86400
        kept = [v for v in vids if v["ts"] and DAYS[0] <= age(v) <= DAYS[1]]
        if len(kept) < MIN_BASE:
            return [v for v in vids if v["ts"] and DAYS[0] <= age(v) <= DAYS_WIDE], DAYS_WIDE
        return kept, DAYS[1]
    return vids[SKIP:], None


def first_seconds(video_id, secs=3.0):
    """Texte des sous-titres auto qui commencent avant `secs` secondes."""
    with tempfile.TemporaryDirectory() as d:
        # Langue d'origine d'abord : demander « fr.* » sur une vidéo anglaise réclame la traduction
        # automatique, que YouTube refuse souvent (HTTP 429) ; yt-dlp sort alors en erreur alors que
        # les sous-titres anglais sont déjà écrits. On lit donc ce qui est sur le disque, erreur ou pas.
        # Après les ~360 pages lues pour les dates, YouTube limite souvent (429) : on réessaie après pause.
        for langs in ("en-orig,en", "fr-orig,fr"):
            for attempt in range(3):
                try:
                    ytdlp("--skip-download", "--write-auto-subs", "--sub-langs", langs, "--sub-format", "vtt",
                          "-o", os.path.join(d, "%(id)s.%(ext)s"), "https://www.youtube.com/shorts/" + video_id)
                    err = ""
                except RuntimeError as e:
                    err = str(e)
                files = sorted(glob.glob(os.path.join(d, "*.vtt")), key=lambda f: "-orig." not in f)
                if files or "429" not in err:
                    break
                time.sleep(15 * (attempt + 1))
            if files:
                break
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

    rows, summary = [], []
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
        kept, window = keep(vids)
        base = [v["views"] for v in kept[:BASE]]
        if len(base) < MIN_BASE:
            print(f"{handle} : ignorée (seulement {len(base)} Shorts comparables)", file=sys.stderr)
            continue
        med = statistics.median(base)
        span = f"7-{window} j" if window else "dates inconnues, 3 plus récents exclus"
        print(f"{handle} : {len(kept)} Shorts comparables sur {len(vids)} ({span}), médiane {med:,.0f} vues", file=sys.stderr)
        summary.append(f"| {name} | {tag[0] if tag else ''} | {len(kept)} / {len(vids)} | {span} | {med:,.0f} |")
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
            f.write(f"# Outliers (≥ {args.min}x la médiane de la chaîne)\n\n"
                    "| chaîne | étiquette | Shorts retenus / lus | fenêtre | médiane (vues) |\n|---|---|---|---|---|\n"
                    + "\n".join(summary) + f"\n\n{table}\n")


if __name__ == "__main__":
    main()
