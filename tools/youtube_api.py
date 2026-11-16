#!/usr/bin/env python3
"""Notre propre API YouTube (Data API v3) pour la tournée, sans Upload-Post ni son plafond de 10 envois/mois.
Module utilisé par tools/youtube_uploadpost.py et tools/reprogrammer.py ; sans dépendance (urllib seulement), donc
identique sur le Mac et dans GitHub Actions.

  python3 tools/youtube_api.py --test     # état de l'interrupteur et du jeton, chaîne reliée ; ne publie rien

ÉTEINT PAR DÉFAUT. Tant que Google n'a pas audité le projet (« YouTube API Services »), toute vidéo envoyée par l'API
reste bloquée en privé, même avec une date : l'épisode serait noté « envoyé » sans jamais sortir. On n'allume donc
qu'après le courriel de Google qui valide l'audit :
  - Mac : touch ~/.config/shorts-factory/youtube_api_audite
  - GitHub Actions : variable de dépôt YOUTUBE_API_AUDITE = 1, et secret YOUTUBE_TOKEN_JSON (contenu du jeton).
Interrupteur éteint ou jeton absent : la tournée reste sur Upload-Post, comme avant.

Jeton : ~/.config/shorts-factory/youtube_token.json, créé une fois par h avec `python3 tools/youtube_upload.py
--connexion` (navigateur, compte de la chaîne) ; ou YOUTUBE_TOKEN_JSON (cloud). Ce module ne fait que le rafraîchir,
il n'ouvre jamais de navigateur. Jamais dans git ni dans le chat.
Quota (10 000 unités/jour par défaut ; videos.insert a son compteur depuis le 01/06/2026) : un Short/jour en est loin."""
import json, os, sys, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone

CONF = os.path.expanduser("~/.config/shorts-factory")
TOKEN = os.path.join(CONF, "youtube_token.json")
INTERRUPTEUR = os.path.join(CONF, "youtube_api_audite")
API = "https://www.googleapis.com/youtube/v3"
UPLOAD = "https://www.googleapis.com/upload/youtube/v3/videos"


class Erreur(Exception):
    pass


def _jeton_brut():
    if os.environ.get("YOUTUBE_TOKEN_JSON"):
        return json.loads(os.environ["YOUTUBE_TOKEN_JSON"]), None
    if os.path.exists(TOKEN):
        return json.load(open(TOKEN, encoding="utf-8")), TOKEN
    return None, None


def jeton_present():
    """Jeton présent : suffit pour modifier nos propres vidéos (descriptions), audit ou pas."""
    return _jeton_brut()[0] is not None


def actif():
    """True seulement si h a allumé l'interrupteur (audit validé) ET qu'un jeton existe."""
    allume = os.path.exists(INTERRUPTEUR) or os.environ.get("YOUTUBE_API_AUDITE") == "1"
    return allume and _jeton_brut()[0] is not None


