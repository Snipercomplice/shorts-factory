# Usage : python3 episodes/en_ep07_crash/make_episode.py (depuis la racine du dépôt) → réécrit episode.json
# Génère episodes/en_ep07_crash/episode.json (montage YouTube, direction v3 clarté, brief 29/10)
import json
W = lambda w, line, off=0.0, nth=None: {k: v for k, v in {"word": w, "line": line, "offset": off or None, "nth": nth}.items() if v is not None}
BASE = {"look": "solid", "air": 0, "swirl": 0, "grid": 0, "pool": 0, "platform": 0, "reflect": 0.1, "drift": 0.35, "exposure": 1.0, "lights": 1, "flow": 0, "window": 0, "window_from": 0}
CUT = ["roof", "cage", "door_r"]
RC = 0.0   # pas de reflet sur les plans en coupe : le sol miroir montrait les mannequins sous la voiture
def shot(**k): d = dict(BASE); d.update(k); return d
X = 3.5   # voiture arrêtée au mur
bg_shots = [
  shot(id="accroche", at=0, cam={"preset": "side", "yaw": 84, "pitch": 17, "dist": 7.6, "tx": -0.5, "ty": 0.8}, cam_to={"preset": "side", "yaw": 88, "pitch": 15, "dist": 7.0, "tx": -0.5, "ty": 0.8},
       hide=CUT, reflect=RC, cut_z=0.68, dummy=1, wheels=6, flow=0.6, flow_speed=2.6),
  shot(id="risque", at=1.80, cam={"preset": "wall", "yaw": 58, "pitch": 10, "dist": 12.5, "tx": 3.0, "ty": 1.2}, cam_to={"preset": "wall", "yaw": 62, "pitch": 10, "dist": 11.5, "tx": 3.0, "ty": 1.2},
       hide=CUT, reflect=RC, cut_z=0.68, dummy=1, wall=1, drive=1.0, drive_at=1.80),
  shot(id="vitesse", at=3.62, cam={"preset": "hero_tight", "yaw": 38, "pitch": 6, "dist": 7.8, "tx": 1.8}, cam_to={"preset": "hero_tight", "yaw": 32, "pitch": 6, "dist": 7.0, "tx": 1.8},
       x=1.8, wheels=13, flow=1, flow_speed=3.2),
  shot(id="hauteur", at=5.76, cam={"preset": "wall", "yaw": 80, "pitch": 5, "dist": 16.0, "tx": 4.4, "ty": 3.7}, drift=0,
       x=2.6, dummy=1, hide=CUT, reflect=RC, cut_z=0.68, wall=1),
  shot(id="choc", at=7.76, cam={"preset": "side", "yaw": 90, "pitch": 16, "dist": 9.8, "tx": 3.5, "ty": 0.85}, cam_to={"preset": "side", "yaw": 90, "pitch": 16, "dist": 9.2, "tx": 3.5, "ty": 0.85},
       x=0.3, drive=8.0, drive_at=7.76, stop_at=W("stops", "corps"), hide=CUT, reflect=RC, cut_z=0.68, dummy=1, wall=1,
       slow=[{"at": W("stops", "corps", -0.05), "dur": 2.0, "factor": 0.25}], shake_at=[W("stops", "corps")], shake=0.07,
       lunge=0.55, lunge_from=0, lunge_at=W("stops", "corps"), lunge_dur=2.2),
  shot(id="sans_ceinture", at=10.50, cam={"preset": "cabin", "yaw": 74, "pitch": 20, "dist": 3.6, "tx": X - 0.75, "ty": 0.95, "tz": 0.4}, cam_to={"preset": "cabin", "yaw": 78, "pitch": 18, "dist": 3.3, "tx": X - 0.75, "ty": 0.95, "tz": 0.4},
       x=X, hide=CUT, reflect=RC, cut_z=0.68, dummy=1, wall=1, lunge=0.7, lunge_from=0.55, lunge_dur=2.6),
  shot(id="percute", at=13.10, cam={"preset": "cabin", "yaw": 52, "pitch": 30, "dist": 4.4, "tx": X - 0.4, "ty": 0.85, "tz": 0.35}, cam_to={"preset": "cabin", "yaw": 56, "pitch": 28, "dist": 4.0, "tx": X - 0.4, "ty": 0.85, "tz": 0.35},
       x=X, hide=CUT, reflect=RC, cut_z=0.68, dummy=1, wall=1,
       lunge=1.0, lunge_from=0.7, lunge_at=W("slams", "devant", -0.3), lunge_dur=0.3,
       push=1.0, push_from=0, push_at=W("slams", "devant", -0.05), push_dur=0.3, shake_at=[W("slams", "devant")], shake=0.06),
  shot(id="devant", at=15.40, cam={"preset": "side", "yaw": 96, "pitch": 8, "dist": 5.6, "tx": X - 0.35, "ty": 0.95}, cam_to={"preset": "side", "yaw": 98, "pitch": 8, "dist": 5.2, "tx": X - 0.35, "ty": 0.95},
       x=X, hide=CUT, reflect=RC, cut_z=0.68, dummy=1, wall=1, lunge=1.0, lunge_from=1.0, push=1.0, push_from=1.0),
  shot(id="verdict", at=17.56, cam={"preset": "side", "yaw": 84, "pitch": 28, "dist": 4.8, "tx": X - 0.9, "ty": 0.45}, drift=0,
       x=X, hide=CUT, reflect=RC, cut_z=0.68, dummy=1, wall=1, lunge=0, lunge_from=0, push=0, push_from=0,
       belt=1, belt_from=0, belt_at=W("buckle", "retenir"), belt_dur=0.25),
  shot(id="suivant", at=20.30, cam={"preset": "hero", "yaw": 30, "pitch": 9, "dist": 10.0}, cam_to={"preset": "hero", "yaw": 24, "pitch": 9, "dist": 9.2},
       wheels=8, flow=1, flow_speed=2.6),
  shot(id="suivant2", at=23.10, cam={"preset": "side", "yaw": 88, "pitch": 5, "dist": 10.6}, cam_to={"preset": "side", "yaw": 86, "pitch": 5, "dist": 9.8},
       wheels=8, flow=1, flow_speed=2.6),
]
key = lambda lines: {"type": "text", "y": 230, "lines": lines}
L = lambda text, at=0, size=88, color="white": {"text": text, "size": size, "weight": 900, "at": at, "color": color}
shots2d = [
  {"id": "accroche", "elements": [
    key([L("WHY DOES A 30 MPH CRASH", 0, 64, "text2"), L("HIT LIKE A 3-STORY FALL?", 0, 72)]),
    {"type": "callout", "anchor": "dummy", "text": "NO BELT", "at": W("belt", "hook"), "dx": 200, "dy": -260, "color": "white", "out": 1.75}]},
  {"id": "vitesse", "from": {"line": "chute"}, "elements": [
    {"type": "hud", "from": 0, "to": 30, "label": "MPH · 48 KM/H", "color": "white", "y": 330, "size": 220, "at": W("thirty", "chute"), "hit_at": W("hour", "chute", -0.02)}]},
  {"id": "hauteur", "from": 5.76, "elements": [
    key([L("= A 3-STORY FALL", W("three-story", "chute", -0.05), 96)])]},
  {"id": "choc", "from": 7.76, "elements": [
    key([L("THE CAR STOPS.", W("stops", "corps", -0.05), 92), L("YOU DON'T.", W("body", "corps", -0.05), 92)]),
    {"type": "arrow", "anchor": "dummy", "pts": [[-40, -30], [120, -40], [260, -20]], "at": W("keeps", "corps"), "dur": 0.6, "width": 22}]},
  {"id": "sans_ceinture", "from": 10.50, "elements": [
    key([L("NOTHING HOLDS YOU", W("nothing", "arriere", -0.05), 90)]),
    {"type": "callout", "anchor": "dummy", "text": "NO BELT", "at": W("belt", "arriere"), "dx": 240, "dy": -300, "color": "white"}]},
  {"id": "percute", "from": 13.10, "elements": [
    key([L("YOU HIT THEM", W("slams", "devant", -0.05), 100)])]},
  {"id": "devant", "from": 15.40, "elements": [
    key([L("YOU HIT THEM", 0, 100)]),
    {"type": "callout", "anchor": "dummy_front", "text": "PERSON IN FRONT", "at": W("person", "devant"), "dx": 160, "dy": -330, "color": "white"}]},
  {"id": "verdict", "from": 17.56, "elements": [
    key([L("BUCKLE UP", W("buckle", "retenir", -0.05), 104), L("IN THE BACK", W("back", "retenir", -0.05), 104)]),
    {"type": "versus", "y": 1050, "panel": True, "width": 740, "rows": [{"title": "IN A CRASH", "at": W("buckle", "retenir"), "bars": [{"label": "NO BELT", "v": 0.9}, {"label": "BELT", "v": 0.15, "win": True}]}]}]},
  {"id": "suivant", "from": 20.30, "elements": [
    key([L("NEXT:", W("next", "question"), 64, "text2"), L("ELECTRIC CAR", W("electric", "question", -0.05), 96), L("1 GEAR?", W("one", "question", -0.05), 120)])]},
]
ep = {
  "id": "en_ep07_crash", "title": "Why does a 30 mph crash hit like a three-story fall?", "fps": 60,
  "theme": {"bg": "#1d2a3d", "bg2": "#2a3c56", "yellow": "#FF6B1A", "cyan": "#38d6ff"},
  "overlays": ["gauge", "steps", "captions"],
  "captions": {"max_width": 900, "max_chars": 30, "group": 5, "size": 40, "y": 1330, "active": "white", "base": "text2"},
  "steps": {"y": 1415, "labels": False, "items": [{"label": "BELT", "at": 0}, {"label": "SPEED", "at": 3.62}, {"label": "CRASH", "at": 7.76}, {"label": "IMPACT", "at": 13.10}, {"label": "VERDICT", "at": 17.56}]},
  "gauge": {"at": W("thirty", "chute"), "rise_at": W("hour", "chute"), "hit_at": W("three-story", "chute", -0.05), "out": 17.5, "floors": 3, "x": 46, "top": 560, "bottom": 1200, "width": 116},
  "sound": {"auto": "sobre",
    "music": {"file": "music_1_steel_and_seething", "peak_in_file": 27.0, "peak_at": W("slams", "devant"), "fade_in": 0.4, "fade_out": 1.6},
    "cues": [
      {"sfx": "zap", "at": 0.0, "dur": 1.6, "gain": 0.5}, {"sfx": "hum", "at": 0.0, "dur": 3.4, "gain": 0.3},
      {"sfx": "wind", "at": 0.0, "dur": 7.6, "gain": 0.35},
      {"sfx": "tick", "at": W("belt", "hook", 0.05), "gain": 0.35},
      {"sfx": "whoosh", "at": W("and", "hook", -0.15), "dur": 0.7, "gain": 0.5},
      {"sfx": "tick", "at": W("hour", "chute", -0.02), "gain": 0.4},
      {"sfx": "riser", "at": W("three-story", "chute", -1.3), "dur": 1.3, "gain": 0.45},
      {"sfx": "impact", "at": W("three-story", "chute", -0.04), "gain": 0.7},
      {"sfx": "riser", "at": W("stops", "corps", -0.9), "dur": 0.9, "gain": 0.45},
      {"sfx": "impact", "at": W("stops", "corps", -0.03), "gain": 0.95},
      {"sfx": "whoosh", "at": W("keeps", "corps", -0.1), "dur": 0.7, "gain": 0.4},
      {"sfx": "riser", "at": W("slams", "devant", -1.2), "dur": 1.2, "gain": 0.5},
      {"sfx": "impact", "at": W("slams", "devant", -0.03), "gain": 0.95},
      {"sfx": "tick", "at": W("buckle", "retenir", 0.25), "gain": 0.6},
      {"sfx": "whoosh", "at": W("next", "question", -0.15), "dur": 0.6, "gain": 0.4}]},
  "background": {"type": "holo3d", "variant": "Torched Graphite", "bloom": 0.5, "bloom_threshold": 1.4, "exposure": 1.45, "env": 1.1, "fog": 0.006, "fill": 1.1,
    "vignette": 0.12, "scanlines": 0, "aberration": 0, "bg_glow": 0, "rim_color": "#8fb4ff",
    "dummies": True, "wall_solid": True, "wall_color": "#c9d3df", "building_color": "#c9d3df", "shots": bg_shots},
  "shots": shots2d,
}
json.dump(ep, open("episodes/en_ep07_crash/episode.json", "w"), indent=1, ensure_ascii=False)
