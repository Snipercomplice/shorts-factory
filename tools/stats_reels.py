#!/usr/bin/env python3
"""Relevé automatique des stats de chaque Reel publié (Instagram, Facebook, YouTube), lancé par la tournée du Mac.
  python3 tools/stats_reels.py            # relève les épisodes publiés depuis 1 h à 8 jours, au plus une fois par heure
  python3 tools/stats_reels.py --force    # relève tout de suite, même si le dernier relevé a moins d'une heure
  python3 tools/stats_reels.py --test     # dit, plateforme par plateforme, si l'accès aux stats marche ; n'écrit rien
  python3 tools/stats_reels.py --plateformes instagram,facebook   # GitHub Actions (.github/workflows/stats.yml)
  python3 tools/stats_reels.py --bilans   # réécrit seulement mesures/bilans_reels.md (tableau H+3 / H+24 / H+72) et mesures/journal_lot.md

Depuis le 16/11, lancé surtout par GitHub Actions (.github/workflows/stats.yml : chaque heure, à chaque push sur main et
après chaque tournée de publication), car le Mac n'a plus rien relevé du 14/11 19:37 au 16/11. La tournée du Mac le lance
encore : le premier passage de l'heure relève, l'autre sort (relevé < 55 min dans le CSV de main).
mesures/bilans_reels.md : pour chaque Reel, le relevé Instagram le plus proche de H+3 (2,5-4,5 h), H+24 (20-30 h) et
H+72 (64-84 h), « — » si aucun relevé dans la fenêtre, avec le taux de balayage à 3 s (reels_skip_rate, relevé dans
mesures/accroche_ig.csv depuis le 2/11) le plus proche du même âge. L'API ne donne PAS la courbe de rétention seconde par
seconde : elle reste à lire dans l'appli (Insights du Reel), procédure dans recherche/algorithme_instagram_2026-11-16.md.
Depuis la refonte V2 (bloc D, 9/12/2026), chaque case porte aussi la part regardée (durée moyenne regardée / durée du
film, mesures/durees_reels.csv) quand la durée du film est connue. Ce fichier est réécrit en entier à chaque passage :
rien ne s'y écrit à la main. Le journal du lot de la V2 (variable, pronostics, verdict, leçon) est mesures/journal_lot.md,
écrit par tools/lot.py. Visites du profil et abonnés par Reel : demandés à l'API à chaque passage (FOLLOW_CANDIDATS) ;
au 9/12/2026 elle n'a jamais répondu pour un Reel et mesures/abonnements_ig.csv n'existe pas : « non relevé ».

Écrit une ligne par épisode et par plateforme dans mesures/stats_reels.csv (poussé sur main par la tournée) :
heure du relevé, heures depuis la sortie, vues, portée, durée moyenne regardée, partages, enregistrements, j'aime,
commentaires. Taux de balayage dans les 3 premières s (accroche), si l'API le donne : mesures/accroche_ig.csv. Une case vide = non fourni par la plateforme. Une erreur d'accès est écrite dans la colonne erreur
(le message Meta/YouTube, jamais le jeton) : c'est elle qui dit à h quelle autorisation manque.

CORRECTION DE MESURE EN ATTENTE (« C », différée par h le 4/11, à faire avant toute analyse des premières heures) :
« heures » est compté depuis `publish_at` (heure PLANIFIÉE), pas depuis l'heure réelle de la plateforme
(`statut.json` → `plateformes.<plateforme>`). Écart : ép. 29 +5 min, ép. 30 −29 min ; négligeable à H+24 ± 8 h, pas à H+1.
FAIT le 16/11 : « heures » part de l'heure réelle de la plateforme (« publié 2026-11-16T00:32+00:00 ») quand statut.json
la donne, sinon de publish_at.

Abonnés (2/11, regard extérieur : 13 abonnés pour 42 600 vues/30 j, jamais mesurés) : à chaque passage, le nombre
d'abonnés du compte Instagram (et de la Page Facebook si le jeton le permet) → mesures/abonnes.csv. Lecture par jour, pour
le compte entier : aucun abonné n'est attribué à un Reel (plusieurs sortent par jour). Un échec n'empêche ni le relevé
des Reels ni la publication.

Sources, sans abonnement payant (h 30/10 : « on oublie Metricool et on crée le nôtre ») :
  - Instagram : API Instagram (graph.instagram.com) /{media}/insights, jeton de instagram_publish.py ;
    demande l'autorisation instagram_business_manage_insights.
  - Facebook : API Graph /{video}/video_insights, jeton de Page de facebook_publish.py ; demande read_insights.
  - YouTube : yt-dlp sur la page Shorts de la chaîne (vues, j'aime, commentaires publics ; pas de durée regardée,
    qui demande YouTube Analytics et un nouveau consentement OAuth)."""
