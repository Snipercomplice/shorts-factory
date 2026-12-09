#!/usr/bin/env python3
"""Publication des Reels sur Instagram par l'API officielle (Instagram API with Instagram Login), à lancer sur le Mac.
  python3 tools/instagram_publish.py --jeton        # enregistre le jeton généré dans le tableau de bord Meta (saisie masquée)
  python3 tools/instagram_publish.py --test         # vérifie le jeton : compte, quota de publication ; ne publie rien
  python3 tools/instagram_publish.py                # publie les Reels dont le créneau est passé (au plus RETARD_MAX_H)
  python3 tools/instagram_publish.py episodes/en_ep04_braking   # idem, pour cet épisode seulement
  python3 tools/instagram_publish.py --maintenant episodes/en_ep03_speed   # rattrapage : tout de suite, hors créneau
  python3 tools/instagram_publish.py --attendre-min 20   # tournée GitHub : un créneau proche est attendu dans ce passage

Garde-fous :
  - ne publie que si statut.json a dépassé "video_validee" (validation écrite de l'utilisateur) et que publish_at est passé
    ou tombe dans moins de AVANCE_MIN minutes, le même seuil que Facebook, qui publie alors tout de suite : un Reel
    validé « maintenant » part sur les deux plateformes dans le même passage (15/11 : IG 18-22 min en retard) ;
    --attendre-min N : un créneau un peu plus lointain est attendu dans ce passage, statut relu sur main avant l'envoi
    (GitHub ne lance qu'une petite partie des crons) ;
  - vidéo refusée ou pas prête : un second essai dans le même passage, puis verrou libéré (rien n'a été publié) ;
    l'API Instagram ne sait pas programmer, c'est ce script lancé à l'heure (launchd, voir docs/instagram_api.md) qui publie ;
  - un créneau raté de plus de RETARD_MAX_H heures n'est pas rattrapé en silence : le script le signale et s'arrête ;
  - étiquette IA (is_ai_generated) toujours envoyée, et la question du public postée en commentaire.
    L'API Instagram ne sait pas épingler (IG Comment : seul `hide` est modifiable, vérifié 31/10) : on n'épingle
    plus ; la question est aussi la dernière ligne de la légende.

Pourquoi un tunnel : l'API va chercher la vidéo à une URL publique (pas d'envoi direct de fichier avec Instagram Login).
Le script sert le seul fichier *_Instagram.mp4 en local et l'expose quelques minutes par un tunnel Cloudflare gratuit
(cloudflared, sans compte : brew install cloudflared), puis coupe tout.

Accès : appli Meta en accès standard, compte @underthehoodcars ajouté comme testeur Instagram : pas d'App Review
pour ses propres comptes. Le jeton dure 60 jours ; le script le renouvelle tout seul s'il a plus de 7 jours.
Il est gardé dans ~/.config/shorts-factory/instagram_token.json, jamais dans git ni dans le chat. Aucune dépendance
hors bibliothèque standard."""
import argparse, getpass, glob, json, os, re, shutil, subprocess, sys, tempfile, threading, time
import urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import verrou  # tools/verrou.py : un seul publieur (Mac ou GitHub Actions) par épisode
import verrou_regles  # verrou des règles, moment « sortie » : un épisode V2 refusé ne part pas

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONF = os.path.expanduser("~/.config/shorts-factory")
TOKEN = os.path.join(CONF, "instagram_token.json")
API = "https://graph.instagram.com/v24.0"
RETARD_MAX_H = 6
AVANCE_MIN = 10   # même seuil que facebook_publish.py : créneau à moins de 10 min = échu
ETAPES_VALIDEES = ("video_validee", "programme", "publie")

def appel(methode, chemin, **params):
    url = chemin if chemin.startswith("https://") else f"{API}/{chemin}"
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url + ("?" + data.decode() if methode == "GET" else ""),
                                 data=None if methode == "GET" else data, method=methode)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        # Le message d'erreur Meta ne contient pas le jeton ; l'URL si, d'où ce message sans l'URL.
        sys.exit(f"Instagram API {methode} {chemin.split('?')[0]} : {e.code} {e.read().decode()[:500]}")