def _requete(methode, url, data=None, headers=None, timeout=120):
    req = urllib.request.Request(url, data=data, method=methode, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            corps = r.read()
            return r.status, dict(r.headers), (json.loads(corps) if corps else {})
    except urllib.error.HTTPError as e:
        raise Erreur(f"YouTube {methode} {url.split('?')[0]} : {e.code} {e.read().decode('utf-8', 'replace')[:500]}")


def _acces():
    """Jeton d'accès valide (rafraîchi par le refresh_token si besoin)."""
    j, fichier = _jeton_brut()
    if not j:
        raise Erreur(f"pas de jeton YouTube ({TOKEN} ou YOUTUBE_TOKEN_JSON)")
    exp = j.get("expiry")
    if j.get("token") and exp:
        fin = datetime.fromisoformat(exp.replace("Z", "+00:00"))
        if fin.tzinfo is None:
            fin = fin.replace(tzinfo=timezone.utc)
        if (fin - datetime.now(timezone.utc)).total_seconds() > 120:
            return j["token"]
    corps = urllib.parse.urlencode({"grant_type": "refresh_token", "refresh_token": j["refresh_token"],
                                    "client_id": j["client_id"], "client_secret": j["client_secret"]}).encode()
    _, _, r = _requete("POST", j.get("token_uri") or "https://oauth2.googleapis.com/token", corps,
                       {"Content-Type": "application/x-www-form-urlencoded"})
    j["token"] = r["access_token"]
    j["expiry"] = datetime.fromtimestamp(datetime.now(timezone.utc).timestamp() + int(r.get("expires_in", 3600)),
                                         timezone.utc).isoformat().replace("+00:00", "Z")
    if fichier:   # Mac : on garde le jeton rafraîchi (le cloud repart du secret à chaque passage)
        fd = os.open(fichier, os.O_WRONLY | os.O_TRUNC | os.O_CREAT, 0o600)
        with os.fdopen(fd, "w") as f:
            json.dump(j, f)
        os.chmod(fichier, 0o600)   # O_CREAT ne règle les droits qu'à la création
    return j["token"]


def _auth(extra=None):
    return {"Authorization": f"Bearer {_acces()}", **(extra or {})}


def chaine():
    _, _, r = _requete("GET", f"{API}/channels?part=snippet&mine=true", headers=_auth())
    it = (r.get("items") or [{}])[0]
    return it.get("id"), (it.get("snippet") or {}).get("title")


def _statut(cfg, quand):
    st = {"selfDeclaredMadeForKids": cfg["selfDeclaredMadeForKids"], "containsSyntheticMedia": cfg["containsSyntheticMedia"]}
    if quand:   # programmé : privé jusqu'à publishAt, YouTube le rend public tout seul
        st.update(privacyStatus="private", publishAt=quand.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    else:
        st.update(privacyStatus="public")
    return st


def envoyer(video, pub_yt, cfg, quand=None):
    """Envoie le Short ; quand = datetime de publication (programmé) ou None (public tout de suite).
    Renvoie (video_id, alerte) ; alerte non vide si YouTube a retiré la date ou gardé la vidéo privée (projet non audité)."""
    body = {"snippet": {"title": pub_yt["title"], "description": pub_yt["description"], "tags": pub_yt.get("tags", []),
                        "categoryId": cfg["categoryId"], "defaultLanguage": cfg["defaultLanguage"],
                        "defaultAudioLanguage": cfg["defaultAudioLanguage"]},
            "status": _statut(cfg, quand)}
    taille = os.path.getsize(video)
    _, h, _ = _requete("POST", f"{UPLOAD}?uploadType=resumable&part=snippet,status", json.dumps(body).encode(),
                       _auth({"Content-Type": "application/json; charset=UTF-8", "X-Upload-Content-Type": "video/mp4",
                              "X-Upload-Content-Length": str(taille)}))
    lieu = h.get("Location") or h.get("location")
    if not lieu:
        raise Erreur("YouTube n'a pas donné d'adresse d'envoi (Location)")
    with open(video, "rb") as f:   # un Short pèse quelques dizaines de Mo : un seul PUT
        _, _, r = _requete("PUT", lieu, f.read(), _auth({"Content-Type": "video/mp4", "Content-Length": str(taille)}),
                           timeout=900)
    st = r.get("status") or {}
    alerte = ""
    if quand and not st.get("publishAt"):
        alerte = "YouTube a retiré la date de publication (projet API non audité ?) : la vidéo reste privée"
    elif not quand and st.get("privacyStatus") != "public":
        alerte = f"YouTube a gardé la vidéo en « {st.get('privacyStatus')} » (projet API non audité ?)"
    return r["id"], alerte


def commenter(video_id, texte):
    body = {"snippet": {"videoId": video_id, "topLevelComment": {"snippet": {"textOriginal": texte}}}}
    _requete("POST", f"{API}/commentThreads?part=snippet", json.dumps(body).encode(),
             _auth({"Content-Type": "application/json"}))


def reprogrammer(video_id, cfg, quand):
    """Change la date de publication d'une vidéo programmée (status remplacé en entier : on renvoie tous ses champs)."""
    body = {"id": video_id, "status": _statut(cfg, quand)}
    _requete("PUT", f"{API}/videos?part=status", json.dumps(body).encode(), _auth({"Content-Type": "application/json"}))


def maj_description(video_id, texte):
    """Remplace la description d'une vidéo de la chaîne ; titre, catégorie, tags et langues sont renvoyés tels quels
    (videos.update remplace tout le snippet)."""
    _, _, r = _requete("GET", f"{API}/videos?part=snippet&id={urllib.parse.quote(video_id)}", headers=_auth())
    items = r.get("items") or []
    if not items:
        raise Erreur(f"vidéo {video_id} introuvable sur la chaîne")
    v = items[0]["snippet"]
    sn = {k: v[k] for k in ("title", "categoryId", "tags", "defaultLanguage", "defaultAudioLanguage") if k in v}
    sn["description"] = texte
    _requete("PUT", f"{API}/videos?part=snippet", json.dumps({"id": video_id, "snippet": sn}).encode(),
             _auth({"Content-Type": "application/json"}))


def trouver_par_titre(titre):
    """Identifiant d'une des 50 dernières vidéos de la chaîne dont le titre est exactement celui-ci, sinon None."""
    _, _, r = _requete("GET", f"{API}/channels?part=contentDetails&mine=true", headers=_auth())
    pl = r["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    _, _, r = _requete("GET", f"{API}/playlistItems?part=snippet&maxResults=50&playlistId={urllib.parse.quote(pl)}",
                       headers=_auth())
    for it in r.get("items") or []:
        if it["snippet"]["title"].strip() == titre.strip():
            return it["snippet"]["resourceId"]["videoId"]
    return None


if __name__ == "__main__":
    if "--test" not in sys.argv:
        sys.exit(__doc__)
    allume = os.path.exists(INTERRUPTEUR) or os.environ.get("YOUTUBE_API_AUDITE") == "1"
    j, fichier = _jeton_brut()
    print(f"Interrupteur (audit validé) : {'allumé' if allume else 'éteint'} ; jeton : "
          f"{'présent (' + (fichier or 'YOUTUBE_TOKEN_JSON') + ')' if j else 'absent'}")
    if j:
        try:
            cid, titre = chaine()
            print(f"Jeton valide : chaîne « {titre} » ({cid})")
        except Erreur as e:
            sys.exit(f"Jeton refusé : {e}")
    print("La tournée publie YouTube par " + ("notre API." if actif() else "Upload-Post (API pas encore allumée)."))