import argparse, csv, glob, json, os, subprocess, sys
import urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONF = os.path.expanduser("~/.config/shorts-factory")
CSV = os.path.join(ROOT, "mesures", "stats_reels.csv")
CHAINE = "https://www.youtube.com/@Underthehoodcars/shorts"
COLS = ["releve", "episode", "plateforme", "heures", "vues", "portee", "duree_moy_s", "partages", "enregistrements",
        "likes", "commentaires", "erreur"]
IG_METRICS = ["views", "reach", "shares", "saved", "likes", "comments", "ig_reels_avg_watch_time"]

def get(url, **params):
    try:
        with urllib.request.urlopen(f"{url}?{urllib.parse.urlencode(params)}", timeout=60) as r:
            return json.load(r), None
    except urllib.error.HTTPError as e:
        try:
            msg = json.loads(e.read().decode()).get("error", {}).get("message", "")
        except ValueError:
            msg = ""
        return None, f"{e.code} {msg}"[:200]
    except urllib.error.URLError as e:
        return None, str(e.reason)[:200]

def jeton(nom):
    f = os.path.join(CONF, nom)
    return json.load(open(f))["access_token"] if os.path.exists(f) else None

def instagram(media):
    tok = jeton("instagram_token.json")
    if not tok:
        return {}, "pas de jeton Instagram"
    url = f"https://graph.instagram.com/v24.0/{media}/insights"
    r, err = get(url, metric=",".join(IG_METRICS), access_token=tok)
    if err:  # une métrique refusée fait tout échouer : on reprend une par une
        vals, errs = {}, []
        for m in IG_METRICS:
            r1, e1 = get(url, metric=m, access_token=tok)
            if r1:
                vals[m] = r1["data"][0]["values"][0]["value"]
            else:
                errs.append(f"{m}: {e1}")
        return vals, "; ".join(errs)[:300] if not vals else ""
    return {d["name"]: d["values"][0]["value"] for d in r["data"]}, ""

# 2/11 (accroche, brief §2 quater) : la part de spectateurs qui balaient dans les 3 premières secondes est LA mesure
# de l'accroche (la durée moyenne mélange accroche et corps). Instagram l'affiche dans l'appli ; le nom de la métrique
# dans l'API n'est pas documenté de façon sûre : on essaie ces noms UNE fois par passage (1er Reel), on garde le premier
# accepté, sinon rien (3 requêtes en plus par heure au plus). Résultat : mesures/accroche_ig.csv, à part de stats_reels.csv
# pour ne pas changer ses colonnes.
SKIP_CANDIDATS = ["reels_skip_rate", "ig_reels_skip_rate", "skip_rate"]
SKIP_CSV = os.path.join(ROOT, "mesures", "accroche_ig.csv")
_skip_nom = []          # [] = pas encore essayé ; [None] = aucun nom accepté ce passage ; [nom]

def instagram_skip(media):
    tok = jeton("instagram_token.json")
    if not tok or _skip_nom == [None]:
        return None, None
    url = f"https://graph.instagram.com/v24.0/{media}/insights"
    for m in (_skip_nom or SKIP_CANDIDATS):
        r, e = get(url, metric=m, access_token=tok)
        if r and r.get("data"):
            _skip_nom[:] = [m]
            return m, r["data"][0]["values"][0]["value"]
    _skip_nom[:] = [None]
    return None, None

