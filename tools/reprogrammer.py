#!/usr/bin/env python3
"""Suit un changement de créneau : quand publish_at d'un statut.json ne correspond plus à l'heure déjà programmée
sur YouTube ou Facebook, déplace la programmation. Lancé par la tournée du Mac (tools/publier_au_creneau.sh) avant
youtube_uploadpost.py et facebook_publish.py ; le cloud n'a qu'à modifier publish_at sur main.
  python3 tools/reprogrammer.py                 # tous les épisodes
  python3 tools/reprogrammer.py episodes/<id>   # un épisode
  python3 tools/reprogrammer.py --essai         # dit ce qu'il ferait, sans appeler les API

YouTube (Upload-Post) : PATCH /api/uploadposts/schedule/<youtube_job> avec le nouveau scheduled_date
  (https://docs.upload-post.com/api/schedule-posts/ ; 409 = déjà en cours de publication, on ne touche à rien).
Facebook : l'API ne change pas l'heure d'un Reel programmé ; on supprime le Reel programmé (DELETE /<facebook_id>)
  puis on retire facebook_id du statut et le verrou facebook (tools/verrou.py) : facebook_publish.py, lancé juste après, le reprogramme au nouveau créneau.
Instagram n'a rien à faire : instagram_publish.py lit publish_at à chaque tournée.

Annulation (19/11) : "facebook_annuler": "<raison>" dans statut.json supprime le Reel Facebook programmé (DELETE /<facebook_id>),
  quelle que soit l'étape, puis marque plateformes.facebook « abandonné par h … » : facebook_publish.py ne le renvoie plus.
  Seulement un Reel « programmé » (jamais « publié ») ; la clé reste tant que la suppression n'a pas réussi.

Garde-fous : seulement une plateforme marquée « programmé <heure> » (jamais « publié ») ; nouveau créneau à plus
de 2 min ; facebook_id retiré seulement si la suppression a réussi (sinon le Reel pourrait sortir deux fois)."""
import argparse, glob, json, os, sys
import urllib.error, urllib.parse, urllib.request
import verrou
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONF = os.path.expanduser("~/.config/shorts-factory")
UP = "https://api.upload-post.com/api"
FB = "https://graph.facebook.com/v24.0"

def heure(txt):
    return datetime.fromisoformat(txt.replace("Z", "+00:00"))

def requete(methode, url, headers=None, body=None):
    req = urllib.request.Request(url, data=body, method=methode, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:400]

def cle_uploadpost():
    f = os.path.join(CONF, "uploadpost_key.txt")
    return os.environ.get("UPLOADPOST_API_KEY") or (open(f).read().strip() if os.path.exists(f) else "")

def traiter(ep, essai):
    f = os.path.join(ep, "statut.json")
    s = json.load(open(f, encoding="utf-8"))
    eid, cible = os.path.basename(ep), s.get("publish_at")
    if s.get("facebook_annuler"):
        annuler_facebook(ep, f, s, eid, essai)
        return
    if not cible or s.get("etape") not in ("video_validee", "programme"):
        return
    neuf = heure(cible)
    if neuf - datetime.now(timezone.utc) < timedelta(minutes=2):
        return
    pl, change = s.get("plateformes", {}), False
    for plat in ("youtube", "facebook"):
        etat = pl.get(plat, "")
        if not etat.startswith("programmé "):
            continue
        if heure(etat.split(" ", 1)[1]) == neuf:
            continue
        print(f"{eid} : {plat} programmé {etat.split(' ', 1)[1]} → nouveau créneau {cible}", flush=True)
        if essai:
            continue
        if plat == "youtube" and s.get("youtube_api") and s.get("youtube_id"):   # envoyé par notre API (tools/youtube_api.py)
            import youtube_api
            cfg = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config",
                                              "publication.json"), encoding="utf-8"))["youtube"]
            try:
                youtube_api.reprogrammer(s["youtube_id"], cfg, neuf)
            except youtube_api.Erreur as e:
                print(f"{eid} : YouTube non reprogrammé ({e})"); continue
            pl["youtube"] = f"programmé {neuf.isoformat(timespec='minutes')}"
        elif plat == "youtube":
            k = cle_uploadpost()
            if not (k and s.get("youtube_job")):
                print(f"{eid} : pas de clé Upload-Post ou de youtube_job, YouTube laissé tel quel"); continue
            code, txt = requete("PATCH", f"{UP}/uploadposts/schedule/{s['youtube_job']}",
                                {"Authorization": f"Apikey {k}", "Content-Type": "application/json"},
                                json.dumps({"scheduled_date": neuf.isoformat()}).encode())
            if code != 200:
                print(f"{eid} : YouTube non reprogrammé ({code} {txt})"); continue
            pl["youtube"] = f"programmé {neuf.isoformat(timespec='minutes')}"
        else:
            tf = os.path.join(CONF, "facebook_token.json")
            if not (os.path.exists(tf) and s.get("facebook_id")):
                print(f"{eid} : pas de jeton Facebook ou de facebook_id, Facebook laissé tel quel"); continue
            tok = json.load(open(tf))["access_token"]
            code, txt = requete("DELETE", f"{FB}/{s['facebook_id']}?" + urllib.parse.urlencode({"access_token": tok}))
            if code != 200:
                print(f"{eid} : Reel Facebook programmé non supprimé ({code} {txt}), laissé tel quel"); continue
            s.setdefault("facebook_ancien", []).append(s.pop("facebook_id"))
            pl.pop("facebook")
            verrou.liberer(verrou.cle(ep), "facebook")  # cle() : avec le suffixe -v<n> de version_publication  # sinon facebook_publish.py croirait le Reel encore programmé (verrou « fait »)
        change = True
    if change:
        s["plateformes"] = pl
        json.dump(s, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def annuler_facebook(ep, f, s, eid, essai):
    etat = s.get("plateformes", {}).get("facebook", "")
    if not (s.get("facebook_id") and etat.startswith("programmé ")):
        print(f"{eid} : annulation Facebook demandée mais rien de programmé ({etat or 'aucun Reel'}), clé laissée")
        return
    print(f"{eid} : annulation du Reel Facebook {etat} ({s['facebook_annuler']})", flush=True)
    if essai:
        return
    tf = os.path.join(CONF, "facebook_token.json")
    if not os.path.exists(tf):
        print(f"{eid} : pas de jeton Facebook ici, annulation laissée à la tournée suivante"); return
    tok = json.load(open(tf))["access_token"]
    code, txt = requete("DELETE", f"{FB}/{s['facebook_id']}?" + urllib.parse.urlencode({"access_token": tok}))
    if code != 200:
        print(f"{eid} : Reel Facebook programmé NON supprimé ({code} {txt}), nouvel essai à la tournée suivante"); return
    s.setdefault("facebook_ancien", []).append(s.pop("facebook_id"))
    s.setdefault("plateformes", {})["facebook"] = f"abandonné par h ({s.pop('facebook_annuler')}) ; Reel programmé supprimé le {datetime.now(timezone.utc):%Y-%m-%dT%H:%MZ}"
    json.dump(s, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{eid} : Reel Facebook programmé supprimé")

ap = argparse.ArgumentParser()
ap.add_argument("episodes", nargs="*")
ap.add_argument("--essai", action="store_true", help="afficher sans appeler les API")
a = ap.parse_args()
for ep in a.episodes or sorted(os.path.dirname(f) for f in glob.glob(os.path.join(ROOT, "episodes", "*", "statut.json"))):
    traiter(os.path.abspath(ep), a.essai)
