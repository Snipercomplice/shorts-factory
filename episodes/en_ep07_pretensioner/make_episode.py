# Usage : python3 episodes/en_ep07_pretensioner/make_episode.py (depuis la racine du dépôt) → réécrit episode.json
# Ép. 7 « ceinture à charge explosive » : montage YouTube, direction v3 clarté, découpage du 29/10 (decoupage.md).
import json
W = lambda w, line, off=0.0, nth=None: {k: v for k, v in {"word": w, "line": line, "offset": off or None, "nth": nth}.items() if v is not None}
BASE = {"look": "solid", "air": 0, "swirl": 0, "grid": 0, "pool": 0, "platform": 0, "reflect": 0.1, "drift": 0.35, "exposure": 1.0, "lights": 1, "flow": 0, "window": 0, "window_from": 0,
        "fire": 0, "wind": 0, "give": 0, "lunge": 0}
CUT = ["roof", "cage", "door_r"]
def shot(**k): d = dict(BASE); d.update(k); return d
def car_cut(**k): return shot(**{"hide": CUT, "reflect": 0.0, "cut_z": 0.68, "dummy": 1, "exposure": 0.75, **k})
def reel(**k): return shot(**{"reel": 1, "reflect": 0.0, "exposure": 0.55, **k})
SEAT = {"yaw": 90, "pitch": 8, "dist": 3.0, "tx": 0.25, "ty": 0.95, "tz": 0.43, "fov": 50}
T = dict(p1=0, p2a=3.20, p2b=5.30, p3a=7.25, p3b=8.90, p4=11.45, p5a=14.40, p5b=16.20, p6=18.80, p7=22.60, p8=26.10)
bg_shots = [
  # 1 : la ceinture, simple sangle qui se bloque quand le buste tire
  car_cut(id="sangle", at=T["p1"], cam=dict(SEAT, yaw=86, dist=2.4, ty=1.0), cam_to=dict(SEAT, yaw=90, dist=2.1, ty=1.0),
          lunge=0.22, lunge_from=0, lunge_at=W("strap", "hook"), lunge_dur=0.35),
  # 2a/2b : l'enrouleur seul ; la charge se nomme sur « explosive »
  reel(id="enrouleur", at=T["p2a"], cam={"yaw": 90, "pitch": 6, "dist": 3.4, "tx": 0.05, "ty": 1.1, "fov": 45}, cam_to={"yaw": 90, "pitch": 6, "dist": 2.6, "tx": 0.05, "ty": 1.0, "fov": 45},
       reel_focus=None),
  reel(id="charge", at=T["p2b"], cam={"yaw": 84, "pitch": 8, "dist": 1.75, "tx": 0.15, "ty": 0.82, "fov": 45}, drift=0.15, reel_focus="charge"),
  # 3a : le choc (voiture entière contre le mur)
  shot(id="choc", at=T["p3a"], reflect=0.0, cam={"preset": "wall", "yaw": 62, "pitch": 10, "dist": 11.5, "tx": 3.0, "ty": 1.1}, wall=1, x=0.6, drive=9.0, drive_at=T["p3a"],
       stop_at=W("crash", "quand", 0.05), shake_at=[W("crash", "quand", 0.05)], shake=0.08, slow=[{"at": W("crash", "quand"), "dur": 1.2, "factor": 0.25}]),
  # 3b : la charge s'allume (« fires »), le gaz part
  reel(id="allumage", at=T["p3b"], cam={"yaw": 84, "pitch": 8, "dist": 1.75, "tx": 0.15, "ty": 0.82, "fov": 45}, drift=0.1, reel_focus="charge",
       fire=1, fire_from=0, fire_at=W("fires", "quand"), fire_dur=0.9, shake_at=[W("fires", "quand")], shake=0.03),
  # 4 : le gaz fait tourner la bobine à l'envers, la sangle rentre
  reel(id="tire", at=T["p4"], cam={"yaw": 90, "pitch": 5, "dist": 2.3, "tx": 0.0, "ty": 1.05, "fov": 45}, drift=0.15, reel_focus="strap",
       fire=1, fire_from=1, wind=1, wind_from=0, wind_at=W("spins", "gaz"), wind_dur=1.3),
  # 5a : plaqué au siège ; « tighter is always safer? »
  car_cut(id="plaque", at=T["p5a"], cam=dict(SEAT, yaw=88, dist=2.9), cam_to=dict(SEAT, yaw=90, dist=2.7), lunge=0, lunge_from=0),
  # 5b : sans rien qui cède, le buste écrase la sangle (hypothèse « would »)
  car_cut(id="ecrase", at=T["p5b"], cam=dict(SEAT, yaw=96, pitch=10, dist=2.0, ty=1.05), drift=0.15, dummy_focus="chest", dummy_focus_at=W("crush", "but"),
          lunge=0.45, lunge_from=0, lunge_at=W("rock-hard", "but"), lunge_dur=0.5, shake_at=[W("crush", "but")], shake=0.04),
  # 6 : la barre se tord et lâche un peu de sangle
  reel(id="barre", at=T["p6"], cam={"yaw": 66, "pitch": 12, "dist": 1.7, "tx": 0.0, "ty": 1.0, "fov": 45}, drift=0.12, reel_focus="bar",
       fire=1, fire_from=1, wind=1, wind_from=1, give=1, give_from=0, give_at=W("twists", "barre"), give_dur=1.1),
  # 7 : verdict, image fixe : sangle tendue (GRAB) + barre tordue (GIVE)
  reel(id="verdict", at=T["p7"], cam={"yaw": 78, "pitch": 8, "dist": 2.5, "tx": 0.05, "ty": 1.05, "fov": 45}, drift=0, reel_focus="bar",
       fire=1, fire_from=1, wind=1, wind_from=1, give=1, give_from=1),
  # 8 : la suite (vue de dessus, deux arcs de longueur différente)
  shot(id="suivant", at=T["p8"], cam={"preset": "top", "yaw": 90, "pitch": 80, "dist": 14.0, "tx": 1.2, "ty": 0.3}, drift=0.1),
]
key = lambda lines: {"type": "text", "y": 230, "lines": lines}
L = lambda text, at=0, size=88, color="white": {"text": text, "size": size, "weight": 900, "at": at, "color": color}
shots2d = [
  {"id": "sangle", "elements": [
    key([L("WHY IS THERE AN EXPLOSIVE", 0, 60, "text2"), L("IN YOUR SEAT BELT?", 0, 76)])]},
  {"id": "enrouleur", "from": T["p2a"], "elements": [
    key([L("A CHARGE INSIDE", W("explosive", "charge", -0.05), 96)])]},
  {"id": "charge", "from": T["p2b"], "elements": [
    key([L("A CHARGE INSIDE", 0, 96)]),
    {"type": "callout", "anchor": "reel_charge", "text": "EXPLOSIVE CHARGE", "at": W("hidden", "charge"), "out": T["p3a"] - 0.3, "dx": -260, "dy": -360, "color": "white"}]},
  {"id": "choc", "from": T["p3a"], "elements": [
    key([L("IN A CRASH", W("crash", "quand", -0.05), 104)])]},
  {"id": "allumage", "from": T["p3b"], "elements": [
    key([L("IT FIRES", W("fires", "quand", -0.05), 104)]),
    {"type": "hud", "from": 0, "to": 30, "label": "MILLISECONDS", "color": "white", "y": 380, "size": 200, "at": W("thirty", "quand"), "hit_at": W("milliseconds", "quand", -0.02)}]},
  {"id": "tire", "from": T["p4"], "elements": [
    key([L("PULLED TIGHT", W("yanks", "gaz", -0.05), 104)]),
    {"type": "callout", "anchor": "reel_spool", "text": "SPINS BACKWARD", "at": W("spins", "gaz"), "out": T["p5a"] - 0.3, "dx": 230, "dy": -330, "color": "white"}]},
  {"id": "plaque", "from": T["p5a"], "elements": [
    key([L("TIGHTER = SAFER?", W("tighter", "but", -0.05), 96)])]},
  {"id": "ecrase", "from": T["p5b"], "elements": [
    key([L("TOO HARD HURTS", W("rock-hard", "but", -0.05), 100)]),
    {"type": "callout", "anchor": "dummy_chest", "text": "YOUR CHEST", "at": W("crush", "but"), "out": T["p6"] - 0.3, "dx": 220, "dy": -300, "color": "white"}]},
  {"id": "barre", "from": T["p6"], "elements": [
    key([L("THE BAR GIVES", W("twists", "barre", -0.05), 104)]),
    {"type": "callout", "anchor": "reel_bar", "text": "STEEL BAR", "at": W("bar", "barre"), "out": T["p7"] - 0.3, "dx": 240, "dy": -330, "color": "white"}]},
  {"id": "verdict", "from": T["p7"], "elements": [
    key([L("GRAB, THEN GIVE", W("grabs", "verdict", -0.05), 100)]),
    {"type": "callout", "anchor": "reel_spool", "text": "GRAB", "at": W("grabs", "verdict"), "out": T["p8"] - 0.3, "dx": 240, "dy": -300, "color": "white"},
    {"type": "callout", "anchor": "reel_bar", "text": "GIVE", "at": W("gives", "verdict"), "out": T["p8"] - 0.3, "dx": 240, "dy": 260, "color": "yellow"}]},
  {"id": "suivant", "from": T["p8"], "elements": [
    key([L("NEXT:", {"line": "question"}, 64, "text2"), L("WHY DON'T YOUR WHEELS", W("wheels", "question", -0.05), 72), L("SPIN THE SAME?", W("same", "question", -0.05), 88)]),
    {"type": "arrow", "pts": [[260, 840], [600, 790], [800, 620]], "at": W("wheels", "question"), "dur": 0.7, "width": 16, "color": "white"},
    {"type": "arrow", "pts": [[260, 1150], [760, 1080], [960, 700]], "at": W("speed", "question"), "dur": 0.8, "width": 22, "color": "yellow"}]},
]
ep = {
  "id": "en_ep07_pretensioner", "title": "Why is there an explosive inside your seat belt?", "fps": 60,
  "theme": {"bg": "#1d2a3d", "bg2": "#2a3c56", "yellow": "#FF6B1A", "cyan": "#38d6ff"},
  "overlays": ["meter", "steps", "captions"],
  "captions": {"max_width": 900, "max_chars": 30, "group": 5, "size": 40, "y": 1330, "active": "white", "base": "text2"},
  "steps": {"y": 1415, "labels": False, "items": [{"label": "LOCK", "at": 0}, {"label": "FIRE", "at": T["p3a"]}, {"label": "PULL", "at": T["p4"]}, {"label": "GIVE", "at": T["p6"]}, {"label": "VERDICT", "at": T["p7"]}]},
  "meter": {"at": W("yanks", "gaz", -0.1), "out": T["p8"] - 0.1, "title": "ON YOUR CHEST", "x": 46, "top": 600, "bottom": 1180, "width": 64, "start": 0.15,
    "zones": [{"label": "LOOSE", "to": 0.33, "color": "text2"}, {"label": "SAFE", "to": 0.7, "color": "white"}, {"label": "CRUSH", "to": 1.0, "color": "yellow"}],
    "keys": [{"at": W("yanks", "gaz"), "v": 0.5, "dur": 0.4}, {"at": W("crush", "but", -0.1), "v": 0.94, "dur": 0.5}, {"at": W("lets", "barre"), "v": 0.6, "dur": 0.6}]},
  "sound": {"auto": "sobre",
    "music": {"file": "music_1_steel_and_seething", "peak_in_file": 27.0, "peak_at": W("crush", "but"), "fade_in": 0.4, "fade_out": 1.6},
    "cues": [
      {"sfx": "hum", "at": 0.0, "dur": 3.2, "gain": 0.3},
      {"sfx": "tick", "at": W("locks", "hook"), "gain": 0.5},
      {"sfx": "riser", "at": W("explosive", "charge", -1.0), "dur": 1.0, "gain": 0.4},
      {"sfx": "riser", "at": W("crash", "quand", -0.7), "dur": 0.7, "gain": 0.45},
      {"sfx": "impact", "at": W("crash", "quand", 0.03), "gain": 0.95},
      {"sfx": "impact", "at": W("fires", "quand"), "gain": 0.55, "dur": 0.6},
      {"sfx": "whoosh", "at": W("spins", "gaz", -0.1), "dur": 0.7, "gain": 0.45},
      {"sfx": "tick", "at": W("yanks", "gaz"), "gain": 0.6},
      {"sfx": "impact", "at": W("crush", "but"), "gain": 0.6, "dur": 0.8},
      {"sfx": "whoosh", "at": W("twists", "barre", -0.1), "dur": 0.9, "gain": 0.35},
      {"sfx": "tick", "at": W("grabs", "verdict"), "gain": 0.5},
      {"sfx": "tick", "at": W("gives", "verdict"), "gain": 0.5},
      {"sfx": "whoosh", "at": W("next", "question", -0.15), "dur": 0.6, "gain": 0.4}]},
  "background": {"type": "holo3d", "variant": "Torched Graphite", "bloom": 0.5, "bloom_threshold": 1.4, "exposure": 1.45, "env": 1.1, "fog": 0.006, "fill": 1.1,
    "vignette": 0.12, "scanlines": 0, "aberration": 0, "bg_glow": 0, "rim_color": "#8fb4ff",
    "dummies": "front", "reel": True, "wall_solid": True, "wall_color": "#c9d3df", "building_color": "#c9d3df", "shots": bg_shots},
  "shots": shots2d,
}
json.dump(ep, open("episodes/en_ep07_pretensioner/episode.json", "w"), indent=1, ensure_ascii=False)