# 22/11 (essai série, h « Vas-y on peut ! ») : abonnés gagnés PAR Reel, si l'API les donne. La doc Meta liste
# `follows` et `profile_visits` pour les publications du fil ; pour un Reel ce n'est pas sûr : chaque nom est essayé
# une fois par passage, gardé s'il est accepté, oublié sinon. Résultat : mesures/abonnements_ig.csv (lu par
# tools/conversion_abonnes.py). Sans réponse, la mesure retombe sur le compte entier, par jour.
FOLLOW_CANDIDATS = ["follows", "profile_visits"]
FOLLOW_CSV = os.path.join(ROOT, "mesures", "abonnements_ig.csv")
_follow_ok = {m: None for m in FOLLOW_CANDIDATS}   # None = pas essayé ; True / False
suivis = []

def instagram_follows(media):
    tok = jeton("instagram_token.json")
    out = {}
    if not tok:
        return out
    url = f"https://graph.instagram.com/v24.0/{media}/insights"
    for m in FOLLOW_CANDIDATS:
        if _follow_ok[m] is False:
            continue
        r, e = get(url, metric=m, access_token=tok)
        if r and r.get("data"):
            _follow_ok[m] = True
            out[m] = r["data"][0]["values"][0]["value"]
        else:
            _follow_ok[m] = False
    return out

def facebook(video):
    tok = jeton("facebook_token.json")
    if not tok:
        return {}, "pas de jeton Facebook"
    r, err = get(f"https://graph.facebook.com/v24.0/{video}/video_insights", access_token=tok)
    if err:
        # 18/11 (sonde Meta) : sans read_insights, les champs de la vidéo donnent quand même vues, j'aime, commentaires
        r2, err2 = get(f"https://graph.facebook.com/v24.0/{video}",
                       fields="views,likes.summary(true).limit(0),comments.summary(true).limit(0)", access_token=tok)
        if err2:
            return {}, err
        return {"views": r2.get("views"), "likes": (r2.get("likes") or {}).get("summary", {}).get("total_count"),
                "comments": (r2.get("comments") or {}).get("summary", {}).get("total_count")}, ""
    v = {d["name"]: d["values"][0]["value"] for d in r.get("data", []) if d.get("values")}
    actions = v.get("post_video_social_actions") or {}
    return {"views": v.get("blue_reels_play_count"), "reach": v.get("post_impressions_unique"),
            "avg_ms": v.get("post_video_avg_time_watched"), "shares": actions.get("SHARE") if isinstance(actions, dict) else None,
            "likes": v.get("post_video_likes_by_reaction_type", {}).get("REACTION_LIKE") if isinstance(v.get("post_video_likes_by_reaction_type"), dict) else None,
            "comments": actions.get("COMMENT") if isinstance(actions, dict) else None}, ""

ABONNES_CSV = os.path.join(ROOT, "mesures", "abonnes.csv")

def abonnes():
    """[{plateforme, abonnes, erreur}] : compte Instagram (/me?fields=followers_count) et Page Facebook (followers_count)."""
    out = []
    tok = jeton("instagram_token.json")
    if tok:
        r, err = get("https://graph.instagram.com/v24.0/me", fields="followers_count,media_count", access_token=tok)
        out.append({"plateforme": "instagram", "abonnes": (r or {}).get("followers_count"), "erreur": err or ""})
    f = os.path.join(CONF, "facebook_token.json")
    if os.path.exists(f) and "facebook" in PLATEFORMES:
        t = json.load(open(f))
        if t.get("page_id"):
            r, err = get(f"https://graph.facebook.com/v24.0/{t['page_id']}", fields="followers_count,fan_count", access_token=t["access_token"])
            out.append({"plateforme": "facebook", "abonnes": (r or {}).get("followers_count", (r or {}).get("fan_count")), "erreur": err or ""})
    return out

_shorts = None
def youtube(titre, url):
    global _shorts
    if _shorts is None:
        try:
            out = subprocess.run(["yt-dlp", "--flat-playlist", "-J", "--playlist-end", "40", CHAINE], capture_output=True,
                                 text=True, timeout=180, stdin=subprocess.DEVNULL).stdout
            _shorts = json.loads(out).get("entries", [])
        except (OSError, ValueError, subprocess.TimeoutExpired) as e:
            _shorts = []
            return {}, f"yt-dlp : {e}"[:200]
    vid = url.rsplit("v=", 1)[-1] if url else None
    for e in _shorts:
        if (vid and e.get("id") == vid) or (titre and e.get("title", "").strip() == titre.strip()):
            return {"views": e.get("view_count"), "likes": e.get("like_count"), "comments": e.get("comment_count")}, ""
    return {}, "short introuvable sur la page Shorts (pas encore en ligne ?)"

