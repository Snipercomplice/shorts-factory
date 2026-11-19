#!/usr/bin/env python3
"""Piste d'ambiances et de bruitages d'une vidéo longue FR, calée sur le découpage (checkpoints 6.x, h 2/11 : « les bruits
de fond … à la hauteur »).
  python3 tools/piste_sons.py episodes_fr/<id>            # → build/<id>_long/bruits.wav + episodes_fr/<id>/bruits.json
  puis : python3 tools/mix.py --long episodes_fr/<id> --bruits build/<id>_long/bruits.wav

Entrées : `decoupage/c*.json` (plans, heures relatives au chapitre), `chapitres.json` (chapitres_long.py preparer),
les sons pris par `tools/sons_mixkit.py` (/mnt/project-files/son/<id>/<nom>.wav, licence dans `sons.json`) et, si
présent, `decoupage/bruits_extra.json` ([{son, at (absolu), dur, db}]) pour un son placé à la main.
Règles (tableau AMB et ONE ci-dessous) : une ambiance par scène (maison la nuit : vent dehors + pièce ; sang : cœur ;
flamme : feu ; inversion : vent), fondue sur 0,8 s, posée de plan en plan ; un bruitage par action datée de la scène
(`tape_at` → ruban, `out_at` → porte puis pas dans la neige, `burn_at` → allumage…), un souffle à chaque chapitre,
un pop discret à l'entrée du 1er pictogramme d'un plan (au plus un toutes les 4 s).
Niveaux : chaque son est ramené à −16 LUFS (comme la voix dans mix_long), puis posé à `db` sous la voix : ambiances
−30 à −36 dB, bruitages −18 à −26 dB ; la piste est ajoutée telle quelle par `mix_long.py --bruits` (pas de
renormalisation). Rapport : `bruits.json` (chaque repère, pour la relecture et le contrôle de licence)."""
import glob
import json
import os
import sys

import warnings

import numpy as np

warnings.filterwarnings("ignore", message="Possible clipped samples")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio_lib as A
import long_lib as L

SR = 48000
FADE = 0.8
from scipy.signal import butter, sosfilt  # noqa: E402
HPF = butter(2, 150, "highpass", fs=SR, output="sos")
# scène → [(son, db)] : ambiance tenue pendant le plan
AMB = {
    "maison": [("vent_hiver", -32), ("fond_piece", -36)],
    "sang": [("coeur", -30)],
    "flamme": [("feu", -33)],
    "inversion": [("vent_hiver", -31)],
    "gaz": [("chaudiere", -36)],
    # ép. 2 « appareils de la maison » (17/11)
    "appart": [("fond_piece", -36)],
    "frigo": [("frigo", -30)],
    "hiver": [("vent_hiver", -31)],
    "casserole": [("ebullition", -33)],
    "situation": [("fond_piece", -36)],   # pièces pleines du papier enrichi (19/11)
}
# paramètre daté → [(son, db, décalage s, durée max s)]
ONE = {
    "tape_at": [("ruban", -21, 0.0, 2.5)],
    "untape_at": [("ruban", -23, 0.0, 1.5)],
    "sick_at": [("respiration", -26, 0.2, 3.0)],
    "out_at": [("porte", -20, 0.0, 2.0), ("pas_neige", -24, 1.0, 3.0)],
    "window_open_at": [("vent_interieur", -22, 0.0, 4.0)],
    "storm_at": [("tempete", -27, 0.0, 6.0)],
    "refoule_at": [("souffle_transition", -24, 0.0, 2.0)],
    "burn_at": [("allumage", -20, -0.1, 2.5)],
    "glass_at": [("allumette", -24, -0.6, 2.0)],
    "mode_co_at": [("souffle_transition", -27, 0.0, 2.0)],
    "lid_at": [("souffle_transition", -23, 0.0, 2.0)],
    "co_at": [("coeur_moyen", -26, 0.0, 4.0)],
    "power_cut_at": [("horloge", -30, 0.0, 3.0)],
    # ép. 2 (17/11)
    "lights_off_at": [("clic", -22, 0.0, 1.0)],
    "off_at": [("clic", -20, 0.0, 1.0)],
    "box_off_at": [("clic", -22, 0.0, 1.0)],
    "placard_open_at": [("placard", -22, 0.0, 2.0)],
    "reveal_at": [("souffle_transition", -22, 0.0, 2.0)],
    "dark_at": [("clic", -22, 0.0, 1.0)],
    "tv_off_at": [("clic", -24, 0.0, 1.0)],
}
# (scène, paramètre) → même forme que ONE, prioritaire : un même nom de clé n'a pas le même son partout
ONE_SCENE = {
    ("frigo", "open_at"): [("placard", -26, 0.0, 1.5)],
    ("mitigeur", "open_at"): [("eau", -26, 0.0, 4.0)],
    ("casserole", "off_at"): [("clic", -22, 0.0, 1.0)],
}
POP_DB, POP_GAP = -27, 4.0


