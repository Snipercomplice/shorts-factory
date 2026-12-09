#!/usr/bin/env python3
"""Publication YouTube par Upload-Post (application déjà auditée par Google), à lancer sur le Mac.
  python3 tools/youtube_uploadpost.py --test                                   # vérifie la clé et la chaîne reliée ; ne publie rien
  python3 tools/youtube_uploadpost.py episodes/en_ep07_crash                   # programme au créneau publish_at
  python3 tools/youtube_uploadpost.py --maintenant episodes/en_ep06_ac_windows # tout de suite, hors créneau
  python3 tools/youtube_uploadpost.py --maintenant --video chemin.mp4 episodes/<id>   # autre fichier que exports/<id>/*YouTube*

Pourquoi : notre projet Google Cloud n'a pas passé l'audit « YouTube API Services », donc tools/youtube_upload.py
ne peut publier qu'en privé. Upload-Post passe par sa propre application auditée : la vidéo sort en public.
Formule gratuite : 10 envois par mois, sans carte (https://docs.upload-post.com/resources/pricing-and-limits).

Garde-fous :
  - n'envoie que si statut.json a dépassé "video_validee" (validation écrite de l'utilisateur) et a un publish_at ;
  - jamais deux fois le même épisode (youtube_url ou youtube_request dans statut.json) ;
  - contenu synthétique déclaré, « conçu pour les enfants » = non, catégorie Autos & Vehicles ;
  - la question du public (publication.json → commentaire) part en 1er commentaire (`youtube_first_comment`,
    posté par Upload-Post à la publication) ; l'épingler est impossible par API (ni YouTube ni Upload-Post) :
    on ne l'épingle plus (décision 31/10, h ne doit plus rien faire à la main ; la question est aussi en description).

Clé : Upload-Post > API Keys, à mettre dans ~/.config/shorts-factory/uploadpost_key.txt (ou UPLOADPOST_API_KEY),
jamais dans git ni dans le chat. Le profil Upload-Post utilisé est celui où la chaîne YouTube est connectée."""
import argparse, glob, json, os, sys, time, uuid
import urllib.error, urllib.request
import verrou  # tools/verrou.py : un seul publieur (Mac ou GitHub Actions) par épisode
import verrou_regles  # verrou des règles, moment « sortie » : un épisode V2 refusé ne part pas
import youtube_api  # notre API YouTube : prend le relais d'Upload-Post une fois l'audit Google validé (éteinte par défaut)
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYFILE = os.path.expanduser("~/.config/shorts-factory/uploadpost_key.txt")
API = "https://api.upload-post.com/api"
ETAPES_VALIDEES = ("video_validee", "programme", "publie")
RETARD_MAX_H = 6

def cle():
    k = os.environ.get("UPLOADPOST_API_KEY") or (open(KEYFILE).read().strip() if os.path.exists(KEYFILE) else "")
    if not k:
        sys.exit(f"Pas de clé : la mettre dans {KEYFILE}")
    return k

