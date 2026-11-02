#!/usr/bin/env python3
"""Contrôles APRÈS rendu d'un épisode (porte 2) : la vidéo exportée est-elle conforme, sans regarder d'images ?
  python3 tools/qa_video.py episodes/<id> [export.mp4] [--no-safezone] [--json rapport.json]
  python3 tools/qa_video.py --16x9 episodes_fr/<id> [video.mp4]   # vidéo longue FR 16:9 : tools/qa_video_long.py (B3)
Export par défaut : exports/<id>/<id>_YouTube_60fps.mp4, sinon /mnt/project-files/videos/<id>/<id>_YouTube_60fps.mp4.
Code de sortie 1 s'il y a une ALERTE. Ce qu'il vérifie (chaque test rattrape un défaut déjà vécu) :
  - format : 1080×1920, 60 i/s (30 pour les exports Instagram/TikTok) ;
  - durée : vidéo = total de episode.json ± 0,3 s, et voix (voix.mp3) finie au moins 1 s avant la fin (bug Trilogy :
    narration plus longue que la timeline) ;
  - son : −14 LUFS ± 1 (ebur128), crête vraie ≤ −1 dBTP ; ni clic au début ni rafale de bruit après le dernier mot
    (WAV Gemini lu brut, 2/11 : tools/reparer_voix.py) ;
  - écran noir (blackdetect ffmpeg) > 0,4 s hors carton final (écran vide des transitions shader, 24/10) ;
  - image figée (freezedetect) : ATTENTION ≥ 1 s, ALERTE ≥ 2 s (grain et sous-titres bougent normalement) ;
  - zone sûre : rendu de contrôle SAFE_ZONE=1 à 2 images/s (Chromium, pas de vidéo), cadres jaunes détectés par pixels :
    0 débordement de texte dans les bandes couvertes par les interfaces (ép. 3 : sous-titres dans la bande droite).
Si un test échoue, une planche de contrôle à 10 i/s autour de l'instant fautif est écrite dans build/<id>/qa/ :
c'est ce qu'on regarde ensuite, pas avant."""
import argparse, json, os, re, shutil, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decoupage_lib import ROOT, Resolver, load_episode_dir

LUFS, LUFS_TOL, TP_MAX = -14.0, 1.0, -1.0
BLACK_MIN, FREEZE_WARN, FREEZE_ALERT, DUR_TOL, VOICE_MARGIN = 0.4, 1.0, 2.0, 0.3, 1.0
YELLOW = (255, 210, 63)   # cadre de HF.el.safezone


class Report:
    def __init__(self): self.items = []
    def alert(self, c, m): self.items.append(("ALERTE", c, m)); print(f"  ALERTE    {c} : {m}")
    def warn(self, c, m): self.items.append(("ATTENTION", c, m)); print(f"  ATTENTION {c} : {m}")
    def ok(self, c, m): self.items.append(("ok", c, m)); print(f"            {c} : {m}")
    @property
    def alerts(self): return [i for i in self.items if i[0] == "ALERTE"]


def sh(args):
    return subprocess.run(args, capture_output=True, text=True).stdout + ""


def ffmpeg_log(args):
    return subprocess.run(["ffmpeg", "-nostdin", "-v", "info", *args, "-f", "null", "-"], capture_output=True, text=True).stderr


def probe(path):
    v = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-of", "json", path])
    f = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    s = json.loads(v)["streams"][0]
    n, d = s["r_frame_rate"].split("/")
    return s["width"], s["height"], round(int(n) / int(d), 2), float(f.strip() or 0)


def duration(path):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).strip() or 0)


def control_sheet(video, t, out_dir, ep_id):
    """20 images à 10 i/s autour de t (±1 s), en une image : build/<id>/qa/qa_<t>.png."""
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, f"qa_{t:05.1f}s.png".replace(" ", "0"))
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{max(0, t - 1):.2f}", "-t", "2", "-i", video,
                    "-vf", "fps=10,scale=270:480,tile=10x2", "-frames:v", "1", out], capture_output=True)
    return out


