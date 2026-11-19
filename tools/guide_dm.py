#!/usr/bin/env python3
"""Mini-guide « comment GUIDE » : envoyer le guide gratuit en message privé Instagram aux abonnés qui commentent GUIDE.

Usage :
  python3 tools/guide_dm.py verifier          # lecture seule : compte, Reels < 7 j, commentaires GUIDE, accès messagerie
  python3 tools/guide_dm.py diagnostic        # lecture seule : ce que l'API voit (commentaires et réponses « guide »,
                                              # conversations des 48 h, décision que prendrait « tourner ») ; n'envoie rien
  python3 tools/guide_dm.py liste             # liste locale des commentaires GUIDE à traiter (envoi à la main) ; rien n'est envoyé
  python3 tools/guide_dm.py tourner           # envoie (relance privée, contrôle d'abonnement, guide) ; refuse si config/guide.json > actif = false
  python3 tools/guide_dm.py tourner --rapide  # même chose, médias de moins de 7 jours seulement (agent Mac toutes les 60 s,
                                              # tools/com.underthehood.guide.plist ; le passage complet reste horaire)
  python3 tools/guide_dm.py essai COMMENT_ID  # une seule relance privée sur un commentaire précis (test de h) ; refuse si actif = false
  GUIDE_ETAT=/chemin/etat.json python3 tools/guide_dm.py tourner   # état ailleurs (GitHub Actions : restauré par actions/cache)

Parcours (API officielle « Instagram API with Instagram Login », graph.instagram.com, aucun service tiers) :
  1. commentaire contenant le mot GUIDE sur un de nos médias de moins de 7 jours → une « private reply » (un seul message
     permis par commentaire, dans les 7 jours) qui demande de s'abonner puis de répondre GO, et, si elle passe, une réponse
     publique sous le commentaire (« Hi @x! Check your DMs », texte tiré de reponses_commentaire, h 19/11/2026).
     Le like du commentaire est impossible : l'API ne propose que répondre, masquer, supprimer (doc Meta relue le 19/11) ;
  2. la personne répond : c'est son consentement (sans lui, l'API de profil refuse) et la fenêtre de 24 h s'ouvre ;
  3. GET /{IGSID}?fields=is_user_follow_business → abonné : le guide (texte, puis le PDF lui-même en pièce jointe « file »,
     bouton vers la page du manuel si la pièce jointe est refusée) ; sinon : « abonne-toi puis
     réponds GO » (au plus 2 fois par personne). Un message direct « guide » sans commentaire suit la même voie.
  Pas de webhook (il exige l'accès avancé, donc un examen de l'app, et un serveur public) : on relit les commentaires et les
  conversations à chaque passage ; délai de réponse = jusqu'à un passage.
  Où ça tourne (17/11/2026) : GitHub Actions, dans le workflow « Stats des Reels » (chaque push sur main, chaque tournée de
  publication, cron horaire), sans le Mac ; la tournée launchd du Mac en secours (toutes les 15 min s'il est allumé).
  Deux machines, deux états : l'étape 2 relit donc la conversation elle-même (dernier mot déjà le nôtre = rien à faire ;
  guide déjà envoyé, relance reçue, rappels comptés d'après nos messages) et l'étape 1 compte sur la règle Meta d'un seul
  message privé par commentaire (un second essai est refusé et noté).

Permissions du jeton : instagram_business_basic, instagram_business_manage_comments, instagram_business_manage_messages.
Limites Meta (page « Messenger Platform rate limits », relue le 16/11/2026) : 750 private replies par heure, 2 appels/s à
l'API des conversations, 300 envois texte/s. Le script s'arrête à 200 relances par passage.

Jeton : ~/.config/shorts-factory/instagram_token.json (celui de tools/instagram_publish.py), jamais dans git.
État (identifiants de commentaires et IGSID, aucun nom d'utilisateur) : ~/.config/shorts-factory/guide_etat.json, hors git,
effacé après 90 jours (promesse de site/privacy.html).
Textes, mot-clé, lien du guide et interrupteur : config/guide.json. Rien ne part tant que h n'a pas mis "actif": true.
"""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