def sortie(s, plat=None):
    """Heure réelle de mise en ligne sur la plateforme (statut.json → plateformes), sinon publish_at."""
    txt = (s.get("plateformes") or {}).get(plat or "", "")
    if isinstance(txt, str) and txt.startswith("publié "):
        try:
            return datetime.fromisoformat(txt.split()[1].replace("Z", "+00:00"))
        except (ValueError, IndexError):
            pass
    return datetime.fromisoformat(s["publish_at"].replace("Z", "+00:00"))

def episodes(maintenant):
    for f in sorted(glob.glob(os.path.join(ROOT, "episodes", "*", "statut.json"))):
        s = json.load(open(f, encoding="utf-8"))
        if not s.get("publish_at"):
            continue
        age = maintenant - sortie(s)
        if timedelta(hours=1) <= age <= timedelta(days=8):
            pub = os.path.join(os.path.dirname(f), "publication.json")
            try:
                titre = json.load(open(pub, encoding="utf-8"))["youtube"]["title"] if os.path.exists(pub) else ""
            except (KeyError, TypeError, ValueError):
                titre = ""
            yield os.path.basename(os.path.dirname(f)), s, titre

skips = []

def releve(maintenant):
    lignes = []
    for eid, s, titre in episodes(maintenant):
        for plat, ok in (("instagram", s.get("instagram_id")), ("facebook", s.get("facebook_id")),
                         ("youtube", s.get("youtube_url") or s.get("youtube_request"))):
            if not ok or plat not in PLATEFORMES:
                continue
            h = (maintenant - sortie(s, plat)).total_seconds() / 3600
            v, err = (instagram(s["instagram_id"]) if plat == "instagram" else facebook(s["facebook_id"]) if plat == "facebook"
                      else youtube(titre, s.get("youtube_url")))
            avg = v.get("ig_reels_avg_watch_time") if plat == "instagram" else v.get("avg_ms")
            lignes.append({"releve": maintenant.isoformat(timespec="minutes"), "episode": eid, "plateforme": plat,
                           "heures": f"{h:.1f}", "vues": v.get("views"), "portee": v.get("reach"),
                           "duree_moy_s": f"{avg / 1000:.1f}" if isinstance(avg, (int, float)) else "",
                           "partages": v.get("shares"), "enregistrements": v.get("saved"), "likes": v.get("likes"),
                           "commentaires": v.get("comments"), "erreur": err})
            if plat == "instagram" and not err:
                nom, val = instagram_skip(s["instagram_id"])
                if nom:
                    skips.append({"releve": maintenant.isoformat(timespec="minutes"), "episode": eid,
                                  "heures": f"{h:.1f}", "metrique": nom, "valeur": val})
                fv = instagram_follows(s["instagram_id"])
                if fv:
                    suivis.append({"releve": maintenant.isoformat(timespec="minutes"), "episode": eid,
                                   "heures": f"{h:.1f}", "follows": fv.get("follows", ""),
                                   "profile_visits": fv.get("profile_visits", "")})
    return lignes

BILANS_MD = os.path.join(ROOT, "mesures", "bilans_reels.md")
JALONS = [("H+3", 3, 2.5, 4.5), ("H+24", 24, 20, 30), ("H+72", 72, 64, 84)]

