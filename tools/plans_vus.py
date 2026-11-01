#!/usr/bin/env python3
"""Plans nouveaux d'un épisode flat2d : combien de ses plans le spectateur n'a PAS vus dans les 5 derniers épisodes ?
  python3 tools/plans_vus.py episodes/<id>             # rapport : chaque plan, nouveau ou déjà vu (et où)
  python3 tools/plans_vus.py episodes/<id> --idees     # + scènes et leviers pas vus récemment (avant d'écrire le découpage)
  python3 tools/plans_vus.py --historique              # mesure sur tous les épisodes flat2d publiés

h (31/10) : « les plans sont souvent les mêmes, il faut au moins 4 nouveaux plans par reel ». Porte appliquée par
tools/lint_episode.py (ALERTE sous `plans_nouveaux_min`, schema.json → lint). Un plan est décrit par 5 axes :
  scène      : road, street, graph… (le décor) ;
  action     : les gestes du plan (clés *_at, modes : lock, frost, slope, voies de `top`, pieds en haut…) ;
  ambiance   : fond (nuit, jour, papier, aube, plein jour) + `tint` + `weather` ;
  cadrage    : zoom de départ et d'arrivée (large < 0,95 ≤ moyen < 1,3 ≤ serré) ;
  angle      : `flip` (miroir) et roulis `r` des clés caméra (penché).
Un plan est DÉJÀ VU si un plan des 5 épisodes précédents (ordre de publish_at) a la même scène, la même action et
au plus UN des trois axes de regard (ambiance, cadrage, angle) différent. Donc : nouvelle scène, nouvelle action, ou
au moins deux changements de regard (ex. même rue, mais en plein jour sous la pluie ; même route, mais serrée et en
miroir). Un seul levier (juste un miroir) ne suffit pas. Les doublons dans l'épisode (boucle) comptent une fois.
Le carton final et le plan `phone` « send it to someone » ne comptent pas comme nouveaux s'ils sont déjà vus."""
import argparse, glob, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decoupage_lib import ROOT, load_schema

SCHEMA = load_schema()
L = SCHEMA["lint"]
NIGHT_ONLY = {"street", "cutaway", "flow", "rear"}
# clés *_at qui n'ajoutent pas de geste visible (étiquettes, origine du mouvement)
NOT_ACTION = {"label_at", "t0_at", "axes_at", "tank_label_at", "slowmo_label_at"}
FLAGS = {"frost": "givre", "light": "feu", "follow": "suit", "no_lead": "seule", "locked": "bloquée"}
LOOK = ("ambiance", "cadrage", "angle")


DECOR_SCENES = {"street", "road", "station"}


def decor_of(p, day_default=True):
    """Nom du décor d'un plan street/road/station (défaut : suburb_day le jour, night_suburb la nuit, snow si snow: true)."""
    sc = p.get("scene") or p.get("kind")
    if sc not in DECOR_SCENES:
        return None
    if p.get("decor"):
        return str(p["decor"])
    if p.get("snow") is True:
        return "snow"
    if sc == "street":
        day = _max(p.get("daylight"), 0) >= 0.5
    elif sc == "station":
        day = p.get("day") is not False
    else:
        day = bool(p.get("day", day_default))
    return "suburb_day" if day else "night_suburb"


def decors(dec):
    return {d for d in (decor_of(p) for p in dec.get("plans", [])) if d}


def _first(keys, default=None):
    if isinstance(keys, list) and keys and isinstance(keys[0], dict):
        return keys[0].get("v", default)
    return keys if keys is not None else default


def _max(keys, default=0):
    if isinstance(keys, list):
        vals = [k.get("v") for k in keys if isinstance(k, dict) and isinstance(k.get("v"), (int, float))]
        return max(vals) if vals else default
    return keys if isinstance(keys, (int, float)) else default


def zoom_class(s):
    return "large" if s < 0.95 else ("moyen" if s < 1.3 else "serré")


