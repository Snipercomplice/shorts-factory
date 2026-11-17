#!/usr/bin/env python3
"""Vidéo longue 16:9 (chaîne FR) : un épisode en chapitres rendus séparément, puis assemblés (checkpoints 6.1, 6.7).
  python3 tools/chapitres_long.py episodes_fr/<id> estimer      # words.json + timeline.json estimés (sans voix)
  python3 tools/chapitres_long.py episodes_fr/<id> preparer     # un projet flat2d par chapitre + chapitres.json/.txt
  python3 tools/chapitres_long.py episodes_fr/<id> rendre [c3]  # rendu 30 i/s chapitre par chapitre (EN TÂCHE DE FOND)
  python3 tools/chapitres_long.py episodes_fr/<id> assembler    # concaténation sans réencodage → muet.mp4
  python3 tools/chapitres_long.py episodes_fr/<id> exporter mix.wav   # encodage YouTube 16:9 → exports/<id>/<id>_16x9.mp4

Entrées dans `episodes_fr/<id>/` : script.json (format long, tools/long_lib.py), words.json et timeline.json de la
voix entière (align_voice.py sur voix.mp3, ou `estimer`), et un découpage par chapitre `decoupage/<cN>.json` au
format des Shorts (studio/flat2d/SCENES.md) avec deux différences : un nombre seul = secondes depuis le début du
chapitre (pas de la vidéo), et les plans ne renvoient qu'aux phrases du chapitre. Par défaut : pas de sous-titres
incrustés (le SRT part à côté, srt_long.py), pas de carton final, pas d'ambiance de rue, pas de musique dans le
chapitre (elle est posée sur toute la vidéo par `mix.py --long`), grain seul en calque.

Découpage du temps : le chapitre N commence juste après le dernier mot du chapitre N-1 (le blanc de ~1,8 s entre
deux chapitres est couvert par le carton « Chapitre N » + la question du chapitre) ; le chapitre 1 commence à 0
(ouverture à froid, pas de carton). Les bornes sont calées sur les images (1/30 s) pour que la concaténation tombe
juste. `preparer` écrit `chapitres.json` (bornes, titres) et `chapitres.txt` (horodatages pour la description :
00:00 en premier, ≥ 10 s chacun). `rendre` saute un chapitre dont le projet n'a pas changé (empreinte) ; un rendu
de 15 min dépasse la limite d'une tâche : lancer cette commande en tâche de fond (run_in_background), jamais avec &.
Sorties de travail dans build/<id>_long/ (hors dépôt)."""
import copy
import hashlib
import glob
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import long_lib as L
from decoupage_lib import ROOT

FPS = 30
CARD_MIN, CARD_MAX = 1.2, 2.4
TAIL = 1.5     # image tenue après le dernier mot de la vidéo


def snap(t):
    return round(round(t * FPS) / FPS, 4)


def work_dir(ep_dir, s):
    return os.path.join(ROOT, "build", f"{s['id']}_long")


