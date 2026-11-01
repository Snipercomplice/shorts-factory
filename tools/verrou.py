#!/usr/bin/env python3
"""Verrou de publication partagé entre la tournée du Mac et GitHub Actions : une plateforme, un épisode, un seul publieur.
  python3 tools/verrou.py etat en_ep18_worntires            # état des verrous youtube / facebook / instagram de l'épisode
  python3 tools/verrou.py liberer en_ep18_worntires facebook  # supprime un verrou (reprogrammer.py le fait seul)
  Module : import verrou ; verrou.prendre(ep, s, "instagram") avant d'envoyer ; verrou.fait(ep, "instagram", {...}) après.

Pourquoi : le Mac et GitHub Actions publient tous les deux (le premier qui passe gagne), et statut.json sur main n'est à
jour qu'après leur push : sans verrou, deux tournées rapprochées enverraient la même vidéo deux fois.

Le verrou est une branche refs/heads/verrou/<id>/<plateforme> qui pointe sur un commit vide dont le message est du JSON :
  {"etat": "en_cours", "qui": "github", "depuis": "…"}            posé AVANT tout appel à l'API ;
  {"etat": "fait", "qui": "mac", "cles": {"instagram_id": …}}       posé APRÈS, avec ce qui va dans statut.json.
Créer la branche est atomique chez GitHub : si l'autre publieur l'a créée une seconde avant, notre push est refusé
(historiques sans lien = pas d'avance rapide), et on ne publie pas.
  - « fait » : on recopie ses clés dans statut.json (si l'autre n'a pas encore poussé) et on ne publie pas ;
  - « en_cours » depuis moins de EXPIRE_MIN minutes : l'autre est en train d'envoyer, on ne publie pas ;
  - « en_cours » plus vieux : l'autre a planté avant d'envoyer, on reprend le verrou (--force-with-lease, atomique).
Sans dépôt git ni remote « origin », ou VERROU=0 : pas de verrou (tests, rattrapage manuel).
Les verrous d'un épisode publié partout sont supprimés par la tournée (Mac ou GitHub), comme les branches tmp/."""
import json, os, subprocess, sys, uuid
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPIRE_MIN = 40
PLATEFORMES = ("youtube", "facebook", "instagram")

def qui():
    return os.environ.get("PUBLIEUR") or ("github" if os.environ.get("GITHUB_ACTIONS") else "mac")

def git(*args, check=True):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if check and r.returncode:
        raise RuntimeError(f"git {' '.join(args[:2])} : {r.stderr.strip()[:300]}")
    return r

def actif():
    return os.environ.get("VERROU", "1") != "0" and git("remote", "get-url", "origin", check=False).returncode == 0

def cle(ep):
    """Nom du verrou d'un épisode : <id>, ou <id>-v<n> si statut.json porte version_publication ≥ 2 (épisode retiré puis
    refait : les verrous « fait » de la 1re version, que le cloud ne peut pas supprimer, ne bloquent pas la nouvelle)."""
    eid = os.path.basename(os.path.abspath(ep))
    try:
        n = json.load(open(os.path.join(ep, "statut.json"), encoding="utf-8")).get("version_publication") or 1
    except (OSError, ValueError):
        n = 1
    return f"{eid}-v{n}" if n > 1 else eid

def ref(eid, plat):
    return f"refs/heads/verrou/{eid}/{plat}"

def lire(eid, plat):
    """(sha, contenu) du verrou distant, ou (None, None)."""
    r = git("ls-remote", "origin", ref(eid, plat))
    sha = r.stdout.split()[0] if r.stdout.strip() else None
    if not sha:
        return None, None
    git("fetch", "-q", "origin", f"+{ref(eid, plat)}:refs/verrous/{eid}/{plat}")
    msg = git("log", "-1", "--format=%B", sha).stdout
    try:
        return sha, json.loads(msg)
    except ValueError:
        return sha, {"etat": "inconnu", "brut": msg[:200]}

