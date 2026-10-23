#!/usr/bin/env python3
"""Envoi des shorts en BROUILLON dans la boîte de réception TikTok (Content Posting API, « upload to inbox »).
  python3 tools/tiktok_upload.py --connexion      # une fois : relie le compte TikTok (saisie masquée)
  python3 tools/tiktok_upload.py --test           # vérifie le jeton : nom du compte ; n'envoie rien
  python3 tools/tiktok_upload.py                  # envoie les brouillons dont le créneau est passé (au plus RETARD_MAX_H)
  python3 tools/tiktok_upload.py --maintenant episodes/en_ep03_speed   # tout de suite, hors créneau
  python3 tools/tiktok_upload.py --statut episodes/en_ep03_speed        # état du brouillon déjà envoyé, côté TikTok

Pourquoi un brouillon : TikTok refuse d'auditer un outil qui publie sur ses propres comptes, et sans audit la
publication directe reste privée. Le brouillon arrive en notification dans l'appli : l'utilisateur colle la légende
(affichée ici et dans publication.json), active « Contenu généré par IA » et publie. L'API ne transmet pas de légende
pour un brouillon.

Accès : appli sur developers.tiktok.com avec Login Kit + Content Posting API, autorisations user.info.basic et
video.upload, compte de la chaîne ajouté comme utilisateur cible (sandbox) ou appli approuvée. Retour de connexion :
la page tiktok.html du mini-site (audit/site/), qui affiche le code à coller ici.
Jetons dans ~/.config/shorts-factory/tiktok_token.json (jeton d'accès 24 h, renouvelé seul ; renouvellement 365 j),
jamais dans git ni dans le chat. Bibliothèque standard seulement."""
import argparse, getpass, glob, json, os, secrets, sys, time, webbrowser
import urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONF = os.path.expanduser("~/.config/shorts-factory")
TOKEN = os.path.join(CONF, "tiktok_token.json")
API = "https://open.tiktokapis.com/v2"
REDIRECT = os.environ.get("TIKTOK_REDIRECT", "https://snipercomplice.github.io/underthehood-site/tiktok.html")
SCOPES = "user.info.basic,video.upload"
RETARD_MAX_H = 6
ETAPES_VALIDEES = ("video_validee", "programme", "publie")
CHUNK = 10 << 20

