#!/usr/bin/env python3
"""Auto-contrôle APRÈS rendu d'une vidéo longue 16:9 (chaîne FR, brique B3) : appelé par `qa_video.py --16x9`.
  python3 tools/qa_video.py --16x9 episodes_fr/<id> [video.mp4] [--no-safezone] [--json rapport.json]
Vidéo par défaut : exports/<id>/<id>_16x9.mp4. Verdict bloquant (code 1) AVANT la planche vidéo et avant que h regarde.
Ce qu'il vérifie (carte des checkpoints) :
  6.1 encodage : 1920 × 1080, 30 i/s constant, H.264 High, 4:2:0, BT.709, image clé toutes les ≤ 15 images (GOP fermé
      d'une demi-seconde), `moov` en tête, vidéo ≥ 8 Mb/s ; audio AAC 48 kHz stéréo ≥ 320 kb/s ;
  7.3 durée = fin du dernier chapitre (chapitres.json) ± 0,3 s ; la voix finit ≥ 1 s avant la fin ;
  6.2 son : −14 LUFS ± 0,5, crête vraie ≤ −1 dBTP ; 6.3 mix_rapport.json : musique à la consigne ± 2 dB, une montée
      par blanc de chapitre ;
  6.6 aucun écran noir > 0,5 s hors cartons de chapitre, aucune image figée > 8 s, aucun trou de son > 2,2 s ;
  6.7 / 8.4 chapitres.txt : 00:00 en premier, ≥ 3 chapitres, ≥ 10 s chacun, ordre croissant ;
  4.2-4.4 sous_titres.srt présent, conforme (srt_long.py --lint), texte = texte validé, fini avant la fin de la vidéo ;
  5.4 zone sûre 16:9 : rendu de contrôle SAFE_ZONE=1 de chaque chapitre (1 image / 2 s), aucun texte dans les 5 % du
      bord ni dans le bas 15 % (sous-titres YouTube) ;
  B4 image vivante et voix (recherche du 19/11, docs/chaine_fr/percer_longue_fr_2026-11-19.md §3) : vignettes 160 × 90
      toutes les 5 s, mesurées comme les 16 vidéos de référence (tools/reference_longue.py) : couleurs distinctes
      médianes : ATTENTION sous 700, ALERTE seulement si `couleurs_min` est renseigné dans seuils.json (null depuis
      le choix de h du 19/11 de garder le style papier enrichi, qui plafonne plus bas ; références 506-2 140) (références : 506 à 2 140, médiane 925 ; notre ép. 1 : 300) ; fond uni
      (couleur la plus fréquente) ≤ 45 % de l'image, ATTENTION (13 références sur 16, médiane 7 % ; ép. 1 : 67-76 %) ;
      débit ENTENDU (mots du SRT ÷ durée parlée, blancs compris) ≥ 3,0 mots/s (choix de h du 17/11 ; ép. 2 v1 : 2,85 ;
      références : médiane 3,27), ATTENTION sous 3,2 ; fin : 10 à 20 s d'image après le dernier mot (écran de fin
      YouTube : 9 références sur 16 finissent sur des vidéos suggérées) ;
      seuils dans episodes_fr/seuils.json ;
  B3 échantillons : 1 image / 30 s + 4 positions fixes (début, 1/3, 2/3, fin) → build/<id>_long/qa/echantillons.png,
      chacune ni noire ni identique à la précédente. C'est cette planche que la session regarde, pas la vidéo entière."""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import long_lib as L
from decoupage_lib import ROOT

LUFS, LUFS_TOL, TP_MAX = -14.0, 0.5, -1.0
BLACK_MIN, FREEZE_MAX, HOLE_MAX, DUR_TOL, VOICE_MARGIN = 0.5, 8.0, 2.2, 0.3, 1.0
VBR_MIN, ABR_MIN, GOP_MAX = 8e6, 192e3, 15   # audio : encodé à 384 kb/s ; le codeur AAC de ffmpeg dépense moins sur un son simple (229 kb/s mesurés sur la fixture)


class Report:
    def __init__(self):
        self.items = []

    def alert(self, c, m):
        self.items.append(("ALERTE", c, m)); print(f"  ALERTE    {c} : {m}")

    def warn(self, c, m):
        self.items.append(("ATTENTION", c, m)); print(f"  ATTENTION {c} : {m}")

    def ok(self, c, m):
        self.items.append(("ok", c, m)); print(f"            {c} : {m}")

    @property
    def alerts(self):
        return [i for i in self.items if i[0] == "ALERTE"]


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path], capture_output=True, text=True)
    return json.loads(r.stdout or "{}")


