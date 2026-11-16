#!/usr/bin/env python3
"""Remet à jour la description d'un Reel ou d'un Short DÉJÀ envoyé quand publication.json a changé sur main
(h 31/10 : « écrire dans la description quand il y a une exception, ex. diesel pour chauffer à froid »).
Lancé par la tournée du Mac (tools/publier_au_creneau.sh) après les publications ; le cloud n'a qu'à corriger
publication.json sur main.
  python3 tools/maj_descriptions.py                 # tous les épisodes qui ont un champ « exceptions »
  python3 tools/maj_descriptions.py episodes/<id>   # un épisode
  python3 tools/maj_descriptions.py --essai         # dit ce qu'il ferait, sans appeler les API

Facebook : POST /<facebook_id> description=<légende> (jeton de Page, pages_manage_posts).
YouTube : API officielle, videos.update (snippet), par tools/youtube_api.py (sans dépendance, comme la tournée) ;
  seulement si le jeton existe (~/.config/shorts-factory/youtube_token.json ou YOUTUBE_TOKEN_JSON, créé une fois par
  `youtube_upload.py --connexion`). Pas besoin de l'audit Google : on modifie nos propres vidéos. L'identifiant vient
  de youtube_url, sinon on le cherche par le titre dans les envois de la chaîne. Sans jeton : rien, la tournée le dit.
Instagram : l'API ne sait pas modifier une légende publiée (seul comment_enabled se modifie) : rien, la tournée le
  dit ; la règle « Good to know: » s'applique aux Reels publiés après le 31/10.

Garde-fous : seulement les épisodes dont publication.json a un champ « exceptions » (contrôlé par
lint_episode.py --publication) et une plateforme déjà envoyée (identifiant dans statut.json) ; chaque texte envoyé est
noté par son empreinte dans statut.json (descriptions_envoyees) : jamais deux fois le même texte."""
import glob, hashlib, json, os, re, sys
import urllib.error, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube_api

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONF = os.path.expanduser("~/.config/shorts-factory")
FB = "https://graph.facebook.com/v24.0"


def empreinte(t):
    return hashlib.sha256(t.encode()).hexdigest()[:12]


def facebook(fid, texte, tok):
    body = urllib.parse.urlencode({"description": texte, "access_token": tok}).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(f"{FB}/{fid}", data=body, method="POST"), timeout=120) as r:
            return json.load(r).get("success", True), ""
    except urllib.error.HTTPError as e:
        return False, f"{e.code} {e.read().decode()[:300]}"  # le message Meta ne contient pas le jeton


def youtube_id(s, titre):
    m = re.search(r"(?:shorts/|v=|youtu\.be/)([\w-]{11})", s.get("youtube_url") or "")
    return m.group(1) if m else youtube_api.trouver_par_titre(titre)


def main():
    a = sys.argv[1:]
    essai = "--essai" in a
    eps = [x.rstrip("/") for x in a if not x.startswith("--")] or sorted(
        os.path.dirname(f) for f in glob.glob(os.path.join(ROOT, "episodes/*/publication.json")))
    fbt = os.path.join(CONF, "facebook_token.json")
    fb_tok = json.load(open(fbt))["access_token"] if os.path.exists(fbt) else None
    yt = youtube_api.jeton_present()
    for ep in eps:
        sf, pf = os.path.join(ep, "statut.json"), os.path.join(ep, "publication.json")
        if not os.path.exists(sf) or not os.path.exists(pf):
            continue
        pub, s = json.load(open(pf, encoding="utf-8")), json.load(open(sf, encoding="utf-8"))
        if not pub.get("exceptions"):
            continue
        eid, faits, pl = os.path.basename(ep), s.setdefault("descriptions_envoyees", {}), s.get("plateformes", {})
        # Facebook
        texte = pub.get("facebook", pub["instagram"])["caption"]
        if s.get("facebook_id") and faits.get("facebook") != empreinte(texte):
            if essai or not fb_tok:
                print(f"{eid} : Facebook {s['facebook_id']} à mettre à jour" + ("" if essai else " (pas de jeton)"))
            else:
                ok, err = facebook(s["facebook_id"], texte, fb_tok)
                print(f"{eid} : Facebook {'description mise à jour' if ok else 'échec ' + err}")
                if ok:
                    faits["facebook"] = empreinte(texte)
        # YouTube
        texte = pub["youtube"]["description"]
        envoye = (pl.get("youtube") or "").startswith(("publié", "programmé")) or s.get("youtube_url")
        if envoye and faits.get("youtube") != empreinte(texte):
            if essai or not yt:
                print(f"{eid} : YouTube à mettre à jour" + ("" if essai else f" : pas de jeton OAuth YouTube ({youtube_api.TOKEN})"))
            else:
                try:
                    vid = youtube_id(s, pub["youtube"]["title"])
                    if not vid:
                        print(f"{eid} : YouTube, vidéo introuvable par le titre « {pub['youtube']['title']} »")
                    else:
                        youtube_api.maj_description(vid, texte)
                        faits["youtube"] = empreinte(texte)
                        s.setdefault("youtube_url", f"https://youtube.com/shorts/{vid}")
                        print(f"{eid} : YouTube {vid} description mise à jour")
                except Exception as e:   # jeton révoqué, quota… : on n'arrête pas la tournée
                    print(f"{eid} : YouTube échec {str(e)[:300]}")
        if s.get("instagram_id") and "instagram" not in faits:
            print(f"{eid} : Instagram, légende non modifiable par l'API (à la main si besoin)")
            faits["instagram"] = "non modifiable par l'API"
        if not faits:
            s.pop("descriptions_envoyees")
        if not essai:
            json.dump(s, open(sf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
