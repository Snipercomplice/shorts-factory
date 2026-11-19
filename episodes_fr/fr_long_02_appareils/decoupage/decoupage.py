#!/usr/bin/env python3
"""Découpage de l'ép. 2 FR (appareils de la maison) : écrit decoupage/c1.json … c8.json à partir de la voix calée.
  python3 episodes_fr/fr_long_02_appareils/decoupage/decoupage.py

Une ligne P(...) par plan ; les heures sont calculées sur words.json (début de chaque segment « | » du texte), puis
rendues relatives au début du chapitre (format de chapitres_long.py). Scènes : studio/runtime/elements/flat2d_fr.js et flat2d_fr_appareils.js."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(EP))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import chapitres_long as CL  # noqa: E402
import long_lib as L  # noqa: E402

s = L.load(EP)
words = json.load(open(os.path.join(EP, "words.json"), encoding="utf-8"))
timeline = json.load(open(os.path.join(EP, "timeline.json"), encoding="utf-8"))
lines = {l["key"]: l for l in timeline["lines"]}
segs = {cid: (a, b) for cid, a, b, _ in CL.segments(s, words, timeline)}
PH = {p["key"]: p for p in L.phrases(s)}
WK = {}
for w in words:
    WK.setdefault(w["key"], []).append(w)


def seg_starts(key):
    """Heure absolue du début de chaque segment « | » de la phrase."""
    segsT = [x.strip() for x in PH[key]["text"].split("|")]
    counts = [len(L.clean(x).split()) for x in segsT]
    ws = WK.get(key, [])
    if sum(counts) == len(ws):
        out, i = [], 0
        for c in counts:
            out.append(ws[i]["start"]); i += c
        return out
    a, b = lines[key]["start"], lines[key]["end"]   # repli : au prorata des mots
    tot, acc, out = sum(counts), 0, []
    for c in counts:
        out.append(a + (b - a) * acc / tot); acc += c
    return out


CH = {}       # chapitre → liste de plans
cur = None


def ch(key):
    return PH[key]["chapitre"]


def rel(t, key):
    return round(t - segs[ch(key)][0], 3)


def T(key, i=0, d=0.0):
    """début du segment i de la phrase (relatif au chapitre) ; i=-1 : fin de la phrase."""
    if i == -1:
        return rel(lines[key]["end"] + d, key)
    return rel(seg_starts(key)[i] + d, key)


def END(key, d=0.0):
    return T(key, -1, d)


def cam(key, a, b=None, key2=None, d=None):
    """caméra native : a = (x, y, s) au début de la phrase `key`, glisse vers b jusqu'à la fin de key2 (ou key)."""
    a0 = T(key, 0, -0.3) if T(key, 0, -0.3) > 0 else 0
    out = [{"at": max(0, a0), "x": a[0], "y": a[1], "s": a[2]}]
    if b:
        e = END(key2 or key, 0.4)
        out.append({"at": max(0, a0) + 0.05, "x": b[0], "y": b[1], "s": b[2], "dur": d or max(1.0, e - a0)})
    return out


def P(key, scene, c=None, at=None, **kw):
    plan = {"at": at if at is not None else max(0, T(key, 0, -0.25)), "scene": scene, "phrase": key, **{k: v for k, v in kw.items() if v is not None}}
    if c:
        plan["cam"] = c
    first = not CH.get(ch(key))
    if first:
        plan["at"] = 0
    CH.setdefault(ch(key), []).append(plan)
    return plan


def items(key, *specs, **common):
    """specs : (icon, label, segment, extra) → items de pictos avec at = début du segment"""
    out = []
    for sp in specs:
        icon, label, i = sp[0], sp[1], sp[2]
        extra = sp[3] if len(sp) > 3 else {}
        it = {"icon": icon, "at": T(key, i) if isinstance(i, int) else i, **({"label": label} if label else {}), **common, **extra}
        out.append(it)
    return out


Z = (960, 540, 1.0)
PUSH = lambda x=960, y=540, s=1.08: (x, y, s)
WIDE = (960, 655, 1.3)          # appart en entier (logement x 300-1620 y 400-910)


def PA(at=None, expr=None, pose=None, bulle=None, x=170, s=1.05, flip=False, out=None):
    """Paul (h, 17/11 « 2A ») : expr/pose = [(heure, valeur)…] ; bulle = [(heure, texte, fin)]."""
    d = {"x": x, "s": s}
    if at is not None:
        d["at"] = at
    if out is not None:
        d["out"] = out
    if flip:
        d["flip"] = True
    if expr:
        d["expr"] = [{"at": a, "v": v} for a, v in expr]
    if pose:
        d["pose"] = [{"at": a, "v": v} for a, v in pose]
    if bulle:
        d["bulle"] = [{"at": a, "text": tx, **({"out": o} if o is not None else {})} for a, tx, o in bulle]
    return d


# classement : du plus cher (haut, n° 1 sous le drap) au moins cher ; euros = kWh ADEME × 0,2001 € (sources.md S34)
RANG = [("frigo", "frigo combiné", 65), ("plaques", "plaques", 36), ("seche_linge", "sèche-linge", 36), ("tele", "télé", 30),
        ("lave_vaisselle", "lave-vaisselle", 28), ("four", "four", 27), ("box", "box internet", 18)]


def rang(vus, at, step=0.0, max_=70, reveal_at=None, title=None):
    """`vus` : noms des appareils déjà classés (les autres restent des lignes vides « ? »)."""
    its = []
    for i, (ic, lab, eur) in enumerate(RANG):
        if ic in vus:
            its.append({"icon": ic, "label": lab, "euros": eur, "at": round(at + step * i, 3)})
        else:
            its.append({"icon": "question", "label": "", "at": round(at, 3)})
    d = {"items": its, "max": max_, "drape": {"at": at, "label": "ballon d'eau chaude", "icon": "ballon", "euros": 250, **({"reveal_at": reveal_at} if reveal_at is not None else {})}}
    if title:
        d["title"] = title
    return d


# ================================================================ c1 : combien d'appareils
k = "c1p1s1"
P(k, "appart", cam(k, (560, 700, 1.7), (620, 690, 1.9)), lights_off_at=T(k, 1, 0.3), leds=T(k, 2), night=1)
k = "c1p1s2"
P(k, "appart", cam(k, (960, 655, 1.45), (960, 655, 1.3)), lights=False, leds=True, night=1)
k = "c1p1s3"
P(k, "appart", cam(k, (560, 720, 2.2), (980, 660, 2.0), d=END(k) - T(k, 0)), lights=False, leds=True,
  focus=[{"id": "box", "at": T(k, 0), "out": T(k, 1)}, {"id": "tele", "at": T(k, 1), "out": T(k, 2)}, {"id": "four", "at": T(k, 2)}])
k = "c1p1s4"
P(k, "appart", cam(k, WIDE, (960, 650, 1.36)), lights=False, leds=True,
  tags=[{"id": "box", "at": T(k, 1), "text": "18 €"}, {"id": "tele", "at": T(k, 1, 0.3), "text": "30 €"}, {"id": "four", "at": T(k, 1, 0.6), "text": "27 €"},
        {"id": "frigo", "at": T(k, 2), "text": "65 €"}, {"id": "lave_linge", "at": T(k, 2, 0.3), "text": "?"}])
k = "c1p1s5"
P(k, "reaction", cam(k, Z, PUSH()), mot="combien ?", mot_at=T(k, 2), paul=PA(at=T(k, 0, 0.1), expr=[(T(k, 0, 0.1), "malin")], s=1.6))
k = "c1p1s6"
P(k, "pictos", cam(k, Z, PUSH(960, 540, 1.04)), title="Bonjour à tous", title_at=T(k, 0),
  items=items(k, ("maison", None, 0, {"s": 1.6})), paul=PA(at=T(k, 0), expr=[(T(k, 0), "content")], pose=[(T(k, 0), "montre")], x=1560, s=1.1, flip=True))
