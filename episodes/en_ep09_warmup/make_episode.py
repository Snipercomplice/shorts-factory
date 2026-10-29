# Usage : python3 episodes/en_ep09_warmup/make_episode.py (depuis la racine du dépôt) → réécrit episode.json
# Ép. 9 « chauffer sa voiture le matin » : montage YouTube, direction v3 clarté, découpage du 29/10 (decoupage.md).
import json
W = lambda w, line, off=0.0, nth=None: {k: v for k, v in {"word": w, "line": line, "offset": off or None, "nth": nth}.items() if v is not None}
BASE = {"look": "solid", "air": 0, "swirl": 0, "grid": 0, "pool": 0, "platform": 0, "reflect": 0.0, "drift": 0.35, "exposure": 1.0, "lights": 1, "flow": 0, "window": 0, "window_from": 0}
def shot(**k): d = dict(BASE); d.update(k); return d
L = lambda k: {"line": k}
HOOD = {"preset": "hood", "dist": 6.0}
# coupes : chaque plan dure 2 à 3 s (règle 9) ; verdict = image fixe
T = dict(p1=0, p2a=W("You'd", "intuition", -0.2), p2b=W("needs", "intuition", -0.1), p3a=W("But", "chiffre", -0.15), p3b=W("ready", "chiffre", -0.1),
         p4a=W("While", "chaleur", -0.2), p4b=W("all", "chaleur", -0.15), p5a=W("If", "rouler", -0.2), p5b=W("the", "rouler", -0.1, 0),
         p6=W("Your", "partage", -0.2), p7a=W("Now", "question", -0.15), p7b=W("someone", "question", -0.1))
