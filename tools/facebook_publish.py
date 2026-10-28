#!/usr/bin/env python3
"""Programmation des Reels sur la Page Facebook par l'API officielle (Reels Publishing API), à lancer sur le Mac.
  python3 tools/facebook_publish.py --jeton        # crée le jeton de Page (saisie masquée), voir docs/instagram_api.md
  python3 tools/facebook_publish.py --test         # vérifie le jeton : nom de la Page ; ne publie rien
  python3 tools/facebook_publish.py                # programme les Reels validés à leur créneau
  python3 tools/facebook_publish.py episodes/en_ep04_braking
  python3 tools/facebook_publish.py --maintenant episodes/en_ep03_speed   # rattrapage : tout de suite, hors créneau
  python3 tools/facebook_publish.py --commenter episodes/en_ep06_ac_windows # poste la question sous un Reel déjà en ligne

Contrairement à Instagram, Facebook sait programmer (scheduled_publish_time, entre 10 min et 29 jours) et accepte
l'envoi direct du fichier : pas de tunnel, et le script peut tourner juste après « ok vidéo ».

Garde-fous :
  - ne programme que si statut.json a dépassé "video_validee" (validation écrite de l'utilisateur) et a un publish_at ;
  - créneau dans moins de 10 min : publication immédiate ; créneau passé depuis plus de RETARD_MAX_H heures : rien ;
  - étiquette IA (is_ai_generated) toujours envoyée ; la question du public est dans la description et postée en
    commentaire par la Page dès la publication immédiate (pages_manage_engagement, présente dans le jeton au 28/10) ;
    pour un Reel programmé, la poster après le créneau avec --commenter. L'épinglage reste à la main (pas d'API).

Accès : appli Meta en mode développement, cas d'usage « Gérer tout sur votre Page », l'utilisateur est admin de
l'appli et de la Page : pas d'App Review. --jeton échange un jeton utilisateur court (Explorateur de l'API Graph)
contre un jeton de Page sans expiration, gardé dans ~/.config/shorts-factory/facebook_token.json. L'ID et la clé
secrète de l'appli ne servent qu'à cet échange et ne sont pas enregistrés."""
import argparse, getpass, glob, json, os, sys, time
import urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONF = os.path.expanduser("~/.config/shorts-factory")
TOKEN = os.path.join(CONF, "facebook_token.json")
API = "https://graph.facebook.com/v24.0"
RUPLOAD = "https://rupload.facebook.com/video-upload/v24.0"
RETARD_MAX_H = 6
ETAPES_VALIDEES = ("video_validee", "programme", "publie")