def ecrire_bilans():
    """mesures/bilans_reels.md : relevé Instagram le plus proche de chaque jalon, par Reel (les plus récents d'abord)."""
    if not os.path.exists(CSV):
        return
    par_ep = {}
    with open(CSV, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["plateforme"] != "instagram" or r["erreur"] or not r["vues"]:
                continue
            try:
                r["_h"] = float(r["heures"])
            except ValueError:
                continue
            par_ep.setdefault(r["episode"], []).append(r)
    skips = {}   # balayage 3 s (accroche_ig.csv) : [(âge h, %)] par épisode
    if os.path.exists(SKIP_CSV):
        with open(SKIP_CSV, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                try:
                    skips.setdefault(r["episode"], []).append((float(r["heures"]), float(r["valeur"])))
                except (KeyError, ValueError):
                    continue
    def balayage(eid, h):
        proches = [x for x in skips.get(eid, []) if abs(x[0] - h) <= 1.5]
        return f" · balayage 3 s {min(proches, key=lambda x: abs(x[0] - h))[1]:.0f} %" if proches else ""
    def n(x):
        try:
            return float(x)
        except (TypeError, ValueError):
            return None
    durees = {}   # durée de chaque film : part regardée = durée moyenne regardée / durée (V2, bloc D). Absente : rien n'est écrit.
    try:
        with open(os.path.join(ROOT, "mesures", "durees_reels.csv"), encoding="utf-8") as f:
            durees = {r["episode"]: float(r["duree_s"]) for r in csv.DictReader(f) if r.get("duree_s")}
    except (OSError, ValueError, KeyError):
        pass
    def regarde(r):
        d, moy = durees.get(r["episode"]), n(r["duree_moy_s"])
        return f" ({100 * moy / d:.0f} % regardé)" if d and moy else ""
    def cellule(r):
        if not r:
            return "—"
        port, part, enr = n(r["portee"]), n(r["partages"]), n(r["enregistrements"])
        pm = lambda v: f"{1000 * v / port:.1f}" if port and v is not None else "?"
        return (f"{int(n(r['vues']) or 0):,} v · {int(port or 0):,} t · {r['duree_moy_s'] or '?'} s{regarde(r)} · "
                f"{int(part or 0)} part. ({pm(part)} ‰) · {int(enr or 0)} enr. ({pm(enr)} ‰) · "
                f"{r['likes'] or 0} ♥ · {r['commentaires'] or 0} com.{balayage(r['episode'], r['_h'])} "
                f"*(H+{r['_h']:.1f})*").replace(",", " ")
    lignes = ["# Bilans Instagram H+3 / H+24 / H+72 (généré par tools/stats_reels.py, ne pas éditer)", "",
              f"Mis à jour {datetime.now(timezone.utc).isoformat(timespec='minutes')}. Relevé le plus proche de chaque "
              "jalon dans sa fenêtre (H+3 : 2,5-4,5 h ; H+24 : 20-30 h ; H+72 : 64-84 h), « — » = aucun relevé dans la "
              "fenêtre. Âge compté depuis l'heure IG réelle. v = vues, t = touchés (portée), s = durée moyenne regardée, "
              "‰ = pour mille touchés, balayage 3 s = part des vues quittées dans les 3 premières secondes (API reels_skip_rate, "
              "plus bas = meilleure accroche), % regardé = durée moyenne regardée / durée du film (absent si la durée du film "
              "n'est pas relevée ; ce n'est pas la part de spectateurs qui finissent, que l'API ne donne pas). "
              "Pas de courbe de rétention seconde par seconde dans l'API : à lire dans l'appli. "
              "Journal et verdict du lot de la V2 : mesures/journal_lot.md (tools/lot.py). "
              "Dernier relevé = valeur cumulée au moment indiqué (rattrapage du 16/11 : un seul relevé, à l'âge réel).", "",
              "| Reel | " + " | ".join(j[0] for j in JALONS) + " | dernier relevé |", "|---|---|---|---|---|"]
    def cle(item):   # heure de sortie estimée = relevé − âge
        return min(datetime.fromisoformat(r["releve"]) - timedelta(hours=r["_h"]) for r in item[1])
    for eid, rs in sorted(par_ep.items(), key=cle, reverse=True):
        cells = []
        for _, cible, lo, hi in JALONS:
            dans = [r for r in rs if lo <= r["_h"] <= hi]
            cells.append(cellule(min(dans, key=lambda r: abs(r["_h"] - cible)) if dans else None))
        lignes.append(f"| {eid} | " + " | ".join(cells) + f" | {cellule(max(rs, key=lambda r: r['_h']))} |")
    os.makedirs(os.path.dirname(BILANS_MD), exist_ok=True)
    open(BILANS_MD, "w", encoding="utf-8").write("\n".join(lignes) + "\n")

def ecrire_journal_lot():
    """mesures/journal_lot.md (tools/lot.py --ecrire), réécrit au même passage que les bilans. Lancé à part et gardé :
    un échec ici n'empêche ni le relevé, ni les bilans, ni le compte des abonnés."""
    try:
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "lot.py"), "--ecrire"], capture_output=True, text=True,
                           timeout=120, stdin=subprocess.DEVNULL)
        print(("journal du lot : " + (r.stdout.strip().splitlines() or ["écrit"])[-1]) if r.returncode == 0
              else f"journal du lot : non écrit ({(r.stderr or r.stdout).strip()[-200:]})")
    except (OSError, subprocess.SubprocessError) as e:
        print(f"journal du lot : non écrit ({str(e)[:120]})")