k = "c1p2s1"
P(k, "reaction", cam(k, Z, PUSH()), mot="petit test", mot_at=T(k, 1), paul=PA(at=T(k, 0), expr=[(T(k, 0), "malin")], pose=[(T(k, 1), "montre")], s=1.6))
k = "c1p2s2"
P(k, "appart", cam(k, (700, 700, 1.2), (1000, 700, 1.2), d=END(k) - T(k, 0)), night=0, leds=True,
  count=[{"id": "tele", "at": T(k, 1)}, {"id": "box", "at": T(k, 1, 0.5)}, {"id": "console", "at": T(k, 2)}, {"id": "lampe", "at": T(k, 2, 0.5)},
         {"id": "chargeur", "at": T(k, 3)}, {"id": "four", "at": T(k, 3, 0.6)}, {"id": "frigo", "at": T(k, 3, 1.1)}],
  paul=PA(at=T(k, 0), expr=[(T(k, 0), "neutre")], pose=[(T(k, 1), "montre")], x=150, s=1.0))
k = "c1p2s3"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("chargeur", "chargeurs", 0), ("lampe", "lampe de chevet", 1), ("reveil", "radio-réveil", 2), ("brosse", "brosse à dents", 3)))
k = "c1p2s4"
P(k, "citation", cam(k, Z, PUSH(940, 560, 1.05)), at=T(k, 0, -0.2), source="ADEME, guide « Réduire sa facture d'électricité »",
  quote="Les Français pensent posséder une trentaine d'appareils électriques.", sub="enquête citée par l'agence, éd. déc. 2024", icon="silhouettes")
k = "c1p2s5"
P(k, "appart", cam(k, (960, 655, 1.5), (960, 655, 1.3)), night=0, leds=True, many_at=T(k, 1), label={"text": "PRÈS DE CENT", "at": T(k, 2), "x": 960, "y": 460},
  paul=PA(at=T(k, 0), expr=[(T(k, 2), "surpris")], x=150, s=1.0))
k = "c1p2s6"
P(k, "appart", cam(k, WIDE, (960, 650, 1.35)), night=0, leds=True, many_at=0, dim_at=T(k, 0, 0.6),
  paul=PA(expr=[(T(k, 1), "inquiet")], pose=[(T(k, 1), "tete")], x=150, s=1.0))
k = "c1p3s1"
P(k, "classement", cam(k, Z, PUSH(960, 540, 1.03)), **rang([], T(k, 0), title="Du moins cher au plus cher"))
k = "c1p3s2"
P(k, "appart", cam(k, (1300, 680, 1.6), (1525, 670, 2.3), d=END(k) - T(k, 0)), night=0.4, leds=True, focus=[{"id": "placard", "at": T(k, 2)}],
  paul=PA(at=T(k, 0), expr=[(T(k, 1), "malin")], x=150, s=1.0))
k = "c1p3s3"
P(k, "pictos", cam(k, Z, PUSH()), title="Les mesures de l'ADEME", items=items(k, ("batiment", "l'agence", 1), ("wattmetre", "chaque appareil", 2), ("maison", "chez des Français", 3)))
k = "c1p3s4"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("eclair", "kilowattheures", 0), ("euro", "en euros", 0, {"at": T(k, 0, 1.0)}), ("facture", "prix de 2026", 1)))
k = "c1p3s5"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("radiateur_elec", "le chauffage", 0), ("horloge", "plus tard", 1), ("maison", "une installation", 2)))
k = "c1p3s6"
P(k, "appart", cam(k, (560, 720, 1.4), (560, 740, 2.4), d=END(k) - T(k, 0)), night=1, lights=False, leds=True, focus=[{"id": "tele", "at": T(k, 1)}])

# ================================================================ c2 : la veille et la box
# v2 « papier enrichi » (h, 19/11 ; docs/chaine_fr/percer_longue_fr_2026-11-19.md §5.2) : pièces pleines (scène
# `situation`) et Paul en pied qui fait l'action ; pictos ≤ 25 %, plan ≤ 4 s
def SIT(key, decor, light, c=None, at=None, **kw):
    return P(key, "situation", c, at=at, decor=decor, light=light, **kw)


def PP(x, at=None, expr=None, arm=None, tient=None, bulle=None, s=1.15, flip=False, assis=None, out=None):
    """Paul en pied : x nombre ou [(heure, x)…] ; expr/arm = [(heure, valeur)…] ; tient = (icône, heure[, fin, échelle])."""
    d = {"x": x if not isinstance(x, list) else [{"at": a, "v": v, "dur": du} for a, v, du in x], "s": s}
    for kk, vv in (("at", at), ("out", out), ("assis", assis)):
        if vv is not None:
            d[kk] = vv
    if flip:
        d["flip"] = True
    if expr:
        d["expr"] = [{"at": a, "v": v} for a, v in expr]
    if arm:
        d["arm"] = [{"at": a, "v": v} for a, v in arm]
    if tient:
        d["tient"] = {"icon": tient[0], "at": tient[1], **({"out": tient[2]} if len(tient) > 2 and tient[2] is not None else {}), **({"s": tient[3]} if len(tient) > 3 else {})}
    if bulle:
        d["bulle"] = [{"at": a, "text": tx, **({"out": o} if o is not None else {})} for a, tx, o in bulle]
    return d


k = "c2p1s1"   # la télé qu'on éteint à la télécommande : le voyant rouge reste
SIT(k, "salon", "nuit", cam(k, (960, 560, 1.0), (900, 560, 1.08)), tv_on=True, tv_off_at=T(k, 0, 0.9),
    props=[{"icon": "tele", "anchor": "tele", "s": 0.001, "led": True, "led_dx": 0, "led_dy": 0, "at": 0, "dx": 175, "dy": 105}],
    paul=PP(1250, expr=[(0, "neutre"), (T(k, 1), "inquiet")], arm=[(0, "tend")], tient=("telecommande", 0, None, 0.35), flip=True))
k = "c2p1s2"
P(k, "reaction", cam(k, Z, PUSH()), mot="ça ruine !", mot_at=T(k, 0, 0.3), paul=PA(at=T(k, 0), expr=[(T(k, 0), "surpris")], s=1.6))
SIT(k, "salon", "nuit", cam(k, (680, 590, 2.2), (680, 590, 2.4)), at=T(k, 1, -0.2), tv_on=False,
    props=[{"icon": "tele", "anchor": "tele", "s": 0.001, "led": True, "at": 0, "dx": 175, "dy": 105}],
    tags=[{"text": "rien ?", "x": 600, "y": 520, "at": T(k, 3)}])
k = "c2p1s3"
P(k, "reaction", cam(k, Z, PUSH(900, 540, 1.06)), mot="à moitié", mot_at=T(k, 2), mot_color="ink",
  paul=PA(at=T(k, 0), expr=[(T(k, 0), "malin")], pose=[(T(k, 1), "tete")], x=620, s=1.6))
k = "c2p2s1"   # la machine à expresso jamais débranchée
SIT(k, "cuisine", "jour", cam(k, (900, 560, 1.0), (760, 600, 1.12)),
    props=[{"icon": "expresso", "anchor": "expresso", "s": 0.75, "led": "#4E8F5A", "led_dx": 40, "led_dy": -70, "at": 0, "dy": -10}],
    paul=PP([(0, 1300, 0.01), (T(k, 0, 0.1), 980, 1.6)], expr=[(0, "neutre"), (T(k, 1), "malin")], arm=[(0, "repos"), (T(k, 1, -0.2), "montre")], flip=True))
k = "c2p2s2"
SIT(k, "cuisine", "jour", cam(k, (640, 580, 1.5), (620, 600, 1.7)), dark_at=T(k, 2, -0.1),
    props=[{"icon": "expresso", "anchor": "expresso", "s": 0.75, "led": "#4E8F5A", "led_dx": 40, "led_dy": -70, "at": 0, "dy": -10}],
    tags=[{"text": "jour et nuit", "x": 640, "y": 330, "at": T(k, 2)}])
