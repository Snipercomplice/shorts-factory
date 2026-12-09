#!/usr/bin/env python3
"""decoupage.json (écrit par l'IA : une ligne par plan) → episode.json (lu par studio/build.mjs). Chaîne fixe flat2d.
  python3 tools/make_episode.py episodes/<id> [--out episode.json] [--print]

Lit script.json, timeline.json, words.json et decoupage.json dans le dossier de l'épisode ; écrit episode.json avec
toute la partie fixe (thème, sous-titres seuls, grain, son sobre, banque de souffles, musique calée sur le pic,
ambiance) et traduit les heures « ligne:mot±s » en renvois aux mots réels. Carton final : aucun par défaut depuis
la refonte V2 (9/12/2026) ; « fin » du découpage en ajoute un, avec son « text » obligatoire.
Format et règles : studio/flat2d/SCENES.md ; paramètres et défauts : studio/flat2d/schema.json.
Ne vérifie que la syntaxe : lancer ensuite tools/lint_episode.py (mots, trous, indicateur, musique, texte)."""
import argparse, copy, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decoupage_lib import Resolver, convert_times, load_episode_dir, load_schema

# ---- partie fixe (charte studio/flat2d/CHARTE.md) ; surcharge rare par decoupage.options
FIXED = {
    "fps": 60,
    "theme": {"bg": "#0E1621", "bg2": "#16223A", "yellow": "#FF6B1A", "white": "#F4F1EA", "text2": "#8FA0B8"},
    "overlays": ["captions", "grain"],
    # max_width 600 / max_chars 16 depuis le 30/10 : à y 1370, un groupe plus large que ~620 px entre dans la bande droite
    # des boutons (x > 850 entre y 900 et 1440) ; les ép. 9-2D et 10 (760 / 18) gardent leur réglage via options.captions
    "captions": {"max_width": 600, "max_chars": 16, "group": 3, "size": 66, "y": 1370, "active": "white", "base": "text2"},
    "bank": {"whoosh": ["trans_fast_swoosh", "trans_small_sweep", "trans_short_sweep", "whoosh_1"]},
    "music_fades": {"fade_in": 0.4, "fade_out": 1.6},
    "ambiance": {"file": "amb_city_light_traffic", "gain": 0.12},
    "credit_note": "Musique Mixkit (Mixkit Stock Music Free License, crédit non requis) : aucun crédit dans les descriptions (h, 30/10) ; dessin 2D original.",
}
NIGHT_ONLY = {"street", "cutaway", "flow", "endcard"}   # scènes qui ignorent la palette jour
STRIP = {"scene", "phrase", "fil", "note", "verbe"}       # clés du découpage qui ne vont pas dans episode.json


def shift(ref, off):
    """Décale une heure (nombre ou renvoi) de off secondes."""
    if not off:
        return copy.deepcopy(ref)
    if isinstance(ref, (int, float)):
        return round(ref + off, 3)
    r = dict(ref)
    r["offset"] = round(r.get("offset", 0) + off, 3)
    return r


def auto_cues(plans, pic, schema):
    """Sons déduits des gestes de scène (schema.json → sound.auto_scenes) + pic (montée + impact)."""
    table = schema["sound"]["auto_scenes"]
    cues = []
    for p in plans:
        kind = p["kind"]
        for key, spec in table.items():
            sc, _, path = key.partition(".")
            if sc != kind:
                continue
            node = p
            for part in path.split("."):
                node = node.get(part) if isinstance(node, dict) else None
                if node is None:
                    break
            if node is None:
                continue
            times = node if isinstance(node, list) else [node]
            for t in times:
                c = {"sfx": spec["sfx"], "at": shift(t, spec.get("offset", 0)), "gain": spec["gain"]}
                if spec.get("file"):
                    c["file"] = spec["file"]
                if spec.get("dur"):
                    c["dur"] = spec["dur"]
                cues.append(c)
    if pic is not None:
        for spec in table["pic"]:
            c = {"sfx": spec["sfx"], "at": shift(pic, spec.get("offset", 0)), "gain": spec["gain"]}
            if spec.get("dur"):
                c["dur"] = spec["dur"]
            cues.append(c)
    return cues


