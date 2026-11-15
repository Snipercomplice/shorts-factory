#!/usr/bin/env python3
"""Découpage de l'ép. 1 FR (monoxyde) : écrit decoupage/c1.json … c7.json à partir de la voix calée.
  python3 episodes_fr/fr_long_01_monoxyde/decoupage/decoupage.py

Une ligne P(...) par plan ; les heures sont calculées sur words.json (début de chaque segment « | » du texte), puis
rendues relatives au début du chapitre (format de chapitres_long.py). Scènes : studio/runtime/elements/flat2d_fr.js."""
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
    plan = {"at": at if at is not None else max(0, T(key, 0, -0.25)), "scene": scene, "phrase": key, **kw}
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

# ================================================================ c1 : la soirée
k = "c1p1s1"
P(k, "maison", cam("c1p1s1", (960, 520, 1.35), (860, 600, 1.55), "c1p1s2"),
  tape_at=0, gas=[{"at": 0, "v": 0}], sick_at=T(k, 1), boiler=[{"at": 0, "v": 0.55}])
P("c1p1s3", "pictos", cam("c1p1s3", Z, PUSH()), items("c1p1s3", ("thermometre", "grippe ?", 1), ("famille", None, 2))[0:0] or None,
  title="Tous pensent à une grippe", items=items("c1p1s3", ("famille", None, 0), ("thermometre", "grippe ?", 2, {"pulse_at": T("c1p1s3", 2, 0.4)})))
CH["c1"][-1].pop("items", None) if False else None
P("c1p1s4", "pictos", cam("c1p1s4", Z, PUSH(960, 560, 1.06)),
  items=items("c1p1s4", ("tete", "la tête qui serre", 1), ("assiette", "la nausée", 2), ("horloge", "la fatigue", 3, {"spin": 0.05})))
P("c1p1s5", "maison", cam("c1p1s5", (600, 760, 2.2), (640, 760, 2.4)), taped=True, sick=True, gas=[{"at": 0, "v": 0.1}])
P("c1p1s6", "pictos", cam("c1p1s6", Z, PUSH(960, 520, 1.05)),
  items=items("c1p1s6", ("loupe", "reconnaître", 1), ("grille", "l'empêcher", 2), ("maison", "chez toi", 3)))
P("c1p1s7", "pictos", cam("c1p1s7", Z, PUSH(960, 540, 1.04)), title="Bonjour à tous", items=items("c1p1s7", ("maison", None, 1, {"s": 2.0})))
k = "c1p2s1"
P(k, "maison", cam(k, (560, 650, 2.0), (960, 520, 1.15), "c1p2s2"), taped=True, gas=[{"at": 0, "v": 0}], boiler=[{"at": 0, "v": 0}])
P("c1p2s3", "maison", cam("c1p2s3", (1360, 520, 2.4), (1330, 520, 2.1), "c1p2s4"), taped=True, boiler=[{"at": 0, "v": 0}])
# 14/11 rétention : la grille bouchée reste visible (indice planté) mais n'est plus désignée ni commentée ; la réponse
# tombe en c7p3s4 (zoom « BOUCHÉE »)
P("c1p2s5", "maison", cam("c1p2s5", (960, 520, 1.0), (1000, 500, 1.12)), taped=True, boiler=[{"at": 0, "v": 0.4}])
k = "c1p2s6"
P(k, "maison", cam(k, (1250, 480, 1.6), (1150, 490, 1.75)), taped=True, boiler=[{"at": 0, "v": 0.4}, {"at": T(k, 1), "v": 0.5, "dur": 3}])
k = "c1p2s7"
P(k, "maison", cam(k, (960, 520, 1.25), (960, 540, 1.0)), taped=True, boiler=[{"at": 0, "v": 0.5}])
P("c1p3s1", "maison", cam("c1p3s1", (960, 540, 1.0), (960, 540, 1.06)), taped=True, boiler=[{"at": 0, "v": 0.6}],
  gas=[{"at": 0, "v": 0}, {"at": T("c1p3s1", 0), "v": 0.9, "dur": 2.5}], sick=True,
  label={"text": "MONOXYDE DE CARBONE", "at": T("c1p3s1", 1), "x": 960, "y": 330})