k = "c2p2s3"
P(k, "chiffre", cam(k, Z, PUSH()), value="quelques €", label="par an, pour une veille seule", bar=0.05, fill_at=T(k, 1))
k = "c2p2s4"
P(k, "reaction", cam(k, Z, PUSH()), mot="pas ruiné", mot_at=T(k, 1), mot_color="ink", paul=PA(at=T(k, 0), expr=[(T(k, 0), "content")], s=1.6))
P(k, "appart", cam(k, (960, 655, 1.35), (960, 655, 1.25), key2=k), at=T(k, 2, -0.2), night=1, lights=False, leds=True)
k = "c2p2s5"   # le décodeur, la console, l'imprimante, la barre de son, les enceintes
SIT(k, "meuble_tv", "soir", cam(k, (960, 560, 1.0), (960, 560, 1.04)),
    props=[{"icon": "decodeur", "anchor": "decodeur", "s": 0.9, "at": T(k, 0), "led": True, "led_dx": 70, "led_dy": 0},
           {"icon": "console", "anchor": "console", "s": 0.001, "at": T(k, 1)}],
    count=[{"x": 1420, "y": 650, "n": 1, "at": T(k, 0, 0.2)}, {"x": 490, "y": 650, "n": 2, "at": T(k, 1, 0.1)}],
    paul=PP(960, expr=[(0, "neutre")], arm=[(0, "repos"), (T(k, 0), "tend")]))
SIT(k, "bureau", "soir", cam(k, (1250, 600, 1.3), (1300, 600, 1.35)), at=T(k, 2, -0.2),
    props=[{"icon": "imprimante", "anchor": "imprimante", "s": 0.8, "at": 0, "led": "#4E8F5A", "led_dx": 66, "led_dy": -10}],
    count=[{"x": 1330, "y": 440, "n": 3, "at": T(k, 2, 0.1)}])
SIT(k, "meuble_tv", "soir", cam(k, (960, 640, 1.15), (960, 640, 1.2)), at=T(k, 3, -0.2),
    props=[{"icon": "barre_son", "anchor": "barre_son", "s": 1.6, "at": 0, "led": "#FFFFFF", "led_dx": 86, "led_dy": 0},
           {"icon": "enceinte", "anchor": "enceinte_g", "s": 0.9, "at": T(k, 4)}, {"icon": "enceinte", "anchor": "enceinte_d", "s": 0.9, "at": T(k, 4, 0.15)}],
    count=[{"x": 960, "y": 560, "n": 4, "at": T(k, 3, 0.1)}, {"x": 330, "y": 600, "n": 5, "at": T(k, 4, 0.2)}])
k = "c2p3s1"
P(k, "appart", cam(k, (960, 655, 1.3), (960, 655, 1.4)), night=1, lights=False, leds=True)
P(k, "chiffre", cam(k, Z, PUSH()), at=T(k, 2, -0.2), value="80 €", label="par an, foyers très équipés", bar=0.32, fill_at=T(k, 2, 0.6))
k = "c2p3s2"   # un plein de courses
SIT(k, "entree", "jour", cam(k, (1000, 560, 1.0), (1040, 560, 1.06)),
    paul=PP([(0, 1700, 0.01), (T(k, 0), 1100, 1.4)], expr=[(0, "neutre"), (T(k, 2), "inquiet")], arm=[(0, "tient")], tient=("magasin", 0, None, 0.4), flip=True,
            bulle=[(T(k, 1), "un plein de courses", None)]),
    tags=[{"text": "≈ 80 €", "x": 620, "y": 360, "at": T(k, 1, 0.3)}])
k = "c2p3s3"
P(k, "veille", cam(k, (870, 520, 1.1), (870, 520, 1.0)), flux_at=T(k, 1), parts_at=[T(k, 2, 0.2), T(k, 2, 0.5), T(k, 2, 0.8)])
k = "c2p3s4"
P(k, "veille", cam(k, (700, 480, 1.3), (1050, 480, 1.3), d=END(k) - T(k, 0)), flux_at=0, parts_at=[T(k, 0), T(k, 1), T(k, 2)], remote_at=T(k, 3))
k = "c2p3s5"   # la console : la partie, puis la mise à jour la nuit
SIT(k, "salon", "soir", cam(k, (1100, 600, 1.1), (1140, 600, 1.15)), tv_on=True,
    props=[{"icon": "console", "anchor": "console", "s": 0.45, "at": 0, "led": "#4F8FB0", "led_dx": 16, "led_dy": -70}],
    paul=PP(1260, assis=True, expr=[(0, "content")], arm=[(0, "tient")], tient=("manette", 0, None, 0.4), s=1.05))
SIT(k, "salon", "soir", cam(k, (800, 600, 1.05), (760, 600, 1.1)), at=T(k, 2, -0.2), tv_on=True, tv_off_at=T(k, 2, 1.0),
    props=[{"icon": "console", "anchor": "console", "s": 0.45, "at": 0, "led": "#4F8FB0", "led_dx": 16, "led_dy": -70}],
    paul=PP([(0, 1200, 0.01), (T(k, 2, 0.6), 1500, 1.4)], expr=[(0, "neutre"), (T(k, 2, 0.6), "content")], arm=[(0, "repos")]),
    tags=[{"text": "prête à reprendre", "x": 360, "y": 560, "at": T(k, 2, 0.4)}])
SIT(k, "salon", "nuit", cam(k, (420, 640, 1.6), (380, 660, 1.75)), at=T(k, 3, -0.2),
    props=[{"icon": "console", "anchor": "console", "s": 0.45, "at": 0, "led": "#4F8FB0", "led_dx": 16, "led_dy": -70, "glow": "#4F8FB0", "pulse_at": T(k, 3, 0.3)}],
    tags=[{"text": "mise à jour", "x": 380, "y": 520, "at": T(k, 3, 0.5)}])
k = "c2p3s6"   # la plus grande partie de l'énergie d'une console part en veille
SIT(k, "meuble_tv", "nuit", cam(k, (560, 700, 1.4), (520, 720, 1.55)),
    props=[{"icon": "console", "anchor": "console", "s": 0.9, "at": 0, "led": "#4F8FB0", "led_dx": 16, "led_dy": -70, "glow": "#4F8FB0"}])
P(k, "chiffre", cam(k, Z, PUSH()), at=T(k, 2, -0.2), value="veille", label="de l'énergie d'une console", pie=0.7, fill_at=T(k, 2, 0.4), size=170)
P(k, "reaction", cam(k, Z, PUSH()), at=T(k, 4, -0.2), mot="pas en jouant", mot_at=T(k, 4, 0.2), paul=PA(at=T(k, 4, -0.2), expr=[(T(k, 4), "surpris")], s=1.6))
k = "c2p3s7"   # les rubans de LED sous les meubles
SIT(k, "meuble_tv", "soir", cam(k, (960, 600, 1.0), (960, 640, 1.08)), ruban_at=T(k, 1, 0.1),
    paul=PP(1720, expr=[(0, "neutre"), (T(k, 1), "malin")], arm=[(0, "repos"), (T(k, 1), "appuie")], flip=True),
    tags=[{"text": "rubans de LED", "x": 960, "y": 560, "at": T(k, 1, 0.4)}])
k = "c2p3s8"
SIT(k, "meuble_tv", "jour", cam(k, (960, 760, 1.5), (960, 780, 1.6)), ruban_at=0,
    tags=[{"text": "rien d'utile", "x": 960, "y": 650, "at": T(k, 1)}])
k = "c2p3s9"   # la multiprise à interrupteur
P(k, "reaction", cam(k, Z, PUSH()), mot="tout simple", mot_at=T(k, 1), mot_color="ink", paul=PA(at=T(k, 0), expr=[(T(k, 0), "malin")], pose=[(T(k, 1), "montre")], s=1.6))
SIT(k, "meuble_tv", "soir", cam(k, (1180, 860, 1.8), (1180, 870, 1.9)), at=T(k, 2, -0.2),
    props=[{"icon": "multiprise", "anchor": "multiprise", "s": 1.0, "at": 0, "led": True, "led_dx": 81, "led_dy": 0, "pulse_at": T(k, 2, 0.2)}])
k = "c2p3s10"  # on branche tout, un clic coupe tout
SIT(k, "meuble_tv", "soir", cam(k, (1000, 620, 1.0), (1040, 640, 1.05)), tv_on=True, tv_off_at=T(k, 3, 0.4), dark_at=T(k, 3, 0.4),
    props=[{"icon": "multiprise", "anchor": "multiprise", "s": 0.8, "at": 0, "led": True, "led_dx": 81, "led_dy": 0, "led_off_at": T(k, 3, 0.4)},
           {"icon": "console", "anchor": "console", "s": 0.001, "at": 0, "led": "#4F8FB0", "led_off_at": T(k, 3, 0.4)},
           {"icon": "decodeur", "anchor": "decodeur", "s": 0.9, "at": 0, "led": True, "led_dx": 70, "led_off_at": T(k, 3, 0.4)}],
    paul=PP([(0, 1600, 0.01), (T(k, 0), 1330, 1.0)], expr=[(0, "neutre"), (T(k, 3, 0.5), "content")], arm=[(0, "repos"), (T(k, 3), "appuie")], flip=True))