def estimer(ep_dir, s):
    """words.json / timeline.json au débit d'Algieba (2,6 mots/s) avec les blancs du montage de la voix."""
    tm = L.estimate(s)
    words, lines = [], []
    for p in L.phrases(s):
        a, b = tm[p["key"]]
        ws = p["dit"].split()
        d = (b - a) / max(1, len(ws))
        for i, w in enumerate(ws):
            words.append({"w": w, "key": p["key"], "start": round(a + i * d, 3), "end": round(a + (i + 1) * d - 0.04, 3)})
        lines.append({"key": p["key"], "text": p["dit"], "start": a, "end": words[-1]["end"]})
    total = round(words[-1]["end"] + TAIL, 2)
    json.dump(words, open(os.path.join(ep_dir, "words.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    json.dump({"total": total, "lines": lines, "estimated": True}, open(os.path.join(ep_dir, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"minutage ESTIMÉ : {len(words)} mots, {L.mmss(total)} → words.json, timeline.json (remplacés par align_voice.py après la voix)")


def segments(s, words, timeline):
    """[(cid, début, fin, carte_dur)] : début du chapitre N = fin du dernier mot du chapitre N-1."""
    ph = L.phrases(s)
    lines = {l["key"]: l for l in timeline["lines"]}
    out = []
    chs = s["chapitres"]
    for k, c in enumerate(chs):
        ks = [p["key"] for p in ph if p["chapitre"] == c["id"]]
        first = lines[ks[0]]["start"]
        start = 0.0 if k == 0 else snap(lines[[p["key"] for p in ph if p["chapitre"] == chs[k - 1]["id"]][-1]]["end"] + 0.05)
        card = 0.0 if k == 0 else max(CARD_MIN, min(CARD_MAX, first - start))
        out.append([c["id"], start, None, round(card, 2)])
    for k in range(len(out)):
        out[k][2] = out[k + 1][1] if k + 1 < len(out) else snap(max(timeline["total"], timeline["lines"][-1]["end"] + TAIL))
    return [tuple(x) for x in out]


def preparer(ep_dir, s):
    words = json.load(open(os.path.join(ep_dir, "words.json"), encoding="utf-8"))
    timeline = json.load(open(os.path.join(ep_dir, "timeline.json"), encoding="utf-8"))
    import make_episode
    segs = segments(s, words, timeline)
    wd = work_dir(ep_dir, s)
    os.makedirs(wd, exist_ok=True)
    titles = {c["id"]: c.get("titre", c["id"]) for c in s["chapitres"]}
    n = len(segs)
    ph = L.phrases(s)
    errors = []
    for k, (cid, a, b, card) in enumerate(segs):
        cd = os.path.join(wd, f"{s['id']}_{cid}")
        os.makedirs(cd, exist_ok=True)
        keys = {p["key"] for p in ph if p["chapitre"] == cid}
        cw = [{**w, "start": round(w["start"] - a, 3), "end": round(w["end"] - a, 3)} for w in words if w["key"] in keys]
        cl = [{**l, "start": round(l["start"] - a, 3), "end": round(l["end"] - a, 3)} for l in timeline["lines"] if l["key"] in keys]
        json.dump(cw, open(os.path.join(cd, "words.json"), "w", encoding="utf-8"), ensure_ascii=False)
        json.dump({"total": round(b - a, 4), "lines": cl, **({"estimated": True} if timeline.get("estimated") else {})},
                  open(os.path.join(cd, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False)
        json.dump({"id": f"{s['id']}_{cid}", "lang": "fr", "title": titles[cid], "lines": [{"key": l["key"], "text": l["text"]} for l in cl]},
                  open(os.path.join(cd, "script.json"), "w", encoding="utf-8"), ensure_ascii=False)
        dp = os.path.join(ep_dir, "decoupage", f"{cid}.json")
        if not os.path.exists(dp):
            errors.append(f"{cid} : decoupage/{cid}.json absent")
            continue
        dec = json.load(open(dp, encoding="utf-8"))
        dec = copy.deepcopy(dec)
        dec["id"] = f"{s['id']}_{cid}"
        dec["fin"] = None
        son = dec.setdefault("son", {})
        son.setdefault("ambiance", False)
        son.pop("music", None)
        json.dump(dec, open(os.path.join(cd, "decoupage.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        try:
            ep, _ = make_episode.make(cd)
        except SystemExit as e:
            errors.append(f"{cid} : {e}")
            continue
        opts = dec.get("options", {})
        ep.update({"format": "16x9", "fps": FPS, "total": round(b - a, 4), "lang": "fr",
                   "overlays": opts.get("overlays", ["grain"]), "captions": opts.get("captions", {})})
        if k > 0:   # carton de chapitre pendant le blanc de la voix (6.7)
            ep["shots"][0]["elements"].append({"type": "chapter_card", "num": k + 1, "total": n, "title": titles[cid], "at": 0, "dur": card})
        json.dump(ep, open(os.path.join(cd, "episode.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    chap = [{"id": cid, "titre": titles[cid], "debut": a, "fin": b, "carton": card} for cid, a, b, card in segs]
    json.dump({"fps": FPS, "chapitres": chap, "estime": bool(timeline.get("estimated"))}, open(os.path.join(ep_dir, "chapitres.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    txt = "\n".join(f"{L.mmss(c['debut'])} {c['titre']}" for c in chap)
    open(os.path.join(ep_dir, "chapitres.txt"), "w", encoding="utf-8").write(txt + "\n")
    print(txt)
    short = [c["id"] for c in chap if c["fin"] - c["debut"] < 10]
    if short:
        errors.append(f"chapitres de moins de 10 s (YouTube les refuse) : {', '.join(short)}")
    for e in errors:
        print("  ALERTE   ", e)
    print(f"{len(segs)} chapitres préparés dans {wd}" + (f", {len(errors)} ALERTE" if errors else ""))
    return 1 if errors else 0


def empreinte(cd):
    h = hashlib.sha256()
    for f in ("episode.json", "words.json", "timeline.json"):
        h.update(open(os.path.join(cd, f), "rb").read())
    for f in sorted(os.listdir(os.path.join(ROOT, "studio", "runtime", "elements"))):
        h.update(open(os.path.join(ROOT, "studio", "runtime", "elements", f), "rb").read())
    # la page aussi (build.mjs, styles, cœur, render.sh) et la définition demandée : sinon un chapitre « inchangé »
    # garde un défaut corrigé dans la page (carton de chapitre décalé en 1440p, 4/11)
    for f in ("build.mjs", "render.sh", "runtime/index.html", "runtime/core.js", "runtime/base.css", "runtime/base16x9.css"):
        fp = os.path.join(ROOT, "studio", f)
        if os.path.exists(fp):
            h.update(open(fp, "rb").read())
    h.update(os.environ.get("RESOLUTION", "").encode())
    return h.hexdigest()


def rendre(ep_dir, s, only=None):
    wd = work_dir(ep_dir, s)
    chap = json.load(open(os.path.join(ep_dir, "chapitres.json"), encoding="utf-8"))["chapitres"]
    for c in chap:
        if only and c["id"] != only:
            continue
        cd = os.path.join(wd, f"{s['id']}_{c['id']}")
        out = os.path.join(wd, f"{c['id']}.mp4")
        fp = empreinte(cd)
        stamp = out + ".empreinte"
        if os.path.exists(out) and os.path.exists(stamp) and open(stamp).read() == fp:
            print(f"{c['id']} : déjà rendu, inchangé")
            continue
        print(f"{c['id']} : rendu de {c['fin'] - c['debut']:.1f} s …", flush=True)
        r = subprocess.run(["bash", os.path.join(ROOT, "studio", "render.sh"), cd, out], env={**os.environ, "FPS": str(FPS)})
        if r.returncode:
            raise SystemExit(f"{c['id']} : rendu en échec")
        open(stamp, "w").write(fp)
        print(f"{c['id']} : {out}", flush=True)
    return 0


def duree(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True).stdout.strip() or 0)


def assembler(ep_dir, s):
    wd = work_dir(ep_dir, s)
    chap = json.load(open(os.path.join(ep_dir, "chapitres.json"), encoding="utf-8"))["chapitres"]
    lst = os.path.join(wd, "concat.txt")
    bad = []
    with open(lst, "w") as f:
        for c in chap:
            p = os.path.join(wd, f"{c['id']}.mp4")
            if not os.path.exists(p):
                raise SystemExit(f"{c['id']} : pas encore rendu ({p})")
            d, want = duree(p), c["fin"] - c["debut"]
            if abs(d - want) > 1.5 / FPS:
                bad.append(f"{c['id']} : {d:.3f} s rendus pour {want:.3f} s attendus")
            f.write(f"file '{p}'\n")
    for b in bad:
        print("  ALERTE   ", b)
    out = os.path.join(wd, "muet.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)
    print(f"{out} : {duree(out):.2f} s (attendu {chap[-1]['fin']:.2f} s)")
    return 1 if bad else 0


def exporter(ep_dir, s, mix):
    """Réglages d'envoi recommandés par YouTube (checkpoint 6.1) : H.264 High, 30 i/s constant, GOP fermé de 15 images,
    4:2:0, BT.709, moov en tête, ≥ 8 Mb/s ; AAC-LC 48 kHz stéréo 384 kb/s. Le son est déjà à −14 LUFS (mix.py --long) :
    pas de second loudnorm ici."""
    wd = work_dir(ep_dir, s)
    out_dir = os.path.join(ROOT, "exports", s["id"])
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, f"{s['id']}_16x9.mp4")
    src = os.path.join(wd, "muet.mp4")
    h = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=height", "-of", "csv=p=0", src],
                           capture_output=True, text=True).stdout.strip() or 1080)
    # rendu 4K (RESOLUTION=4k, 2× sur-échantillonné) → 1440p lanczos : traits nets et YouTube sert le codec VP9/AV1
    # plus généreux ; débit recommandé 16 Mb/s en 1440p30 SDR
    vf, br = ("scale=2560:1440:flags=lanczos,fps=30,format=yuv420p", ["16M", "12M", "24M", "32M"]) if h > 1080 else ("fps=30,format=yuv420p", ["10M", "8M", "14M", "20M"])
    # deux passes (ép. 2 FR, 17/11) : en une passe, x264 ignore -minrate et descend à ~7 Mb/s sur des aplats papier
    # (qa_video veut ≥ 8) ; la 2e passe tient le débit moyen demandé
    plog = os.path.join(os.path.dirname(out), "x264_2pass")
    venc = ["-vf", vf, "-c:v", "libx264", "-profile:v", "high", "-preset", "medium",
            "-b:v", br[0], "-maxrate", br[2], "-bufsize", br[3],
            "-x264-params", "keyint=15:min-keyint=15:scenecut=0:open-gop=0", "-passlogfile", plog,
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709"]
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, *venc, "-pass", "1", "-an", "-f", "mp4", os.devnull], check=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-i", mix, "-map", "0:v", "-map", "1:a", *venc, "-pass", "2",
                    "-c:a", "aac", "-b:a", "384k", "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart", out], check=True)
    for f in glob.glob(plog + "*"):
        os.remove(f)
    print(out)
    return 0


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    ep_dir, cmd = a[0], a[1]
    s = L.load(ep_dir)
    if cmd == "estimer":
        return estimer(ep_dir, s)
    if cmd == "preparer":
        return preparer(ep_dir, s)
    if cmd == "rendre":
        return rendre(ep_dir, s, a[2] if len(a) > 2 else None)
    if cmd == "assembler":
        return assembler(ep_dir, s)
    if cmd == "exporter":
        return exporter(ep_dir, s, a[2])
    sys.exit(__doc__)


if __name__ == "__main__":
    sys.exit(main() or 0)