k = "c1p3s2"
P(k, "maison", cam(k, (1360, 520, 1.9), (960, 540, 1.0)), taped=True, boiler=[{"at": 0, "v": 0.7}], gas=[{"at": 0, "v": 0.6}], lights_off_at=T(k, 3))
k = "c1p3s3"
P(k, "pictos", cam(k, Z, PUSH()), title="« Je le sentirais forcément »", title_at=T(k, 3),
  items=items(k, ("silhouettes", None, 1, {"s": 1.8}), ("nez", None, 4, {"s": 1.8})))

# ================================================================ c2 : le nez
k = "c2p1s1"
P(k, "pictos", cam(k, (960, 560, 1.15), (960, 540, 1.0)), items=items(k, ("nez", None, 0, {"s": 2.6, "x": 960, "y": 540})))
k = "c2p1s2"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("silhouettes", None, 0, {"s": 2.2, "x": 960, "y": 560})), title="Beaucoup en sont persuadés", title_at=T(k, 1))
k = "c2p1s3"
P(k, "carte", cam(k, (1000, 560, 1.0), (1150, 640, 1.25)), region=True, region_at=T(k, 0, 0.6), label="1 sur 4", sub="compte sur l'odeur", label_at=T(k, 1), label_x=1580, label_y=520)
k = "c2p1s4"
P(k, "chiffre", cam(k, Z, PUSH()), value="1 sur 4", label="compte sur son nez", people=[1, 4], light_at=T(k, 0, 0.4))
k = "c2p1s5"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("plaque", None, 1), ("nez", "l'odeur du gaz", 2, {"pulse_at": T(k, 2, 0.5)})))
k = "c2p2s1"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("oeuf", "œuf pourri", 0), ("plaque", None, 1), ("exclamation", "signal d'alarme", 2)))
k = "c2p2s2"
P(k, "gaz", cam(k, (900, 560, 1.0), (1100, 520, 1.12), "c2p2s2"), drop_at=T(k, 1), leak_at=T(k, 2))
k = "c2p2s3"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("drapeau_be", "Belgique", 0), ("document", "réglementation", 1), ("tuyau_gaz", None, 2)))
k = "c2p2s4"
P(k, "citation", cam(k, Z, PUSH(940, 560, 1.05)), at=T(k, 0, -0.2), source="Synergrid, prescription G5/32", quote="Le gaz distribué doit être odorisé d'une façon suffisamment intense pour déceler immédiatement les fuites",
  sub="reprend l'arrêté royal belge du 28/6/1971", icon="tuyau_gaz")
k = "c2p2s5"
P(k, "pictos", cam(k, (960, 540, 1.0), (1000, 520, 1.25)), items=items(k, ("document", None, 0, {"s": 2.2, "x": 900, "y": 560}), ("loupe", None, 1, {"x": 1120, "y": 480, "s": 1.6})))
k = "c2p2s6"
P(k, "citation", cam(k, Z, PUSH(940, 560, 1.06)), source="Synergrid, prescription G5/32", quote="Cette odeur doit disparaître à la combustion du gaz.", sub="même texte, même article", icon="flacon")
k = "c2p3s1"
P(k, "gaz", cam(k, (1300, 520, 1.1), (1500, 480, 1.3)), drop_at=0, leak_at=T(k, 1), burn_at=T(k, 2))
k = "c2p3s2"
P(k, "gaz", cam(k, (1500, 480, 1.3), (1800, 520, 1.8), "c2p3s3"), drop_at=0, burn_at=T("c2p3s3", 0))
k = "c2p3s4"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("flacon", "parfum", 0, {"bar_at": T(k, 0, 0.6)}), ("chaudiere", "chez toi", 2), ("maison", None, 3)))
k = "c2p3s5"
P(k, "citation", cam(k, Z, PUSH(940, 560, 1.06)), source="Santé publique France", quote="Un gaz toxique, incolore, inodore, sans saveur et non irritant.", sub="page « Qu'est-ce que le monoxyde de carbone », 18/4/2026", icon="nez")
k = "c2p3s6"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("tete", "les yeux", 0, {"check_at": T(k, 0, 0.5)}), ("poumons", "la gorge", 1, {"check_at": T(k, 1, 0.5)}), ("nez", "l'odeur", 2, {"check_at": T(k, 2, 0.5)})), title="Aucune réaction")
k = "c2p3s7"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("cheminee", "feu de bois", 0), ("nez", "on sent la fumée", 1), ("question", "le monoxyde ?", 2)))
k = "c2p3s8"
P(k, "citation", cam(k, Z, PUSH(940, 560, 1.05)), source="Institut royal météorologique de Belgique", quote="On peut parfois soupçonner sa présence en percevant l'odeur d'autres produits de combustion.", sub="« CO : un tueur insidieux dans la maison »", icon="question")
k = "c2p3s9"
P(k, "pictos", cam(k, (960, 560, 1.2), (960, 540, 1.0)), items=items(k, ("nez", None, 0, {"s": 2.6, "x": 960, "y": 540, "bar_at": T(k, 2)})))
k = "c2p3s10"
P(k, "maison", cam(k, (960, 540, 1.0), (1330, 520, 1.9)), taped=True, boiler=[{"at": 0, "v": 0.5}, {"at": T(k, 2), "v": 0.8, "dur": 2}])