k = "c2p4s1"   # la box internet, dans l'entrée, que personne n'éteint
SIT(k, "entree", "nuit", cam(k, (900, 560, 1.0), (560, 600, 1.35), d=END(k) - T(k, 0)),
    props=[{"icon": "box", "anchor": "box", "s": 0.7, "at": 0, "led": "#4E8F5A", "led_dx": -14, "led_dy": 6}],
    paul=PP([(0, 1500, 0.01), (T(k, 0, 0.2), 1100, 2.2)], expr=[(0, "neutre")], arm=[(0, "repos")], flip=True, out=T(k, 2)))
k = "c2p4s2"
SIT(k, "entree", "jour", cam(k, (620, 560, 1.15), (640, 560, 1.2)),
    paul=PP(760, expr=[(0, "neutre"), (T(k, 1), "malin")], arm=[(0, "tient")], tient=("box", 0, None, 0.4), flip=True, bulle=[(T(k, 1, 0.3), "presque rien ?", None)]))
k = "c2p4s3"   # mesurée : 18 € par an
SIT(k, "entree", "jour", cam(k, (560, 600, 1.2), (560, 600, 1.25)),
    props=[{"icon": "box", "anchor": "box", "s": 0.7, "at": 0, "led": "#4E8F5A", "led_dx": -14, "led_dy": 6},
           {"icon": "wattmetre", "anchor": "prise", "s": 0.6, "at": T(k, 1)}],
    tags=[{"text": "≈ 18 € / an", "x": 520, "y": 380, "at": T(k, 2, 0.6)}],
    paul=PP(860, expr=[(0, "neutre"), (T(k, 2, 0.6), "surpris")], arm=[(0, "repos"), (T(k, 1), "appuie")], flip=True))
k = "c2p4s4"
SIT(k, "entree", "soir", cam(k, (500, 580, 1.6), (480, 580, 1.7)),
    props=[{"icon": "box", "anchor": "box", "s": 0.8, "at": 0, "led": "#4E8F5A", "led_dx": -14, "led_dy": 6, "glow": True}],
    tags=[{"text": "minuscule", "x": 480, "y": 420, "at": T(k, 2)}])
P(k, "pictos", cam(k, Z, PUSH()), at=T(k, 3, -0.2), items=items(k, ("box", "la box", 3), ("ampoule", "une petite ampoule", 3, {"at": T(k, 3, 0.4)})))
k = "c2p4s5"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("horloge", "toutes les heures", 0, {"spin": 2.0}), ("calendrier", "toute l'année", 1)))
SIT(k, "entree", "nuit", cam(k, (700, 580, 1.05), (600, 590, 1.15)), at=T(k, 2, -0.2),
    props=[{"icon": "box", "anchor": "box", "s": 0.7, "at": 0, "led": "#4E8F5A", "led_dx": -14, "led_dy": 6, "glow": "#4E8F5A"}],
    tags=[{"text": "même la nuit", "x": 520, "y": 400, "at": T(k, 2, 0.3)}])
k = "c2p4s6"
P(k, "regle", cam(k, Z, PUSH(960, 560, 1.04)), cards=[{"n": 1, "text": "Ce qui ne s'arrête jamais", "icon": "horloge", "at": T(k, 0)}],
  paul=PA(at=T(k, 2), expr=[(T(k, 2), "surpris")], x=1720, s=0.9, flip=True))
k = "c2p4s7"   # l'éteindre la nuit, ou une prise programmable
SIT(k, "entree", "nuit", cam(k, (640, 580, 1.1), (620, 590, 1.15)),
    props=[{"icon": "box", "anchor": "box", "s": 0.7, "at": 0, "led": "#4E8F5A", "led_dx": -14, "led_dy": 6, "led_off_at": T(k, 1, 0.6)}],
    paul=PP(780, expr=[(0, "neutre"), (T(k, 1, 0.7), "content")], arm=[(0, "repos"), (T(k, 1), "appuie")], flip=True))
SIT(k, "entree", "soir", cam(k, (580, 720, 1.5), (580, 730, 1.6)), at=T(k, 2, -0.2),
    props=[{"icon": "prise_prog", "anchor": "prise", "s": 0.7, "at": T(k, 2), "pulse_at": T(k, 3)}],
    tags=[{"text": "prise programmable", "x": 580, "y": 560, "at": T(k, 2, 0.4)}])
k = "c2p4s8"   # le téléphone fixe coupé aussi
SIT(k, "entree", "jour", cam(k, (700, 560, 1.15), (720, 560, 1.2)),
    props=[{"icon": "box", "anchor": "box", "s": 0.7, "at": 0}, {"icon": "telephone_fixe", "anchor": "telephone_fixe", "s": 0.55, "at": 0, "pulse_at": T(k, 1)}],
    paul=PP(1000, expr=[(0, "inquiet")], arm=[(0, "repos"), (T(k, 1), "montre")], flip=True, bulle=[(T(k, 0, 0.2), "attention", T(k, 1, 0.6))]))
SIT(k, "entree", "nuit", cam(k, (620, 560, 1.7), (620, 560, 1.8)), at=T(k, 2, -0.2),
    props=[{"icon": "box", "anchor": "box", "s": 0.7, "at": 0}, {"icon": "telephone_fixe", "anchor": "telephone_fixe", "s": 0.55, "at": 0}],
    tags=[{"text": "coupé aussi", "x": 620, "y": 420, "at": T(k, 2, 0.3)}])
k = "c2p4s9"   # direction la cuisine
SIT(k, "cuisine", "jour", cam(k, (700, 560, 1.0), (1000, 580, 1.1), d=END(k) - T(k, 0)),
    props=[{"icon": "four", "anchor": "four", "s": 0.55, "at": T(k, 2), "glow": True, "glow_at": T(k, 2)}],
    paul=PP([(0, 250, 0.01), (T(k, 1), 800, 2.2)], expr=[(0, "neutre"), (T(k, 3), "malin")], arm=[(0, "repos"), (T(k, 2, 0.4), "montre")]))

# ================================================================ c3 : le four et les plaques
k = "c3p1s1"
P(k, "appart", cam(k, (1000, 690, 2.3), (800, 690, 1.5), d=END(k) - T(k, 0)), night=0, oven_on=True, heat=[{"id": "four", "at": T(k, 1)}, {"id": "tele", "at": T(k, 3)}])
k = "c3p1s2"
P(k, "classement", cam(k, Z, PUSH(960, 540, 1.03)), items=[{"icon": "four", "label": "four ?", "euros": 70, "at": T(k, 1)}], max=70, title="Tout en haut ?", title_at=T(k, 1),
  paul=PA(at=T(k, 0), expr=[(T(k, 2), "malin")], x=1720, s=0.9, flip=True))
k = "c3p2s1"
P(k, "balance", cam(k, Z, PUSH(960, 560, 1.04)), left=[{"icon": "four", "at": T(k, 0)}], right=[{"icon": "pieces", "at": T(k, 2)}],
  tilt=[{"at": 0, "v": -0.6}, {"at": T(k, 2), "v": 0.15, "dur": 1}], right_label={"text": "≈ 27 € / an", "at": T(k, 2, 1.0)})
k = "c3p2s2"
P(k, "classement", cam(k, Z, PUSH(960, 540, 1.03)), **rang(["four"], T(k, 0)), pulse=[{"i": 6, "at": T(k, 0, 0.6)}])
k = "c3p2s3"
P(k, "regle", cam(k, Z, PUSH()), cards=[{"n": 1, "text": "Ce qui ne s'arrête jamais", "icon": "horloge", "at": T(k, 1), "flip_at": T(k, 2)}],
  paul=PA(at=T(k, 0), expr=[(T(k, 0), "malin")], x=1720, s=0.9, flip=True))