def commit(contenu, parent=None):
    vide = subprocess.run(["git", "mktree"], cwd=ROOT, input="", capture_output=True, text=True).stdout.strip()
    contenu = dict(contenu, jeton=uuid.uuid4().hex[:8])  # deux verrous n'ont jamais le même commit
    args = ["commit-tree", vide, "-m", json.dumps(contenu, ensure_ascii=False)]
    if parent:
        args += ["-p", parent]
    env = dict(os.environ, GIT_AUTHOR_NAME="verrou", GIT_AUTHOR_EMAIL="verrou@localhost",
               GIT_COMMITTER_NAME="verrou", GIT_COMMITTER_EMAIL="verrou@localhost")
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, env=env)
    if r.returncode:
        raise RuntimeError(f"git commit-tree : {r.stderr.strip()[:300]}")
    return r.stdout.strip()

def maintenant():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def appliquer(ep, s, cles):
    """Recopie dans statut.json ce que l'autre publieur a obtenu (identifiant, état de la plateforme)."""
    for k, v in cles.items():
        if k == "plateformes":
            s.setdefault("plateformes", {}).update(v)
        else:
            s[k] = v
    json.dump(s, open(os.path.join(ep, "statut.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

_tenus = {}

def prendre(ep, s, plat):
    """None si on peut publier (verrou pris), sinon la raison de ne pas publier."""
    if not actif():
        return None
    eid = cle(ep)
    try:
        sha, c = lire(eid, plat)
        lease = []
        if c:
            ancien = (c.get("cles") or {}).get(f"{plat}_id") in (s.get(f"{plat}_ancien") or [])
            if c.get("etat") == "fait" and ancien:
                # reprogrammer.py a supprimé ce Reel (identifiant passé dans <plat>_ancien) mais n'a pas pu effacer le
                # verrou (403 depuis le cloud) : sans ça, le verrou recopiait l'ancien identifiant et rien ne repartait (ép. 23, 1/11).
                print(f"{eid} : verrou {plat} « fait » pour un envoi supprimé ({c['cles'][f'{plat}_id']}), repris", flush=True)
                lease = [f"--force-with-lease={ref(eid, plat)}:{sha}"]
            elif c.get("etat") == "fait":
                if c.get("cles"):
                    appliquer(ep, s, c["cles"])
                return f"déjà envoyé par {c.get('qui')} (verrou)"
            else:
                depuis = datetime.fromisoformat(c.get("depuis", "2000-01-01T00:00:00+00:00"))
                if datetime.now(timezone.utc) - depuis < timedelta(minutes=EXPIRE_MIN):
                    return f"envoi en cours par {c.get('qui')} depuis {c.get('depuis')} (verrou)"
                print(f"{eid} : verrou {plat} de {c.get('qui')} expiré ({c.get('depuis')}), repris", flush=True)
                lease = [f"--force-with-lease={ref(eid, plat)}:{sha}"]
        neuf = commit({"etat": "en_cours", "qui": qui(), "depuis": maintenant()})
        r = git("push", "-q", *lease, "origin", f"{neuf}:{ref(eid, plat)}", check=False)
        if r.returncode:
            return "verrou pris par l'autre publieur à l'instant"
        _tenus[(eid, plat)] = neuf
        return None
    except RuntimeError as e:
        # Sans accès au dépôt on ne sait pas si l'autre publie : on s'abstient (un créneau en retard vaut mieux qu'un doublon).
        return f"verrou illisible ({e}), rien envoyé"

def fait(ep, plat, cles):
    """Marque le verrou « fait » avec les clés écrites dans statut.json (à appeler juste après l'envoi réussi)."""
    eid = cle(ep)
    parent = _tenus.pop((eid, plat), None)
    if not actif() or not parent:
        return
    try:
        neuf = commit({"etat": "fait", "qui": qui(), "depuis": maintenant(), "cles": cles}, parent)
        r = git("push", "-q", "origin", f"{neuf}:{ref(eid, plat)}", check=False)
        if r.returncode:
            print(f"{eid} : verrou {plat} non marqué « fait » ({r.stderr.strip()[:200]})", flush=True)
    except RuntimeError as e:
        print(f"{eid} : verrou {plat} non marqué « fait » ({e})", flush=True)

def liberer(eid, plat):
    if actif():
        git("push", "-q", "origin", f":{ref(eid, plat)}", check=False)

if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "etat":
        for p in PLATEFORMES:
            print(p, lire(sys.argv[2], p)[1] or "libre")
    elif len(sys.argv) == 4 and sys.argv[1] == "liberer":
        liberer(sys.argv[2], sys.argv[3])
        print(f"verrou {sys.argv[3]} de {sys.argv[2]} supprimé")
    else:
        sys.exit(__doc__)
