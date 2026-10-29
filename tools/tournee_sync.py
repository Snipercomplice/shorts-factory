#!/usr/bin/env python3
"""Synchronise le dossier de la tournée (Mac) avant la publication au créneau : lancé par tools/publier_au_creneau.sh.
Le dossier de la tournée est un worktree à lui (branche locale « tournee »), où personne ne travaille à la main.
1. commite les statut.json modifiés par les scripts de publication (identifiants, heures réelles) ;
2. fusionne origin/main (outils, épisodes) ; sur un conflit, la version de la tournée gagne (-X ours) : c'est elle qui
   détient les identifiants de ce qui est parti ;
3. pour chaque branche origin/tmp/export-* : copie episodes/<id>/ et exports/<id>/ des épisodes qu'elle porte, tant que
   rien n'est encore parti pour cet épisode (aucune clé *_id, *_request ou *_url dans le statut.json local) et que la
   branche le donne validé ;
   un refus l'emporte toujours : si main dit « video_refusee », ce statut est remis dans la tournée (une vieille branche
   d'export ne fait jamais repartir une vidéo refusée) ;
   C'est par ces branches que le cloud dépose la vidéo validée (« ok vidéo »), son publish_at et publication.json.
4. pousse la branche locale sur origin/tournee-statut (lisible depuis le cloud ; jamais de push -f).
Usage : python3 tools/tournee_sync.py [--simulation]   (--simulation : dit ce qui serait copié, ne modifie rien)"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIMU = "--simulation" in sys.argv
CLES_ENVOI = ("_id", "_request", "_url")
ETAPES_VALIDEES = ("video_validee", "programme", "publie")


def git(*a, ok=False):
    r = subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)
    if r.returncode and not ok:
        sys.exit(f"tournée : git {' '.join(a)} : {r.stderr.strip()}")
    return r


def commit(message):
    if git("diff", "--cached", "--quiet", ok=True).returncode:
        git("commit", "-q", "-m", message)


def statut(ref, eid):
    r = git("show", f"{ref}:episodes/{eid}/statut.json", ok=True)
    return json.loads(r.stdout) if not r.returncode else {}


def deja_envoye(eid):
    p = os.path.join(ROOT, "episodes", eid, "statut.json")
    return os.path.exists(p) and any(k.endswith(CLES_ENVOI) for k in json.load(open(p, encoding="utf-8")))


# 1. ce que les scripts de publication ont écrit
if not SIMU:
    git("add", "-u", "--", "episodes")
    commit("Tournée : identifiants de publication (statut.json)")

# 2. outils et épisodes de main
git("fetch", "-q", "--prune", "origin", "main", "+refs/heads/tmp/export-*:refs/remotes/origin/tmp/export-*")
if not SIMU and git("merge", "-q", "--no-edit", "-X", "ours", "origin/main", ok=True).returncode:
    git("merge", "--abort", ok=True)
    print("tournée : fusion de origin/main impossible, état actuel gardé")

# 3. épisodes validés déposés par le cloud
for ref in git("for-each-ref", "--format=%(refname:short)", "refs/remotes/origin/tmp/export-*").stdout.split():
    for eid in git("ls-tree", "--name-only", f"{ref}:exports", ok=True).stdout.split():
        if deja_envoye(eid) or statut("origin/main", eid).get("etape") == "video_refusee" \
                or statut(ref, eid).get("etape") not in ETAPES_VALIDEES:
            continue
        chemins = [c for c in (f"episodes/{eid}", f"exports/{eid}") if not git("cat-file", "-e", f"{ref}:{c}", ok=True).returncode]
        if SIMU:
            print(f"simulation : {eid} ← {ref} : {', '.join(chemins)}")
            continue
        git("checkout", ref, "--", *chemins)
        git("reset", "-q", "--", f"exports/{eid}")  # les vidéos restent hors git (.gitignore), seul l'épisode est commité
        commit(f"Tournée : {eid} depuis {ref}")

# refus de main : toujours appliqués, même par-dessus une copie faite avant le refus
for f in git("ls-tree", "-r", "--name-only", "origin/main", "episodes").stdout.split():
    eid = f.split("/")[1]
    if f.endswith("/statut.json") and statut("origin/main", eid).get("etape") == "video_refusee" and not SIMU:
        git("checkout", "origin/main", "--", f)
        commit(f"Tournée : {eid} refusé dans main")

# 4. visible depuis le cloud
if not SIMU and git("push", "-q", "origin", "HEAD:refs/heads/tournee-statut", ok=True).returncode:
    print("tournée : push de tournee-statut impossible (réseau ?), nouvel essai au prochain passage")