k = "c3p2s4"
P(k, "courbe", cam(k, Z, PUSH(960, 540, 1.04)), spike_at=T(k, 0, 0.2))
k = "c3p2s5"
P(k, "courbe", cam(k, (930, 550, 1.06), (960, 540, 1.0)), spike_at=0, line_at=None if False else None)
k = "c3p2s6"
P(k, "courbe", cam(k, Z, PUSH(960, 540, 1.05)), spike_at=0, line_at=T(k, 2), aire_at=T(k, 2, 1.4))
k = "c3p2s7"
P(k, "pictos", cam(k, Z, PUSH()), title="L'astuce du guide", items=items(k, ("four", "pyrolyse", 2), ("check", "juste après la cuisson", 3)))
k = "c3p2s8"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("thermometre", "déjà chaud", 0, {"s": 1.6}), ("check", "moins de chemin", 1)))
k = "c3p3s1"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("plaques", "plaques", 0), ("calendrier", "presque tous les jours", 2), ("pieces", "un peu plus", 3)))
k = "c3p3s2"
P(k, "casserole", cam(k, (800, 600, 1.0), (800, 580, 1.1)), gauge=False, paul=PA(at=T(k, 1), expr=[(T(k, 1), "malin")], pose=[(T(k, 1), "montre")], x=200, s=1.0))
k = "c3p3s3"
P(k, "casserole", cam(k, Z, PUSH(960, 540, 1.04)), lid_at=T(k, 0, 0.8))
k = "c3p3s4"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("casserole", "le même plat", 0, {"s": 1.6}), ("pieces", "moins cher", 1)))
k = "c3p3s5"
P(k, "casserole", cam(k, (800, 420, 1.3), (800, 520, 1.0), d=END(k) - T(k, 0)), gauge=False, arrows_at=T(k, 1))
k = "c3p3s6"
P(k, "casserole", cam(k, (1100, 760, 1.4), (1000, 700, 1.2)), lid=True, off_at=T(k, 1, 0.3), gauge=False)
k = "c3p3s7"
P(k, "pictos", cam(k, Z, PUSH()), title="Au moment d'en changer", title_at=T(k, 0),
  items=items(k, ("plaques", "induction", 1, {"check_at": T(k, 1, 0.6)}), ("plaques", "vitrocéramique", 2), ("four", "catalyse", 3, {"check_at": T(k, 3, 0.6)}), ("four", "pyrolyse", 3, {"at": T(k, 3, 1.4)})))
k = "c3p3s8"
P(k, "appart", cam(k, (1100, 690, 2.0), (1225, 680, 2.3), d=END(k) - T(k, 0)), night=0, focus=[{"id": "frigo", "at": T(k, 1)}],
  paul=PA(at=T(k, 0), expr=[(T(k, 2), "malin")], x=150, s=1.0))

# ================================================================ c4 : la télé
k = "c4p1s1"
P(k, "appart", cam(k, (560, 700, 1.6), (500, 690, 2.1)), night=0.7, tv_on=True, focus=[{"id": "tele", "at": T(k, 0, 0.5)}])
k = "c4p1s2"
P(k, "appart", cam(k, (620, 720, 1.8), (620, 720, 1.6)), night=0.9, tv_on=True, lights=False,
  paul=PA(at=T(k, 2), expr=[(T(k, 2), "neutre")], x=150, s=1.0, bulle=[(T(k, 2), "zzz…", None)]))
k = "c4p1s3"
P(k, "classement", cam(k, Z, PUSH(960, 540, 1.03)), **rang(["four", "box", "lave_vaisselle"], T(k, 0)), pulse=[{"i": 0, "at": T(k, 1)}],
  paul=PA(at=T(k, 2), expr=[(T(k, 2), "malin")], x=1760, s=0.8, flip=True))
k = "c4p2s1"
P(k, "balance", cam(k, Z, PUSH(960, 560, 1.04)), left=[{"icon": "tele", "at": T(k, 1)}], right=[{"icon": "pieces", "at": T(k, 2)}],
  tilt=[{"at": 0, "v": -0.6}, {"at": T(k, 2), "v": 0.1, "dur": 1}], right_label={"text": "≈ 30 € / an", "at": T(k, 2, 1.0)})
k = "c4p2s2"
P(k, "classement", cam(k, Z, PUSH(960, 540, 1.03)), items=[{"icon": "tele", "label": "télé", "euros": 30, "at": T(k, 0)}, {"icon": "box", "label": "box", "euros": 18, "at": T(k, 1)}], max=40,
  title="Plus que la box", title_at=T(k, 0, 0.3))
k = "c4p2s3"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("tele", "petite", 1, {"s": 0.9}), ("tele", "immense", 2, {"s": 2.0})), paul=PA(at=T(k, 0), expr=[(T(k, 2), "surpris")], x=1680, s=0.9, flip=True))
k = "c4p2s4"
P(k, "balance", cam(k, Z, PUSH(960, 560, 1.04)), left=[{"icon": "tele", "at": T(k, 2), "s": 1.4}],
  right=[{"icon": "tele", "at": T(k, 3)}, {"icon": "tele", "at": T(k, 3, 0.3)}, {"icon": "tele", "at": T(k, 3, 0.6)}, {"icon": "tele", "at": T(k, 3, 0.9)}],
  tilt=[{"at": 0, "v": -0.7}, {"at": T(k, 3, 1.0), "v": 0, "dur": 1}])
k = "c4p3s1"
P(k, "ecran", cam(k, Z, PUSH(960, 520, 1.04)), grid_at=None, big_at=T(k, 1))
k = "c4p3s2"
P(k, "ecran", cam(k, Z, PUSH(960, 520, 1.03)), big_at=0, diag_at=T(k, 0), w_at=T(k, 1), h_at=T(k, 2))
k = "c4p3s3"
P(k, "ecran", cam(k, Z, PUSH(960, 520, 1.04)), big_at=0, grid_at=T(k, 2, -0.2), fill_at=T(k, 2, 0.4))
k = "c4p3s4"
P(k, "ecran", cam(k, (960, 470, 1.15), (960, 500, 1.05)), big_at=0, grid_at=0, fill_at=T(k, 0))
k = "c4p3s5"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("tele", "en double", 1), ("ordinateur", None, 1, {"at": T(k, 1, 0.5)}), ("tele", "voire en triple", 2), ("ordinateur", None, 2, {"at": T(k, 2, 0.4)})))
k = "c4p4s1"
P(k, "appart", cam(k, (500, 690, 2.4), (500, 690, 2.2)), night=0.9, tv_on=True, lights=False)
k = "c4p4s2"
P(k, "appart", cam(k, (620, 720, 1.8), (560, 720, 2.0)), night=1, tv_on=True, lights=False, leds=True, off_at=T(k, 3, 0.2))
k = "c4p4s3"
P(k, "pictos", cam(k, Z, PUSH()), title="Au moment d'en changer", title_at=T(k, 0), items=items(k, ("magasin", None, 0), ("tele", "la taille", 1, {"s": 1.6}), ("balance", "pèse lourd", 2)))
k = "c4p4s4"
P(k, "regle", cam(k, Z, PUSH()), cards=[{"n": 1, "text": "Ce qui ne s'arrête jamais", "icon": "horloge", "at": T(k, 0)}, {"n": 2, "text": "Ce qui coûte, c'est la chaleur", "icon": "lave_linge", "at": T(k, 0, 0.4), "blur": True}])

# ================================================================ c5 : les machines
k = "c5p1s1"
P(k, "machine", cam(k, (720, 590, 1.15), (720, 590, 1.0)), spin=[{"at": 0, "v": 0.5}, {"at": T(k, 2), "v": 1.5}, {"at": T(k, 3), "v": 4, "dur": 1}], water=True, temp=[{"at": 0, "v": 30}])
k = "c5p1s2"
P(k, "machine", cam(k, (900, 760, 1.6), (900, 760, 1.8)), spin=[{"at": 0, "v": 0.5}], temp=[{"at": 0, "v": 30}],
  paul=PA(at=T(k, 0), expr=[(T(k, 2), "malin")], x=1700, s=1.0, flip=True, bulle=[(T(k, 2), "le moteur ?", None)]))