def signature(p, day_default=True):
    sc = p.get("scene") or p.get("kind")
    act = set()
    for k, v in p.items():
        if (k.endswith("_at") or k == "ghost_out") and k not in NOT_ACTION and v is not None:
            act.add(k[:-3] if k.endswith("_at") else "ghost")
        if k in FLAGS and v:
            act.add(FLAGS[k])
    if p.get("slope"):
        act.add("pente")
    if sc == "street" and p.get("snow") is False:
        act.add("sans neige")
    if sc == "station" and p.get("cut") is False:
        act.add("sol plein")
    if sc == "rear" and p.get("drl") is False:
        act.add("sans DRL")
    if sc == "rear" and _first(p.get("tail"), 1) < 0.5:
        act.add("feux éteints")
    if sc == "cabin":
        act.add("pieds en haut" if _first(p.get("feet"), 0) >= 0.5 else "pieds au sol")
    if sc == "personnage":   # le narrateur plein cadre (1/11) : chaque pose et chaque action comique est un geste
        for k in p.get("poses") or []:
            act.add("pose:" + str(k.get("pose", "idle")))
        for k in p.get("actions") or []:
            act.add("action:" + str(k.get("action")))
    if isinstance(p.get("perso"), dict):   # personnage sur un plan (médaillon ou dans la scène) : action nouvelle sur un décor connu
        act.add("perso:" + "+".join(sorted({str(k.get("pose", "idle")) for k in p["perso"].get("poses") or []}) or ["idle"]))
        for k in p["perso"].get("actions") or []:
            act.add("action:" + str(k.get("action")))
    if sc == "wheel" and _first(p.get("spin"), 1) == 0:
        act.add("immobile")
    if sc == "top" and p.get("lanes"):
        act.add("voies:" + "+".join(sorted(str(l.get("mode", "lock")) for l in p["lanes"])))
    if sc == "graph":
        n = len(p.get("curves") or [])
        act.add(f"{n} courbe" + ("s" if n > 1 else ""))
    # ambiance
    if p.get("paper"):
        amb = "papier"
    elif p.get("decor") and sc in DECOR_SCENES:   # 1/11 soir : 12 décors selon le mood
        amb = "décor:" + str(p["decor"])
    elif sc == "street":
        amb = "plein jour" if _max(p.get("daylight"), 0) >= 0.5 else ("aube" if _max(p.get("dawn"), 0) >= 0.5 else "nuit")
    elif sc == "station":
        amb = "nuit" if p.get("day") is False else "jour"
    elif sc in NIGHT_ONLY:
        amb = "nuit"
    else:
        amb = "jour" if p.get("day", day_default) else "nuit"
    if p.get("tint"):
        amb += "/" + p["tint"]
    if p.get("weather"):
        amb += "/" + p["weather"]
    cam = p.get("cam") or [{"s": 1.0}]
    zs = [k.get("s") for k in cam if isinstance(k, dict) and k.get("s") is not None] or [1.0]
    cad = zoom_class(zs[0]) + (">" + zoom_class(zs[-1]) if zoom_class(zs[-1]) != zoom_class(zs[0]) else "")
    rolls = [abs(k.get("r", 0) or 0) for k in cam if isinstance(k, dict)]
    ang = ("miroir" if p.get("flip") else "face") + ("/penché" if max(rolls or [0]) >= 2 else "")
    return {"scene": sc, "action": tuple(sorted(act)), "ambiance": amb, "cadrage": cad, "angle": ang}


def same_plan(a, b):
    if a["scene"] != b["scene"] or a["action"] != b["action"]:
        return False
    return sum(a[k] != b[k] for k in LOOK) <= 1


def label(s):
    act = ", ".join(s["action"]) or "—"
    return f"{s['scene']} [{act}] {s['ambiance']} · {s['cadrage']} · {s['angle']}"