def make(ep_dir):
    d = load_episode_dir(ep_dir)
    dec = d["decoupage"]
    if dec is None:
        raise SystemExit(f"decoupage.json manquant dans {ep_dir} (format : studio/flat2d/SCENES.md)")
    schema = load_schema()
    script, timeline = d["script"], d["timeline"]
    opts = dec.get("options", {})
    ep_id = dec.get("id") or os.path.basename(os.path.abspath(ep_dir))
    if dec.get("id") and dec["id"] != os.path.basename(os.path.abspath(ep_dir)):
        print(f"ATTENTION : id « {dec['id']} » ≠ dossier « {os.path.basename(os.path.abspath(ep_dir))} »")
    day_default = dec.get("day", True)

    # ---- plans
    plans = []
    for i, p in enumerate(dec.get("plans", [])):
        if "scene" not in p:
            raise SystemExit(f"plan {i} : « scene » manquante")
        if p["scene"] not in schema["scenes"]:
            raise SystemExit(f"plan {i} : scène inconnue « {p['scene']} » (connues : {', '.join(schema['scenes'])})")
        q = {"at": p.get("at", 0 if i == 0 else None), "kind": p["scene"]}
        if q["at"] is None:
            raise SystemExit(f"plan {i} ({p['scene']}) : « at » manquant")
        for k, v in p.items():
            if k not in STRIP and k != "at":
                q[k] = v
        if day_default and p["scene"] not in NIGHT_ONLY and "day" not in p:
            q["day"] = True
        plans.append(convert_times(q))

    # ---- carton final
    last = timeline["lines"][-1]
    fin = dec.get("fin", schema["top"]["fin"]["default"])   # défaut du schéma : null, pas de carton (refonte V2)
    total = None
    if fin:
        if not isinstance(fin, dict) or not str(fin.get("text") or "").strip():
            raise SystemExit("fin : « text » manquant. Un carton final porte son texte (annonce de la suite, règle à "
                             "retenir) ; sans carton, écrire \"fin\": null ou ne rien écrire (studio/flat2d/SCENES.md).")
        after, dur = fin.get("after", 0.3), fin.get("dur", 1.6)
        card = {"at": {"line": last["key"], "end": True, "offset": after}, "kind": "endcard",
                "text": fin["text"], "cam": [{"at": 0, "x": 540, "y": 960, "s": 1.0}]}
        if fin.get("type") == "carte":   # carte « À retenir » sur papier (ép. 12) au lieu du carton noir
            card.update({"carte": True, **{k: fin[k] for k in ("kicker", "brand") if k in fin}})
        plans.append(card)
        total = round(last["end"] + after + dur, 2)

    background = {"type": "flat2d"}
    ind = dec.get("indicateur")
    if ind:
        if ind.get("type") not in schema["indicators"]:
            raise SystemExit(f"indicateur inconnu « {ind.get('type')} » (connus : {', '.join(schema['indicators'])})")
        background[ind["type"]] = convert_times({k: v for k, v in ind.items() if k != "type"})
    if dec.get("notes"):   # annotations au feutre : faux barré, vrai entouré (ép. 12)
        background["notes"] = convert_times(dec["notes"])
    if dec.get("abonne"):   # rappel « abonne-toi » toutes les ~5 min de la vidéo entière (chaîne FR, h 2/11)
        background["abonne"] = dec["abonne"]
    background["shots"] = plans

    # ---- son
    son = dec.get("son", {})
    sound = {"auto": "sobre", "bank": opts.get("bank", FIXED["bank"])}
    if son.get("music"):
        m = dict(son["music"])
        if "peak_at" not in m and son.get("pic") is not None:
            m["peak_at"] = son["pic"]
        for k, v in FIXED["music_fades"].items():
            m.setdefault(k, v)
        if son.get("silence_before_pic") and son.get("pic") is not None:
            # « interrupteur » (recherche chaîne automatique §3, règle 8) : la musique se tait 0,4 s juste avant le chiffre
            m["duck_at"] = shift(convert_times({"at": son["pic"]})["at"], -0.45)
            m["duck_dur"] = 0.4
        sound["music"] = convert_times(m)
    cues = []
    amb = son.get("ambiance", True)
    if amb is not False:
        a = dict(FIXED["ambiance"]) if amb is True else {**FIXED["ambiance"], **amb}
        cues.append({"sfx": "hum", "file": a["file"], "at": 0.0, "dur": a.get("dur", round(last["end"] - 2.0, 1)), "gain": a["gain"]})
    pic = convert_times({"at": son["pic"]})["at"] if son.get("pic") is not None else None
    cues += auto_cues(plans if son.get("auto_scenes", True) else [], pic, schema)   # pic : toujours ; gestes : si auto_scenes
    cues += [convert_times(c) for c in son.get("cues", [])]
    sound["cues"] = cues
    sound["credit_note"] = opts.get("credit_note", FIXED["credit_note"])

    ep = {"id": ep_id, "title": dec.get("title") or script.get("title", ""), "lang": script.get("lang", "en"), "fps": FIXED["fps"],
          "theme": opts.get("theme", FIXED["theme"]), "overlays": opts.get("overlays", FIXED["overlays"]),
          "captions": opts.get("captions", FIXED["captions"]), "background": background,
          "shots": [{"id": "tout", "elements": []}], "sound": sound}
    if total is not None:
        ep["total"] = total
    ep["genere_par"] = "tools/make_episode.py depuis decoupage.json : ne pas éditer à la main, modifier le découpage"
    return ep, d


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("episode")
    ap.add_argument("--out", default="episode.json")
    ap.add_argument("--print", action="store_true", help="affiche la liste des plans avec leurs heures résolues")
    a = ap.parse_args()
    ep, d = make(a.episode)
    out = os.path.join(a.episode, a.out)
    json.dump(ep, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    res = Resolver(d["words"], d["timeline"])
    shots = ep["background"]["shots"]
    print(f"{ep['id']} : {len(shots)} plans, total {ep.get('total', d['timeline']['total'])} s, {len(ep['sound']['cues'])} bruitages → {out}")
    if a.print:
        for i, s in enumerate(shots):
            t = res.absolute(s["at"], f"plan {i}")
            ph = d["decoupage"]["plans"][i].get("phrase", "") if i < len(d["decoupage"]["plans"]) else ""
            print(f"  {t:6.2f}  {s['kind']:9s} {ph}")


if __name__ == "__main__":
    main()
