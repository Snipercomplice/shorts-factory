#!/usr/bin/env python3
"""Radar des tendances de la semaine : ce qui monte MAINTENANT, pour nourrir le choix des sujets (grille de
partage, brief §0) et les formats du moment. Sans IA ni clé : yt-dlp + flux publics Google. Tourne seul chaque
lundi dans la tournée du Mac (tools/publier_au_creneau.sh) ; marche aussi dans le cloud.

  python3 tools/radar.py                       # écrit recherche/radar/AAAA-MM-JJ.md
  python3 tools/radar.py --out /tmp/r.md --max-chaines 3   # essai rapide

Signal 0 (1/11, h : « il y a des chaînes qui sont tout le temps virales car elles ont la recette ») : les chaînes à
plus haute médiane et leurs Shorts les plus vus, en .md et en .json (lu par tools/veille.py, références externes).
Quatre signaux, du plus fort au plus faible :
  1. Shorts qui explosent : publiés il y a 1 à 14 jours sur les chaînes de config/radar_chaines.txt, vues ≥ 2x la
     médiane des 15 derniers Shorts de la chaîne (un Short jeune monte encore : 2x à 3 jours vaut plus que 3x à
     6 mois, d'où un seuil plus bas que tools/outliers.py, qui juge le long terme) ;
  2. questions nouvelles : saisie semi-automatique YouTube sur des débuts de questions de conducteur ; « nouveau »
     = absent du relevé précédent (recherche/radar/suggestions.json) ;
  3. actualité auto des 7 derniers jours (Google Actualités) et recherches du jour (Google Trends US + GB) qui
     touchent la voiture : sujets « d'actualité » à expliquer (rappel, loi, météo, carburant) ;
  4. saison : ce que le calendrier rend utile ce mois-ci (liste fixe, ci-dessous).
En tête du rapport, un résumé de 10 lignes. On copie un sujet ou une formule, jamais une vidéo."""
import argparse, datetime as dt, json, os, re, statistics, subprocess, sys, time
import urllib.parse, urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "recherche", "radar")
N_LAST, N_DATED, MIN_X, MAX_AGE = 15, 8, 2.0, 14
# débuts de questions de conducteur ; les suggestions sans mot « voiture » (CAR) sont écartées
SEEDS = ["why does my car", "is it bad to drive", "is it bad for your car", "should you warm up",
         "what happens if you put", "why do cars", "why do new cars", "how does a car", "can you drive with",
         "is it illegal to drive", "do you really need to", "why you should never drive"]
CAR = re.compile(r"\b(car|cars|vehicle|driv\w*|tire|tyre|brake|engine|fuel|gas price|gasoline|petrol|diesel|"
                 r"ev|evs|electric vehicle|tesla|toyota|ford|honda|bmw|recall|crash|highway|road|traffic|"
                 r"battery|charging|speed|motor|automaker|nhtsa|dmv|winter|snow|ice)\b", re.I)
NOISE = re.compile(r"\b(dies|died|killed|dead|fatal|shooting|police|suspect|nascar|f1|formula 1|car t|cell therapy|"
                   r"stocks?|shares|earnings|tariff)\b", re.I)
VEHICLE = re.compile(r"\b(vehicles?|cars?|drivers?|driving|tires?|tyres?|evs?|nhtsa|gas prices|automakers?|toyota|"
                     r"ford|honda|tesla|gm|hyundai|kia|bmw|stellantis|nissan|subaru|volkswagen|vw)\b", re.I)
SEASON = {
    1: "froid extrême : batterie qui lâche, gazole qui fige, pare-brise gelé",
    2: "sel sur les routes et rouille, nids-de-poule",
    3: "changement d'heure US (2e dimanche) : fatigue au volant ; pneus hiver → été",
    4: "pneus hiver → été, pollen et filtre d'habitacle",
    5: "départs en vacances : charge du coffre, pression des pneus",
    6: "chaleur : voiture au soleil, clim, enfant ou chien dans l'habitacle",
    7: "canicule : clim et consommation, pneus chauds, longs trajets",
    8: "longs trajets et fatigue, surchauffe moteur",
    9: "rentrée : pluie revenue, aquaplaning, essuie-glaces",
    10: "matins froids : chauffer la voiture, buée, pneus qui perdent de la pression ; changement d'heure EU",
    11: "changement d'heure US (1er dimanche) : nuit plus tôt, phares ; 1re neige, pneus hiver ; Thanksgiving (trajet record)",
    12: "neige et verglas : ABS, distance de freinage, chaînes ; trajets des fêtes",
}


