# Usage : python3 episodes/en_ep08_differential/make_episode.py (depuis la racine du dépôt) → réécrit episode.json
# Ép. 8 « différentiel » : montage YouTube, direction v3 clarté, découpage du 29/10 (decoupage.md).
import json
W = lambda w, line, off=0.0, nth=None: {k: v for k, v in {"word": w, "line": line, "offset": off or None, "nth": nth}.items() if v is not None}
BASE = {"look": "solid", "air": 0, "swirl": 0, "grid": 0, "pool": 0, "platform": 0, "reflect": 0.1, "drift": 0.35, "exposure": 1.0, "lights": 1, "flow": 0, "window": 0, "window_from": 0}
def shot(**k): d = dict(BASE); d.update(k); return d
# virage à gauche : essieu arrière au départ en (0, 0), rayon 4 m, la voiture monte à l'écran (vers −z)
UT = {"turn": 1, "turn_r": 4.0, "turn_lead": 1.5, "turn_deg": 180, "tracks": 1, "reflect": 0.0}
def ut(**k): return shot(**{**UT, **k})
def diff(**k): return shot(**{"diff": 1, "reflect": 0.0, "exposure": 0.6, "rim": 0.2, **k})
TOP = {"yaw": 90, "pitch": 88, "dist": 30.0, "tx": 0.0, "ty": 0.0, "tz": -0.6, "fov": 50}   # demi-tour entier entre la phrase-clé et les barres
DFR = {"yaw": 38, "pitch": 24, "dist": 5.2, "tx": 0.0, "ty": 0.42, "tz": 0.0, "fov": 45}   # différentiel, 3/4 avant
L = lambda k: {"line": k}
# coupes calées sur words.json (voix calée le 29/10) : chaque plan dure 2 à 3 s (règle 9)
T = dict(p1a=0, p1b=W("one", "hook", -0.1, 0), p2a=W("You'd", "intuition", -0.26), p2b=W("and", "intuition", -0.1), p3a=W("U-turn", "chiffre", -0.1), p3b=W("farther", "chiffre", 0.3),
         p4a=W("axle", "bloque", -0.16), p4b=W("the", "bloque", -0.2), p5=W("sits", "boite", -0.38), p6a=W("differential", "boite", -0.13), p6b=W("lets", "engrenages", -0.25), p7=L("verdict"), p8=L("question"))