k = "c5p2s1"
P(k, "machine", cam(k, Z, PUSH(960, 540, 1.04)), spin=[{"at": 0, "v": 0.5}], temp=[{"at": 0, "v": 30}, {"at": T(k, 3), "v": 60, "dur": 1.2}],
  bars_at=None)
k = "c5p2s2"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("lave_linge", "30°", 1), ("lave_linge", "60°", 1, {"at": T(k, 1, 0.3)})), title="Le même tambour", title_at=T(k, 1))
k = "c5p2s3"
P(k, "machine", cam(k, (720, 740, 1.4), (720, 700, 1.25)), spin=[{"at": 0, "v": 0.5}], water_at=T(k, 0), temp=[{"at": 0, "v": 20}, {"at": T(k, 1), "v": 60, "dur": 2}])
k = "c5p3s1"
P(k, "regle", cam(k, Z, PUSH()), cards=[{"n": 1, "text": "Ce qui ne s'arrête jamais", "icon": "horloge", "at": T(k, 0)}, {"n": 2, "text": "Ce qui coûte, c'est la chaleur", "icon": "lave_linge", "at": T(k, 0, 0.3), "blur": True, "unblur_at": T(k, 3)}])
k = "c5p3s2"
P(k, "machine", cam(k, (1100, 560, 1.0), (1000, 560, 1.06)), spin=[{"at": 0, "v": 0.8}], temp=[{"at": 0, "v": 60}], bars_at=T(k, 0), bars2_at=T(k, 2))
k = "c5p3s3"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("lave_vaisselle", "la même chose", 1, {"s": 1.8})), paul=PA(at=T(k, 0), expr=[(T(k, 1), "content")], x=200, s=1.0))
k = "c5p3s4"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("lave_vaisselle", "programme éco", 0, {"check_at": T(k, 1)}), ("lave_vaisselle", "intensif", 2, {"bar_at": T(k, 2, 0.5)})))
k = "c5p3s5"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("lave_vaisselle", "seulement plein", 0, {"check_at": T(k, 0, 1.0)}), ("mitigeur", "pas de rinçage", 1, {"bar_at": T(k, 1, 0.8)}), ("assiette", "une brosse suffit", 2)))
k = "c5p4s1"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("seche_linge", "sèche-linge", 0), ("thermometre", "il chauffe", 3), ("horloge", "longtemps", 5, {"spin": 1.0})))
k = "c5p4s2"
P(k, "machine", cam(k, Z, PUSH(960, 540, 1.04)), spin=[{"at": 0, "v": 1}, {"at": T(k, 3), "v": 5, "dur": 1}], temp=[{"at": 0, "v": 20}], essorage_at=T(k, 3, 0.5),
  paul=PA(at=T(k, 1), expr=[(T(k, 1), "neutre")], x=1700, s=0.9, flip=True))
k = "c5p4s3"
P(k, "machine", cam(k, (1100, 560, 1.0), (1000, 560, 1.06)), spin=[{"at": 0, "v": 5}], temp=[{"at": 0, "v": 20}, {"at": T(k, 2), "v": 60}], essorage_at=0, bars_at=T(k, 0), bars2_at=T(k, 2), vapeur_at=T(k, 2))
k = "c5p4s4"
P(k, "pictos", cam(k, Z, PUSH()), title="Au moment d'en changer", title_at=T(k, 0), items=items(k, ("seche_linge", "pompe à chaleur", 1), ("check", "sonde d'humidité", 2)))
k = "c5p4s5"
P(k, "pictos", cam(k, Z, PUSH()), title="Le geste du jour", title_at=T(k, 0), items=items(k, ("lave_linge", "machines pleines", 2), ("check", "éco, basse température", 3), ("etendoir", "à l'air libre", 4)))
k = "c5p4s6"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("document", "heures creuses", 0), ("lune", "la nuit", 1), ("euro", "moins cher", 2)))
k = "c5p4s7"
P(k, "appart", cam(k, (1100, 690, 1.8), (1225, 680, 2.4), d=END(k) - T(k, 0)), night=0.6, focus=[{"id": "frigo", "at": T(k, 2)}],
  paul=PA(at=T(k, 0), expr=[(T(k, 3), "surpris")], x=150, s=1.0))

# ================================================================ c6 : le frigo
k = "c6p1s1"
P(k, "appart", cam(k, (1225, 690, 2.4), (1225, 680, 2.0)), night=1, lights=False, leds=True, focus=[{"id": "frigo", "at": 0}])
k = "c6p1s2"
P(k, "reaction", cam(k, Z, PUSH()), mot="combien ?", mot_at=T(k, 1), paul=PA(at=T(k, 0), expr=[(T(k, 1), "malin")], s=1.6))
k = "c6p2s1"
P(k, "balance", cam(k, Z, PUSH(960, 560, 1.04)), left=[{"icon": "frigo", "at": T(k, 0)}], right=[{"icon": "pieces", "at": T(k, 2)}, {"icon": "pieces", "at": T(k, 2, 0.3)}],
  tilt=[{"at": 0, "v": -0.6}, {"at": T(k, 2), "v": 0.3, "dur": 1}], right_label={"text": "≈ 65 € / an", "at": T(k, 2, 1.0)})
k = "c6p2s2"
P(k, "classement", cam(k, Z, PUSH(960, 540, 1.03)), items=[{"icon": "frigo", "label": "frigo combiné", "euros": 65, "at": T(k, 0)}, {"icon": "congelateur", "label": "congélateur", "euros": 59, "at": T(k, 1)},
  {"icon": "four", "label": "four", "euros": 27, "at": T(k, 0, 0.4)}], max=70)
k = "c6p2s3"
P(k, "regle", cam(k, Z, PUSH()), cards=[{"n": 1, "text": "Ce qui ne s'arrête jamais", "icon": "frigo", "at": T(k, 1)}], paul=PA(at=T(k, 0), expr=[(T(k, 0), "malin")], x=1720, s=0.9, flip=True))
k = "c6p2s4"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("lune_soleil", "ni le jour, ni la nuit", 0), ("valise", "ni en vacances", 2), ("frigo", None, 2, {"at": T(k, 2, 0.5)})))
k = "c6p3s1"
P(k, "frigo", cam(k, (860, 520, 1.15), (960, 540, 1.0)), open_at=T(k, 0), flow_at=T(k, 2), paul=PA(at=T(k, 1), expr=[(T(k, 2), "surpris")], x=180, s=1.0))
k = "c6p3s2"
P(k, "frigo", cam(k, (900, 560, 1.0), (1180, 520, 1.25), d=END(k) - T(k, 0)), flow_at=0, grille_at=T(k, 2))
k = "c6p3s3"
P(k, "frigo", cam(k, (1200, 560, 1.4), (1200, 540, 1.3)), flow_at=0, hand_at=T(k, 0, 0.3))
k = "c6p3s4"
P(k, "frigo", cam(k, (1000, 560, 1.05), (900, 600, 1.0)), flow_at=0, wall=[{"at": 0, "v": 0}, {"at": T(k, 0), "v": 1, "dur": 1}], four_at=T(k, 1))
k = "c6p3s5"
P(k, "frigo", cam(k, Z, PUSH(1000, 540, 1.05)), flow_at=0, wall=[{"at": 0, "v": 1}, {"at": T(k, 1), "v": 0, "dur": 1}], air_at=T(k, 1, 0.8))
k = "c6p3s6"
P(k, "frigo", cam(k, (700, 700, 1.3), (760, 680, 1.15)), flow_at=0, plat_at=T(k, 1))
k = "c6p4s1"
P(k, "reaction", cam(k, Z, PUSH()), mot="petit test", mot_at=T(k, 0, 0.4), paul=PA(at=T(k, 0), expr=[(T(k, 0), "malin")], pose=[(T(k, 0, 0.3), "montre")], s=1.6))
k = "c6p4s2"
P(k, "frigo", cam(k, (860, 290, 2.0), (860, 280, 2.3)), givre=[{"at": 0, "v": 0.6}], open_at=T(k, 0))
k = "c6p4s3"
P(k, "chiffre", cam(k, Z, PUSH()), value="3 mm", label="de givre : on dégivre", bar=0.3, fill_at=T(k, 1))
k = "c6p4s4"
P(k, "frigo", cam(k, (860, 300, 1.9), (960, 540, 1.0), d=END(k) - T(k, 0)), givre=[{"at": 0, "v": 0.6}, {"at": T(k, 0), "v": 1}], manteau_at=T(k, 1), moteur=[{"at": 0, "v": 0.4}, {"at": T(k, 3), "v": 1}])
k = "c6p4s5"
P(k, "pictos", cam(k, Z, PUSH()), title="Au moment d'en changer", title_at=T(k, 0), items=items(k, ("frigo", "américain", 1, {"s": 1.6}), ("neige", "des glaçons", 2), ("pieces", "beaucoup plus", 3)))
k = "c6p4s6"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("frigo", "trop grand", 0, {"s": 2.2}), ("verre", "du vide", 1)))
k = "c6p4s7"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("question", None, 1), ("question", None, 1, {"at": T(k, 1, 0.3)}), ("frigo", "le frigo", 2, {"s": 0.9})),
  paul=PA(at=T(k, 0), expr=[(T(k, 0), "surpris")], x=1720, s=0.9, flip=True))