# ================================================================ c3 : la flamme
k = "c3p1s1"
P(k, "flamme", cam(k, (960, 560, 0.9), (960, 520, 1.2), "c3p1s2"), show_out=False, show_air=False, labels=[])
k = "c3p1s3"
P(k, "flamme", cam(k, (960, 560, 1.0), (960, 520, 1.1), "c3p1s4"), show_o2=True, show_out=False,
  labels=[{"text": "OXYGÈNE", "at": T(k, 0, 0.3), "x": 420, "y": 470, "color": "o2"}, {"text": "CARBONE", "at": T(k, 1), "x": 1380, "y": 720}])
k = "c3p1s5"
P(k, "molecules", cam(k, Z, PUSH()), mode="co2", join_at=T(k, 0, 0.2), label_at=T(k, 0, 0.6))
k = "c3p2s1"
P(k, "flamme", cam(k, (960, 560, 1.0), (960, 540, 1.15)), air=[{"at": 0, "v": 0}, {"at": T(k, 0), "v": 0.8, "dur": 2}], show_air=True)
k = "c3p2s2"
P(k, "molecules", cam(k, Z, PUSH()), mode="co", join_at=T(k, 0, 0.2), label_at=T(k, 2))
k = "c3p2s3"
P(k, "molecules", cam(k, Z, PUSH(960, 520, 1.05)), mode="nom", split_at=T(k, 1))
k = "c3p2s4"
P(k, "flamme", cam(k, (960, 520, 1.0), (960, 560, 1.15), "c3p2s5"), glass_at=T(k, 0), starve=max(1.5, T("c3p2s5", 1) - T(k, 0) - 1.4), out_at=END("c3p2s5", -0.6),
  mode_co_at=T("c3p2s5", 1), labels=[{"text": "MONOXYDE", "at": T("c3p2s5", 2), "x": 1460, "y": 320, "color": "danger"}])
k = "c3p2s6"
P(k, "maison", cam(k, (1360, 520, 2.2), (1360, 540, 2.0)), taped=True, boiler=[{"at": 0, "v": 0.3}, {"at": T(k, 1), "v": 0.9, "dur": 3}], gas=[{"at": 0, "v": 0}, {"at": T(k, 2), "v": 0.5, "dur": 4}])
k = "c3p3s1"
P(k, "pictos", cam(k, Z, PUSH()), title="Tous les combustibles", items=items(k, ("tuyau_gaz", "gaz", 1), ("buche", "bois", 1, {"at": T(k, 1, 0.5)}), ("charbon", "charbon", 1, {"at": T(k, 1, 0.9)}), ("bouteille_gaz", "butane, propane", 2), ("bidon", "essence", 3)))
k = "c3p3s2"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("chaudiere", "chaudière", 0), ("chauffe_eau", "chauffe-eau", 1), ("poele", "poêle", 2), ("cheminee", "cheminée", 2, {"at": T(k, 2, 0.5)})))
k = "c3p3s3"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("groupe", "groupe électrogène", 0), ("voiture", "voiture", 1), ("garage", "garage fermé", 2)))
k = "c3p3s4"
P(k, "flamme", cam(k, (960, 520, 1.1), (960, 560, 1.0)), air=[{"at": 0, "v": 0.2}, {"at": T(k, 2), "v": 0.9, "dur": 1.5}], labels=[{"text": "MANQUE D'AIR", "at": T(k, 2), "x": 1460, "y": 300, "color": "danger"}])
k = "c3p3s5"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("radiateur", "radiateur électrique", 0, {"s": 2.0, "x": 760, "y": 520}), ("check", "pas de flamme", 1, {"x": 1240, "y": 520, "s": 1.4})))
k = "c3p3s6"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("chaudiere", None, 0), ("question", "au plafond ?", 1, {"bar_at": T(k, 2)})))
k = "c3p3s7"
P(k, "molecules", cam(k, Z, PUSH()), mode="balance")
P(k, "maison", cam(k, (960, 560, 1.15), (960, 540, 1.0)), at=T(k, 1), taped=True, gas=[{"at": 0, "v": 0}, {"at": T(k, 1), "v": 1, "dur": 3}])
k = "c3p3s8"
P(k, "flamme", cam(k, (960, 520, 1.0), (960, 540, 1.2)), show_o2=True, labels=[{"text": "L'AIR", "at": T(k, 2), "x": 420, "y": 470, "color": "o2", "size": 70}])
k = "c3p3s9"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("chaudiere", "pendant des heures", 0), ("famille", None, 2), ("question", None, 3, {"pulse_at": T(k, 3, 0.4)})))