def check_safezone(ep_dir, ep, total, R, build):
    """Build SAFE_ZONE=1, images à 2 i/s par studio/holo3d/shoot.mjs, pixels jaunes = cadre de débordement."""
    from PIL import Image
    zs = os.path.join(build, "zs")
    r = subprocess.run(["node", os.path.join(ROOT, "studio", "build.mjs"), ep_dir, zs], env={**os.environ, "SAFE_ZONE": "1"}, capture_output=True, text=True)
    if r.returncode:
        R.alert("zone sûre", "build SAFE_ZONE impossible : " + r.stderr.strip().splitlines()[-1]); return
    frames = os.path.join(zs, "frames"); shutil.rmtree(frames, ignore_errors=True)
    times = [round(k * 0.5, 2) for k in range(int(total / 0.5) + 1) if k * 0.5 < total]
    r = subprocess.run(["node", os.path.join(ROOT, "studio", "holo3d", "shoot.mjs"), zs, frames, ",".join(map(str, times)), "--scale", "0.5"], capture_output=True, text=True)
    if r.returncode:
        R.alert("zone sûre", "capture impossible : " + (r.stderr or r.stdout).strip().splitlines()[-1]); return
    bad = []
    for t in times:
        p = os.path.join(frames, f"t{t:.2f}".replace(".", "_") + ".png")
        if not os.path.exists(p):
            continue
        import numpy as np
        px = np.asarray(Image.open(p).convert("RGB")).astype(int)
        n = int((np.abs(px - np.array(YELLOW)).max(axis=2) < 12).sum())
        if n > 150:   # un cadre de 6 px autour d'un mot fait > 1 000 px à l'échelle 0,5
            bad.append((t, n))
    if bad:
        R.alert("zone sûre", f"texte dans une bande couverte par l'interface à {', '.join(f'{t:.1f} s' for t, _ in bad[:8])}{' …' if len(bad) > 8 else ''} (images : {frames})")
    else:
        R.ok("zone sûre", f"{len(times)} images à 2 i/s, aucun cadre de débordement")