ap = argparse.ArgumentParser()
ap.add_argument("--force", action="store_true")
ap.add_argument("--test", action="store_true")
ap.add_argument("--plateformes", default="instagram,facebook,youtube", help="liste séparée par des virgules")
ap.add_argument("--bilans", action="store_true", help="réécrit seulement mesures/bilans_reels.md")
a = ap.parse_args()
PLATEFORMES = set(a.plateformes.split(","))
CODE_SORTIE = 0
now = datetime.now(timezone.utc)
if a.bilans:
    ecrire_bilans()
    ecrire_journal_lot()
    sys.exit()
if a.test:
    for l in releve(now):
        print(l["episode"], l["plateforme"], "OK" if not l["erreur"] else f"ERREUR {l['erreur']}", l["vues"])
    for x in abonnes():
        print("abonnés", x["plateforme"], x["abonnes"] if not x["erreur"] else f"ERREUR {x['erreur']}")
    print("taux de balayage 3 s (accroche) :", f"{skips[0]['metrique']} = {skips[0]['valeur']}" if skips
          else f"aucun des noms {SKIP_CANDIDATS} accepté par l'API")
    print("abonnés par Reel :", {m: ok for m, ok in _follow_ok.items()}, suivis[:1])
    sys.exit()
if os.path.exists(CSV) and not a.force:
    with open(CSV, encoding="utf-8") as f:
        dernier = [r["releve"] for r in csv.DictReader(f)][-1:]
    if dernier and now - datetime.fromisoformat(dernier[0]) < timedelta(minutes=55):
        sys.exit()
lignes = releve(now)
if lignes:
    neuf = not os.path.exists(CSV)
    with open(CSV, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        if neuf:
            w.writeheader()
        w.writerows({k: ("" if v is None else v) for k, v in l.items()} for l in lignes)
    print(f"stats : {len(lignes)} lignes ajoutées à mesures/stats_reels.csv")
    ecrire_bilans()
    ecrire_journal_lot()
    ig = [l for l in lignes if l["plateforme"] == "instagram"]
    if ig and all(l["erreur"] for l in ig):   # GitHub Actions passe en rouge et prévient h ; le message Meta est dans le CSV
        print(f"ERREUR Instagram sur tous les Reels : {ig[0]['erreur']}")
        CODE_SORTIE = 2
try:        # abonnés du compte : jamais bloquant (2/11)
    ab = abonnes()
    if ab:
        neuf = not os.path.exists(ABONNES_CSV)
        with open(ABONNES_CSV, "a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["releve", "plateforme", "abonnes", "erreur"])
            if neuf:
                w.writeheader()
            w.writerows({"releve": now.isoformat(timespec="minutes"), **x} for x in ab)
        print("abonnés : " + ", ".join(f"{x['plateforme']} {x['abonnes'] if not x['erreur'] else 'ERREUR'}" for x in ab))
except Exception as e:   # noqa: BLE001 (le relevé des Reels et la publication ne dépendent pas de ce compteur)
    print(f"abonnés : échec ({str(e)[:120]}), réessai à la tournée suivante")
if skips:
    neuf = not os.path.exists(SKIP_CSV)
    with open(SKIP_CSV, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["releve", "episode", "heures", "metrique", "valeur"])
        if neuf:
            w.writeheader()
        w.writerows(skips)
    print(f"accroche : {len(skips)} lignes ajoutées à mesures/accroche_ig.csv ({skips[0]['metrique']})")
if suivis:
    neuf = not os.path.exists(FOLLOW_CSV)
    with open(FOLLOW_CSV, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["releve", "episode", "heures", "follows", "profile_visits"])
        if neuf:
            w.writeheader()
        w.writerows(suivis)
    print(f"abonnés par Reel : {len(suivis)} lignes ajoutées à mesures/abonnements_ig.csv")
sys.exit(CODE_SORTIE)