def load_dec(d):
    p = os.path.join(d, "decoupage.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def published():
    """Épisodes flat2d (decoupage.json) programmés ou publiés, triés par publish_at croissant."""
    out = []
    for d in glob.glob(os.path.join(ROOT, "episodes", "*")):
        st = os.path.join(d, "statut.json")
        if not (os.path.isdir(d) and os.path.exists(st) and os.path.exists(os.path.join(d, "decoupage.json"))):
            continue
        s = json.load(open(st, encoding="utf-8"))
        if s.get("publish_at") or s.get("etape") in ("publie", "video_validee", "programme"):
            out.append((s.get("publish_at") or "", os.path.abspath(d)))
    return sorted(out)


def previous(ep_dir, n=None):
    """Les n épisodes publiés juste avant celui-ci (avant son publish_at s'il en a un, sinon les n derniers)."""
    n = n or L.get("plans_nouveaux_fenetre", 5)
    ep_dir = os.path.abspath(ep_dir)
    me = None
    st = os.path.join(ep_dir, "statut.json")
    if os.path.exists(st):
        me = json.load(open(st, encoding="utf-8")).get("publish_at")
    pub = [(t, d) for t, d in published() if d != ep_dir and (not me or not t or t < me)]
    return [d for _, d in pub[-n:]]


def analyse(dec, prev_dirs):
    """[(index, signature, nouveau, vu_dans)] pour chaque plan + nombre de signatures nouvelles distinctes."""
    seen = []
    for d in prev_dirs:
        pd = load_dec(d)
        if not pd:
            continue
        for p in pd.get("plans", []):
            seen.append((os.path.basename(d), signature(p, pd.get("day", True))))
    rows, new_sigs = [], []
    for i, p in enumerate(dec.get("plans", [])):
        s = signature(p, dec.get("day", True))
        hit = next((e for e, q in seen if same_plan(s, q)), None)
        rows.append((i, s, hit is None, hit))
        if hit is None and not any(same_plan(s, q) for q in new_sigs):
            new_sigs.append(s)
    return rows, new_sigs


def vraiment_nouveaux(dec, ep_dir, n=10):
    """Plans dont la scène OU l'action n'a jamais été vue dans les n épisodes précédents (miroir, teinte, pluie et
    cadrage ne comptent pas : pour l'œil c'est la même image ; h 31/10 soir). Brief §4.5 : au moins 2 par épisode."""
    seen = set()
    for d in previous(ep_dir, n):
        pd = load_dec(d) or {}
        for p in pd.get("plans", []):
            q = signature(p, pd.get("day", True))
            seen.add((q["scene"], q["action"]))
    out = []
    for p in dec.get("plans", []):
        q = signature(p, dec.get("day", True))
        if (q["scene"], q["action"]) not in seen and (q["scene"], q["action"]) not in {(o["scene"], o["action"]) for o in out}:
            out.append(q)
    return out


def repeats(dec):
    """Signatures présentes 3 fois ou plus dans l'épisode (la boucle début = fin en compte 2, c'est voulu)."""
    sigs = [signature(p, dec.get("day", True)) for p in dec.get("plans", [])]
    out = []
    for i, s in enumerate(sigs):
        n = sum(same_plan(s, q) for q in sigs)
        if n >= 3 and not any(same_plan(s, q) for q in out):
            out.append(s)
    return [(s, sum(same_plan(s, q) for q in sigs)) for s in out]


def idees(prev_dirs):
    used = {}
    for d in prev_dirs:
        pd = load_dec(d) or {}
        for p in pd.get("plans", []):
            used[p.get("scene")] = used.get(p.get("scene"), 0) + 1
    scenes = [s for s in SCHEMA["scenes"] if s != "endcard"]
    print("\nScènes absentes des épisodes de la fenêtre (chacune = plan nouveau d'office) :")
    print("  " + (", ".join(s for s in scenes if s not in used) or "aucune"))
    print("Scènes les plus vues (à varier par deux leviers de regard, ou une action neuve) :")
    print("  " + ", ".join(f"{s} ×{n}" for s, n in sorted(used.items(), key=lambda x: -x[1])))
    print("Leviers sans dessin neuf (SCENES.md §4 bis) : `flip: true` (miroir), roulis `r` ±3-6° dans `cam`, cadrage serré "
          "(s ≥ 1,3) ou large (s < 0,95), `tint` dusk|cold|warm|dim, `weather` rain|snow|fog, `paper`/`day`, "
          "`daylight`/`dawn` sur street, `hour` sur station, une action pas encore montrée (`lock_at`, `sink_at`, `plane_at`…).")


def report(ep_dir, show_ideas=False):
    dec = load_dec(ep_dir)
    if dec is None:
        raise SystemExit(f"pas de decoupage.json dans {ep_dir}")
    prev = previous(ep_dir)
    rows, new_sigs = analyse(dec, prev)
    print(f"{os.path.basename(os.path.abspath(ep_dir))} : comparé à {', '.join(os.path.basename(d) for d in prev) or 'rien'}")
    for i, s, nouveau, hit in rows:
        print(f"  {i:2d} {'NOUVEAU' if nouveau else 'vu     '} {label(s)}" + ("" if nouveau else f"   (déjà dans {hit})"))
    for s, n in repeats(dec):
        print(f"  répété ×{n} dans l'épisode : {label(s)}")
    need = L.get("plans_nouveaux_min", 4)
    print(f"{len(new_sigs)} plan(s) nouveau(x) distinct(s) ; minimum {need}")
    vn = vraiment_nouveaux(dec, ep_dir)
    print(f"{len(vn)} plan(s) VRAIMENT nouveau(x) (scène ou action jamais vue dans les 10 derniers) ; minimum {L.get('plans_vraiment_nouveaux_min', 2)} : "
          + ("; ".join(label(q) for q in vn) or "aucun"))
    if show_ideas:
        idees(prev)
    return len(new_sigs)


def historique():
    pub = published()
    print("épisode                         plans  nouveaux (fenêtre 5)  vraiment nouveaux (10)")
    for k, (_, d) in enumerate(pub):
        dec = load_dec(d)
        prev = [x for _, x in pub[max(0, k - L.get('plans_nouveaux_fenetre', 5)):k]]
        _, new_sigs = analyse(dec, prev)
        print(f"  {os.path.basename(d):30s} {len(dec.get('plans', [])):3d}  {len(new_sigs):3d}  vraiment {len(vraiment_nouveaux(dec, d)):2d}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("episode", nargs="?")
    ap.add_argument("--idees", action="store_true", help="scènes et leviers pas vus dans la fenêtre")
    ap.add_argument("--historique", action="store_true", help="mesure sur tous les épisodes flat2d publiés")
    a = ap.parse_args()
    if a.historique:
        historique()
    elif a.episode:
        n = report(a.episode, a.idees)
        sys.exit(0 if n >= L.get("plans_nouveaux_min", 4) else 1)
    else:
        ap.error("donner un épisode ou --historique")