bg_shots = [
  # 1 : le matin, la voiture garée ; les phares s'allument sur « start » (contact), petite secousse
  shot(id="matin", at=T["p1"], cam={"preset": "hero", "dist": 10.4}, cam_to={"preset": "hero", "dist": 9.4}, lights=1, lights_at=W("start", "hook"), exhaust=1,
       shake_at=[W("start", "hook", 0.1)], shake=0.03),
  # 2a : le pari : on laisse tourner, la fumée blanche du pot (matin froid) ; fil rouge
  shot(id="froid", at=T["p2a"], cam={"yaw": 205, "pitch": 12, "dist": 7.6, "tx": -1.6, "ty": 0.7, "tz": 0.0}, cam_to={"yaw": 200, "pitch": 12, "dist": 6.8, "tx": -1.6, "ty": 0.7, "tz": 0.0}, exhaust=1, drift=0.2),
  # 2b : on attend devant la voiture, les minutes passent (la barre PARKED monte lentement)
  shot(id="attente", at=T["p2b"], cam={"preset": "front_low", "dist": 7.4}, drift=0.15, exhaust=1),
  # 3a : le chiffre arrive : profil figé, compteur de secondes en haut
  shot(id="pret", at=T["p3a"], cam="side", drift=0.0, exhaust=1),
  # 3b : le compteur tombe sur 30 ; moteur moderne 3/4 avant serré
  shot(id="trente", at=T["p3b"], cam="hero_tight", drift=0.0, exhaust=1, slow=[{"at": W("thirty", "chiffre", -0.3), "dur": 0.8, "factor": 0.25}], shake_at=[W("thirty", "chiffre")], shake=0.04),
  # 4a : la voiture reste à l'arrêt, la chaleur commence à sortir du capot (contre-exemple : l'argent qui part)
  shot(id="arret", at=T["p4a"], cam={"yaw": 118, "pitch": 10, "dist": 9.6, "tx": -0.8, "ty": 0.9, "tz": 0.0}, heat=1.0, fx_in=0.6, drift=0.2, exhaust=1, exhaust_hot=1),
  # 4b : capot ôté, toute la chaleur monte dans l'air froid (orange = l'essence payée)
  shot(id="chaleur", at=T["p4b"], cam=dict(HOOD, dist=6.6), cam_to=dict(HOOD, dist=5.8), hide=["hood_all"], heat=1.0, fx_in=0.4, key=0.8),
  # 5a : la voiture part doucement (profil), la chaleur reste dans le moteur
  shot(id="depart", at=T["p5a"], x=-1.5, cam={"preset": "side", "dist": 12.5}, drive=2.4, drive_at=W("drive", "rouler"), heat=0.2),
  # 5b : on suit la voiture qui roule (3/4 arrière), la barre DRIVING monte vite
  shot(id="roule", at=T["p5b"], x=0.5, drive=2.4, cam={"preset": "rear34", "tx": 0.5}, cam_to={"preset": "rear34", "tx": 5.3}, move="linear", heat=0.1),
  # 6 : verdict, image fixe : même cadrage que le plan 1 (la fin répond au début)
  shot(id="verdict", at=T["p6"], cam="hero", drift=0.0, exhaust=0.5),
  # 7a : fin = appel au partage (h 29/10 19:52Z) : la voiture part (profil large), fumée faible
  shot(id="file", at=T["p7a"], x=-3.0, drive=3.0, cam={"preset": "side", "dist": 14.0}, drift=0.0, exhaust=0.3),
  # 7b : on la regarde s'éloigner sur la route (3/4 arrière, caméra fixe)
  shot(id="sen_va", at=T["p7b"], x=1.0, drive=3.0, cam={"preset": "rear34", "dist": 11.0, "tx": 1.0}, drift=0.0, exhaust=0.3),
]
key = lambda lines: {"type": "text", "y": 230, "lines": lines}
Lk = lambda text, at=0, size=88, color="white": {"text": text, "size": size, "weight": 900, "at": at, "color": color}
TITLE = [Lk("SHOULD YOU STILL", 0, 62, "text2"), Lk("WARM UP YOUR CAR", 0, 80), Lk("IN THE MORNING?", 0, 80)]
# h 29/10 19:50Z : « trop d'écritures, pourquoi 2 fois les sous-titres » → sous-titres seuls (plus gros), plus de phrases-clés
# ni de barre d'étapes ; restent la question-titre à 0 s, les deux compteurs (pari / révélation) et les barres.
shots2d = [
  {"id": "matin", "elements": []},   # h 29/10 20:02Z : « retire le titre au début, on en a pas besoin »
  {"id": "froid", "from": T["p2a"], "elements": []},
  {"id": "attente", "from": T["p2b"], "elements": [
    {"type": "hud", "from": 0, "to": 5, "label": "MINUTES?", "at": W("few", "intuition"), "hit_at": W("drive", "intuition", 0.2), "color": "white", "y": 330, "size": 210}]},
  {"id": "chiffre", "from": T["p3a"], "elements": [
    {"type": "hud", "from": 0, "to": 30, "label": "SECONDS", "at": W("ready", "chiffre"), "hit_at": W("thirty", "chiffre", 0.15), "color": "white", "y": 330, "size": 210}]},
  {"id": "arret", "from": T["p4a"], "elements": []},
  {"id": "verdict", "from": T["p6"], "elements": []},
  {"id": "suite", "from": T["p7a"], "elements": []},
]
ep = {
  "id": "en_ep09_warmup", "title": "Should you still warm up your car in the morning?", "fps": 60,
  "theme": {"bg": "#1d2a3d", "bg2": "#2a3c56", "yellow": "#FF6B1A", "cyan": "#38d6ff"},
  "overlays": ["duo", "captions"],
  "captions": {"max_width": 760, "max_chars": 18, "group": 3, "size": 66, "y": 1370, "active": "white", "base": "text2"},
  "steps": {"y": 1415, "labels": False, "items": [{"label": "MORNING", "at": 0}, {"label": "WAIT", "at": T["p2a"]}, {"label": "HEAT", "at": T["p4a"]}, {"label": "DRIVE", "at": T["p5a"]}, {"label": "VERDICT", "at": T["p6"]}]},
  # indicateur persistant : réchauffement du moteur, à l'arrêt / en roulant (sans chiffre)
  "duo": {"at": W("cold", "intuition", -0.1), "out": T["p7a"], "title": "ENGINE WARM-UP", "x": 46, "y": 1130, "w": 420, "start": [0.05, 0.05],
    "rows": [{"label": "PARKED", "color": "white"}, {"label": "DRIVING", "color": "white"}],
    "keys": [{"at": W("minutes", "intuition"), "v": [0.35, 0.05], "dur": 1.4},          # le pari : à l'arrêt, ça chauffe
             {"at": W("becomes", "chaleur"), "v": [0.42, 0.05], "dur": 1.0},            # l'argent part en chaleur, le moteur chauffe à peine
             {"at": W("warm", "rouler"), "v": [0.42, 0.95], "dur": 0.8}]},              # en roulant, il chauffe bien plus vite
  "sound": {"auto": "sobre", "ui": True,
    "bank": {"whoosh": ["trans_fast_swoosh", "trans_small_sweep", "trans_short_sweep", "whoosh_1"]},
    "music": {"file": "music_1_steel_and_seething", "peak_in_file": 27.0, "peak_at": W("thirty", "chiffre"), "fade_in": 0.4, "fade_out": 1.6},
    "cues": [
      {"sfx": "hum", "file": "amb_city_light_traffic", "at": 0.0, "dur": 26.0, "gain": 0.12},      # rue : circulation au loin
      {"sfx": "impact", "file": "car_keys", "at": W("start", "hook", -0.9), "gain": 0.3},
      {"sfx": "impact", "file": "car_start_ignition", "at": W("start", "hook", -0.2), "gain": 0.55}, # contact, le moteur démarre
      {"sfx": "riser", "at": W("thirty", "chiffre", -1.0), "dur": 1.0, "gain": 0.45},
      {"sfx": "impact", "at": W("thirty", "chiffre", 0.15), "gain": 0.45},
      {"sfx": "chime", "file": "ui_page_chime", "at": W("thirty", "chiffre", 0.05), "gain": 0.75},   # h : « un petit tiiin de dopamine » sur 30 secondes
      {"sfx": "whoosh", "file": "trans_tech_slide", "at": W("becomes", "chaleur", -0.1), "gain": 0.35},
      {"sfx": "impact", "file": "car_fast_drive_by", "at": W("drive", "rouler", -0.2), "dur": 2.0, "gain": 0.35},
      {"sfx": "impact", "file": "car_fast_drive_by", "at": W("Now", "question", -0.1), "gain": 0.4}]},
  "background": {"type": "holo3d", "variant": "Torched Graphite", "bloom": 0.2, "bloom_threshold": 3.0, "exposure": 1.0, "env": 1.1, "fog": 0.006, "fill": 1.1,
    "vignette": 0.12, "scanlines": 0, "aberration": 0, "bg_glow": 0, "rim_color": "#8fb4ff", "backdrop": "german_town_street_4k.hdr", "backdrop_rot": -55, "backdrop_height": 2.2, "backdrop_env": 0.9, "shots": bg_shots},
  "shots": shots2d,
}
s = json.dumps(ep, ensure_ascii=False)
for k, v in T.items(): s = s.replace(f'"{{{k}}}"', json.dumps(v))
json.dump(json.loads(s), open("episodes/en_ep09_warmup/episode.json", "w"), indent=1, ensure_ascii=False)