def jeton():
    if not os.path.exists(TOKEN):
        sys.exit("Pas de jeton : lancer d'abord  python3 tools/instagram_publish.py --jeton")
    t = json.load(open(TOKEN))
    age = datetime.now(timezone.utc) - datetime.fromisoformat(t["renouvele"])
    if os.environ.get("INSTAGRAM_SANS_RENOUVELLEMENT"):
        # GitHub Actions : le jeton vient d'un secret recopié du Mac, on ne peut pas y réécrire un jeton renouvelé.
        # Il expire 60 jours après « renouvele » : publier_cloud.sh prévient h (A_FAIRE_H.md) 10 jours avant.
        return t["access_token"]
    if age > timedelta(days=7):
        r = appel("GET", "https://graph.instagram.com/refresh_access_token",
                  grant_type="ig_refresh_token", access_token=t["access_token"])
        ecrire_jeton(r["access_token"])
        return r["access_token"]
    return t["access_token"]

def ecrire_jeton(valeur):
    os.makedirs(CONF, exist_ok=True)
    json.dump({"access_token": valeur, "renouvele": datetime.now(timezone.utc).isoformat()}, open(TOKEN, "w"))
    os.chmod(TOKEN, 0o600)

def load(ep, f):
    return json.load(open(os.path.join(ep, f), encoding="utf-8"))

def save_statut(ep, s):
    json.dump(s, open(os.path.join(ep, "statut.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

class Tunnel:
    """Sert la vidéo (et sa couverture s'il y en a une) en local et l'expose par un tunnel Cloudflare éphémère."""
    def __init__(self, fichier, couverture=None):
        if not shutil.which("cloudflared"):
            sys.exit("cloudflared manquant : brew install cloudflared")
        self.dir = tempfile.mkdtemp()
        self.nom = "reel.mp4"
        os.symlink(os.path.abspath(fichier), os.path.join(self.dir, self.nom))
        if couverture:   # tools/couverture.mjs → episodes/<id>/images/couverture.jpg, envoyée en cover_url
            os.symlink(os.path.abspath(couverture), os.path.join(self.dir, "cover.jpg"))
        self.http = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=self.dir))
        threading.Thread(target=self.http.serve_forever, daemon=True).start()
        port = self.http.server_address[1]
        self.proc = subprocess.Popen(["cloudflared", "tunnel", "--no-autoupdate", "--url", f"http://127.0.0.1:{port}"],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
        self.base, self.connecte = None, threading.Event()
        # Lit la sortie de cloudflared en continu (sinon le tuyau plein bloquerait le tunnel) : adresse, puis connexion.
        threading.Thread(target=self._lire, daemon=True).start()
        fin = time.time() + 60
        while time.time() < fin and not (self.base and self.connecte.is_set()):
            time.sleep(0.5)
        if not self.base:
            self.fermer()
            sys.exit("Le tunnel Cloudflare n'a pas donné d'adresse en 60 s")
        self.url = f"{self.base}/{self.nom}"
        self.url_couverture = f"{self.base}/cover.jpg" if couverture else None
        # Vérification hors du DNS du Mac : interroger le nom trop tôt y met en cache un « nom inconnu »
        # pendant plusieurs minutes (cause de l'échec du 23/10), alors que les serveurs de Meta le voient bien.
        hote = self.base.split("//")[1]
        for _ in range(45):
            if self._repond(hote):
                return
            time.sleep(2)
        print(f"  le tunnel ne répond pas encore à la vérification ({self.url}) : on tente quand même")

    def _lire(self):
        for ligne in self.proc.stderr:
            m = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", ligne)
            if m and not self.base:
                self.base = m.group(0)
            if re.search(r"[Rr]egistered tunnel connection|Connection [0-9a-f-]+ registered", ligne):
                self.connecte.set()

    def _repond(self, hote):
        try:
            req = urllib.request.Request(f"https://cloudflare-dns.com/dns-query?name={hote}&type=A",
                                         headers={"accept": "application/dns-json"})
            ips = [r["data"] for r in json.load(urllib.request.urlopen(req, timeout=10)).get("Answer", [])
                   if r.get("type") == 1]
            if not ips:
                return False
            r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-I", "--max-time", "10",
                                "--resolve", f"{hote}:443:{ips[0]}", self.url], capture_output=True, text=True)
            return r.stdout.strip() == "200"
        except Exception:
            return False

    def fermer(self):
        self.proc.terminate()
        self.http.shutdown()
        shutil.rmtree(self.dir, ignore_errors=True)