def appel(methode, chemin, data=None, headers=None, **params):
    url = chemin if chemin.startswith("https://") else f"{API}/{chemin}"
    q = urllib.parse.urlencode(params)
    if methode == "GET" or data is not None:
        url, body = f"{url}?{q}", data
    else:
        body = q.encode()
    req = urllib.request.Request(url, data=body, method=methode, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        # Le message Meta ne contient pas le jeton ; l'URL si, d'où ce message sans l'URL.
        sys.exit(f"Facebook API {methode} {chemin.split('?')[0]} : {e.code} {e.read().decode()[:500]}")

def creer_jeton():
    print("Explorateur de l'API Graph : choisir l'appli, autorisations pages_show_list, pages_manage_posts,")
    print("pages_read_engagement (+ business_management), « Generate Access Token ». Rien ne s'affiche à la saisie.")
    app_id = input("ID de l'appli : ").strip()
    secret = getpass.getpass("Clé secrète de l'appli : ").strip()
    court = getpass.getpass("Jeton utilisateur de l'Explorateur : ").strip()
    long_ = appel("GET", "oauth/access_token", grant_type="fb_exchange_token", client_id=app_id,
                  client_secret=secret, fb_exchange_token=court)["access_token"]
    pages = appel("GET", "me/accounts", fields="id,name,access_token", access_token=long_)["data"]
    if not pages:
        sys.exit("Aucune Page trouvée : vérifier que tu es admin de la Page et que pages_show_list est accordée")
    page = next((p for p in pages if "under the hood" in p["name"].lower()), pages[0])
    os.makedirs(CONF, exist_ok=True)
    json.dump({"page_id": page["id"], "page_name": page["name"], "access_token": page["access_token"]}, open(TOKEN, "w"))
    os.chmod(TOKEN, 0o600)
    print(f"Jeton de la Page « {page['name']} » enregistré dans {TOKEN}")

def load(ep, f):
    return json.load(open(os.path.join(ep, f), encoding="utf-8"))

def save_statut(ep, s):
    json.dump(s, open(os.path.join(ep, "statut.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def programmer(t, ep, rattrapage=False):
    s, pub = load(ep, "statut.json"), load(ep, "publication.json")
    eid = os.path.basename(os.path.abspath(ep))
    raison = ("déjà envoyé (facebook_id dans statut.json)" if s.get("facebook_id") else
              f"étape « {s['etape']} », vidéo pas encore validée" if s["etape"] not in ETAPES_VALIDEES else
              "pas de publish_at dans statut.json" if not s.get("publish_at") else None)
    if raison:
        if rattrapage:
            print(f"{eid} : rien envoyé, {raison}.")
        return
    quand = datetime.fromisoformat(s["publish_at"].replace("Z", "+00:00"))
    maintenant = datetime.now(timezone.utc)
    if rattrapage:
        quand = maintenant
    elif maintenant - quand > timedelta(hours=RETARD_MAX_H):
        print(f"{eid} : créneau {s['publish_at']} raté depuis plus de {RETARD_MAX_H} h, non publié sur Facebook.")
        return
    video = glob.glob(os.path.join(ROOT, "exports", eid, "*Instagram*.mp4"))  # même export 9:16 30 i/s qu'Instagram
    if not video:
        sys.exit(f"{eid} : pas d'export Instagram dans exports/{eid}/")
    tok, page = t["access_token"], t["page_id"]
    print(f"{eid} : envoi de {os.path.basename(video[0])} sur la Page…", flush=True)
    v = appel("POST", f"{page}/video_reels", upload_phase="start", access_token=tok)
    data = open(video[0], "rb").read()
    appel("POST", f"{RUPLOAD}/{v['video_id']}", data=data, headers={
        "Authorization": f"OAuth {tok}", "offset": "0", "file_size": str(len(data)),
        "Content-Type": "application/octet-stream"})
    texte = pub.get("facebook", pub["instagram"])["caption"]
    fin = dict(upload_phase="finish", video_id=v["video_id"], description=texte, is_ai_generated="true",
               access_token=tok)
    if quand - maintenant > timedelta(minutes=10):
        fin.update(video_state="SCHEDULED", scheduled_publish_time=str(int(quand.timestamp())))
    else:
        fin.update(video_state="PUBLISHED")
    appel("POST", f"{page}/video_reels", **fin)
    for _ in range(60):  # traitement côté Facebook : souvent moins de 2 min
        st = appel("GET", v["video_id"], fields="status", access_token=tok)["status"]
        if st.get("video_status") in ("ready", "upload_complete") and st.get("processing_phase", {}).get("status") == "complete":
            break
        if st.get("video_status") in ("error", "expired", "upload_failed"):
            sys.exit(f"{eid} : Facebook a refusé la vidéo : {st}")
        time.sleep(10)
    etat = fin["video_state"].lower()
    # publié tout de suite (créneau proche ou passé) : on note l'heure réelle, pas le créneau prévu
    s.setdefault("plateformes", {})["facebook"] = (f"programmé {quand.isoformat(timespec='minutes')}" if etat == "scheduled"
                                                  else f"publié {maintenant.isoformat(timespec='minutes')}")
    s.update(facebook_id=v["video_id"])
    save_statut(ep, s)
    print(f"{eid} : Reel Facebook {'programmé pour ' + s['publish_at'] if etat == 'scheduled' else 'publié'}"
          f" → https://www.facebook.com/reel/{v['video_id']}")
    if etat != "scheduled":
        commenter(t, ep)

def commenter(t, ep):
    s, pub = load(ep, "statut.json"), load(ep, "publication.json")
    eid, q = os.path.basename(os.path.abspath(ep)), pub.get("commentaire")
    if not q or not s.get("facebook_id") or s.get("facebook_commentaire"):
        print(f"{eid} : pas de question à poster (absente, Reel pas encore envoyé, ou déjà postée).")
        return
    try:
        c = appel("POST", f"{s['facebook_id']}/comments", message=q, access_token=t["access_token"])
    except SystemExit as e:
        print(f"  question non postée sur Facebook ({e}) : la poster et l'épingler à la main : « {q} »")
        return
    s.update(facebook_commentaire=c.get("id", True))
    save_statut(ep, s)
    print(f"  question postée sous le Reel Facebook, à épingler à la main : « {q} »")

ap = argparse.ArgumentParser()
ap.add_argument("episodes", nargs="*")
ap.add_argument("--jeton", action="store_true", help="créer le jeton de Page (saisie masquée)")
ap.add_argument("--test", action="store_true", help="vérifier le jeton sans rien publier")
ap.add_argument("--maintenant", action="store_true", help="publier tout de suite les épisodes nommés, hors créneau")
ap.add_argument("--commenter", action="store_true", help="poster la question sous les Reels déjà en ligne des épisodes nommés")
a = ap.parse_args()
if a.jeton:
    creer_jeton()
    a.test = True
if not os.path.exists(TOKEN):
    sys.exit("Pas de jeton : lancer d'abord  python3 tools/facebook_publish.py --jeton")
t = json.load(open(TOKEN))
if a.test:
    p = appel("GET", t["page_id"], fields="name,link", access_token=t["access_token"])
    print(f"Page « {p['name']} » ({p.get('link')}) : jeton valide")
    sys.exit()
if a.commenter:
    for ep in a.episodes:
        commenter(t, ep)
    sys.exit()
eps = a.episodes or sorted(os.path.dirname(f) for f in glob.glob(os.path.join(ROOT, "episodes", "*", "statut.json")))
for ep in eps:
    programmer(t, ep, a.maintenant and bool(a.episodes))