API = "https://graph.instagram.com/v24.0"
CONF = os.path.expanduser("~/.config/shorts-factory")
TOKEN = os.path.join(CONF, "instagram_token.json")
ETAT = os.environ.get("GUIDE_ETAT") or os.path.join(CONF, "guide_etat.json")
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGLAGES = os.path.join(RACINE, "config", "guide.json")
MAX_RELANCES = 200
RAPIDE = "--rapide" in sys.argv     # passage léger toutes les 60 s (h 19/11 : « le message doit arriver directement après »)
VERROU = ETAT + ".verrou"           # deux passages du Mac (agent 60 s + tournée horaire) ne tournent jamais en même temps
MAX_RAPPELS = 2


def maintenant():
    return datetime.now(timezone.utc)


def date_ig(s):
    return datetime.strptime(s.replace("Z", "+0000"), "%Y-%m-%dT%H:%M:%S%z")


def jeton():
    if os.environ.get("INSTAGRAM_TOKEN_JSON"):
        return json.loads(os.environ["INSTAGRAM_TOKEN_JSON"])["access_token"]
    return json.load(open(TOKEN))["access_token"]


class ErreurAPI(Exception):
    def __init__(self, code, message):
        super().__init__(f"{code} {message}")
        self.code, self.message = code, message


