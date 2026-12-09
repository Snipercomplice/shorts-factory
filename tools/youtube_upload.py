#!/usr/bin/env python3
"""Envoi programmé sur YouTube par l'API officielle (OAuth), à lancer sur le Mac.
  python3 tools/youtube_upload.py episodes/en_ep04_braking             # envoie en privé, publication à publish_at
  python3 tools/youtube_upload.py --commenter                           # poste la question sous les shorts déjà en ligne
  python3 tools/youtube_upload.py --tout                                # les deux, pour tous les épisodes prêts
  python3 tools/youtube_upload.py --lire-commentaires                   # copie les commentaires des shorts publiés
                                                                        # dans production/commentaires/ (lecture seule)
  python3 tools/youtube_upload.py --connexion                           # 1re connexion OAuth seule (audit) : ouvre le
                                                                        # navigateur, garde le jeton, affiche la chaîne
  python3 tools/youtube_upload.py --demo video.mp4                      # vidéo de démonstration de l'audit : envoi en
                                                                        # PRIVÉ sans date de publication, puis lien Studio

Garde-fous :
  - n'envoie que si statut.json est à "video_validee" (validation écrite de l'utilisateur) et a un publish_at ;
  - la vidéo part en privé avec une date de publication : rien n'est public avant le créneau, et l'utilisateur
    peut l'annuler dans Studio jusque-là ;
  - contenu synthétique déclaré, « conçu pour les enfants » = non, catégorie Autos & Vehicles (config/publication.json).

Limites connues (à vérifier au premier envoi) :
  - Un projet Google Cloud non audité ne publie qu'en privé : les vidéos envoyées par l'API restent verrouillées en
    privé tant que le projet n'a pas passé l'audit « YouTube API Services » (formulaire gratuit, quelques semaines).
  - L'API ne sait pas épingler un commentaire : l'épinglage reste à la main dans Studio (10 s par short).
  - Quota : depuis le 01/06/2026, videos.insert a son propre compteur (100 envois/jour par défaut) ; le reste
    (commentaire 50 unités) puise dans les 10 000 unités/jour.

Installation : pip install google-api-python-client google-auth-oauthlib
Identifiants : client OAuth « Application de bureau » téléchargé dans ~/.config/shorts-factory/client_secret.json
(ou YT_CLIENT_SECRET=...). Le jeton est gardé dans ~/.config/shorts-factory/youtube_token.json, jamais dans git."""
import argparse, glob, json, os, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONF = os.path.expanduser("~/.config/shorts-factory")
SECRET = os.environ.get("YT_CLIENT_SECRET", os.path.join(CONF, "client_secret.json"))
TOKEN = os.path.join(CONF, "youtube_token.json")
SCOPES = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube.force-ssl"]
cfg = json.load(open(os.path.join(ROOT, "config", "publication.json"), encoding="utf-8"))["youtube"]

def service():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build
    creds = Credentials.from_authorized_user_file(TOKEN, SCOPES) if os.path.exists(TOKEN) else None
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
    if not creds or not creds.valid:
        # Ouvre le navigateur une seule fois : se connecter avec le compte de la chaîne (underthehood1.cars@gmail.com).
        creds = InstalledAppFlow.from_client_secrets_file(SECRET, SCOPES).run_local_server(port=0)
    os.makedirs(CONF, exist_ok=True)
    open(TOKEN, "w").write(creds.to_json())
    os.chmod(TOKEN, 0o600)
    return build("youtube", "v3", credentials=creds)

def chaine(yt):
    r = yt.channels().list(part="snippet", mine=True).execute()["items"][0]
    print(f"Connecté à la chaîne « {r['snippet']['title']} » ({r['id']}). Jeton gardé dans {TOKEN}.")
    return r

def demo(yt, video):
    """Envoi de démonstration pour l'audit : privé, sans publishAt, rien de public. Supprimer ensuite dans Studio."""
    chaine(yt)
    from googleapiclient.http import MediaFileUpload
    body = {"snippet": {"title": "Under the Hood Uploader - API demo (private)",
                        "description": "Private test upload made for the YouTube API Services audit.",
                        "categoryId": cfg["categoryId"]},
            "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": cfg["selfDeclaredMadeForKids"],
                       "containsSyntheticMedia": cfg["containsSyntheticMedia"]}}
    req = yt.videos().insert(part="snippet,status", body=body,
                             media_body=MediaFileUpload(video, chunksize=8 << 20, resumable=True))
    resp = None
    while resp is None:
        st, resp = req.next_chunk()
        if st:
            print(f"  upload {int(st.progress() * 100)} %")
    print(f"Uploaded (private): https://studio.youtube.com/video/{resp['id']}/edit")

def load(ep, f):
    return json.load(open(os.path.join(ep, f), encoding="utf-8"))