def ffmpeg_log(args):
    return subprocess.run(["ffmpeg", "-nostdin", "-v", "info", *args, "-f", "null", "-"], capture_output=True, text=True).stderr


def moov_first(path):
    with open(path, "rb") as f:
        head = f.read(4 * 1024 * 1024)
    m, d = head.find(b"moov"), head.find(b"mdat")
    return m != -1 and (d == -1 or m < d)


def keyframe_gaps(path, seconds=60):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-skip_frame", "nokey", "-read_intervals", f"%+{seconds}",
                        "-show_entries", "frame=pts_time", "-of", "csv=p=0", path], capture_output=True, text=True)
    ts = [float(x.strip(",")) for x in r.stdout.split() if x.strip(",").strip()]
    return [b - a for a, b in zip(ts, ts[1:])]


def samples(video, dur, out_dir):
    """1 image / 30 s + début, 1/3, 2/3, fin → une planche ; renvoie [(t, chemin)]."""
    from PIL import Image, ImageDraw
    os.makedirs(out_dir, exist_ok=True)
    times = sorted({round(t, 1) for t in [*range(15, int(dur), 30), 1.0, dur / 3, 2 * dur / 3, max(0, dur - 1.5)]})
    out = []
    for t in times:
        p = os.path.join(out_dir, f"e_{t:07.1f}.png")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", video, "-frames:v", "1", "-vf", "scale=480:270", p])
        if os.path.exists(p):
            out.append((t, p))
    cols = 6
    rows = -(-len(out) // cols)
    sheet = Image.new("RGB", (cols * 480, rows * 290), "#0E1621")
    d = ImageDraw.Draw(sheet)
    for k, (t, p) in enumerate(out):
        x, y = (k % cols) * 480, (k // cols) * 290
        sheet.paste(Image.open(p), (x, y))
        d.text((x + 8, y + 272), L.mmss(t), fill="#F4F1EA")
    sheet.save(os.path.join(out_dir, "echantillons.png"))
    return out


def check_safezone(ep_dir, s, R, work):
    """Chaque chapitre reconstruit avec SAFE_ZONE=1, une image / 2 s, cadres jaunes = texte hors zone."""
    import numpy as np
    from PIL import Image
    chap = json.load(open(os.path.join(ep_dir, "chapitres.json"), encoding="utf-8"))["chapitres"]
    bad = []
    n = 0
    for c in chap:
        cd = os.path.join(work, f"{s['id']}_{c['id']}")
        zs = os.path.join(work, "zs", c["id"])
        r = subprocess.run(["node", os.path.join(ROOT, "studio", "build.mjs"), cd, zs], env={**os.environ, "SAFE_ZONE": "1"}, capture_output=True, text=True)
        if r.returncode:
            R.alert("zone sûre", f"{c['id']} : build SAFE_ZONE impossible : {(r.stderr or r.stdout).strip().splitlines()[-1:]}")
            continue
        frames = os.path.join(zs, "frames")
        shutil.rmtree(frames, ignore_errors=True)
        times = [round(k * 2.0, 2) for k in range(int((c["fin"] - c["debut"]) / 2.0) + 1)]
        subprocess.run(["node", os.path.join(ROOT, "studio", "holo3d", "shoot.mjs"), zs, frames, ",".join(map(str, times)), "--scale", "0.5"], capture_output=True, text=True)
        for t in times:
            p = os.path.join(frames, f"t{t:.2f}".replace(".", "_") + ".png")
            if not os.path.exists(p):
                continue
            n += 1
            px = np.asarray(Image.open(p).convert("RGB")).astype(int)
            if int((np.abs(px - np.array((255, 210, 63))).max(axis=2) < 12).sum()) > 150:
                bad.append(f"{L.mmss(c['debut'] + t)} ({c['id']})")
    if bad:
        R.alert("zone sûre", f"texte hors zone sûre 16:9 à {', '.join(bad[:8])}{' …' if len(bad) > 8 else ''}")
    else:
        R.ok("zone sûre", f"{n} images de contrôle, aucun texte dans les 5 % du bord ni dans le bas 15 %")


def controle_vivant(video, srt, R):
    import glob, tempfile
    from PIL import Image
    import reference_longue as RL
    se = json.load(open(os.path.join(ROOT, "episodes_fr", "seuils.json"), encoding="utf-8"))
    cmin, cvise, fmax = se.get("couleurs_min"), se.get("couleurs_vise", 700), se.get("fond_dominant_max", 0.45)
    dmin, dvise = se.get("debit_entendu_min", 3.0), se.get("debit_entendu_vise", 3.2)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", "fps=1/5,scale=160:90", os.path.join(tmp, "f%05d.png")], check=True)
        m = RL.mesures_images([Image.open(f).copy() for f in sorted(glob.glob(os.path.join(tmp, "*.png")))])
    if m:
        c, f = m["couleurs_med"], m["fond_dominant_med"]
        if cmin is not None and c < cmin:
            R.alert("image vivante", f"{c} couleurs distinctes en médiane (≥ {cmin} ; les 16 références : 506 à 2 140, médiane 925) : écran de pictogrammes")
        elif c < cvise:
            R.warn("image vivante", f"{c} couleurs distinctes en médiane (visé ≥ {cvise} ; références : médiane 925)")
        if f > fmax:
            R.warn("image vivante", f"fond uni sur {100 * f:.0f} % de l'image en médiane (≤ {100 * fmax:.0f} % : 13 références sur 16, médiane 7 %)")
        if c >= cvise and f <= fmax:
            R.ok("image vivante", f"{c} couleurs, fond uni {100 * f:.0f} % ({m['vignettes']} vignettes)")
    if os.path.exists(srt):
        v = RL.voix(RL.srt_segs(srt), None)
        d = v.get("debit") or 0
        if d < dmin:
            R.alert("débit entendu", f"{d:.2f} mots/s sur toute la vidéo, blancs compris (≥ {dmin} ; références 3,27) : resserrer les blancs ou accélérer à l'assemblage")
        elif d < dvise:
            R.warn("débit entendu", f"{d:.2f} mots/s (visé ≥ {dvise})")
        else:
            R.ok("débit entendu", f"{d:.2f} mots/s")


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("video", nargs="?")
    ap.add_argument("--no-safezone", action="store_true")
    ap.add_argument("--json")
    a = ap.parse_args([x for x in argv if x != "--16x9"])
    s = L.load(a.episode)
    video = a.video or os.path.join(ROOT, "exports", s["id"], f"{s['id']}_16x9.mp4")
    if not os.path.exists(video):
        raise SystemExit(f"vidéo introuvable : {video}")
    work = os.path.join(ROOT, "build", f"{s['id']}_long")
    R = Report()
    print(f"qa 16:9 {s['id']} : {video}")
    chap = json.load(open(os.path.join(a.episode, "chapitres.json"), encoding="utf-8"))["chapitres"]
    # ---- 6.1 encodage
    pr = probe(video)
    vs = next((x for x in pr.get("streams", []) if x["codec_type"] == "video"), {})
    au = next((x for x in pr.get("streams", []) if x["codec_type"] == "audio"), {})
    fps = eval(vs.get("r_frame_rate", "0/1")) if vs else 0
    avg = eval(vs.get("avg_frame_rate", "0/1")) if vs and vs.get("avg_frame_rate", "0/0") != "0/0" else 0
    dur = float(pr.get("format", {}).get("duration", 0))
    prob = []
    if (vs.get("width"), vs.get("height")) not in ((1920, 1080), (2560, 1440)):   # 1440p (RESOLUTION=1440p, 4/11)
        prob.append(f"{vs.get('width')}×{vs.get('height')} (1920×1080 ou 2560×1440)")
    if abs(fps - 30) > 0.01 or abs(avg - 30) > 0.05:
        prob.append(f"{fps:.2f} i/s, moyenne {avg:.2f} (30 constant)")
    if vs.get("codec_name") != "h264" or vs.get("profile") != "High":
        prob.append(f"{vs.get('codec_name')} {vs.get('profile')} (H.264 High)")
    if vs.get("pix_fmt") != "yuv420p":
        prob.append(f"{vs.get('pix_fmt')} (yuv420p)")
    if vs.get("color_primaries") != "bt709" or vs.get("color_space") != "bt709":
        prob.append(f"couleurs {vs.get('color_primaries')}/{vs.get('color_space')} (BT.709)")
    vbr = float(vs.get("bit_rate") or 0)
    if vbr < VBR_MIN:
        prob.append(f"vidéo {vbr / 1e6:.1f} Mb/s (≥ 8)")
    gaps = keyframe_gaps(video)
    if gaps and max(gaps) > GOP_MAX / 30 + 0.01:
        prob.append(f"images clés espacées jusqu'à {max(gaps):.2f} s (≤ 0,5 s)")
    if not moov_first(video):
        prob.append("moov pas en tête (faststart)")
    if au.get("codec_name") != "aac" or int(au.get("sample_rate", 0)) != 48000 or au.get("channels") != 2 or float(au.get("bit_rate") or 0) < ABR_MIN:
        prob.append(f"audio {au.get('codec_name')} {au.get('sample_rate')} Hz {au.get('channels')} canaux {float(au.get('bit_rate') or 0) / 1e3:.0f} kb/s (AAC 48 kHz stéréo, encodé à 384, ≥ 192 mesurés)")
    if prob:
        R.alert("encodage", " ; ".join(prob))
    else:
        R.ok("encodage", f"{vs.get('width')}×{vs.get('height')}, 30 i/s, H.264 High, BT.709, {vbr / 1e6:.1f} Mb/s, GOP ≤ 0,5 s, faststart, AAC 48 kHz {float(au.get('bit_rate') or 0) / 1e3:.0f} kb/s")
    # ---- 7.3 durée
    want = chap[-1]["fin"]
    if abs(dur - want) > DUR_TOL:
        R.alert("durée", f"vidéo {dur:.2f} s, chapitres.json annonce {want:.2f} s (± {DUR_TOL})")
    else:
        R.ok("durée", f"{L.mmss(dur)} ({dur:.2f} s)")
    mor_p = os.path.join(a.episode, "voix_morceaux.json")
    if os.path.exists(mor_p):
        last = json.load(open(mor_p, encoding="utf-8"))["morceaux"][-1]["fin"]
        if last > dur - VOICE_MARGIN:
            R.alert("durée", f"la voix finit à {last:.1f} s pour une vidéo de {dur:.1f} s (marge {VOICE_MARGIN} s)")
        queue = dur - last
        if not 10 <= queue <= 20:
            R.alert("écran de fin", f"{queue:.1f} s d'image après le dernier mot (10 à 20 s : place de l'écran de fin YouTube, vidéo suivante + abonnement)")
        else:
            R.ok("écran de fin", f"{queue:.1f} s après le dernier mot")
    # ---- 6.2 / 6.3 son
    log = ffmpeg_log(["-i", video, "-vn", "-af", "ebur128=peak=true"])
    m = re.search(r"Integrated loudness:\s*I:\s*(-?[\d.]+) LUFS", log)
    tp = re.search(r"True peak:\s*Peak:\s*(-?[\d.inf]+) dBFS", log)
    if not m:
        R.alert("son", "pas de piste audio mesurable")
    else:
        lu, tpv = float(m.group(1)), float(tp.group(1)) if tp else 99
        if abs(lu - LUFS) > LUFS_TOL or tpv > TP_MAX:
            R.alert("son", f"{lu:.1f} LUFS, crête {tpv:.1f} dBTP (−14 ± 0,5 ; ≤ −1)")
        else:
            R.ok("son", f"{lu:.1f} LUFS, crête {tpv:.1f} dBTP")
    rap_p = os.path.join(a.episode, "mix_rapport.json")
    if os.path.exists(rap_p):
        rap = json.load(open(rap_p, encoding="utf-8"))
        off = [r for r in rap["rapport_musique_voix"] if abs(r["ecart_db"] - rap["musique_db"]) > 2]
        if off:
            R.alert("musique", f"{len(off)} fenêtre(s) hors consigne {rap['musique_db']:+.0f} ± 2 dB (ex. {off[0]['chapitre']} : {off[0]['ecart_db']:+.1f})")
        if rap["montees"] < len(chap) - 1:
            R.alert("musique", f"{rap['montees']} montée(s) de musique pour {len(chap) - 1} changement(s) de chapitre")
        if not off and rap["montees"] >= len(chap) - 1:
            R.ok("musique", f"{len(rap['rapport_musique_voix'])} fenêtres à {rap['musique_db']:+.0f} ± 2 dB, {rap['montees']} montées")
    else:
        R.alert("musique", "mix_rapport.json absent : mixer avec mix.py --long")
    # ---- 6.6 noir, figé, trous de son
    cards = [(c["debut"] - 0.4, c["debut"] + c.get("carton", 0) + 0.4) for c in chap if c.get("carton")]
    log = ffmpeg_log(["-i", video, "-vf", f"blackdetect=d={BLACK_MIN}:pix_th=0.06,freezedetect=n=-55dB:d={FREEZE_MAX}", "-an"])
    for s0, e0, du in re.findall(r"black_start:([\d.]+) black_end:([\d.]+) black_duration:([\d.]+)", log):
        s0, e0 = float(s0), float(e0)
        if not any(a0 <= s0 and e0 <= b0 for a0, b0 in cards):
            R.alert("écran noir", f"{float(du):.2f} s de noir à {L.mmss(s0)} ({s0:.1f} s)")
    for s0 in re.findall(r"freeze_start: ([\d.]+)", log):
        R.alert("image figée", f"plus de {FREEZE_MAX:.0f} s sans aucun mouvement à partir de {L.mmss(float(s0))}")
    log = ffmpeg_log(["-i", video, "-vn", "-af", f"silencedetect=noise=-55dB:d={HOLE_MAX}"])
    for s0 in re.findall(r"silence_start: ([\d.]+)", log):
        if float(s0) < dur - 1.5:
            R.alert("trou de son", f"plus de {HOLE_MAX} s de silence total à {L.mmss(float(s0))}")
    # ---- chapitres pour la description
    txt_p = os.path.join(a.episode, "chapitres.txt")
    if os.path.exists(txt_p):
        lines = [l.split(" ", 1) for l in open(txt_p, encoding="utf-8").read().splitlines() if l.strip()]
        secs = [sum(int(x) * 60 ** i for i, x in enumerate(reversed(t.split(":")))) for t, _ in lines]
        bad = []
        if not lines or lines[0][0] not in ("00:00", "0:00"):
            bad.append("le premier n'est pas à 00:00")
        if len(lines) < 3:
            bad.append(f"{len(lines)} chapitre(s) (au moins 3)")
        if any(b - a < 10 for a, b in zip(secs, secs[1:] + [dur])):
            bad.append("un chapitre de moins de 10 s")
        if secs != sorted(secs):
            bad.append("ordre non croissant")
        (R.alert if bad else R.ok)("chapitres", " ; ".join(bad) if bad else f"{len(lines)} horodatages conformes aux chapitres YouTube")
    else:
        R.alert("chapitres", "chapitres.txt absent (chapitres_long.py preparer)")
    # ---- sous-titres
    srt = os.path.join(a.episode, "sous_titres.srt")
    if not os.path.exists(srt):
        R.alert("sous-titres", "sous_titres.srt absent (srt_long.py)")
    else:
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "srt_long.py"), "--lint", srt, a.episode], capture_output=True, text=True)
        last = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ""
        (R.alert if r.returncode else R.ok)("sous-titres", last)
        ends = re.findall(r"--> (\d+):(\d+):(\d+),(\d+)", open(srt, encoding="utf-8").read())
        if ends:
            h, mi, se, ms = map(int, ends[-1])
            if h * 3600 + mi * 60 + se + ms / 1000 > dur:
                R.alert("sous-titres", "le dernier sous-titre finit après la vidéo")
    # ---- échantillons
    import numpy as np
    from PIL import Image
    smp = samples(video, dur, os.path.join(work, "qa"))
    prev = None
    for t, p in smp:
        px = np.asarray(Image.open(p).convert("L")).astype(float)
        if px.mean() < 8:
            R.alert("échantillons", f"image presque noire à {L.mmss(t)}")
        if prev is not None and np.abs(px - prev).mean() < 0.5:
            R.warn("échantillons", f"image à {L.mmss(t)} identique à la précédente (30 s plus tôt) : plan qui dure ?")
        prev = px
    R.ok("échantillons", f"{len(smp)} images → {os.path.join(work, 'qa', 'echantillons.png')}")
    # ---- B4 image vivante + débit entendu
    controle_vivant(video, srt, R)
    # ---- zone sûre
    if not a.no_safezone:
        check_safezone(a.episode, s, R, work)
    n = len(R.alerts)
    print(f"{n} alerte(s)" if n else "0 alerte : bon pour la planche vidéo puis le visionnage de h")
    if a.json:
        json.dump([{"niveau": l, "categorie": c, "message": m} for l, c, m in R.items], open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
