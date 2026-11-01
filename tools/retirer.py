#!/usr/bin/env python3
"""Retirer un épisode déjà publié (Facebook, Instagram) quand h le demande (1/11, ép. 23 : « pas nickel, supprime »).
  python3 tools/retirer.py episodes/<id>            # supprime le Reel Facebook (facebook_id) et tente Instagram (instagram_id)
  python3 tools/retirer.py episodes/<id> --essai    # affiche ce qui serait supprimé, sans rien appeler

Lancé par GitHub Actions (.github/workflows/retirer.yml, workflow_dispatch avec le nom de l'épisode) : les jetons sont les
secrets FACEBOOK_TOKEN_JSON et INSTAGRAM_TOKEN_JSON, écrits dans ~/.config/shorts-factory comme pour la publication.
Facebook : DELETE /{video-id} avec le jeton de Page. Instagram : DELETE /{media-id} ; si l'API refuse (selon le type de
compte, la suppression d'un média n'est pas toujours ouverte), le script le dit et h supprime le Reel dans l'appli.
Le résultat est écrit dans statut.json (« retrait »), à pousser sur main par l'appelant. Ne supprime que si
statut.json est à l'étape « retire » (garde-fou : jamais un épisode encore validé)."""
import argparse, json, os, sys, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone

CONF = os.path.expanduser("~/.config/shorts-factory")

def delete(url, token):
    req = urllib.request.Request(f"{url}?{urllib.parse.urlencode({'access_token': token})}", method="DELETE")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return True, r.read().decode()[:200]
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code} {e.read().decode()[:300]}"
    except Exception as e:
        return False, str(e)[:300]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("episode"); ap.add_argument("--essai", action="store_true")
    a = ap.parse_args()
    p = os.path.join(a.episode, "statut.json"); s = json.load(open(p, encoding="utf-8"))
    if s.get("etape") != "retire":
        sys.exit(f"{p} : étape « {s.get('etape')} », pas « retire » : rien supprimé")
    res = {}
    for plat, cle, fichier, api in (("facebook", "facebook_id", "facebook_token.json", "https://graph.facebook.com/v24.0"),
                                    ("instagram", "instagram_id", "instagram_token.json", "https://graph.instagram.com/v24.0")):
        mid = s.get(cle)
        if not mid:
            continue
        tok = os.path.join(CONF, fichier)
        if a.essai or not os.path.exists(tok):
            print(f"{plat} {mid} : {'essai' if a.essai else 'pas de jeton'}"); continue
        ok, msg = delete(f"{api}/{mid}", json.load(open(tok))["access_token"])
        res[plat] = ("supprimé " if ok else "ÉCHEC ") + datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ") + ("" if ok else f" : {msg}")
        print(plat, mid, res[plat])
    if res and not a.essai:
        s.setdefault("suppression", {}).update(res)
        json.dump(s, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
