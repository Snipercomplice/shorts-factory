#!/usr/bin/env python3
"""Contrôle du découpage d'une vidéo longue 16:9 avant la planche et le rendu (chaîne FR) : appelé par
`lint_episode.py --long`.
  python3 tools/lint_episode.py --long episodes_fr/<id>      # après chapitres_long.py preparer ; code 1 si ALERTE

Lit les projets par chapitre de build/<id>_long/ (heures résolues sur la voix) et `decoupage/<cN>.json`.
Contrôles (carte des checkpoints) :
  5.2 rythme : aucun plan > 25 s ; ≤ 8 s dans l'ouverture (30 premières secondes) et autour des relances (± 10 s) ;
      plan > 20 s ailleurs = ATTENTION ; un plan de plus de 8 s bouge (scène qui bouge seule, ou ≥ 2 clés caméra
      dont l'une change x, y ou s) ; ≥ 1 plan neuf par minute (couple scène + décor jamais vu dans les autres vidéos
      de episodes_fr/) ;
  5.3 chaque chapitre ouvre sur un couple scène + décor différent de celui des autres chapitres (ATTENTION) ;
  5.5 texte à l'écran : ≤ 6 mots par carton, jamais une phrase de la voix mot pour mot (sauf la ligne à retenir) ;
  B2 score « risque diaporama » (0 = vivant, 100 = diaporama) : 30 % plans qui reprennent la scène du plan d'avant,
      30 % plans longs (> 8 s) sans mouvement, 10 % plans de texte ou de graphe, 30 % durée moyenne des plans
      (6 s → 0, 20 s → 1). Le seuil se fixe sur la 1re vidéo validée par h (`episodes_fr/seuils.json`,
      `risque_diaporama_max`) ; tant qu'il est null, le score est seulement affiché ;
  B5 personnes et pictogrammes (recherche du 19/11, docs/chaine_fr/percer_longue_fr_2026-11-19.md §3), en part de la
      durée : visage expressif à l'écran ≥ 30 % du temps, visé 40 % (plan avec `paul`, `"visage": true`, ou scène de
      `scenes_humaines` dans seuils.json ; références : 50-62 % des plans au juge, notre ép. 1 : 0 %, ép. 2 v1 : 24 % des
      plans) ; pictogrammes, chiffres ou schémas (`scenes_pictos`) ≤ 35 % du temps, visé 25 % (ép. 2 v1 : 35 % des
      plans en `pictos`) ; plan moyen visé ≤ 4 s (ATTENTION) ; aucun couple scène + décor sur plus de 10 % du temps
      (ATTENTION ; « la même maison en coupe quinze fois »)."""
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import long_lib as L
from decoupage_lib import ROOT, Resolver, load_schema

PLAN_MAX, PLAN_VIF, PLAN_EXPL = 25.0, 8.0, 20.0
TEXTE_MOTS = 6
TEXT_SCENES = {"graph", "flow", "phone", "endcard"}


def moving(shot, schema, dur):
    if schema["scenes"].get(shot["kind"], {}).get("bouge_seul"):
        return True
    cam = shot.get("cam") or []
    if len(cam) >= 2:
        a, b = cam[0], cam[-1]
        if any(abs((b.get(k) or 0) - (a.get(k) or 0)) > (0.02 if k == "s" else 5) for k in ("x", "y", "s") if k in b):
            return True
    return bool(shot.get("perso") or shot.get("poses") or shot.get("actions"))