def cues(ep_dir):
    chap = json.load(open(os.path.join(ep_dir, "chapitres.json"), encoding="utf-8"))["chapitres"]
    amb, one = [], []
    for k, c in enumerate(chap):
        dec = json.load(open(os.path.join(ep_dir, "decoupage", f"{c['id']}.json"), encoding="utf-8"))
        pl = dec["plans"]
        a0, length = c["debut"], c["fin"] - c["debut"]
        if k:
            one.append({"son": "souffle_transition", "at": a0 + 0.1, "db": -22, "dur": 2.0, "why": f"chapitre {c['id']}"})
        last_pop = -9
        for i, p in enumerate(pl):
            s, e = a0 + p["at"], a0 + (pl[i + 1]["at"] if i + 1 < len(pl) else length)
            for son, db in AMB.get(p["scene"], []):
                if p["scene"] == "maison" and p.get("night") is False:
                    continue
                amb.append({"son": son, "a": s, "b": e, "db": db})
            if "from_at" in p:   # suite d'un plan coupé : ses actions sont déjà posées
                continue
            for key, lst in list(ONE.items()) + [(k2, v) for (sc, k2), v in ONE_SCENE.items() if sc == p["scene"] and k2 not in ONE]:
                lst = ONE_SCENE.get((p["scene"], key), lst)
                t = p.get(key)
                if key == "reveal_at":
                    t = (p.get("drape") or {}).get("reveal_at")
                if isinstance(t, (int, float)) and t > 0 and p["at"] - 0.5 <= t < (e - a0):
                    for son, db, off, dur in lst:
                        one.append({"son": son, "at": a0 + t + off, "db": db, "dur": dur, "why": f"{c['id']} {p['scene']} {key}"})
            for it in p.get("items", []) if p["scene"] == "pictos" else []:
                t = it.get("at")
                if isinstance(t, (int, float)) and t >= p["at"] and t - last_pop >= POP_GAP:
                    one.append({"son": "pop", "at": a0 + t, "db": POP_DB, "dur": 0.6, "why": f"{c['id']} picto {it.get('icon')}"})
                    last_pop = t
                    break
            coins = [tg.get("at") for tg in p.get("tags", [])] + [it.get("at") for it in p.get("right", []) if it.get("icon") == "pieces"][:1]
            for t in [x for x in coins if isinstance(x, (int, float)) and x >= p["at"]][:2]:
                one.append({"son": "pieces", "at": a0 + t, "db": -27, "dur": 1.0, "why": f"{c['id']} {p['scene']} pièces"})
            if p["scene"] == "urgence" and i and pl[i - 1]["scene"] != "urgence":
                one.append({"son": "sirene", "at": s + 0.3, "db": -33, "dur": 5.0, "why": f"{c['id']} urgence"})
    # ambiances : fusionner les plans contigus d'un même son
    amb.sort(key=lambda x: (x["son"], x["a"]))
    merged = []
    for x in amb:
        m = merged[-1] if merged else None
        if m and m["son"] == x["son"] and abs(m["b"] - x["a"]) < 0.05 and m["db"] == x["db"]:
            m["b"] = x["b"]
        else:
            merged.append(dict(x))
    extra = os.path.join(ep_dir, "decoupage", "bruits_extra.json")
    if os.path.exists(extra):
        one += json.load(open(extra, encoding="utf-8"))
    return chap[-1]["fin"], merged, sorted(one, key=lambda x: x["at"])


def level(x, db):
    try:
        y = A.normalize(x, SR, -16.0) if len(x) > 0.5 * SR else x / (np.abs(x).max() + 1e-9) * 0.5
    except Exception:
        y = x / (np.abs(x).max() + 1e-9) * 0.5
    return y * 10 ** (db / 20)


def loop(x, n):
    f = int(1.0 * SR)
    out = x.copy()
    while len(out) < n:
        out = np.concatenate([out[:-f], out[-f:] * np.linspace(1, 0, f) + x[:f] * np.linspace(0, 1, f), x[f:]])
    return out[:n]


def main(argv):
    if not argv:
        raise SystemExit(__doc__)
    ep_dir = argv[0].rstrip("/")
    s = L.load(ep_dir)
    eid = os.path.basename(ep_dir)
    sdir = os.path.join("/mnt/project-files/son" if os.path.isdir("/mnt/project-files/son") else os.path.join(L.ROOT, "build", "son"), eid)
    total, amb, one = cues(ep_dir)
    n = int(round(total * SR)) + SR
    bed = np.zeros(n, np.float32)
    cache, missing = {}, set()

    def snd(name):
        if name not in cache:
            p = os.path.join(sdir, name + ".wav")
            cache[name] = A.read(p, SR) if os.path.exists(p) else None
            if cache[name] is None:
                missing.add(name)
        return cache[name]

    for x in amb:
        src = snd(x["son"])
        if src is None:
            continue
        ia, ib = int(x["a"] * SR), min(n, int(x["b"] * SR))
        seg = level(loop(src, ib - ia), x["db"])
        seg = sosfilt(HPF, seg).astype(np.float32)   # coupe-bas 150 Hz : laisse le grave à la voix (retour du juge, 4/11)
        f = min(int(FADE * SR), (ib - ia) // 2)
        env = np.ones(ib - ia, np.float32)
        env[:f], env[-f:] = np.linspace(0, 1, f), np.linspace(1, 0, f)
        bed[ia:ib] += seg * env
    for x in one:
        src = snd(x["son"])
        if src is None:
            continue
        ia = max(0, int(x["at"] * SR))
        seg = level(src, x["db"])[: int(x.get("dur", 3) * SR)]
        f = min(int(0.3 * SR), len(seg) // 3)
        if f:
            seg = seg.copy()
            seg[-f:] *= np.linspace(1, 0, f)
        ib = min(n, ia + len(seg))
        bed[ia:ib] += seg[: ib - ia]
    wd = os.path.join(L.ROOT, "build", f"{s['id']}_long")
    os.makedirs(wd, exist_ok=True)
    out = os.path.join(wd, "bruits.wav")
    import soundfile as sf
    sf.write(out, bed, SR, subtype="FLOAT")
    json.dump({"ambiances": amb, "bruitages": one, "absents": sorted(missing), "sortie": out},
              open(os.path.join(ep_dir, "bruits.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for m in sorted(missing):
        print("  ALERTE    son absent :", m, f"(tools/sons_mixkit.py prendre {ep_dir} <id>:{m})")
    print(f"{out} : {len(amb)} ambiances, {len(one)} bruitages")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