bg_shots = [
  # 1a : la voiture entre dans le virage, vue de dessus ; les deux traces se dessinent
  ut(id="virage", at=T["p1a"], turn_deg=120, turn_v=2.7, turn_at=0, cam=dict(TOP, dist=15.0, tx=1.4, tz=-1.0), drift=0.15),
  # 1b : même virage, plus bas : la trace extérieure (orange) est plus longue
  ut(id="traces", at=T["p1b"], turn_deg=120, turn_v=2.7, turn_at=0, cam={"yaw": 150, "pitch": 42, "dist": 10.5, "tx": 2.6, "ty": 0.2, "tz": -2.6, "fov": 50}, drift=0.2),
  # 2a : l'intuition : un seul essieu rigide, deux roues qui tournent ensemble
  diff(id="rigide", at=T["p2a"], diff_solid=1, cam=dict(DFR, dist=7.4), cam_to=dict(DFR, dist=6.6),
       tremble_at=W("solid", "intuition"), diff_focus="inner", diff_focus_at=W("solid", "intuition")),   # h 10:57Z : la tension se voit dès « solid »
  # 2b : les repères des deux roues tournent ensemble (vue dans l'axe)
  diff(id="ensemble", at=T["p2b"], diff_solid=1, tremble_at=T["p2b"], diff_focus="inner", cam={"yaw": 66, "pitch": 14, "dist": 5.6, "tx": 0.0, "ty": 0.42, "tz": 0.0, "fov": 45}, drift=0.1),
  # 3a : le demi-tour complet, très haut ; les demi-cercles se ferment
  ut(id="demitour", at=T["p3a"], turn_v=5.2, turn_s0=2.0, turn_at=T["p3a"], cam=TOP, drift=0.05),
  # 3b : les deux traces déroulées côte à côte ; une voiture tient dans l'écart
  shot(id="deroule", at=T["p3b"], unroll=1, unroll_x0=0, unroll_z0=0, unroll_lane=2.6, reflect=0.0,
       cam={"yaw": 90, "pitch": 88, "dist": 16.0, "tx": 0.0, "ty": 0.0, "tz": -10.5, "fov": 50}, drift=0.05),
  # 4a : essieu rigide en virage : la roue intérieure ripe (trace orange en zigzag)
  ut(id="ripe", at=T["p4a"], skid=1, turn_v=1.3, turn_s0=2.2, turn_at=T["p4a"], cam={"yaw": 200, "pitch": 22, "dist": 9.5, "tx": 2.8, "ty": 0.4, "tz": -1.4, "fov": 50},
     shake_at=[W("skid", "bloque")], shake=0.03),
  # 4b : la voiture sautille dans le virage
  ut(id="saute", at=T["p4b"], skid=1, hop=1, turn_v=2.6, turn_s0=4.4, turn_at=T["p4b"], cam={"yaw": 150, "pitch": 14, "dist": 9.0, "tx": 3.0, "ty": 0.6, "tz": -3.0, "fov": 50},
     shake_at=[W("hop", "bloque")], shake=0.05),
  # 5 : le différentiel apparaît entre les deux roues
  diff(id="boite", at=T["p5"], cam=dict(DFR, dist=6.4, yaw=30, ty=0.2), cam_to=dict(DFR, dist=5.0, yaw=34, ty=0.2), diff_focus="box", diff_focus_at=W("box", "boite")),
  # 6a : la roue intérieure ralentit
  diff(id="ralentit", at=T["p6a"], split=0.38, split_from=0, split_at=W("slows", "engrenages", -0.1), split_dur=0.7,
       cam={"yaw": 140, "pitch": 14, "dist": 3.9, "tx": 0.0, "ty": 0.42, "tz": -0.45, "fov": 45}, drift=0.1),
  # 6b : les satellites tournent, la roue extérieure accélère
  diff(id="accelere", at=T["p6b"], split=0.38, split_from=0.38, cam={"yaw": 52, "pitch": 26, "dist": 4.4, "tx": 0.0, "ty": 0.25, "tz": 0.2, "fov": 45}, drift=0.1,
       diff_focus="spiders"),
  # 7 : verdict, image fixe : le demi-tour et ses deux traces (deux couloirs)
  ut(id="verdict", at=T["p7"], turn_s0=99, turn_v=0, cam=TOP, drift=0),
  # 8 : la suite : capot ôté, le moteur chauffe
  shot(id="suivant", at=T["p8"], cam={"preset": "hood", "dist": 6.4}, cam_to={"preset": "hood", "dist": 5.6}, hide=["hood_all"], heat=1, fx_in=0.6),
]
key = lambda lines: {"type": "text", "y": 230, "lines": lines}
Lk = lambda text, at=0, size=88, color="white": {"text": text, "size": size, "weight": 900, "at": at, "color": color}
shots2d = [
  {"id": "virage", "elements": [
    key([Lk("WHY DON'T YOUR WHEELS", 0, 62, "text2"), Lk("SPIN THE SAME", 0, 80), Lk("IN A TURN?", 0, 80)])]},
  {"id": "traces", "from": T["p1b"], "elements": [
    key([Lk("WHY DON'T YOUR WHEELS", 0, 62, "text2"), Lk("SPIN THE SAME", 0, 80), Lk("IN A TURN?", 0, 80)])]},
  {"id": "rigide", "from": T["p2a"], "elements": [
    key([Lk("ONE SOLID AXLE?", W("solid", "intuition", -0.05), 92)])]},
  {"id": "ensemble", "from": T["p2b"], "elements": [
    key([Lk("SAME SPEED?", W("together", "intuition", -0.05), 100)])]},
  {"id": "demitour", "from": T["p3a"], "elements": [
    key([Lk("5 METERS FARTHER", W("five", "chiffre", -0.05), 92)])]},
  {"id": "deroule", "from": T["p3b"], "elements": [
    key([Lk("= A WHOLE CAR", W("whole", "chiffre", -0.05), 100)])]},
  {"id": "ripe", "from": T["p4a"], "elements": [
    key([Lk("ONE TIRE SKIDS", W("skid", "bloque", -0.05), 100)])]},
  {"id": "saute", "from": T["p4b"], "elements": [
    key([Lk("THE CAR HOPS", W("hop", "bloque", -0.05), 104)])]},
  {"id": "boite", "from": T["p5"], "elements": [
    key([Lk("A BOX OF GEARS", W("box", "boite", -0.05), 100)])]},
  {"id": "ralentit", "from": T["p6a"], "elements": [
    key([Lk("INSIDE SLOWS", W("slows", "engrenages", -0.05), 104)]),
    {"type": "callout", "anchor": "diff_box", "text": "DIFFERENTIAL", "at": W("differential", "boite"), "out": W("inside", "engrenages", -0.1), "dx": 200, "dy": -330, "color": "white"},
    {"type": "callout", "anchor": "diff_inner", "text": "INSIDE", "at": W("inside", "engrenages"), "out": W("lets", "engrenages", -0.6), "dx": -200, "dy": -330, "color": "white"}]},
  {"id": "accelere", "from": T["p6b"], "elements": [
    key([Lk("OUTSIDE SPEEDS UP", W("outside", "engrenages", -0.05), 92)]),
    {"type": "callout", "anchor": "diff_outer", "text": "OUTSIDE", "at": W("outside", "engrenages"), "out": "{p7}", "dx": 200, "dy": -330, "color": "white"}]},
  {"id": "verdict", "from": T["p7"], "elements": [
    key([Lk("EACH ITS OWN PACE", W("own", "verdict", -0.05), 92)])]},
  {"id": "suivant", "from": T["p8"], "elements": [
    key([Lk("NEXT:", L("question"), 64, "text2"), Lk("WHERE DOES YOUR", W("where", "question", -0.05), 76), Lk("GAS MONEY GO?", W("gas", "question", -0.05), 88)])]},
]
ep = {
  "id": "en_ep08_differential", "title": "Why don't your wheels spin at the same speed in a turn?", "fps": 60,
  "theme": {"bg": "#1d2a3d", "bg2": "#2a3c56", "yellow": "#FF6B1A", "cyan": "#38d6ff"},
  "overlays": ["duo", "steps", "captions"],
  "captions": {"max_width": 900, "max_chars": 30, "group": 5, "size": 40, "y": 1330, "active": "white", "base": "text2"},
  "steps": {"y": 1415, "labels": False, "items": [{"label": "TURN", "at": 0}, {"label": "AXLE", "at": T["p2a"]}, {"label": "GEARS", "at": T["p5"]}, {"label": "VERDICT", "at": T["p7"]}]},
  "duo": {"at": W("both", "intuition", -0.1), "out": T["p8"], "title": "DISTANCE ROLLED", "x": 46, "y": 1190, "w": 420, "start": [0.6, 0.6],
    "rows": [{"label": "INSIDE", "color": "white"}, {"label": "OUTSIDE", "color": "yellow", "hot_at": W("five", "chiffre")}],
    "keys": [{"at": W("five", "chiffre"), "v": [0.62, 1.0], "dur": 0.6}], "gap": {"at": W("meters", "chiffre"), "text": "+5 M"}},
  "sound": {"auto": "sobre",
    "music": {"file": "music_1_steel_and_seething", "peak_in_file": 27.0, "peak_at": W("five", "chiffre"), "fade_in": 0.4, "fade_out": 1.6},
    "cues": [
      {"sfx": "hum", "at": 0.0, "dur": 3.2, "gain": 0.3},
      {"sfx": "tick", "at": W("solid", "intuition"), "gain": 0.5},
      {"sfx": "riser", "at": W("five", "chiffre", -1.0), "dur": 1.0, "gain": 0.45},
      {"sfx": "impact", "at": W("meters", "chiffre"), "gain": 0.8},
      {"sfx": "whoosh", "at": W("skid", "bloque", -0.1), "dur": 0.6, "gain": 0.45},
      {"sfx": "impact", "at": W("hop", "bloque"), "gain": 0.45, "dur": 0.5},
      {"sfx": "tick", "at": W("gears", "boite"), "gain": 0.55},
      {"sfx": "tick", "at": W("slows", "engrenages"), "gain": 0.5},
      {"sfx": "tick", "at": W("speed", "engrenages"), "gain": 0.5},
      {"sfx": "tick", "at": W("own", "verdict"), "gain": 0.5},
      {"sfx": "whoosh", "at": W("next", "question", -0.15), "dur": 0.6, "gain": 0.4}]},
  "background": {"type": "holo3d", "variant": "Torched Graphite", "bloom": 0.5, "bloom_threshold": 1.4, "exposure": 1.45, "env": 1.1, "fog": 0.006, "fill": 1.1,
    "vignette": 0.12, "scanlines": 0, "aberration": 0, "bg_glow": 0, "rim_color": "#8fb4ff", "diff": True, "turn": True, "shots": bg_shots},
  "shots": shots2d,
}
# heures « {pN} » des étiquettes : début du plan suivant
s = json.dumps(ep, ensure_ascii=False)
for k, v in T.items(): s = s.replace(f'"{{{k}}}"', json.dumps(v))
json.dump(json.loads(s), open("episodes/en_ep08_differential/episode.json", "w"), indent=1, ensure_ascii=False)