k = "c6p4s8"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("piscine", "pompe de piscine", 0), ("aquarium", "aquarium chauffé", 2), ("frigo", "moins cher", 3, {"s": 0.8})))
k = "c6p4s9"
P(k, "classement", cam(k, Z, PUSH(960, 540, 1.03)), **rang(["four", "box", "lave_vaisselle", "tele", "plaques", "seche_linge", "frigo"], T(k, 0)),
  hors={"icon": "radiateur_elec", "label": "chauffage", "at": T(k, 2)})

# ================================================================ c7 : le chauffage
k = "c7p1s1"
P(k, "hiver", cam(k, (960, 560, 1.15), (960, 540, 1.0)), temp=[{"at": 0, "v": 20}], fuite_at=99999)
k = "c7p1s2"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("radiateur_elec", "électrique", 0), ("chaudiere", "chaudière", 1), ("poele", "poêle", 1, {"at": T(k, 1, 0.5)})))
k = "c7p1s3"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("radiateur_elec", None, 0, {"s": 1.6}), ("question", "combien ?", 1)))
k = "c7p1s4"
P(k, "chiffre", cam(k, Z, PUSH()), value="860 €", label="par an, maison chauffée à l'électricité", bar=1.0, fill_at=T(k, 1))
k = "c7p2s1"
P(k, "hiver", cam(k, (1500, 420, 1.3), (1300, 480, 1.1)), temp=[{"at": 0, "v": 20}, {"at": T(k, 2), "v": 19, "dur": 1}], fuite_at=99999,
  paul=PA(at=T(k, 0), expr=[(T(k, 3), "content")], x=170, s=1.0))
k = "c7p2s2"
P(k, "balance", cam(k, Z, PUSH(960, 560, 1.04)), left=[{"icon": "thermostat", "at": T(k, 1)}], right=[{"icon": "frigo", "at": T(k, 3)}], tilt=[{"at": 0, "v": -0.5}, {"at": T(k, 3), "v": 0.05, "dur": 1}],
  left_label={"text": "1 degré", "at": T(k, 1, 0.5)}, right_label={"text": "un frigo", "at": T(k, 3, 0.5)})
k = "c7p2s3"
P(k, "hiver", cam(k, Z, PUSH(960, 540, 1.04)), temp=[{"at": 0, "v": 20}], fuite_at=T(k, 1))
k = "c7p2s4"
P(k, "hiver", cam(k, Z, PUSH(960, 540, 1.04)), temp=[{"at": 0, "v": 20}, {"at": T(k, 0), "v": 19, "dur": 1}, {"at": T(k, 1), "v": 15, "dur": 1.5}, {"at": T(k, 3), "v": 19, "dur": 1}], fuite_at=0)
k = "c7p2s5"
P(k, "hiver", cam(k, (760, 560, 1.4), (760, 600, 1.2)), temp=[{"at": 0, "v": 19}], fuite_at=0, humide_at=T(k, 2), courant_at=T(k, 3),
  paul=PA(at=T(k, 0), expr=[(T(k, 0), "inquiet")], x=170, s=1.0))
k = "c7p2s6"
P(k, "hiver", cam(k, Z, PUSH(960, 540, 1.04)), temp=[{"at": 0, "v": 19}, {"at": T(k, 1), "v": 23, "dur": 1.2}], fuite_at=0, humide_at=0, courant_at=0, coins_at=T(k, 3))
k = "c7p3s1"
P(k, "pictos", cam(k, Z, PUSH()), title="Le geste du jour", title_at=T(k, 0), items=items(k, ("thermostat", "un degré de moins", 2), ("lune", "la nuit, dans les chambres", 3)))
k = "c7p3s2"
P(k, "hiver", cam(k, (960, 520, 1.15), (960, 540, 1.0)), temp=[{"at": 0, "v": 19}], fuite_at=0, volets_at=T(k, 1))
k = "c7p3s3"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("radiateur", "vieux convecteur", 0), ("thermometre", "l'air monte", 2), ("radiateur_elec", "plus régulier", 3, {"check_at": T(k, 3, 0.8)})))
k = "c7p3s4"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("document", "le guide", 1), ("radiateur_elec", "chauffage", 1, {"at": T(k, 1, 0.5)}), ("question", "un autre poste", 2)),
  paul=PA(at=T(k, 3), expr=[(T(k, 3), "malin")], x=1720, s=0.9, flip=True))

# ================================================================ c8 : le ballon
k = "c8p1s1"
P(k, "classement", cam(k, Z, PUSH(960, 520, 1.05)), **rang(["four", "box", "lave_vaisselle", "tele", "plaques", "seche_linge", "frigo"], 0), pulse=[{"i": 0, "at": T(k, 2)}])
k = "c8p1s2"
P(k, "appart", cam(k, (960, 655, 1.35), (1525, 670, 1.9), d=END(k) - T(k, 0)), night=1, lights=False, leds=True)
k = "c8p1s3"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("porte", "un placard", 0), ("lave_linge", "une buanderie", 1), ("garage", "un garage", 2)))
k = "c8p1s4"
P(k, "appart", cam(k, (1525, 670, 2.4), (1525, 660, 2.2)), night=0.6, placard_open_at=T(k, 0, 0.3), heat=[{"id": "ballon", "at": T(k, 2)}])
k = "c8p1s5"
P(k, "classement", cam(k, (960, 510, 1.06), (960, 520, 1.0), d=END(k) - T(k, 0) + 1.0), **rang(["four", "box", "lave_vaisselle", "tele", "plaques", "seche_linge", "frigo"], 0, max_=250, reveal_at=T(k, 0, 0.3)))
k = "c8p2s1"
P(k, "balance", cam(k, Z, PUSH(960, 560, 1.04)), left=[{"icon": "ballon", "at": T(k, 0)}], right=[{"icon": "pieces", "at": T(k, 2, -0.3 + 0.15 * j)} for j in range(6)],
  tilt=[{"at": 0, "v": -0.6}, {"at": T(k, 2), "v": 0.1, "dur": 1.5}], right_label={"text": "≈ 250 € / an", "at": T(k, 2, 1.2)})
k = "c8p2s2"
P(k, "balance", cam(k, (960, 560, 1.0), (960, 540, 1.04), d=END(k) - T(k, 0)),
  left=[{"icon": ic, "at": T(k, j)} for j, ic in enumerate(["box", "tele", "four", "plaques", "lave_vaisselle", "seche_linge", "frigo"])],
  right=[{"icon": "ballon", "at": T(k, 10, -0.6), "s": 1.3}],
  tilt=[{"at": 0, "v": 0}, {"at": T(k, 3), "v": -0.6, "dur": 2}, {"at": T(k, 10), "v": 0.3, "dur": 1.2}],
  left_label={"text": "≈ 240 €", "at": T(k, 8)}, right_label={"text": "≈ 250 €", "at": T(k, 10)})