# ================================================================ c4 : le sang
k = "c4p1s1"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("personne", None, 0), ("poumons", None, 2, {"pulse_at": T(k, 2)})))
k = "c4p1s2"
P(k, "sang", cam(k, (500, 450, 1.3), (960, 600, 1.0), "c4p1s3"))
k = "c4p1s4"
P(k, "sang", cam(k, (700, 760, 2.0), (1100, 760, 2.2)))
k = "c4p1s5"
P(k, "sang", cam(k, (300, 500, 1.5), (1600, 500, 1.5)))
k = "c4p2s1"
P(k, "sang", cam(k, (900, 760, 1.8), (960, 700, 1.4), "c4p2s2"), co_at=T(k, 1))
P("c4p2s2", "chiffre", cam("c4p2s2", Z, PUSH()), at=T("c4p2s2", 1), value="× 200", label="plus fort que l'oxygène", bar=0.95, fill_at=T("c4p2s2", 1, 0.4))
k = "c4p2s3"
P(k, "sang", cam(k, (960, 760, 2.4), (1000, 760, 2.6)), co=True)
k = "c4p2s4"
P(k, "sang", cam(k, (960, 700, 1.3), (960, 600, 1.0), "c4p2s5"), co=True, pale_at=T("c4p2s5", 2))
k = "c4p2s6"
P(k, "citation", cam(k, Z, PUSH(940, 560, 1.05)), source="INRS, fiche toxicologique n° 47", quote="Il se fixe aussi sur la cytochrome c-oxydase : la respiration des cellules ralentit.", sub="d'où une inhibition de la respiration mitochondriale", icon="cellule")
k = "c4p2s7"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("globule" if False else "coeur", "pendant le trajet", 1, {"bar_at": T(k, 1, 0.8)}), ("cellule", "à l'arrivée", 2, {"bar_at": T(k, 2, 0.8)})))
k = "c4p2s8"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("cerveau", None, 0, {"s": 2.0, "x": 760}), ("tete", None, 1, {"s": 1.6, "x": 1200})))
k = "c4p3s1"
P(k, "citation", cam(k, Z, PUSH(940, 560, 1.05)), source="Santé publique France", quote="Maux de tête, grande fatigue, nausées, vomissements ou vertiges.", sub="communiqué du 26/11/2025", icon="tete")
k = "c4p3s2"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("personne", None, 0), ("assiette", "intoxication alimentaire", 1)))
k = "c4p3s3"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("famille", None, 0), ("thermometre", "grippe", 1), ("bassine", "gastro", 2)))
k = "c4p3s4"
P(k, "pictos", cam(k, (960, 540, 1.2), (960, 540, 1.0)), items=items(k, ("question", None, 0, {"s": 2.4, "x": 960, "y": 540})))
k = "c4p3s5"
P(k, "pictos", cam(k, Z, PUSH()), title="Plusieurs touchés en même temps", items=items(k, ("famille", None, 1), ("chien", "même le chien", 2), ("horloge", "en même temps", 3)))
k = "c4p3s6"
P(k, "maison", cam(k, (760, 700, 1.8), (600, 780, 2.2)), taped=True, sick=True, gas=[{"at": 0, "v": 0.5}])
k = "c4p3s7"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("virus", "un virus qui circule ?", 0)))
P(k, "maison", cam(k, (960, 560, 1.15), (960, 540, 1.0)), at=T(k, 1), taped=True, sick=True, gas=[{"at": 0, "v": 0.2}, {"at": T(k, 1), "v": 1, "dur": 1.5}])
k = "c4p3s8"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("maison", "la quantité de gaz", 0), ("horloge", "le temps", 1, {"spin": 0.2}), ("poumons", "l'air respiré", 2, {"pulse_at": T(k, 2)})))
k = "c4p3s9"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("enfant", "les enfants", 1, {"s": 1.8}), ("poumons", "respirent plus vite", 2, {"pulse_at": T(k, 2)})))
k = "c4p3s10"
P(k, "citation", cam(k, Z, PUSH(940, 560, 1.05)), source="Santé publique France", quote="En quelques minutes, une intoxication grave peut provoquer un coma.", sub="communiqué du 26/11/2025", icon="horloge")
k = "c4p3s11"
P(k, "maison", cam(k, (960, 540, 1.0), (760, 640, 1.4)), taped=True, sick=True, lights_off_at=0, gas=[{"at": 0, "v": 0.8}])
k = "c4p3s12"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("question", None, 0), ("calendrier", "l'hiver", 2), ("thermometre", None, 2, {"at": T(k, 2, 0.4)})))