def appel(methode, chemin, corps=None, **params):
    url = chemin if chemin.startswith("http") else f"{API}/{chemin.lstrip('/')}"
    if params:
        url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
    donnees = json.dumps(corps).encode() if corps is not None else None
    req = urllib.request.Request(url, data=donnees, method=methode,
                                 headers={"Authorization": f"Bearer {jeton()}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            err = json.load(e).get("error", {})
        except Exception:
            err = {}
        raise ErreurAPI(err.get("code", e.code), err.get("message", str(e)))


def pages(chemin, **params):
    r = appel("GET", chemin, **params)
    while True:
        yield from r.get("data", [])
        suite = r.get("paging", {}).get("next")
        if not suite:
            return
        r = appel("GET", suite)


def reglages(compte=None):
    """Textes de config/guide.json ; {compte} = identifiant Instagram renvoyé par l'API (le guide ne doit pas citer un autre compte)."""
    r = json.load(open(REGLAGES, encoding="utf-8"))
    if compte:
        r = {k: v.replace("{compte}", compte) if isinstance(v, str) else v for k, v in r.items()}
    return r


def lire_etat():
    try:
        return json.load(open(ETAT))
    except FileNotFoundError:
        return {"commentaires": {}, "personnes": {}}


def purger(e, jours=90):
    """Politique de confidentialité du site : les traces d'envoi sont effacées après 90 jours."""
    limite = (maintenant() - timedelta(days=jours)).isoformat()
    e["commentaires"] = {k: v for k, v in e["commentaires"].items() if v.get("relance", "") >= limite}
    e["personnes"] = {k: v for k, v in e["personnes"].items() if max(v.get("depuis", ""), v.get("envoye", "")) >= limite}
    return e


def ecrire_etat(e):
    os.makedirs(os.path.dirname(ETAT), exist_ok=True)
    tmp = ETAT + ".tmp"
    json.dump(e, open(tmp, "w"), indent=1)
    os.replace(tmp, ETAT)


def demande_guide(texte, mot):
    return bool(re.search(rf"(?<![a-z]){re.escape(mot.lower())}(?![a-z])", (texte or "").lower()))


def commentaires_guide(moi, mot):
    """Commentaires GUIDE sur nos médias de moins de 7 jours (la private reply n'est plus permise au-delà)."""
    limite = maintenant() - timedelta(days=7)
    for m in pages("me/media", fields="id,timestamp,comments_count", limit=25):
        if date_ig(m["timestamp"]) < limite - timedelta(days=0 if RAPIDE else 60):
            break                                   # médias anciens : leurs commentaires récents sont rares, on s'arrête
        if not m.get("comments_count"):
            continue
        for c in pages(f"{m['id']}/comments", fields="id,text,timestamp,username,from", limit=50):
            if date_ig(c["timestamp"]) < limite or not demande_guide(c.get("text"), mot):
                continue
            if (c.get("from") or {}).get("id") in (moi["user_id"], moi.get("id")) or c.get("username") == moi["username"]:
                continue
            yield m, c


def moi():
    return appel("GET", "me", fields="id,user_id,username")


def envoyer_texte(igsid, texte):
    return appel("POST", "me/messages", {"recipient": {"id": igsid}, "message": {"text": texte}})


def envoyer_bouton(igsid, r):
    return appel("POST", "me/messages", {"recipient": {"id": igsid}, "message": {"attachment": {
        "type": "template", "payload": {"template_type": "button", "text": r["texte_guide"],
                                        "buttons": [{"type": "web_url", "url": r["url_guide"], "title": r["bouton"]}]}}}})


def envoyer_guide(igsid, r):
    """Le texte du guide, puis le PDF directement dans la conversation (pièce jointe « file » : pdf, 25 Mo max, URL
    publique). Si Meta refuse la pièce jointe, repli sur l'ancien bouton vers la page du manuel."""
    if not r.get("url_pdf"):
        return envoyer_bouton(igsid, r)
    envoyer_texte(igsid, r["texte_guide"])
    try:
        return appel("POST", "me/messages", {"recipient": {"id": igsid}, "message": {"attachment": {
            "type": "file", "payload": {"url": r["url_pdf"]}}}})
    except ErreurAPI as err:
        print(f"  PDF refusé ({err}) : envoi du lien à la place")
        return envoyer_texte(igsid, f"{r['bouton']}: {r['url_guide']}")


def repondre_commentaire(c, r):
    """Réponse publique sous le commentaire, après une relance privée réussie. Texte tourné parmi reponses_commentaire
    pour ne pas poster cent fois la même phrase (Instagram masque les réponses identiques répétées)."""
    textes = r.get("reponses_commentaire") or []
    if not textes:
        return None
    t = textes[sum(map(ord, c["id"])) % len(textes)].replace("{user}", c.get("username") or "")
    t = t.replace("@ ", "").replace("  ", " ")
    return appel("POST", f"{c['id']}/replies", {"message": t})


def relance_privee(comment_id, r):
    return appel("POST", "me/messages", {"recipient": {"comment_id": comment_id}, "message": {"text": r["texte_relance"]}})


def verifier():
    r = reglages()
    print("Lecture seule : rien n'est envoyé.")
    try:
        m = moi()
        print(f"  compte : @{m['username']} — OK (instagram_business_basic)")
    except ErreurAPI as e:
        print(f"  compte : ÉCHEC {e}"); return 1
    try:
        par_media = {}
        for med, _ in commentaires_guide(m, r["mot"]):
            par_media[med["id"]] = par_media.get(med["id"], 0) + 1
        print(f"  commentaires « {r['mot']} » de moins de 7 jours : {sum(par_media.values())} sur {len(par_media)} média(s) — OK (manage_comments)")
        for mid, n in par_media.items():       # à retirer du total des commentaires au bilan A9 (critère « commentaires × 3 »)
            print(f"    média {mid} : {n}")
    except ErreurAPI as e:
        print(f"  commentaires : ÉCHEC {e}")
    try:
        conv = appel("GET", "me/conversations", platform="instagram", fields="updated_time", limit=5)
        print(f"  conversations : {len(conv.get('data', []))} lue(s) — OK (instagram_business_manage_messages présent)")
    except ErreurAPI as e:
        print(f"  conversations : ÉCHEC {e} — permission instagram_business_manage_messages absente ou app non autorisée")
    print(f"  interrupteur config/guide.json > actif : {r['actif']} ; lien du guide : {r.get('url_guide') or '(aucun)'}")
    return 0


def court(i):
    """Empreinte courte d'un identifiant (comparer sans l'afficher)."""
    import hashlib
    return hashlib.sha256(str(i).encode()).hexdigest()[:8] if i else "-"


def diagnostic():
    """Lecture seule, sans nom d'utilisateur : pourquoi un commentaire ou un GO n'a rien déclenché."""
    m = moi(); r = reglages(m["username"]); e = lire_etat(); ids_moi = (m["user_id"], m.get("id"))
    print(f"Diagnostic (lecture seule) · compte @{m['username']} · mot {r['mot']} · état local : "
          f"{len(e['commentaires'])} commentaire(s), {len(e['personnes'])} personne(s)")
    limite = maintenant() - timedelta(days=7)
    for i, med in enumerate(pages("me/media", fields="id,timestamp,comments_count,media_product_type,caption", limit=25)):
        if i >= 8:
            break
        print(f"\nmédia {med['id']} {med['timestamp'][:16]}Z {med.get('media_product_type')} "
              f"commentaires={med.get('comments_count')} « {(med.get('caption') or '')[:40]!s} »")
        try:
            coms = list(pages(f"{med['id']}/comments", fields="id,text,timestamp,from,hidden,replies{id,text,timestamp,from}", limit=50))
        except ErreurAPI as err:
            print(f"  (champs replies/hidden refusés : {err} ; lecture simple)")
            coms = list(pages(f"{med['id']}/comments", fields="id,text,timestamp,from", limit=50))
        print(f"  commentaires lus par l'API : {len(coms)}")
        for c in coms:
            for x, niveau in [(c, "commentaire")] + [(y, "  réponse") for y in (c.get("replies") or {}).get("data", [])]:
                t = x.get("text") or ""
                if "guide" not in t.lower():
                    continue
                age = "< 7 j" if date_ig(x["timestamp"]) >= limite else "> 7 j"
                nous = (x.get("from") or {}).get("id") in ids_moi
                print(f"  {niveau} {x['id']} de {court((x.get('from') or {}).get('id'))} {x['timestamp'][:16]}Z {age} « {t[:30]} » regex={demande_guide(t, r['mot'])} "
                      f"masqué={c.get('hidden')} de_nous={nous} vu_par_tourner={niveau == 'commentaire'} "
                      f"état={e['commentaires'].get(x['id'], '-')}")
    print("\nconversations des 48 dernières heures :")
    for conv in pages("me/conversations", platform="instagram", fields="id,updated_time", limit=25):
        if date_ig(conv["updated_time"]) < maintenant() - timedelta(hours=48):
            break
        msgs = derniers_messages(conv["id"])
        if not msgs:
            print(f"  {conv['updated_time'][:16]}Z : aucun message lisible"); continue
        etape, rap = lu_dans_conversation(msgs, ids_moi, r)
        dernier = msgs[0]; de_nous = (dernier.get("from") or {}).get("id") in ids_moi
        print(f"  {conv['updated_time'][:16]}Z · {len(msgs)} message(s) · étape lue {etape} · rappels {rap} · dernier mot "
              f"{'nous' if de_nous else 'eux'} « {(dernier.get('message') or '')[:25]} »")
        for x in msgs[:4]:
            qui = "nous" if (x.get("from") or {}).get("id") in ids_moi else f"eux {court((x.get('from') or {}).get('id'))}"
            print(f"      {x.get('created_time', '')[:16]} {qui} « {(x.get('message') or '(pièce jointe)')[:40]} »")
        if not de_nous:
            igsid = dernier["from"]["id"]
            try:
                ab = appel("GET", igsid, fields="is_user_follow_business").get("is_user_follow_business")
                print(f"      abonné : {ab} → tourner enverrait {'le guide' if ab else 'le rappel « abonne-toi »'}"
                      f"{'' if etape or demande_guide(dernier.get('message'), r['mot']) or igsid in e['personnes'] else ' (NON : conversation jugée sans rapport)'}")
            except ErreurAPI as err:
                print(f"      contrôle d'abonnement refusé : {err}")
    return 0


def liste():
    m = moi(); r = reglages(m["username"]); e = lire_etat()
    lignes = []
    for med, c in commentaires_guide(m, r["mot"]):
        if c["id"] in e["commentaires"]:
            continue
        reste = date_ig(c["timestamp"]) + timedelta(days=7) - maintenant()
        lignes.append(f"@{c.get('username', '?')}\t{c['timestamp'][:16]}Z\treste {reste.days} j {reste.seconds // 3600} h\tcommentaire {c['id']}")
    print(f"{len(lignes)} commentaire(s) « {r['mot']} » à traiter (liste locale, à ne pas committer) :")
    print("\n".join(lignes) or "  aucun")
    print("\nÀ la main, dans l'appli : répondre au commentaire → « Envoyer un message » (ou ouvrir le profil → Message),"
          " coller texte_relance de config/guide.json.")


def derniers_messages(conv_id):
    r = appel("GET", conv_id, fields="messages.limit(10){id,from,to,message,created_time}")
    msgs = r.get("messages", {}).get("data", [])
    return sorted(msgs, key=lambda x: x.get("created_time", ""), reverse=True)   # le plus récent d'abord


def est_reponse(t, r):
    """Notre message est-il le guide ou un rappel « abonne-toi » (et non la relance sous le commentaire) ?"""
    t = (t or "").strip()
    return t[:40] in (r["texte_guide"].strip()[:40], r["texte_pas_abonne"].strip()[:40]) or r["url_guide"] in t


def lu_dans_conversation(msgs, ids_moi, r):
    """Où en est la personne d'après nos propres messages de la conversation (indépendant de l'état local, que le Mac et
    GitHub Actions ne partagent pas) : (étape, rappels). Étape : "envoye", "attente" ou None (aucun message du guide)."""
    def debut(t):
        return (t or "").strip()[:40]
    nos = [x.get("message") or "" for x in msgs if (x.get("from") or {}).get("id") in ids_moi]
    if any(debut(t) == debut(r["texte_guide"]) or r["url_guide"] in t or (r.get("url_pdf") and r["url_pdf"] in t) for t in nos):
        return "envoye", 0
    rappels = sum(debut(t) == debut(r["texte_pas_abonne"]) for t in nos)
    if rappels or any(debut(t) == debut(r["texte_relance"]) for t in nos):
        return "attente", rappels
    return None, 0


def deja_servis(ids_moi, r):
    """IGSID des personnes dont une conversation des 7 derniers jours contient déjà notre relance ou le guide. Le Mac et
    GitHub Actions n'ont pas le même état local : sans ce contrôle, chacun relançait le même commentaire (essai de h,
    19/11 : relance reçue deux fois, et le doublon masquait le GO)."""
    vus = set()
    for conv in pages("me/conversations", platform="instagram", fields="id,updated_time", limit=25):
        if date_ig(conv["updated_time"]) < maintenant() - timedelta(days=7):
            break
        msgs = derniers_messages(conv["id"])
        if lu_dans_conversation(msgs, ids_moi, r)[0] is None:
            continue
        for x in msgs:                               # la personne, qu'elle ait répondu (from) ou non (to)
            for q in [x.get("from") or {}] + (x.get("to") or {}).get("data", []):
                if q.get("id") and q["id"] not in ids_moi:
                    vus.add(q["id"])
        time.sleep(0.2)
    return vus


def verrou():
    """Verrou par répertoire (atomique, sans dépendance) ; un verrou de plus de 10 min est jugé abandonné."""
    try:
        os.mkdir(VERROU); return True
    except FileExistsError:
        if time.time() - os.path.getmtime(VERROU) > 600:
            os.rmdir(VERROU); os.mkdir(VERROU); return True
        return False


def tourner():
    os.makedirs(os.path.dirname(VERROU), exist_ok=True)
    if not verrou():
        print("Un autre passage du mini-guide tourne déjà : rien à faire."); return 0
    try:
        return _tourner()
    finally:
        os.rmdir(VERROU)


def _tourner():
    r = reglages()
    if not r.get("actif") or not r.get("url_guide"):
        print("Arrêt : config/guide.json > actif = false ou url_guide vide (h n'a pas lancé l'envoi)."); return 2
    m = moi(); r = reglages(m["username"]); e = purger(lire_etat()); relances = 0
    ids_moi = (m["user_id"], m.get("id"))
    deja = None                                      # personnes qui ont déjà notre relance ou le guide (lu à la demande)
    # 1. relance privée sous chaque nouveau commentaire GUIDE
    for med, c in commentaires_guide(m, r["mot"]):
        if c["id"] in e["commentaires"] or relances >= MAX_RELANCES:
            continue
        auteur = (c.get("from") or {}).get("id")
        if deja is None:
            deja = deja_servis(ids_moi, r)
        if auteur and auteur in deja:
            # Relance déjà partie (autre machine, ou un autre commentaire GUIDE de la même personne) : l'identifiant du
            # commentaire est celui de la messagerie (vérifié le 19/11), on n'en renvoie pas une seconde.
            e["commentaires"][c["id"]] = {"igsid": auteur, "relance": maintenant().isoformat(), "deja": True}
            ecrire_etat(e)
            continue
        try:
            rep = relance_privee(c["id"], r)
            igsid = rep.get("recipient_id")
            e["commentaires"][c["id"]] = {"igsid": igsid, "relance": maintenant().isoformat()}
            deja.update(x for x in (igsid, auteur) if x)
            if igsid:
                e["personnes"].setdefault(igsid, {"etape": "attente", "rappels": 0, "depuis": maintenant().isoformat()})
            relances += 1
            try:
                if repondre_commentaire(c, r):
                    e["commentaires"][c["id"]]["repondu"] = maintenant().isoformat()
            except ErreurAPI as err:
                print(f"  réponse publique refusée ({err})")
        except ErreurAPI as err:
            e["commentaires"][c["id"]] = {"erreur": str(err)[:200], "relance": maintenant().isoformat()}
            print(f"  relance refusée ({err})")
        ecrire_etat(e)
        time.sleep(1)
    # 2. réponses dans les conversations des dernières 24 h : contrôle d'abonnement puis guide
    envoyes = rappels = 0
    for conv in pages("me/conversations", platform="instagram", fields="id,updated_time", limit=25):
        if date_ig(conv["updated_time"]) < maintenant() - timedelta(hours=24):
            break
        msgs = derniers_messages(conv["id"])
        eux = [x for x in msgs if (x.get("from") or {}).get("id") not in ids_moi + (None,)]
        if not eux:
            continue
        dernier = eux[0]; igsid = dernier["from"]["id"]
        # Le dernier mot peut être une relance (doublon d'une autre machine) arrivée après leur GO : on ne regarde que nos
        # réponses (guide ou rappel) postérieures à leur dernier message (essai réel de h, 19/11 : GO masqué par un doublon).
        if any(est_reponse(x.get("message"), r) for x in msgs
               if (x.get("from") or {}).get("id") in ids_moi and x.get("created_time", "") > dernier.get("created_time", "")):
            continue
        etape_lue, rappels_lus = lu_dans_conversation(msgs, ids_moi, r)
        p = e["personnes"].get(igsid)
        if p is None:
            if etape_lue is None and not demande_guide(dernier.get("message"), r["mot"]):
                continue                             # conversation sans rapport avec le guide : on n'y touche pas
            p = e["personnes"][igsid] = {"etape": "attente", "rappels": 0, "depuis": maintenant().isoformat()}
        if etape_lue == "envoye":
            p["etape"] = "envoye"                    # guide déjà parti (par l'autre machine)
        p["rappels"] = max(p.get("rappels", 0), rappels_lus)
        if p["etape"] == "envoye" or p.get("dernier_vu") == dernier["id"]:
            ecrire_etat(e)
            continue
        p["dernier_vu"] = dernier["id"]
        try:
            abonne = appel("GET", igsid, fields="is_user_follow_business").get("is_user_follow_business")
            if abonne:
                envoyer_guide(igsid, r); p["etape"] = "envoye"; p["envoye"] = maintenant().isoformat(); envoyes += 1
            elif p["rappels"] < MAX_RAPPELS:
                envoyer_texte(igsid, r["texte_pas_abonne"]); p["rappels"] += 1; rappels += 1
        except ErreurAPI as err:
            print(f"  conversation : {err}")
        ecrire_etat(e)
        time.sleep(0.6)
    if not RAPIDE or relances or envoyes or rappels:
        print(f"Passage : {relances} relance(s) privée(s), {envoyes} guide(s) envoyé(s), {rappels} rappel(s) « abonne-toi ».")
    return 0


def essai(comment_id):
    r = reglages()
    if not r.get("actif"):
        print("Arrêt : config/guide.json > actif = false."); return 2
    r = reglages(moi()["username"])
    rep = relance_privee(comment_id, r)
    e = lire_etat(); igsid = rep.get("recipient_id")
    e["commentaires"][comment_id] = {"igsid": igsid, "relance": maintenant().isoformat(), "essai": True}
    if igsid:
        e["personnes"].setdefault(igsid, {"etape": "attente", "rappels": 0, "depuis": maintenant().isoformat()})
    ecrire_etat(e)
    print("Relance privée envoyée. Réponds GO depuis le compte de test, puis lance « tourner ».")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("verifier", "diagnostic", "liste", "tourner", "essai"):
        print(__doc__); sys.exit(1)
    try:
        sys.exit({"verifier": verifier, "diagnostic": diagnostic, "liste": liste, "tourner": tourner}[a[0]]() if a[0] != "essai" else essai(a[1]))
    except ErreurAPI as err:
        print(f"Erreur API : {err}"); sys.exit(1)