k = "c8p2s3"
P(k, "regle", cam(k, Z, PUSH()), cards=[{"n": 1, "text": "Ce qui ne s'arrête jamais", "icon": "horloge", "at": T(k, 0)}, {"n": 2, "text": "Ce qui coûte, c'est la chaleur", "icon": "ballon", "at": T(k, 0, 0.3)}])
k = "c8p2s4"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("douche", "chaque douche", 0), ("assiette", "chaque vaisselle", 1), ("mitigeur", "chaque lavage de mains", 2)))
k = "c8p2s5"
P(k, "ballon", cam(k, (960, 520, 1.1), (960, 540, 1.0)), chauffe=[{"at": 0, "v": 0.6}], paul=PA(at=T(k, 2), expr=[(T(k, 2), "inquiet")], x=1700, s=1.0, flip=True))
k = "c8p2s6"
P(k, "ballon", cam(k, (960, 400, 1.25), (960, 540, 1.0), d=END(k) - T(k, 0)), chauffe=[{"at": 0, "v": 0.3}], leak_at=T(k, 2))
k = "c8p3s1"
P(k, "pictos", cam(k, Z, PUSH()), title="Peu cher, selon l'agence", title_at=T(k, 1), items=items(k, ("mousseur", "mousseur", 2), ("douche", "douchette économe", 3), ("housse", "couverture isolante", 4)))
k = "c8p3s2"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("douche", "douche courte", 0), ("savon", "eau coupée", 2, {"check_at": T(k, 2, 0.6)})))
k = "c8p3s3"
P(k, "pictos", cam(k, Z, PUSH()), title="Au moment de le changer", title_at=T(k, 1), items=items(k, ("ballon", "vieux ballon", 0), ("chauffe_eau", "thermodynamique", 2, {"check_at": T(k, 3)}), ("pieces", "beaucoup moins", 3)))
k = "c8p3s4"
P(k, "reaction", cam(k, Z, PUSH()), mot="gratuit", mot_at=T(k, 3), paul=PA(at=T(k, 0), expr=[(T(k, 0), "malin"), (T(k, 3), "content")], pose=[(T(k, 0, 0.3), "montre")], s=1.6))
k = "c8p3s5"
P(k, "mitigeur", cam(k, (700, 450, 1.3), (960, 600, 1.0), d=END(k) - T(k, 0)), pos=[{"at": 0, "v": 0}], open_at=T(k, 2), verre_at=T(k, 4))
k = "c8p3s6"
P(k, "mitigeur", cam(k, (1050, 600, 1.1), (1200, 600, 1.0), d=END(k) - T(k, 0)), pos=[{"at": 0, "v": 0}], open_at=0, refroidit_at=T(k, 0), cold_in_at=T(k, 2), verre_at=0)
k = "c8p3s7"
P(k, "mitigeur", cam(k, (700, 400, 1.4), (700, 420, 1.5)), pos=[{"at": 0, "v": 0}, {"at": T(k, 1, 0.3), "v": 1, "dur": 0.6}], hand_at=T(k, 1))
k = "c8p3s8"
P(k, "appart", cam(k, WIDE, (960, 650, 1.35)), night=0.5, placard_open=True, focus=[{"id": "ballon", "at": T(k, 2)}, {"id": "frigo", "at": T(k, 3, 0.2)}, {"id": "box", "at": T(k, 3, 0.9)}],
  heat=[{"id": "ballon", "at": T(k, 2)}], leds=True)
k = "c8p3s9"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("commentaire", "quel appareil ?", 1), ("mitigeur", "quel geste ?", 2)), paul=PA(at=T(k, 0), expr=[(T(k, 0), "content")], x=200, s=1.0))
k = "c8p3s10"
P(k, "reaction", cam(k, Z, PUSH()), mot="abonne-toi", mot_at=T(k, 1), paul=PA(at=T(k, 0), expr=[(T(k, 0), "content")], pose=[(T(k, 1), "montre")], s=1.6))

# ---------------------------------------------------------------- écriture
NOUV = {"c1": "le logement en coupe, voyants allumés dans le noir : fil rouge de la vidéo", "c2": "la télé en coupe, trois parties éveillées en veille",
        "c3": "la courbe : un pic court contre une ligne sans fin ; la casserole et son couvercle", "c4": "l'écran découpé en carreaux : diagonale × 2, surface × 4",
        "c5": "le lave-linge en coupe : la résistance qui grandit de 30 à 60 degrés", "c6": "le frigo en coupe : la chaleur qui sort par la grille",
        "c7": "la maison d'hiver dont la fuite rétrécit d'un degré", "c8": "le drap retiré du n° 1 et le robinet poussé côté froid"}
for cid, plans in CH.items():
    a = segs[cid][0]
    for pl in plans:
        pl["at"] = max(0, round(pl["at"], 3))
    plans.sort(key=lambda p: p["at"])
    # plans de plus de 7,8 s : coupe franche à mi-durée vers un cadrage plus serré du même dessin (mouvement toutes les
    # 4-6 s, 5.2) ; la suite garde les animations du plan d'origine (`from_at`) et ne rejoue pas l'entrée
    long_ch = segs[cid][1] - a
    out_pl = []
    for i, pl in enumerate(plans):
        end = plans[i + 1]["at"] if i + 1 < len(plans) else long_ch
        out_pl.append(pl)
        d = end - pl["at"]
        if d <= 7.8:
            continue
        n = int(d // 6.5) + 1 if d > 13 else 2
        last = (pl.get("cam") or [{"x": 960, "y": 540, "s": 1}])[-1]
        for j in range(1, n):
            t = round(pl["at"] + d * j / n, 3)
            s0 = last.get("s", 1)   # serrer si le plan est large, desserrer s'il est déjà serré (pas de recadrage qui coupe)
            sc = round(max(1.0, min(1.3, s0 * 1.14 if s0 < 1.15 else s0 * 0.86)) * (1 if j % 2 else 0.97), 3)
            dx = (-1) ** j * 60
            cont = {k: v for k, v in pl.items() if k not in ("cam",)}
            cont.update({"at": t, "from_at": pl.get("from_at", pl["at"]),
                         "cam": [{"at": t, "x": last.get("x", 960) + dx, "y": last.get("y", 540), "s": sc},
                                 {"at": t + 0.05, "x": last.get("x", 960) + dx * 0.4, "y": last.get("y", 540), "s": round(sc * 1.03, 3), "dur": round(d / n, 2)}]})
            out_pl.append(cont)
    plans = out_pl
    # pas de papier vide en tête d'un plan de pictos : le 1er élément entre 0,25 s après la coupe (au plus 2,5 s d'avance)
    for pl in plans:
        if pl["scene"] != "pictos" or "from_at" in pl or pl["at"] == 0:
            continue
        cands = [it for it in pl.get("items", []) if isinstance(it.get("at"), (int, float))]
        first = min([it["at"] for it in cands] + ([pl["title_at"]] if "title_at" in pl else []), default=None)
        if first is not None and 0.5 < first - pl["at"] <= 2.5:
            for it in cands:
                if it["at"] == first:
                    it["at"] = round(pl["at"] + 0.25, 3)
            if pl.get("title_at") == first:
                pl["title_at"] = round(pl["at"] + 0.25, 3)
    # zone sûre 16:9 (qa 5.4) : sur les écrans de texte (pictos, citation, chiffre), caméra presque fixe, centrée
    for pl in plans:
        if pl["scene"] in ("pictos", "citation", "chiffre", "sang"):
            for kk in pl.get("cam", []):
                kk["s"] = round(min(kk.get("s", 1), 1.05), 3)
                kk["x"] = 960 + max(-30, min(30, kk.get("x", 960) - 960))
                kk["y"] = 540 + max(-20, min(20, kk.get("y", 540) - 540))
        # graphes plein cadre (classement, balance, courbe, écran) : texte jusqu'aux bords, caméra ≤ 1,08 et presque centrée
        if pl["scene"] in ("classement", "balance", "courbe", "ecran"):
            for kk in pl.get("cam", []):
                kk["s"] = round(min(kk.get("s", 1), 1.08), 3)
                kk["x"] = 960 + max(-60, min(60, kk.get("x", 960) - 960))
                kk["y"] = 540 + max(-20, min(20, kk.get("y", 540) - 540))
    out = {"note": "généré par decoupage.py (ne pas éditer à la main)", "day": False, "nouveaute": NOUV[cid],
           "options": {"overlays": []}, "plans": plans,
           "abonne": {"every": 300, "dur": 4, "offset": round(a, 3), "video_total": round(max(b for _, b in segs.values()), 3)}}
    json.dump(out, open(os.path.join(HERE, f"{cid}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(cid, len(plans), "plans")