# ================================================================ c5 : l'hiver
k = "c5p1s1"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("flacon" if False else "bougie", "d'où il sort", 0), ("coeur", "ce qu'il fait", 1)))
k = "c5p1s2"
P(k, "maison", cam(k, (1360, 520, 2.0), (960, 540, 1.0)), taped=False, boiler=[{"at": 0, "v": 0}])
k = "c5p1s3"
P(k, "maison", cam(k, (960, 540, 1.0), (960, 400, 1.1)), taped=False, storm_at=0)
k = "c5p1s4"
P(k, "chiffre", cam(k, Z, PUSH()), value="3/4", label="des intoxications en saison de chauffe", pie=0.75, fill_at=T(k, 1))
k = "c5p1s5"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("calendrier", "novembre", 1), ("chaudiere", "la chaudière", 2), ("poele", "le poêle", 3), ("cheminee", "la cheminée", 3, {"at": T(k, 3, 0.4)})))
k = "c5p2s1"
P(k, "maison", cam(k, (960, 540, 1.1), (960, 540, 1.0)), taped=False)
k = "c5p2s2"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("fenetre", "on ferme", 0), ("boudin", "des boudins", 1), ("grille_bouchee", "on bouche", 4)))
k = "c5p2s3"
P(k, "maison", cam(k, (1185, 430, 2.6), (1185, 440, 2.8)), taped=False)
k = "c5p2s4"
P(k, "maison", cam(k, (1250, 480, 2.0), (1300, 500, 2.3)), taped=False, boiler=[{"at": 0, "v": 0}], label={"text": "L'AIR DE LA FLAMME", "at": T(k, 1), "x": 1185, "y": 375})
k = "c5p2s5"
P(k, "citation", cam(k, Z, PUSH(940, 560, 1.05)), source="Santé publique France", quote="Pièce calfeutrée, aération insuffisante, entrée d'air bouchée…", sub="causes de la combustion incomplète", icon="grille_bouchee")
k = "c5p3s1"
P(k, "maison", cam(k, (1245, 260, 1.6), (1245, 300, 1.4), "c5p3s2"), taped=False)
k = "c5p3s3"
P(k, "maison", cam(k, (1300, 360, 1.8), (1300, 440, 1.9)), taped=False, refoule_at=T(k, 3), gas=[{"at": 0, "v": 0}, {"at": T(k, 3), "v": 0.5, "dur": 2}])
k = "c5p3s4"
P(k, "maison", cam(k, (960, 540, 1.0), (960, 520, 1.08)), storm_at=0, power_cut_at=T(k, 0, 1.0))
k = "c5p3s5"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("groupe", "groupe électrogène", 0), ("garage", "au garage", 1), ("check", "à l'abri ?", 2)))
k = "c5p3s6"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("groupe", None, 0), ("garage", "garage fermé", 1), ("maison", "toute la maison", 3, {"pulse_at": T(k, 3, 0.3)})))
k = "c5p3s7"
P(k, "citation", cam(k, Z, PUSH(940, 560, 1.05)), source="ARS Provence-Alpes-Côte d'Azur", quote="Tout local et logement est potentiellement concerné par ce risque.", sub="vrai ou faux : « seulement les publics précaires » → FAUX", icon="immeuble")
k = "c5p3s8"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("maison", "maison", 0), ("immeuble", "appartement", 0, {"at": T(k, 0, 0.5)}), ("chaudiere", "mal entretenu", 1)))
k = "c5p4s1"
P(k, "maison", cam(k, (1500, 260, 1.4), (960, 300, 1.0)), taped=False)
k = "c5p4s2"
P(k, "citation", cam(k, Z, PUSH(940, 560, 1.05)), source="Institut royal météorologique de Belgique", quote="Souvent quand le temps est calme et brumeux, les cheminées ne tirent pas suffisamment.", sub="« Le CO lors de conditions météorologiques défavorables »", icon="tempete")
k = "c5p4s3"
P(k, "inversion", cam(k, (960, 560, 1.0), (960, 460, 1.08)))
k = "c5p4s4"
P(k, "inversion", cam(k, (960, 460, 1.0), (960, 400, 1.12), "c5p4s5"), lid_at=T(k, 1))
k = "c5p4s6"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("tempete", "la météo seule", 1, {"s": 1.8}), ("croix", "ne suffit pas", 2)))
k = "c5p4s7"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("grille_bouchee", "grille bouchée", 1), ("cheminee", "conduit encrassé", 2), ("tempete", "le facteur décisif", 3, {"pulse_at": T(k, 4)})))
k = "c5p4s8"
P(k, "pictos", cam(k, Z, PUSH()), title="Plus d'intoxications", items=items(k, ("thermometre", "grands froids", 2), ("neige", "redoux", 3), ("eclair", "coupures de courant", 4)))
k = "c5p4s9"
P(k, "maison", cam(k, (960, 400, 1.1), (1185, 430, 2.2)), taped=True, boiler=[{"at": 0, "v": 0.6}], label={"text": "LE POINT FAIBLE", "at": T(k, 3), "x": 1185, "y": 375})
k = "c5p5s1"
P(k, "carte", cam(k, (1000, 540, 1.0), (1050, 520, 1.06)), dots=100, dots_at=T(k, 1), dots_dur=2.5, label="≈ 100", sub="morts par an", label_at=T(k, 1, 0.5))
k = "c5p5s2"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("calendrier", "en hiver", 1), ("silhouettes", "plusieurs par semaine", 2)))
k = "c5p5s3"
P(k, "maison", cam(k, (960, 540, 1.0), (1185, 430, 2.0)), tape_at=T(k, 2), boiler=[{"at": 0, "v": 0}, {"at": T(k, 3), "v": 0.9, "dur": 2}])
k = "c5p5s4"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("maison", "chez soi", 1, {"s": 2.0})))