def echeance(publish_at, now, attendre_min=0):
    """("publier", 0) | ("attendre", secondes) | ("pas_encore", 0) | ("rate", 0) pour un créneau publish_at (ISO, Z)."""
    avance = datetime.fromisoformat(publish_at.replace("Z", "+00:00")) - now
    if avance <= timedelta(minutes=AVANCE_MIN):
        return ("rate", 0) if -avance > timedelta(hours=RETARD_MAX_H) else ("publier", 0)
    if avance <= timedelta(minutes=AVANCE_MIN + attendre_min):
        return "attendre", (avance - timedelta(minutes=AVANCE_MIN)).total_seconds()
    return "pas_encore", 0

def statut_main(ep):
    """statut.json tel qu'il est sur origin/main maintenant ; None si git est injoignable (on garde la copie locale)."""
    rel = os.path.relpath(os.path.join(os.path.abspath(ep), "statut.json"), ROOT)
    try:
        subprocess.run(["git", "-C", ROOT, "fetch", "-q", "origin", "main"], check=True, timeout=60)
        r = subprocess.run(["git", "-C", ROOT, "show", f"origin/main:{rel}"], check=True, capture_output=True, text=True)
        return json.loads(r.stdout)
    except Exception:
        return None

def conteneur(tok, uid, eid, video, caption, couverture=None):
    """Envoie la vidéo (tunnel) et attend qu'Instagram l'ait traitée ; renvoie le conteneur prêt à publier.
    couverture : image JPEG 1080×1920 (tools/couverture.mjs) envoyée en cover_url ; sans elle, Instagram prend la 1re image."""
    t = Tunnel(video, couverture)
    try:
        extra = {"cover_url": t.url_couverture} if t.url_couverture else {}
        c = appel("POST", f"{uid}/media", media_type="REELS", video_url=t.url, caption=caption,
                  share_to_feed="true", is_ai_generated="true", access_token=tok, **extra)
        for _ in range(60):  # traitement de la vidéo par Instagram : souvent 30 s à 2 min
            st = appel("GET", c["id"], fields="status_code,status", access_token=tok)
            if st["status_code"] == "FINISHED":
                return c
            if st["status_code"] in ("ERROR", "EXPIRED"):
                sys.exit(f"{eid} : Instagram a refusé la vidéo : {st.get('status')}")
            time.sleep(10)
        sys.exit(f"{eid} : vidéo toujours en traitement après 10 min, rien publié")
    finally:
        t.fermer()

def couverture(ep):
    """episodes/<id>/images/couverture.jpg si elle existe (tools/couverture.mjs), sinon None."""
    f = os.path.join(ep, "images", "couverture.jpg")
    return f if os.path.exists(f) else None