def texts(obj, out, key=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            texts(v, out, k)
    elif isinstance(obj, list):
        for v in obj:
            texts(v, out, key)
    elif isinstance(obj, str) and key in ("text", "label", "title", "kicker", "tank_label") and obj.strip():
        out.append(obj)


def main(ep_dir):
    s = L.load(ep_dir)
    schema = load_schema()
    work = os.path.join(ROOT, "build", f"{s['id']}_long")
    cp = os.path.join(ep_dir, "chapitres.json")
    if not os.path.exists(cp):
        raise SystemExit("chapitres.json absent : python3 tools/chapitres_long.py <ép> preparer")
    chap = json.load(open(cp, encoding="utf-8"))["chapitres"]
    tm, _ = L.timing(ep_dir, s)
    rel = [tm[k][0] for k in s.get("relances", []) if k in tm]
    alerts, warns = [], []

    def say(level, num, msg):
        print(f"  {level:<9} {num:<4} {msg}")
        (alerts if level == "ALERTE" else warns).append(msg)

    # couples scène + décor déjà vus dans la chaîne (autres vidéos de episodes_fr/, hors fixtures « _ »)
    seen = set()
    for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(ep_dir)), "*", "decoupage", "*.json")):
        if os.path.basename(os.path.dirname(os.path.dirname(f))).startswith("_") or os.path.abspath(f).startswith(os.path.abspath(ep_dir)):
            continue
        for p in json.load(open(f, encoding="utf-8")).get("plans", []):
            seen.add((p.get("scene"), p.get("decor")))
    plans = []
    for c in chap:
        cd = os.path.join(work, f"{s['id']}_{c['id']}")
        ep = json.load(open(os.path.join(cd, "episode.json"), encoding="utf-8"))
        res = Resolver(json.load(open(os.path.join(cd, "words.json"), encoding="utf-8")), json.load(open(os.path.join(cd, "timeline.json"), encoding="utf-8")))
        shots = ep["background"]["shots"]
        starts = [res.absolute(sh["at"], f"{c['id']} plan {i}") for i, sh in enumerate(shots)]
        dec = json.load(open(os.path.join(ep_dir, "decoupage", f"{c['id']}.json"), encoding="utf-8"))
        card = c.get("carton", 0)
        for i, sh in enumerate(shots):
            a = c["debut"] + max(starts[i], card if i == 0 else 0)
            b = c["debut"] + (starts[i + 1] if i + 1 < len(shots) else c["fin"] - c["debut"])
            raw = dec["plans"][i] if i < len(dec.get("plans", [])) else {}
            plans.append({"chapitre": c["id"], "i": i, "kind": sh["kind"], "decor": raw.get("decor"), "a": a, "b": b, "d": b - a,
                          "bouge": moving(sh, schema, b - a), "raw": raw})
        tx = []
        texts(dec, tx)
        said = {L.clean(p["dit"]).lower().strip(" .!?") for p in L.phrases(s) if p["key"] != s.get("ligne_cle")}
        for t in tx:
            n = len(L.words(t))
            if n > TEXTE_MOTS:
                say("ALERTE", "5.5", f"{c['id']} : texte à l'écran de {n} mots (au plus {TEXTE_MOTS}) : « {t} »")
            if t.lower().strip(" .!?") in said:
                say("ALERTE", "5.5", f"{c['id']} : texte à l'écran = phrase de la voix mot pour mot (redondance) : « {t} »")
    # ---- 5.2 rythme
    for p in plans:
        where = f"{p['chapitre']} plan {p['i'] + 1} ({p['kind']}, {L.mmss(p['a'])}, {p['d']:.1f} s)"
        vif = p["a"] < 30 or any(r - 10 <= p["a"] <= r + 10 for r in rel)
        if p["d"] > PLAN_MAX:
            say("ALERTE", "5.2", f"{where} : plus de {PLAN_MAX:.0f} s sur le même plan")
        elif vif and p["d"] > PLAN_VIF:
            say("ALERTE", "5.2", f"{where} : ouverture ou relance, au plus {PLAN_VIF:.0f} s par plan")
        elif p["d"] > PLAN_EXPL:
            say("ATTENTION", "5.2", f"{where} : plan long (viser 8-20 s en explication)")
        if p["d"] > PLAN_VIF and not p["bouge"]:
            say("ALERTE", "5.2", f"{where} : plus de {PLAN_VIF:.0f} s sans mouvement (2 clés caméra ou une scène qui bouge)")
    total = chap[-1]["fin"]
    new = [p for p in plans if (p["kind"], p["decor"]) not in seen]
    need = int(total // 60)
    if len({(p["kind"], p["decor"]) for p in new}) < need and len(new) < need:
        say("ALERTE", "5.2", f"{len(new)} plan(s) neuf(s) pour {need} minute(s) : au moins un plan jamais vu dans la chaîne par minute")
    # ---- 5.3 ouvertures de chapitre différentes
    firsts = {}
    for c in chap:
        f = next(p for p in plans if p["chapitre"] == c["id"])
        k = (f["kind"], f["decor"])
        if k in firsts:
            say("ATTENTION", "5.3", f"{c['id']} ouvre sur le même plan ({f['kind']}, décor {f['decor']}) que {firsts[k]}")
        firsts.setdefault(k, c["id"])
    # ---- B2 risque diaporama
    n = max(1, len(plans))
    rep = sum(1 for a, b in zip(plans, plans[1:]) if a["kind"] == b["kind"] and a["chapitre"] == b["chapitre"]) / n
    static = sum(1 for p in plans if p["d"] > PLAN_VIF and not p["bouge"]) / n
    textual = sum(1 for p in plans if p["kind"] in TEXT_SCENES) / n
    mean = sum(p["d"] for p in plans) / n
    score = round(100 * (0.3 * rep + 0.3 * static + 0.1 * textual + 0.3 * min(1, max(0, (mean - 6) / 14))), 1)
    sp = os.path.join(os.path.dirname(os.path.abspath(ep_dir)), "seuils.json")
    lim = json.load(open(sp, encoding="utf-8")).get("risque_diaporama_max") if os.path.exists(sp) else None
    detail = f"{score}/100 (reprises {100 * rep:.0f} %, statiques {100 * static:.0f} %, texte/graphe {100 * textual:.0f} %, plan moyen {mean:.1f} s, {len(plans)} plans)"
    if lim is None:
        say("ATTENTION", "B2", f"risque diaporama {detail} ; seuil pas encore fixé (1re vidéo validée par h)")
    elif score > lim:
        say("ALERTE", "B2", f"risque diaporama {detail} > {lim}")
    else:
        print(f"  {'':<9} B2   risque diaporama {detail} ≤ {lim}")
    # ---- B5 personnes et pictogrammes
    se = json.load(open(sp, encoding="utf-8")) if os.path.exists(sp) else {}
    tot = sum(p["d"] for p in plans) or 1
    hum = set(se.get("scenes_humaines", ["reaction", "illustration"]))
    pic = set(se.get("scenes_pictos", ["pictos", "chiffre", "regle", "classement", "balance", "graph", "flow", "phone"]))
    visage = sum(p["d"] for p in plans if p["raw"].get("paul") or p["raw"].get("visage") or p["kind"] in hum) / tot
    pictos = sum(p["d"] for p in plans if p["kind"] in pic and not p["raw"].get("visage")) / tot
    vmin, vvise = se.get("part_plans_visage_min", 0.3), se.get("part_plans_visage_vise", 0.4)
    pmax, pvise = se.get("part_plans_pictos_max", 0.35), se.get("part_plans_pictos_vise", 0.25)
    cmax, mvise = se.get("part_couple_max", 0.1), se.get("plan_moyen_vise", 4.0)
    if visage < vmin:
        say("ALERTE", "B5", f"visage expressif à l'écran {100 * visage:.0f} % du temps (≥ {100 * vmin:.0f} %, visé {100 * vvise:.0f} %) : Paul ou une personne en situation")
    elif visage < vvise:
        say("ATTENTION", "B5", f"visage expressif à l'écran {100 * visage:.0f} % du temps (visé ≥ {100 * vvise:.0f} %)")
    if pictos > pmax:
        say("ALERTE", "B5", f"pictogrammes, chiffres ou schémas {100 * pictos:.0f} % du temps (≤ {100 * pmax:.0f} %, visé {100 * pvise:.0f} %) : montrer la situation, pas l'icône")
    elif pictos > pvise:
        say("ATTENTION", "B5", f"pictogrammes, chiffres ou schémas {100 * pictos:.0f} % du temps (visé ≤ {100 * pvise:.0f} %)")
    if mean > mvise:
        say("ATTENTION", "B5", f"plan moyen {mean:.1f} s (visé ≤ {mvise:.0f} s : les références coupent ≈ 25 % plus souvent que nous au même juge)")
    couples = {}
    for p in plans:
        couples[(p["kind"], p["decor"])] = couples.get((p["kind"], p["decor"]), 0) + p["d"]
    (k, v), = sorted(couples.items(), key=lambda kv: -kv[1])[:1] or [((None, None), 0)]
    if v / tot > cmax:
        say("ATTENTION", "B5", f"scène {k[0]} (décor {k[1]}) sur {100 * v / tot:.0f} % du temps (≤ {100 * cmax:.0f} %)")
    if visage >= vmin and pictos <= pmax:
        print(f"  {'':<9} B5   visage {100 * visage:.0f} % du temps, pictogrammes {100 * pictos:.0f} %")
    json.dump({"score": score, "reprises": rep, "statiques": static, "texte": textual, "plan_moyen": mean, "plans": len(plans)},
              open(os.path.join(ep_dir, "risque_diaporama.json"), "w", encoding="utf-8"), indent=1)
    print(f"{len(alerts)} ALERTE, {len(warns)} ATTENTION" + (" : bon pour la planche" if not alerts else ""))
    return 1 if alerts else 0


if __name__ == "__main__":
    sys.exit(main(next(a for a in sys.argv[1:] if a != "--long")))