# ================================================================ c6 : ce qui protège
k = "c6p1s1"
P(k, "maison", cam(k, (960, 540, 1.0), (960, 560, 1.1)), night=False, taped=False)
k = "c6p1s2"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("detecteur", "un détecteur ?", 0), ("document", "le communiqué officiel", 1), ("question", None, 2, {"pulse_at": T(k, 2, 0.4)})))
k = "c6p1s3"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("calendrier", "une fois par an", 1, {"s": 2.0})))
k = "c6p1s4"
P(k, "pictos", cam(k, Z, PUSH()), title="Vérifier chaque année", items=items(k, ("chaudiere", "chaudière", 0), ("chauffe_eau", "chauffe-eau", 1), ("cheminee", "conduits", 2), ("technicien", "un professionnel", 3)))
k = "c6p1s5"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("document", "ministère de la Santé", 0), ("chaudiere", "avant de rallumer", 1), ("maison", "résidence secondaire", 2)))
k = "c6p1s6"
P(k, "citation", cam(k, Z, PUSH(940, 560, 1.05)), source="Service-Public.fr", quote="Le professionnel qualifié est tenu de mesurer le monoxyde de carbone.", sub="lors de l'entretien annuel de la chaudière", icon="technicien")
k = "c6p2s1"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("fenetre_ouverte", "gratuit", 0, {"s": 2.0})))
k = "c6p2s2"
P(k, "pictos", cam(k, Z, PUSH()), title="Santé publique France", items=items(k, ("fenetre_ouverte", "aérer", 1), ("horloge", "10 minutes", 2, {"spin": 0.15}), ("calendrier", "chaque jour", 3), ("thermometre", "même s'il fait froid", 4)))
k = "c6p2s3"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("grille_bouchee", "jamais boucher", 1, {"bar_at": T(k, 1, 0.5)}), ("grille", "ni la ventilation", 2)))
k = "c6p2s4"
P(k, "maison", cam(k, (1185, 430, 2.4), (1300, 500, 2.0)), night=False, tape_at=T(k, 0, 0.3), boiler=[{"at": 0, "v": 0}, {"at": T(k, 2), "v": 0.9, "dur": 2}])
k = "c6p3s1"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("poele", "chauffage d'appoint", 0), ("horloge", "2 heures max", 2, {"spin": 0.3}), ("telephone" if False else "tete", "le temps d'un film", 3)))
k = "c6p3s2"
P(k, "pictos", cam(k, Z, PUSH()), title="Jamais dans un lieu fermé", items=items(k, ("barbecue", "barbecue", 1), ("cheminee" if False else "poele", "brasero", 1, {"at": T(k, 1, 0.5)}), ("groupe", "groupe électrogène", 1, {"at": T(k, 1, 1.0)}), ("croix", None, 2)))
k = "c6p3s3"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("plaque", "plaques et four", 0, {"bar_at": T(k, 1, 0.3)}), ("thermometre", "jamais pour se chauffer", 1)))
k = "c6p3s4"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("voiture", "moteur qui tourne", 1, {"bar_at": T(k, 1, 0.8)}), ("garage", "garage fermé", 1, {"at": T(k, 1, 0.4)})))
k = "c6p4s1"
P(k, "pictos", cam(k, (960, 540, 1.2), (960, 540, 1.0)), items=items(k, ("detecteur", None, 0, {"s": 2.4, "x": 960, "y": 540})))
k = "c6p4s2"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("drapeau_fr", "pas obligatoire", 1), ("document", "proposition de loi n° 606", 2), ("croix", "pas votée", 2, {"at": T(k, 2, 1.0)})))
k = "c6p4s3"
P(k, "citation", cam(k, Z, PUSH(940, 560, 1.05)), source="Service-Public.fr", quote="Leur niveau de sécurité est souvent insuffisant.", sub="d'après la Commission de la sécurité des consommateurs", icon="detecteur")
k = "c6p4s4"
P(k, "chiffre", cam(k, Z, PUSH()), value="NF EN 50291", label="la norme sur l'emballage", size=170)
k = "c6p4s5"
P(k, "pictos", cam(k, Z, PUSH()), title="Les gestes d'abord", items=items(k, ("technicien", "vérifier", 2), ("fenetre_ouverte", "aérer", 2, {"at": T(k, 2, 0.4)}), ("grille", "ne rien boucher", 2, {"at": T(k, 2, 0.8)})))
k = "c6p4s6"
P(k, "maison", cam(k, (960, 540, 1.0), (860, 640, 1.3)), taped=True, sick_at=T(k, 2), gas=[{"at": 0, "v": 0.6}])