def main():
    if "--16x9" in sys.argv:   # vidéo longue de la chaîne FR (1/11) : contrôles propres dans qa_video_long.py (B3)
        import qa_video_long
        sys.exit(qa_video_long.main(sys.argv[1:]))
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("episode"); ap.add_argument("video", nargs="?")
    ap.add_argument("--no-safezone", action="store_true"); ap.add_argument("--json")
    a = ap.parse_args()
    d = load_episode_dir(a.episode)
    ep = d["episode"] or {}
    ep_id = ep.get("id") or os.path.basename(os.path.abspath(a.episode))
    video = a.video
    if not video:
        for c in (os.path.join(ROOT, "exports", ep_id, f"{ep_id}_YouTube_60fps.mp4"), f"/mnt/project-files/videos/{ep_id}/{ep_id}_YouTube_60fps.mp4"):
            if os.path.exists(c):
                video = c; break
    if not video or not os.path.exists(video):
        raise SystemExit("export introuvable : donner le chemin du .mp4")
    build = os.path.join(ROOT, "build", ep_id)
    qa_dir = os.path.join(build, "qa")
    R = Report()
    print(f"qa {ep_id} : {video}")
    total = ep.get("total", d["timeline"]["total"])
    res = Resolver(d["words"], d["timeline"])
    endcard_at = None
    try:
        shots = res.resolve(ep.get("background", {}), "background").get("shots", [])
        endcard_at = next((s["at"] for s in shots if s["kind"] == "endcard"), None)
    except ValueError as e:
        R.warn("episode.json", str(e))
    # ---- format
    w, h, fps, vdur = probe(video)
    want_fps = 60 if "60fps" in os.path.basename(video) else 30
    if (w, h) != (1080, 1920) or abs(fps - want_fps) > 0.5:
        R.alert("format", f"{w}×{h} à {fps} i/s (attendu 1080×1920 à {want_fps})")
    else:
        R.ok("format", f"{w}×{h}, {fps} i/s")
    # ---- durée
    if abs(vdur - total) > DUR_TOL:
        R.alert("durée", f"vidéo {vdur:.2f} s, episode.json annonce {total:.2f} s (± {DUR_TOL})")
    else:
        R.ok("durée", f"{vdur:.2f} s (= {total} s)")
    voice = os.path.join(a.episode, "voix.mp3")
    if os.path.exists(voice):
        vd = duration(voice)
        if vd > vdur - VOICE_MARGIN:
            R.alert("durée", f"voix {vd:.2f} s pour une vidéo de {vdur:.2f} s : la voix finit trop tard (marge {VOICE_MARGIN} s)")
        # clic en tête / rafale de bruit après le dernier mot (WAV Gemini lu brut, ép. 6 à 24, corrigé le 2/11)
        import reparer_voix
        if reparer_voix.verifier(voice) or reparer_voix.verifier(video, voice):
            R.alert("son", "clic au début ou bruit après le dernier mot → python3 tools/reparer_voix.py (voix ou video)")
        else:
            R.ok("son", "ni clic au début ni bruit après le dernier mot")
    # ---- son
    log = ffmpeg_log(["-i", video, "-af", "ebur128=peak=true", "-vn"])
    m = re.search(r"Integrated loudness:\s*I:\s*(-?[\d.]+) LUFS", log); tp = re.search(r"Peak:\s*(-?[\d.]+) dBFS", log)
    if not m:
        R.alert("son", "pas de piste audio mesurable")
    else:
        lu = float(m.group(1))
        if abs(lu - LUFS) > LUFS_TOL:
            R.alert("son", f"{lu:.1f} LUFS (attendu {LUFS} ± {LUFS_TOL})")
        elif tp and float(tp.group(1)) > TP_MAX:
            R.alert("son", f"crête {tp.group(1)} dBTP (au plus {TP_MAX})")
        else:
            R.ok("son", f"{lu:.1f} LUFS, crête {tp.group(1) if tp else '?'} dBTP")
    # ---- écran noir, image figée
    log = ffmpeg_log(["-i", video, "-vf", f"blackdetect=d={BLACK_MIN}:pix_th=0.10,freezedetect=n=-50dB:d={FREEZE_WARN}", "-an"])
    for s, e, du in re.findall(r"black_start:([\d.]+) black_end:([\d.]+) black_duration:([\d.]+)", log):
        s, e, du = float(s), float(e), float(du)
        if endcard_at is not None and s >= endcard_at - 0.5:
            continue
        R.alert("écran noir", f"{du:.2f} s de noir de {s:.2f} à {e:.2f} s (au plus {BLACK_MIN} s) → {control_sheet(video, s, qa_dir, ep_id)}")
    starts = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"freeze_end: ([\d.]+)", log)]
    for i, s in enumerate(starts):
        e = ends[i] if i < len(ends) else vdur
        if endcard_at is not None and s >= endcard_at - 0.5:
            continue
        du = e - s
        if du >= FREEZE_ALERT:
            R.alert("image figée", f"{du:.1f} s sans aucun mouvement de {s:.1f} à {e:.1f} s → {control_sheet(video, s, qa_dir, ep_id)}")
        elif du >= FREEZE_WARN:
            R.warn("image figée", f"{du:.1f} s sans mouvement de {s:.1f} à {e:.1f} s")
    # ---- zone sûre
    if not a.no_safezone and ep:
        check_safezone(a.episode, ep, total, R, build)
    n = len(R.alerts)
    print(f"{n} alerte(s)" if n else "0 alerte : bon pour « ok vidéo »")
    if a.json:
        json.dump([{"niveau": l, "categorie": c, "message": m} for l, c, m in R.items], open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.exit(1 if n else 0)


if __name__ == "__main__":
    main()