def save_statut(ep, s):
    json.dump(s, open(os.path.join(ep, "statut.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def envoyer(yt, ep):
    from googleapiclient.http import MediaFileUpload
    s, pub = load(ep, "statut.json"), load(ep, "publication.json")["youtube"]
    if s["etape"] != "video_validee" or not s.get("publish_at"):
        sys.exit(f"{ep} : étape {s['etape']}, publish_at {s.get('publish_at')} : pas d'envoi sans vidéo validée et créneau")
    import verrou_regles   # verrou des règles, moment « sortie » : un épisode V2 refusé ne part pas
    refus = verrou_regles.refus_sortie(ep)
    if refus:
        sys.exit(f"{ep} : rien envoyé, verrou de sortie :\n  - " + "\n  - ".join(refus))
    when = datetime.fromisoformat(s["publish_at"].replace("Z", "+00:00"))
    if when <= datetime.now(timezone.utc):
        sys.exit(f"{ep} : créneau {s['publish_at']} déjà passé, relancer tools/planning.py --assigner après l'avoir vidé")
    eid = os.path.basename(os.path.abspath(ep))
    video = glob.glob(os.path.join(ROOT, "exports", eid, "*YouTube*.mp4"))
    if not video:
        sys.exit(f"{ep} : pas d'export YouTube dans exports/{eid}/")
    body = {
        "snippet": {"title": pub["title"], "description": pub["description"], "tags": pub.get("tags", []),
                    "categoryId": cfg["categoryId"], "defaultLanguage": cfg["defaultLanguage"],
                    "defaultAudioLanguage": cfg["defaultAudioLanguage"]},
        "status": {"privacyStatus": cfg["privacy_avant_publication"], "publishAt": s["publish_at"],
                   "selfDeclaredMadeForKids": cfg["selfDeclaredMadeForKids"],
                   "containsSyntheticMedia": cfg["containsSyntheticMedia"]},
    }
    req = yt.videos().insert(part="snippet,status", body=body,
                             media_body=MediaFileUpload(video[0], chunksize=8 << 20, resumable=True))
    resp = None
    while resp is None:
        st, resp = req.next_chunk()
        if st:
            print(f"  {eid} : {int(st.progress() * 100)} %")
    s.update(etape="programme", youtube_id=resp["id"])
    save_statut(ep, s)
    print(f"{eid} : programmé pour {s['publish_at']} → https://youtube.com/shorts/{resp['id']}")
    if resp.get("status", {}).get("privacyStatus") == "private" and resp["status"].get("publishAt") is None:
        print("  ATTENTION : YouTube a retiré la date de publication (projet API non audité ?). Programmer à la main dans Studio.")

def commenter(yt, ep):
    s = load(ep, "statut.json")
    if s["etape"] != "programme" or not s.get("youtube_id") or s.get("commentaire"):
        return
    if datetime.fromisoformat(s["publish_at"].replace("Z", "+00:00")) > datetime.now(timezone.utc):
        return
    q = load(ep, "publication.json")["commentaire"]
    yt.commentThreads().insert(part="snippet", body={"snippet": {"videoId": s["youtube_id"],
                               "topLevelComment": {"snippet": {"textOriginal": q}}}}).execute()
    s.update(etape="publie", commentaire=q)
    save_statut(ep, s)
    print(f"{os.path.basename(ep)} : question postée, à épingler dans Studio : « {q} »")

def lire_commentaires(yt, ep):
    """Lecture seule : aucune réponse n'est postée. Le skill commentaires-short prépare les réponses à relire."""
    s = load(ep, "statut.json")
    if s["etape"] != "publie" or not s.get("youtube_id"):
        return
    out, page = [], None
    while True:
        r = yt.commentThreads().list(part="snippet", videoId=s["youtube_id"], maxResults=100, textFormat="plainText",
                                     order="time", pageToken=page).execute()
        for it in r.get("items", []):
            c = it["snippet"]["topLevelComment"]["snippet"]
            out.append({"id": it["id"], "auteur": c.get("authorDisplayName"), "texte": c.get("textDisplay"),
                        "likes": c.get("likeCount", 0), "date": c.get("publishedAt"),
                        "reponses": it["snippet"].get("totalReplyCount", 0)})
        page = r.get("nextPageToken")
        if not page:
            break
    dossier = os.path.join(ROOT, "production", "commentaires")
    os.makedirs(dossier, exist_ok=True)
    f = os.path.join(dossier, f"{os.path.basename(ep)}_{datetime.now(timezone.utc):%Y-%m-%d}.json")
    json.dump({"episode": os.path.basename(ep), "youtube_id": s["youtube_id"], "publish_at": s.get("publish_at"),
               "commentaires": out}, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{os.path.basename(ep)} : {len(out)} commentaires -> {os.path.relpath(f, ROOT)}")
    # Règles YouTube API (et politique de confidentialité du site) : copie locale gardée 30 jours au plus.
    import time
    for vieux in glob.glob(os.path.join(dossier, "*.json")):
        if time.time() - os.path.getmtime(vieux) > 30 * 86400:
            os.remove(vieux)

ap = argparse.ArgumentParser()
ap.add_argument("episodes", nargs="*")
ap.add_argument("--commenter", action="store_true")
ap.add_argument("--tout", action="store_true")
ap.add_argument("--lire-commentaires", action="store_true")
ap.add_argument("--connexion", action="store_true")
ap.add_argument("--demo", metavar="VIDEO")
a = ap.parse_args()
yt = service()
if a.connexion or a.demo:
    demo(yt, a.demo) if a.demo else chaine(yt)
    sys.exit(0)
eps = a.episodes or sorted(os.path.dirname(f) for f in glob.glob(os.path.join(ROOT, "episodes", "*", "statut.json")))
for ep in eps:
    s = load(ep, "statut.json")
    if (a.tout or a.episodes) and not (a.commenter or a.lire_commentaires) and s["etape"] == "video_validee":
        envoyer(yt, ep)
    if a.commenter or a.tout:
        commenter(yt, ep)
    if a.lire_commentaires:
        lire_commentaires(yt, ep)