def appel(methode, chemin, body=None, ctype=None):
    h = {"Authorization": f"Apikey {cle()}"}
    if ctype:
        h["Content-Type"] = ctype
    req = urllib.request.Request(f"{API}/{chemin}", data=body, method=methode, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Upload-Post {methode} {chemin.split('?')[0]} : {e.code} {e.read().decode()[:500]}")

def multipart(champs, fichier):
    b = uuid.uuid4().hex
    parts = []
    for k, v in champs:
        parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    nom = os.path.basename(fichier)
    parts.append(f'--{b}\r\nContent-Disposition: form-data; name="video"; filename="{nom}"\r\n'
                 f'Content-Type: video/mp4\r\n\r\n'.encode() + open(fichier, "rb").read() + b"\r\n")
    parts.append(f"--{b}--\r\n".encode())
    return b"".join(parts), f"multipart/form-data; boundary={b}"

def profil_youtube():
    for p in appel("GET", "uploadposts/users").get("profiles", []):
        yt = (p.get("social_accounts") or {}).get("youtube")
        if yt:
            return p["username"], yt
    sys.exit("Aucun profil Upload-Post n'a de chaîne YouTube connectée (Manage Users > YouTube)")

def load(ep, f):
    return json.load(open(os.path.join(ep, f), encoding="utf-8"))

def save_statut(ep, s):
    json.dump(s, open(os.path.join(ep, "statut.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def commentaire_api(ep, s, pub, eid, deja_public=False):
    """Envoi par notre API et programmé : la question part en 1er commentaire une fois la vidéo publique
    (impossible avant, sur une vidéo privée). Une tournée de 15 à 30 min après le créneau s'en charge."""
    if not (s.get("youtube_api") and s.get("youtube_id") and pub.get("commentaire") and not s.get("youtube_commentaire")):
        return
    if not deja_public and datetime.fromisoformat(s["publish_at"].replace("Z", "+00:00")) > datetime.now(timezone.utc):
        return
    v = verrou.prendre(ep, s, "commentaire")   # le Mac et GitHub Actions ne le postent pas tous les deux
    if v:
        print(f"{eid} : 1er commentaire YouTube, rien posté, {v}.")
        return
    try:
        youtube_api.commenter(s["youtube_id"], pub["commentaire"])
    except youtube_api.Erreur as e:
        verrou.liberer(verrou.cle(ep), "commentaire")
        print(f"{eid} : 1er commentaire YouTube pas posté ({e}), réessai à la tournée suivante")
        return
    s["youtube_commentaire"] = pub["commentaire"]
    save_statut(ep, s)
    verrou.fait(ep, "commentaire", {"youtube_commentaire": pub["commentaire"]})
    print(f"{eid} : 1er commentaire YouTube posté")

def publier_api(ep, s, pub, eid, video, quand, programme):
    """Même travail qu'Upload-Post, par notre API (appelé après verrou.prendre)."""
    cfg = json.load(open(os.path.join(ROOT, "config", "publication.json"), encoding="utf-8"))["youtube"]
    maintenant = datetime.now(timezone.utc)
    print(f"{eid} : envoi de {os.path.basename(video)} vers YouTube (notre API)…", flush=True)
    try:
        vid, alerte = youtube_api.envoyer(video, pub["youtube"], cfg, quand if programme else None)
    except youtube_api.Erreur as e:
        verrou.liberer(verrou.cle(ep), "youtube")   # rien n'est parti : l'épisode reste à envoyer
        sys.exit(f"{eid} : {e}")
    etat = f"programmé {quand.isoformat(timespec='minutes')}" if programme else f"publié {maintenant.isoformat(timespec='minutes')}"
    s.setdefault("plateformes", {})["youtube"] = etat
    s.update(youtube_id=vid, youtube_url=f"https://youtube.com/shorts/{vid}", youtube_api=True)
    if alerte:
        s["youtube_alerte"] = alerte
    save_statut(ep, s)
    verrou.fait(ep, "youtube", {"youtube_id": vid, "youtube_url": s["youtube_url"], "youtube_api": True,
                                "plateformes": {"youtube": etat}})
    print(f"{eid} : YouTube {etat} → {s['youtube_url']}")
    if alerte:
        print(f"{eid} : ALERTE {alerte}. Passer la vidéo en public dans Studio et éteindre l'API (youtube_api.py).")
    if not programme and not alerte:   # publiée tout de suite : la question part sans attendre le créneau
        commentaire_api(ep, s, pub, eid, deja_public=True)

def publier(ep, rattrapage, video=None):
    s, pub = load(ep, "statut.json"), load(ep, "publication.json")
    eid = os.path.basename(os.path.abspath(ep))
    commentaire_api(ep, s, pub, eid)
    raison = ("déjà envoyé (youtube_url ou youtube_request dans statut.json)" if s.get("youtube_url") or s.get("youtube_request") else
              f"étape « {s['etape']} », vidéo pas encore validée" if s["etape"] not in ETAPES_VALIDEES else
              "pas de publish_at dans statut.json" if not s.get("publish_at") else None)
    if raison:
        print(f"{eid} : rien envoyé, {raison}.")
        return
    # verrou de sortie V2 (tools/verrou_regles.py) : trois feux verts datés, verdict du film par un fil séparé, reçu de
    # l'export, promesse de série, créneau, une sortie par jour. Un épisode programmé avant la V2 n'est pas concerné.
    refus = verrou_regles.refus_sortie(ep)
    verrou_regles.noter_refus(ep, refus)   # le motif s'écrit dans statut.json → verrou_sortie, et s'en va quand il est levé
    s.pop("verrou_sortie", None)
    if refus:
        s["verrou_sortie"] = {"etat": "refusé", "motifs": refus}
        print(f"{eid} : YouTube, rien envoyé, verrou de sortie :\n  - " + "\n  - ".join(refus), flush=True)
        return
    quand = datetime.fromisoformat(s["publish_at"].replace("Z", "+00:00"))
    maintenant = datetime.now(timezone.utc)
    if not rattrapage and maintenant - quand > timedelta(hours=RETARD_MAX_H):
        print(f"{eid} : créneau {s['publish_at']} raté depuis plus de {RETARD_MAX_H} h, non publié sur YouTube.")
        return
    video = video or next(iter(sorted(glob.glob(os.path.join(ROOT, "exports", eid, "*YouTube*.mp4")))), None)
    if not video or not os.path.exists(video):
        sys.exit(f"{eid} : pas d'export YouTube dans exports/{eid}/ (ou passer --video)")
    api = youtube_api.actif()
    user = None if api else profil_youtube()[0]
    programme = not rattrapage and quand - maintenant > timedelta(minutes=10)
    v = verrou.prendre(ep, s, "youtube")
    if v:
        print(f"{eid} : YouTube, rien envoyé, {v}.")
        return
    if api:
        return publier_api(ep, s, pub, eid, video, quand, programme)
    yt, rid = pub["youtube"], f"{eid}-{uuid.uuid4().hex[:8]}"
    champs = [("user", user), ("platform[]", "youtube"), ("title", yt["title"]), ("description", yt["description"]),
              ("privacyStatus", "public"), ("categoryId", "2"), ("containsSyntheticMedia", "true"),
              ("selfDeclaredMadeForKids", "false"), ("async_upload", "true"), ("request_id", rid)]
    champs += [("tags[]", t) for t in yt.get("tags", [])]
    if pub.get("commentaire"):
        champs.append(("youtube_first_comment", pub["commentaire"]))
    if programme:
        champs.append(("scheduled_date", quand.isoformat()))
    print(f"{eid} : envoi de {os.path.basename(video)} vers YouTube (profil {user})…", flush=True)
    r = appel("POST", "upload", *multipart(champs, video))
    s.update(youtube_request=r.get("request_id", rid))
    if r.get("job_id"):
        s.update(youtube_job=r["job_id"])
    save_statut(ep, s)  # noté avant d'attendre : un second lancement ne renverra pas la vidéo
    etat = f"programmé {quand.isoformat(timespec='minutes')}" if programme else f"envoyé {maintenant.isoformat(timespec='minutes')}"
    verrou.fait(ep, "youtube", {k: s[k] for k in ("youtube_request", "youtube_job") if k in s} | {"plateformes": {"youtube": etat}})
    if programme:
        s.setdefault("plateformes", {})["youtube"] = etat
        save_statut(ep, s)
        print(f"{eid} : programmé sur YouTube pour {s['publish_at']} (job {r.get('job_id')})")
        return
    for _ in range(90):  # traitement : souvent 1 à 3 min
        st = appel("GET", f"uploadposts/status?request_id={s['youtube_request']}")
        r_ = st.get("results") or {}
        if isinstance(r_, list):  # l'API renvoie une liste ; .get() sur une liste plantait après l'envoi
            res = next((x for x in r_ if x.get("platform") == "youtube"), {})
        else:
            res = r_.get("youtube") or {}
        if st.get("status") in ("completed", "failed") or res.get("status") in ("completed", "failed"):
            break
        time.sleep(10)
    url = res.get("url") or res.get("post_url")
    if not res.get("success", st.get("status") == "completed") or not url:
        sys.exit(f"{eid} : YouTube n'a pas confirmé la publication : {json.dumps(st)[:800]}")
    s.setdefault("plateformes", {})["youtube"] = f"publié {maintenant.isoformat(timespec='minutes')}"
    s.update(youtube_url=url)
    save_statut(ep, s)
    print(f"{eid} : short YouTube publié → {url}")

ap = argparse.ArgumentParser()
ap.add_argument("episodes", nargs="*")
ap.add_argument("--test", action="store_true", help="vérifier la clé et la chaîne reliée sans rien publier")
ap.add_argument("--maintenant", action="store_true", help="publier tout de suite les épisodes nommés, hors créneau")
ap.add_argument("--video", help="fichier vidéo à envoyer à la place de exports/<id>/*YouTube*.mp4")
a = ap.parse_args()
if a.test:
    me = appel("GET", "uploadposts/me")
    user, yt = profil_youtube()
    nom = yt.get("display_name", yt) if isinstance(yt, dict) else yt
    print(f"Clé valide ({me.get('email')}, formule {me.get('plan')}) ; profil « {user} » → chaîne YouTube « {nom} »")
    quota = {k: v for k, v in me.items() if any(m in k.lower() for m in ("limit", "usage", "used", "count", "quota", "remaining", "plan"))}
    print(f"Quota Upload-Post : {json.dumps(quota, ensure_ascii=False)}")
    sys.exit()
if not a.episodes:
    sys.exit("Nommer au moins un épisode : python3 tools/youtube_uploadpost.py episodes/<id>")
for ep in a.episodes:
    publier(ep.rstrip("/"), a.maintenant, a.video)
