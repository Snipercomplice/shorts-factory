#!/usr/bin/env python3
"""Relevé automatique des stats de chaque Reel publié (Instagram, Facebook, YouTube), lancé par la tournée du Mac.
  python3 tools/stats_reels.py            # relève les épisodes publiés depuis 1 h à 8 jours, au plus une fois par heure
  python3 tools/stats_reels.py --force    # relève tout de suite, même si le dernier relevé a moins d'une heure
  python3 tools/stats_reels.py --test     # dit, plateforme par plateforme, si l'accès aux stats marche ; n'écrit rien

Écrit une ligne par épisode et par plateforme dans mesures/stats_reels.csv (poussé sur main par la tournée) :
heure du relevé, heures depuis la sortie, vues, portée, durée moyenne regardée, partages, enregistrements, j'aime,
commentaires. Taux de balayage dans les 3 premières s (accroche), si l'API le donne : mesures/accroche_ig.csv. Une case vide = non fourni par la plateforme. Une erreur d'accès est écrite dans la colonne erreur
(le message Meta/YouTube, jamais le jeton) : c'est elle qui dit à h quelle autorisation manque.

CORRECTION DE MESURE EN ATTENTE (« C », différée par h le 4/11, à faire avant toute analyse des premières heures) :
« heures » est compté depuis `publish_at` (heure PLANIFIÉE), pas depuis l'heure réelle de la plateforme
(`statut.json` → `plateformes.<plateforme>`). Écart : ép. 29 +5 min, ép. 30 −29 min ; négligeable à H+24 ± 8 h, pas à H+1.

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

def facebook(video):
    tok = jeton("facebook_token.json")
    if not tok:
        return {}, "pas de jeton Facebook"
    r, err = get(f"https://graph.facebook.com/v24.0/{video}/video_insights", access_token=tok)
    if err:
        return {}, err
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
    if os.path.exists(f):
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

def episodes(maintenant):
    for f in sorted(glob.glob(os.path.join(ROOT, "episodes", "*", "statut.json"))):
        s = json.load(open(f, encoding="utf-8"))
        if not s.get("publish_at"):
            continue
        age = maintenant - datetime.fromisoformat(s["publish_at"].replace("Z", "+00:00"))
        if timedelta(hours=1) <= age <= timedelta(days=8):
            pub = os.path.join(os.path.dirname(f), "publication.json")
            titre = json.load(open(pub, encoding="utf-8"))["youtube"]["title"] if os.path.exists(pub) else ""
            yield os.path.basename(os.path.dirname(f)), s, age.total_seconds() / 3600, titre

skips = []

def releve(maintenant):
    lignes = []
    for eid, s, h, titre in episodes(maintenant):
        for plat, ok in (("instagram", s.get("instagram_id")), ("facebook", s.get("facebook_id")),
                         ("youtube", s.get("youtube_url") or s.get("youtube_request"))):
            if not ok:
                continue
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
    return lignes

ap = argparse.ArgumentParser()
ap.add_argument("--force", action="store_true")
ap.add_argument("--test", action="store_true")
a = ap.parse_args()
now = datetime.now(timezone.utc)
if a.test:
    for l in releve(now):
        print(l["episode"], l["plateforme"], "OK" if not l["erreur"] else f"ERREUR {l['erreur']}", l["vues"])
    for x in abonnes():
        print("abonnés", x["plateforme"], x["abonnes"] if not x["erreur"] else f"ERREUR {x['erreur']}")
    print("taux de balayage 3 s (accroche) :", f"{skips[0]['metrique']} = {skips[0]['valeur']}" if skips
          else f"aucun des noms {SKIP_CANDIDATS} accepté par l'API")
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