# ================================================================ c7 : le soir où ça arrive
k = "c7p1s1"
P(k, "maison", cam(k, (960, 540, 1.0), (860, 640, 1.25)), taped=True, sick=True, gas=[{"at": 0, "v": 0.8}])
k = "c7p1s2"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("fenetre_ouverte", "l'air", 1, {"s": 2.2, "x": 960})))
k = "c7p1s3"
P(k, "maison", cam(k, (960, 540, 1.0), (900, 560, 1.1)), taped=True, sick=True, gas=[{"at": 0, "v": 0.8}, {"at": T(k, 3), "v": 0.2, "dur": 3}], window_open_at=T(k, 3), out_at=T(k, 4))
k = "c7p2s1"
P(k, "pictos", cam(k, Z, PUSH()), title="Quatre gestes, dans l'ordre", items=items(k, ("fenetre_ouverte", "1. aérer", 1), ("chaudiere", "2. arrêter", 2, {"bar_at": T(k, 2, 0.6)}), ("porte", "3. sortir", 3), ("telephone", "4. appeler", 4)))
k = "c7p2s2"
P(k, "maison", cam(k, (960, 540, 1.0), (960, 540, 1.08)), taped=True, window_open_at=0, out_at=0, gas=[{"at": 0, "v": 0.6}, {"at": T(k, 1), "v": 0.05, "dur": 4}])
k = "c7p2s3"
P(k, "urgence", cam(k, Z, PUSH()), numbers=[{"n": "15", "label": "Samu", "at": T(k, 1)}, {"n": "18", "label": "pompiers", "at": T(k, 2)}, {"n": "112", "label": "numéro européen", "at": T(k, 3)}], flag="drapeau_fr")
k = "c7p2s4"
P(k, "urgence", cam(k, Z, PUSH()), numbers=[{"n": "100", "label": "Belgique", "at": T(k, 2)}, {"n": "112", "label": "numéro européen", "at": T(k, 2, 0.6)}], flag="drapeau_be")
k = "c7p2s5"
P(k, "sang", cam(k, (960, 700, 1.3), (960, 600, 1.0)), co=True)
k = "c7p2s6"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("ambulance", "les secours", 1), ("hopital", "l'hôpital", 2)))
k = "c7p2s7"
P(k, "pictos", cam(k, Z, PUSH()), items=items(k, ("poumons", "il ressort par les poumons", 1, {"pulse_at": T(k, 1)}), ("masque", "plus vite avec de l'oxygène", 3)))
k = "c7p2s8"
P(k, "citation", cam(k, Z, PUSH(940, 560, 1.05)), source="INRS, fiche toxicologique n° 47", quote="Les séquelles semblent en rapport avec la gravité et la durée de l'intoxication.", sub="d'où l'importance d'un traitement rapide et approprié", icon="horloge")
k = "c7p2s9"
P(k, "urgence", cam(k, Z, PUSH()), numbers=[{"n": "15", "label": "Samu", "at": T(k, 0, 0.3)}, {"n": "112", "label": "même quand ça va mieux", "at": T(k, 2)}], night=True)
k = "c7p3s1"
P(k, "maison", cam(k, (300, 760, 2.0), (960, 540, 1.0), "c7p3s2"), taped=True, out_at=0, boiler=[{"at": 0, "v": 0}])
k = "c7p3s3"
P(k, "maison", cam(k, (1300, 480, 2.0), (1185, 430, 2.6), "c7p3s4"), taped=True, boiler=[{"at": 0, "v": 0.7}], label={"text": "BOUCHÉE", "at": T("c7p3s4", 2), "x": 1185, "y": 375})
k = "c7p3s5"
P(k, "maison", cam(k, (1185, 430, 2.6), (960, 540, 1.0), "c7p3s6"), taped=True, sick=True, gas=[{"at": 0, "v": 0.3}, {"at": T(k, 1), "v": 0.9, "dur": 2}])
k = "c7p3s7"
P(k, "flamme", cam(k, (960, 520, 1.25), (960, 560, 1.0)), air=[{"at": 0, "v": 0.2}, {"at": T(k, 0), "v": 0.95, "dur": 2.5}], labels=[{"text": "UN FEU QUI MANQUE D'AIR", "at": T(k, 0, 0.3), "x": 1330, "y": 470, "color": "danger", "size": 48}])
k = "c7p4s1"
P(k, "pictos", cam(k, Z, PUSH(960, 540, 1.04)), title="Merci d'avoir regardé", items=items(k, ("maison", None, 0, {"s": 1.6}), ("exclamation" if False else "check", "abonne-toi", 1)))

# ---------------------------------------------------------------- écriture
NOUV = {"c1": "la maison en coupe de la famille, fil rouge de toute la vidéo", "c2": "le réseau de gaz : l'odorisant qui disparaît dans la flamme",
        "c3": "la bougie sous le verre qui fabrique du monoxyde", "c4": "les globules rouges en navettes dont le monoxyde prend les sièges",
        "c5": "l'inversion de température qui rabat les fumées", "c6": "les gestes officiels, cochés un par un", "c7": "les numéros d'urgence et la boucle refermée"}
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
    out = {"note": "généré par decoupage.py (ne pas éditer à la main)", "day": False, "nouveaute": NOUV[cid],
           "options": {"overlays": []}, "plans": plans,
           "abonne": {"every": 300, "dur": 4, "offset": round(a, 3), "video_total": round(max(b for _, b in segs.values()), 3)}}
    json.dump(out, open(os.path.join(HERE, f"{cid}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(cid, len(plans), "plans")