def requete(methode, url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, method=methode, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            corps = r.read()
            return json.loads(corps) if corps else {}
    except urllib.error.HTTPError as e:
        sys.exit(f"TikTok API {methode} {url.split('?')[0]} : {e.code} {e.read().decode()[:500]}")

def jeton_oauth(**params):
    r = requete("POST", f"{API}/oauth/token/", urllib.parse.urlencode(params).encode(),
                {"Content-Type": "application/x-www-form-urlencoded"})
    if "access_token" not in r:
        sys.exit(f"TikTok a refusé le jeton : {r.get('error')} {r.get('error_description')}")
    return r

def ecrire(t):
    os.makedirs(CONF, exist_ok=True)
    json.dump(t, open(TOKEN, "w"))
    os.chmod(TOKEN, 0o600)

def connexion():
    cle = input("Client key de l'appli TikTok : ").strip()
    secret = getpass.getpass("Client secret (rien ne s'affiche) : ").strip()
    etat = secrets.token_urlsafe(16)
    url = "https://www.tiktok.com/v2/auth/authorize/?" + urllib.parse.urlencode(
        {"client_key": cle, "scope": SCOPES, "response_type": "code", "redirect_uri": REDIRECT, "state": etat})
    print("Le navigateur s'ouvre : se connecter avec le compte TikTok de la chaîne et accepter.")
    webbrowser.open(url)
    code = getpass.getpass("Code affiché par la page de retour (rien ne s'affiche) : ").strip()
    r = jeton_oauth(client_key=cle, client_secret=secret, code=code, grant_type="authorization_code",
                    redirect_uri=REDIRECT)
    ecrire({"client_key": cle, "client_secret": secret, "access_token": r["access_token"],
            "refresh_token": r["refresh_token"], "open_id": r.get("open_id"),
            "expire": time.time() + r.get("expires_in", 86400)})

def jeton():
    if not os.path.exists(TOKEN):
        sys.exit("Pas de jeton : lancer d'abord  python3 tools/tiktok_upload.py --connexion")
    t = json.load(open(TOKEN))
    if time.time() > t["expire"] - 600:
        r = jeton_oauth(client_key=t["client_key"], client_secret=t["client_secret"],
                        grant_type="refresh_token", refresh_token=t["refresh_token"])
        t.update(access_token=r["access_token"], refresh_token=r.get("refresh_token", t["refresh_token"]),
                 expire=time.time() + r.get("expires_in", 86400))
        ecrire(t)
    return t["access_token"]

def load(ep, f):
    return json.load(open(os.path.join(ep, f), encoding="utf-8"))

def save_statut(ep, s):
    json.dump(s, open(os.path.join(ep, "statut.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def envoyer(tok, ep, maintenant=False):
    s, pub = load(ep, "statut.json"), load(ep, "publication.json")
    eid = os.path.basename(os.path.abspath(ep))
    # Raison affichée seulement pour un épisode nommé : la tournée launchd resterait sinon très bavarde.
    raison = ("déjà envoyé (tiktok_id dans statut.json)" if s.get("tiktok_id") else
              f"étape « {s['etape']} », vidéo pas encore validée" if s["etape"] not in ETAPES_VALIDEES else
              "pas de publish_at dans statut.json" if not s.get("publish_at") else None)
    if raison:
        if maintenant:
            print(f"{eid} : rien envoyé, {raison}.")
        return
    retard = datetime.now(timezone.utc) - datetime.fromisoformat(s["publish_at"].replace("Z", "+00:00"))
    if retard < timedelta(0) and not maintenant:
        return
    if retard > timedelta(hours=RETARD_MAX_H) and not maintenant:
        print(f"{eid} : créneau {s['publish_at']} raté de {retard}, brouillon TikTok non envoyé.")
        return
    # L'export TikTok et l'export Instagram sont le même fichier 9:16 30 i/s : l'un remplace l'autre.
    video = (glob.glob(os.path.join(ROOT, "exports", eid, "*TikTok*.mp4"))
             or glob.glob(os.path.join(ROOT, "exports", eid, "*Instagram*.mp4")))
    if not video:
        sys.exit(f"{eid} : pas d'export TikTok ni Instagram dans exports/{eid}/")
    taille = os.path.getsize(video[0])
    # Un seul morceau sous 64 Mo ; au-delà, morceaux de 10 Mo, le dernier absorbant le reste (règle TikTok).
    morceau, nb = (taille, 1) if taille <= 64 << 20 else (CHUNK, taille // CHUNK)
    auth = {"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8"}
    init = requete("POST", f"{API}/post/publish/inbox/video/init/", json.dumps({"source_info": {
        "source": "FILE_UPLOAD", "video_size": taille, "chunk_size": morceau, "total_chunk_count": nb}}).encode(), auth)
    if init.get("error", {}).get("code", "ok") != "ok":
        sys.exit(f"{eid} : TikTok refuse l'envoi : {init['error']}")
    d = init["data"]
    print(f"{eid} : envoi de {os.path.basename(video[0])} ({taille >> 20} Mo)…", flush=True)
    with open(video[0], "rb") as f:
        for i in range(nb):
            debut = i * morceau
            fin = taille - 1 if i == nb - 1 else debut + morceau - 1
            f.seek(debut)
            requete("PUT", d["upload_url"], f.read(fin - debut + 1),
                    {"Content-Range": f"bytes {debut}-{fin}/{taille}", "Content-Type": "video/mp4"})
    for _ in range(60):
        st = requete("POST", f"{API}/post/publish/status/fetch/", json.dumps({"publish_id": d["publish_id"]}).encode(),
                     auth).get("data", {})
        if st.get("status") in ("SEND_TO_USER_INBOX", "PUBLISH_COMPLETE"):
            break
        print(f"  traitement TikTok : {st.get('status')}", flush=True)
        if st.get("status") == "FAILED":
            sys.exit(f"{eid} : TikTok a refusé la vidéo : {st.get('fail_reason')}")
        time.sleep(10)
    else:
        sys.exit(f"{eid} : TikTok traite encore la vidéo après 10 min (publish_id {d['publish_id']}), rien noté")
    s.setdefault("plateformes", {})["tiktok"] = f"brouillon envoyé {datetime.now(timezone.utc).isoformat(timespec='minutes')}"
    s.update(tiktok_id=d["publish_id"])
    save_statut(ep, s)
    legende = pub.get("tiktok", {}).get("caption") or pub["instagram"]["caption"]
    print(f"{eid} : brouillon dans la boîte TikTok. Dans l'appli : notification > coller la légende > "
          f"« Contenu généré par IA » > Publier.\n  Légende : {legende}")

ap = argparse.ArgumentParser()
ap.add_argument("episodes", nargs="*")
ap.add_argument("--connexion", action="store_true", help="relier le compte TikTok (une fois)")
ap.add_argument("--test", action="store_true", help="vérifier le jeton sans rien envoyer")
ap.add_argument("--statut", action="store_true", help="afficher l'état côté TikTok des brouillons envoyés")
ap.add_argument("--maintenant", action="store_true", help="envoyer tout de suite les épisodes nommés, hors créneau")
a = ap.parse_args()
if a.connexion:
    connexion()
    a.test = True
tok = jeton()
if a.test:
    u = requete("GET", f"{API}/user/info/?fields=open_id,display_name",
                headers={"Authorization": f"Bearer {tok}"}).get("data", {}).get("user", {})
    print(f"Compte TikTok « {u.get('display_name')} » : jeton valide")
    sys.exit()
eps = a.episodes or sorted(os.path.dirname(f) for f in glob.glob(os.path.join(ROOT, "episodes", "*", "statut.json")))
if a.statut:
    for ep in eps:
        pid = load(ep, "statut.json").get("tiktok_id")
        if pid:
            st = requete("POST", f"{API}/post/publish/status/fetch/", json.dumps({"publish_id": pid}).encode(),
                         {"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8"})
            print(f"{os.path.basename(os.path.abspath(ep))} : {json.dumps(st, ensure_ascii=False)}")
    sys.exit()
for ep in eps:
    envoyer(tok, ep, a.maintenant and bool(a.episodes))
