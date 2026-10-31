#!/usr/bin/env python3
"""Fusion automatique de deux versions d'un statut.json (pilote de fusion git), clé par clé.
  Réglage (une fois par clone ; publier_au_creneau.sh et publier_cloud.sh le font à chaque tournée) :
    git config merge.statut.driver "python3 tools/fusion_statut.py %O %A %B"
  .gitattributes : episodes/*/statut.json merge=statut
  Essai : python3 tools/fusion_statut.py base.json a.json b.json   (résultat écrit dans a.json)

Pourquoi : le Mac et GitHub Actions publient chacun des plateformes différentes du même épisode et ajoutent tous les deux
des clés en fin de statut.json (youtube_job, facebook_id, instagram_id…) : git y voit un conflit de lignes et la synchro
s'arrêtait. Ici, chaque clé changée d'un seul côté est gardée ; un dictionnaire changé des deux côtés (plateformes) est
fusionné clé par clé ; une même clé changée différemment des deux côtés garde la version %A (main pendant un rebase).
JSON illisible = code 1 (git laisse le conflit, comme sans ce pilote)."""
import json, sys

ABSENT = object()

def fusion(o, a, b):
    out = {}
    for k in list(a) + [k for k in b if k not in a]:
        vo, va, vb = o.get(k, ABSENT), a.get(k, ABSENT), b.get(k, ABSENT)
        if va == vb:
            v = va
        elif va == vo:
            v = vb
        elif vb == vo:
            v = va
        elif all(isinstance(x, dict) for x in (va, vb)):
            v = fusion(vo if isinstance(vo, dict) else {}, va, vb)
        else:
            v = va if va is not ABSENT else vb
        if v is not ABSENT:
            out[k] = v
    return out

if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    try:
        o = json.load(open(sys.argv[1], encoding="utf-8")) if open(sys.argv[1], encoding="utf-8").read().strip() else {}
        a, b = (json.load(open(f, encoding="utf-8")) for f in sys.argv[2:4])
    except (ValueError, OSError) as e:
        print(f"fusion_statut : {e}", file=sys.stderr)
        sys.exit(1)
    json.dump(fusion(o, a, b), open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
