#!/usr/bin/env python3
"""Sonde Meta : ce que les API Instagram et Facebook acceptent de nous dire et qu'on ne relève pas encore.

Usage :
  python3 tools/sonde_meta.py [--sortie mesures/sonde_meta.json]

Lancé par .github/workflows/sonde.yml (bouton « Run workflow »), avec les jetons déjà en secret
(INSTAGRAM_TOKEN_JSON, FACEBOOK_TOKEN_JSON écrits dans ~/.config/shorts-factory/), ou sur le Mac.
Lecture seule : aucune publication, aucune modification de compte.

Relève :
  1. Public Instagram : follower_demographics, engaged_audience_demographics, reached_audience_demographics
     (pays, ville, âge, genre ; agrégats fournis par Meta, aucun nom de personne).
  2. Métriques Reels pas encore relevées, essayées une par une sur 4 Reels (pince, garage, clé morte, frein) :
     crossposted_views, facebook_views, profile_visits, follows, profile_activity, total_interactions, reposts,
     ig_reels_video_view_total_time. Chaque métrique : valeur ou message d'erreur.
  3. Facebook : plusieurs façons de lire les vues d'une vidéo de la Page sans read_insights (champs de la vidéo,
     liste video_reels de la Page), sur les mêmes 4 Reels.
Doc : recherche/2026-11-18_donnees_inexploitees.md (pistes 2 et 3).
"""
import argparse
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONF = os.path.expanduser("~/.config/shorts-factory")
IG = "https://graph.instagram.com/v24.0"
FB = "https://graph.facebook.com/v24.0"
REELS = ["en_ep44_jumpstart", "en_ep46_garagewarmup", "en_ep41_deadfob", "en_ep67_epbbrake"]
METRIQUES = ["crossposted_views", "facebook_views", "profile_visits", "follows", "profile_activity",
             "total_interactions", "reposts", "ig_reels_video_view_total_time"]


def get(url, **params):
    try:
        with urllib.request.urlopen(f"{url}?{urllib.parse.urlencode(params)}", timeout=60) as r:
            return json.load(r), None
    except urllib.error.HTTPError as e:
        try:
            msg = json.loads(e.read().decode()).get("error", {}).get("message", "")
        except ValueError:
            msg = ""
        return None, f"{e.code} {msg}"[:300]
    except urllib.error.URLError as e:
        return None, str(e.reason)[:300]


def jeton(nom):
    f = os.path.join(CONF, nom)
    return json.load(open(f)) if os.path.exists(f) else None


def ids(eid):
    try:
        s = json.load(open(os.path.join(ROOT, "episodes", eid, "statut.json")))
    except (OSError, ValueError):
        return None, None
    return s.get("instagram_id"), s.get("facebook_id")


def public_instagram(tok):
    out = {}
    for metrique in ("follower_demographics", "engaged_audience_demographics", "reached_audience_demographics"):
        for coupe in ("country", "city", "age", "gender"):
            essais = [{}] if metrique == "follower_demographics" else [{"timeframe": t} for t in ("this_month", "this_week")]
            for extra in essais:
                r, err = get(f"{IG}/me/insights", metric=metrique, period="lifetime", metric_type="total_value",
                             breakdown=coupe, access_token=tok, **extra)
                cle = f"{metrique}/{coupe}" + (f"/{extra['timeframe']}" if extra else "")
                if r:
                    try:
                        res = r["data"][0]["total_value"]["breakdowns"][0]["results"]
                        out[cle] = sorted(({"valeur": x["dimension_values"][0], "n": x["value"]} for x in res),
                                          key=lambda x: -x["n"])[:25]
                    except (KeyError, IndexError):
                        out[cle] = {"brut": r}
                    break
                out[cle] = {"erreur": err}
    return out


def metriques_reels(tok):
    out = {}
    for eid in REELS:
        ig, _ = ids(eid)
        if not ig:
            continue
        out[eid] = {}
        for m in METRIQUES:
            r, err = get(f"{IG}/{ig}/insights", metric=m, access_token=tok)
            if r and r.get("data"):
                d = r["data"][0]
                out[eid][m] = d.get("values", [{}])[0].get("value", d.get("total_value"))
            else:
                out[eid][m] = {"erreur": err or "vide"}
    return out


def facebook(t):
    out = {"page": {}, "videos": {}}
    tok, page = t.get("access_token"), t.get("page_id")
    if page:
        tous, url, params, err = [], f"{FB}/{page}/video_reels", {"fields": "id,created_time,views,length", "limit": 100}, None
        for _ in range(10):   # pagination : toutes les vidéos Reels de la Page, avec leurs vues
            r, err = get(url, access_token=tok, **params)
            if not r:
                break
            tous += r.get("data", [])
            nxt = (r.get("paging") or {}).get("cursors", {}).get("after")
            if not nxt or not (r.get("paging") or {}).get("next"):
                break
            params["after"] = nxt
        out["page"]["video_reels"] = {"n": len(tous), "videos": tous} if tous else {"erreur": err}
    for eid in REELS:
        _, fb = ids(eid)
        if not fb:
            continue
        v = {}
        for champs in ("views", "post_views", "length,created_time", "likes.summary(true),comments.summary(true)"):
            r, err = get(f"{FB}/{fb}", fields=champs, access_token=tok)
            v[champs] = r if r else {"erreur": err}
        for m in ("blue_reels_play_count", "post_video_views", "fb_reels_total_plays"):
            r, err = get(f"{FB}/{fb}/video_insights", metric=m, access_token=tok)
            v[f"insights/{m}"] = r.get("data") if r else {"erreur": err}
        out["videos"][eid] = v
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sortie", default=os.path.join(ROOT, "mesures", "sonde_meta.json"))
    a = ap.parse_args()
    res = {"releve": datetime.now(timezone.utc).isoformat(timespec="minutes")}
    t = jeton("instagram_token.json")
    if t:
        res["instagram_public"] = public_instagram(t["access_token"])
        res["instagram_metriques_reels"] = metriques_reels(t["access_token"])
    else:
        res["instagram"] = "pas de jeton"
    f = jeton("facebook_token.json")
    res["facebook"] = facebook(f) if f else "pas de jeton"
    json.dump(res, open(a.sortie, "w"), ensure_ascii=False, indent=1)
    ok = [k for k, v in res.get("instagram_public", {}).items() if isinstance(v, list)]
    print(f"public : {len(ok)} coupes lues ({', '.join(ok) or 'aucune'})")
    for eid, d in res.get("instagram_metriques_reels", {}).items():
        print(eid, {m: (v if not isinstance(v, dict) else "×") for m, v in d.items()})
    print("écrit :", a.sortie)


if __name__ == "__main__":
    main()