def get(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (radar shorts-factory)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def ytdlp(*args):
    r = subprocess.run(["yt-dlp", "--no-warnings", "--ignore-errors", *args], capture_output=True, text=True)
    return r.stdout


def hot_shorts(channels):
    """Shorts récents bien au-dessus de la médiane de leur chaîne ; renvoie aussi le relevé par chaîne."""
    rows, seen, recettes = [], [], []
    for handle, tag in channels:
        try:
            d = json.loads(ytdlp("--flat-playlist", "--playlist-end", str(N_LAST), "-J",
                                 f"https://www.youtube.com/{handle}/shorts") or "{}")
        except json.JSONDecodeError:
            d = {}
        if not isinstance(d, dict):   # chaîne introuvable ou refusée : yt-dlp --ignore-errors écrit « null » (16/11)
            seen.append(f"{handle} : ignorée (yt-dlp n'a rien renvoyé)")
            continue
        vids = [e for e in d.get("entries") or [] if isinstance(e, dict) and e.get("id") and e.get("view_count")]
        if len(vids) < 6:
            seen.append(f"{handle} : ignorée ({len(vids)} Shorts lus)")
            continue
        med = statistics.median(v["view_count"] for v in vids)
        # chaînes « qui ont la recette » (h 1/11) : médiane haute = virales tout le temps ; on garde leurs 2 Shorts les plus vus
        recettes.append({"channel": d.get("channel") or handle, "tag": tag, "median": med,
                         "top": [{"id": v["id"], "title": v.get("title") or "", "views": v["view_count"]}
                                 for v in sorted(vids, key=lambda v: -v["view_count"])[:2]]})
        # l'onglet Shorts ne donne pas de date : on lit la page des N_DATED plus récents (vues exactes en prime)
        out = ytdlp("--skip-download", "-O", "%(id)s %(timestamp)s %(view_count)s",
                    *("https://www.youtube.com/shorts/" + v["id"] for v in vids[:N_DATED]))
        now = time.time()
        if not out.strip():   # YouTube refuse les pages (« confirm you're not a bot ») : le dire, ne pas conclure « rien »
            seen.append(f"{d.get('channel') or handle} : dates refusées par YouTube (anti-robot), chaîne non jugée")
            continue
        for line in out.splitlines():
            vid, ts, views = (line.split() + ["NA", "NA"])[:3]
            if not (ts.isdigit() and views.isdigit()):
                continue
            age = (now - int(ts)) / 86400
            v = next((x for x in vids if x["id"] == vid), {})
            if 1 <= age <= MAX_AGE:
                rows.append({"x": int(views) / med, "views": int(views), "age": age, "id": vid,
                             "title": v.get("title") or "", "channel": d.get("channel") or handle, "tag": tag})
        seen.append(f"{d.get('channel') or handle} ({tag}) : médiane {med:,.0f} vues")
        time.sleep(2)
    return sorted(rows, key=lambda r: -r["x"]), seen, sorted(recettes, key=lambda c: -c["median"])  # tous les récents ; le seuil MIN_X sert à l'affichage


def suggestions():
    out = {}
    for s in SEEDS:
        try:
            q = urllib.parse.quote(s)
            data = json.loads(get(f"https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q={q}"))
            out[s] = [x for x in data[1] if x != s and CAR.search(x)][:10]
        except Exception as e:   # un début de question qui échoue n'arrête pas le radar
            print(f"saisie « {s} » : {e}", file=sys.stderr)
        time.sleep(1)
    return out


def rss_titles(url, limit=40):
    try:
        root = ET.fromstring(get(url))
    except Exception as e:
        print(f"flux {url[:60]} : {e}", file=sys.stderr)
        return []
    items = []
    for it in root.iter("item"):
        t = (it.findtext("title") or "").strip()
        traffic = it.findtext("{https://trends.google.com/trending/rss}approx_traffic") or ""
        items.append((t, traffic))
    return items[:limit]


def news():
    # angle « à expliquer » (rappel, loi, prix, conseil) ; les faits divers et le sport sont écartés
    q = urllib.parse.quote('(recall OR "gas prices" OR "new law" OR "drivers warned" OR "car owners" OR NHTSA '
                           'OR "winter driving" OR "car experts") when:7d')
    items = [(t, tr) for t, tr in rss_titles(f"https://news.google.com/rss/search?q={q}&hl=en-US&gl=US&ceid=US:en", 40)
             if VEHICLE.search(t) and not NOISE.search(t)]
    trends = [(t, tr, geo) for geo in ("US", "GB")
              for t, tr in rss_titles(f"https://trends.google.com/trending/rss?geo={geo}") if CAR.search(t)]
    return [t for t, _ in items], trends


def main():
    ap = argparse.ArgumentParser(description="Radar des tendances de la semaine.")
    ap.add_argument("--out", help="fichier de sortie (défaut : recherche/radar/<date>.md)")
    ap.add_argument("--max-chaines", type=int, default=99)
    args = ap.parse_args()
    today = dt.date.today().isoformat()
    out = args.out or os.path.join(DIR, f"{today}.md")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)

    channels = []
    for raw in open(os.path.join(ROOT, "config", "radar_chaines.txt"), encoding="utf-8"):
        raw = raw.split("#", 1)[0].strip()
        if raw:
            h, *tag = raw.split(None, 1)
            channels.append((h, tag[0] if tag else ""))
    recent, seen, recettes = hot_shorts(channels[:args.max_chaines])
    # pour tools/veille.py (références externes) : même nom, en .json
    json.dump({"date": today, "recettes": recettes, "explose": [r for r in recent if r["x"] >= MIN_X]},
              open(os.path.splitext(out)[0] + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    hot = [r for r in recent if r["x"] >= MIN_X]

    state_f = os.path.join(DIR, "suggestions.json")
    try:
        before = json.load(open(state_f, encoding="utf-8"))
    except (OSError, ValueError):
        before = {}
    sugg = suggestions()
    old = {x for v in before.get("suggestions", {}).values() for x in v}
    new = [x for v in sugg.values() for x in v if x not in old]
    if not args.out and sugg:
        json.dump({"date": today, "suggestions": sugg}, open(state_f, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    headlines, trends = news()
    month = dt.date.today().month

    link = lambda r: f"[{r['title'][:70].replace('|', '/')}](https://www.youtube.com/shorts/{r['id']})"
    top = [f"- **Explose** : {link(r)} ({r['channel']}, {r['x']:.1f}x, {r['views']:,} vues en {r['age']:.0f} j)"
           for r in hot[:3]] or [f"- **Explose** : aucun Short ≥ {MIN_X:g}x ; le meilleur récent : {link(r)} ({r['channel']}, "
                          f"{r['x']:.1f}x en {r['age']:.0f} j)"
                          for r in ([x for x in recent if x["tag"] != "format"] or recent)[:1]]
    qs = [f"- **On demande** : « {q} »" for q in (new if before else [v[0] for v in sugg.values() if v])[:3]]
    nw = [f"- **Actu** : {t}" for t in headlines[:2]] + [f"- **Recherche du jour** : {t} ({tr}, {g})" for t, tr, g in trends[:1]]
    lines = [f"# Radar des tendances, semaine du {today}", "",
             "Résumé (10 lignes max). À passer à la grille de partage (brief §0) avant tout sujet ; "
             "un signal isolé reste un pari, une recette = 2 fois ou plus.", ""]
    lines += (top + qs + nw + [f"- **Saison** : {SEASON[month]}"])[:10]
    lines += ["", "## 0. Recettes : chaînes virales en permanence (médiane des 15 derniers Shorts, la plus haute d'abord)", "",
              "| médiane | chaîne | Shorts les plus vus |", "|---|---|---|"]
    lines += [f"| {c['median']:,.0f} | {c['channel']} ({c['tag']}) | " + " · ".join(
              f"[{t['title'][:50].replace('|', '/')}](https://www.youtube.com/shorts/{t['id']}) {t['views']:,}" for t in c["top"]) + " |"
              for c in recettes[:6]] or ["| | | aucune chaîne lue |"]
    lines += ["", f"## 1. Shorts qui explosent (1-{MAX_AGE} jours, ≥ {MIN_X:g}x la médiane de la chaîne)", "",
              "| × | vues | âge | chaîne | titre |", "|---|---|---|---|---|"]
    lines += [f"| {r['x']:.1f} | {r['views']:,} | {r['age']:.0f} j | {r['channel']} ({r['tag']}) | {link(r)} |"
              for r in (hot or recent[:5])] or ["| | | | | aucun Short récent |"]
    if not hot and recent:
        lines += ["", f"(aucun ≥ {MIN_X:g}x : les 5 meilleurs récents, pour mémoire)"]
    lines += ["", "Chaînes lues : " + " ; ".join(seen), "",
              "## 2. Saisie semi-automatique YouTube" + (" (nouveau = absent du relevé précédent)" if before else " (1er relevé : tout est nouveau)"), ""]
    for s, v in sugg.items():
        lines.append(f"- *{s}* : " + " · ".join(("**" + x + "**") if before and x in new else x for x in v))
    lines += ["", "## 3. Actualité auto (7 jours, Google Actualités US)", ""] + [f"- {t}" for t in headlines[:12]]
    lines += ["", "## 4. Recherches du jour liées à la voiture (Google Trends)", ""]
    lines += [f"- {t} ({tr}, {g})" for t, tr, g in trends] or ["- aucune aujourd'hui"]
    lines += ["", f"## 5. Saison ({month:02d})", "", f"- {SEASON[month]}", ""]
    open(out, "w", encoding="utf-8").write("\n".join(lines))
    print(out)


if __name__ == "__main__":
    main()