def publier(tok, uid, ep, maintenant=False, attendre_min=0):
    s = load(ep, "statut.json")
    eid = os.path.basename(os.path.abspath(ep))
    if not os.path.exists(os.path.join(ep, "publication.json")):   # épisode arrêté avant l'étape 8 (ép. 27, 28 le 3/11) :
        return                                                     # ne doit pas faire tomber toute la tournée
    pub = load(ep, "publication.json")
    # « abandonné… » dans plateformes.instagram : h a renoncé à cette plateforme pour l'épisode (ex. créneau raté)
    abandon = (s.get("plateformes") or {}).get("instagram", "").startswith("abandonné")
    if s.get("instagram_id") or abandon or s["etape"] not in ETAPES_VALIDEES or not s.get("publish_at"):
        return
    # verrou de sortie V2 (tools/verrou_regles.py) : trois feux verts datés, verdict du film par un fil séparé, reçu de
    # l'export, promesse de série, créneau, une sortie par jour. Un épisode programmé avant la V2 n'est pas concerné.
    refus = verrou_regles.refus_sortie(ep)
    verrou_regles.noter_refus(ep, refus)   # le motif s'écrit dans statut.json → verrou_sortie, et s'en va quand il est levé
    s.pop("verrou_sortie", None)
    if refus:
        s["verrou_sortie"] = {"etat": "refusé", "motifs": refus}
        print(f"{eid} : Instagram, rien envoyé, verrou de sortie :\n  - " + "\n  - ".join(refus), flush=True)
        return
    if not maintenant:
        d, pause = echeance(s["publish_at"], datetime.now(timezone.utc), attendre_min)
        if d == "pas_encore":
            return
        if d == "rate":
            print(f"{eid} : créneau {s['publish_at']} raté de plus de {RETARD_MAX_H} h, non publié. Réassigner un créneau puis relancer.")
            return
        if d == "attendre":
            print(f"{eid} : créneau {s['publish_at']}, attente de {int(pause)} s dans ce passage", flush=True)
            time.sleep(pause)
            frais = statut_main(ep)   # h a pu dire « attends » ou déplacer le créneau pendant l'attente
            if frais is not None and (frais.get("instagram_id") or frais.get("etape") not in ETAPES_VALIDEES
                                      or frais.get("publish_at") != s["publish_at"]):
                print(f"{eid} : statut.json changé sur main pendant l'attente, rien publié ici")
                return
    video = glob.glob(os.path.join(ROOT, "exports", eid, "*Instagram*.mp4"))
    if not video:
        sys.exit(f"{eid} : pas d'export Instagram dans exports/{eid}/")
    v = verrou.prendre(ep, s, "instagram")
    if v:
        print(f"{eid} : Instagram, rien publié, {v}.")
        return
    for essai in (1, 2):   # avant media_publish rien n'est visible : un second essai ne fait pas de doublon
        try:
            c = conteneur(tok, uid, eid, video[0], pub["instagram"]["caption"], couverture(ep))
            break
        except SystemExit as e:
            if essai == 2:
                verrou.liberer(verrou.cle(ep), "instagram")   # rien publié : le passage suivant peut réessayer
                raise
            print(f"{eid} : essai Instagram 1 raté ({e}), nouvel essai dans 30 s", flush=True)
            time.sleep(30)
    m = appel("POST", f"{uid}/media_publish", creation_id=c["id"], access_token=tok)
    etat = f"publié {datetime.now(timezone.utc).isoformat(timespec='minutes')}"
    verrou.fait(ep, "instagram", {"instagram_id": m["id"], "plateformes": {"instagram": etat}})
    lien = appel("GET", m["id"], fields="permalink", access_token=tok).get("permalink")
    s.setdefault("plateformes", {})["instagram"] = etat
    s.update(instagram_id=m["id"])
    save_statut(ep, s)
    print(f"{eid} : Reel publié → {lien}")
    q = pub.get("commentaire")
    if q:
        try:
            appel("POST", f"{m['id']}/comments", message=q, access_token=tok)
            print(f"  question postée en commentaire : « {q} »")
        except SystemExit as e:
            print(f"  question non postée ({e}) ; elle reste dans la légende : « {q} »")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("episodes", nargs="*")
    ap.add_argument("--jeton", action="store_true", help="enregistrer le jeton (saisie masquée)")
    ap.add_argument("--test", action="store_true", help="vérifier le jeton sans rien publier")
    ap.add_argument("--maintenant", action="store_true",
                    help="publier tout de suite les épisodes nommés, sans attendre ni vérifier le créneau (rattrapage)")
    ap.add_argument("--attendre-min", type=int, default=0,
                    help="attendre dans ce passage un créneau situé jusqu'à AVANCE_MIN + N minutes (tournée GitHub)")
    a = ap.parse_args()
    if a.jeton:
        ecrire_jeton(getpass.getpass("Coller le jeton Instagram (rien ne s'affiche) puis Entrée : ").strip())
        print(f"Jeton enregistré dans {TOKEN}")
        a.test = True
    tok = jeton()
    me = appel("GET", "me", fields="user_id,username,account_type", access_token=tok)
    if a.test:
        lim = appel("GET", "me/content_publishing_limit", fields="quota_usage,config", access_token=tok)
        print(f"Compte @{me['username']} ({me.get('account_type')}), publications API sur 24 h : {lim['data'][0]}")
        sys.exit()
    eps = a.episodes or sorted(os.path.dirname(f) for f in glob.glob(os.path.join(ROOT, "episodes", "*", "statut.json")))
    for ep in eps:
        publier(tok, me["user_id"], ep, a.maintenant and bool(a.episodes), a.attendre_min)
