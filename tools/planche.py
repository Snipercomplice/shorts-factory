#!/usr/bin/env python3
"""Compose la planche de validation d'un épisode (porte 1 de h) : 8 images clés + texte + minutage en UNE image.
Appelé par tools/planche.sh (qui construit l'épisode et capture les images) ; utilisable seul :
  python3 tools/planche.py episodes/<id> dossier_images planche.png [--times 0,2.6,…]
Lit episode.json (résolu via words/timeline), script.json, decoupage.json (phrase par plan) ; les images sont
celles de studio/holo3d/shoot.mjs (t<secondes>.png, échelle 0,5). Choix des 8 instants : --times, sinon le début
de chaque plan + 0,5 s, 8 plans répartis sur l'épisode (le premier et le dernier toujours)."""
import argparse, glob, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decoupage_lib import Resolver, load_episode_dir
from PIL import Image, ImageDraw, ImageFont

FONT_DIR = os.environ.get("INTER_DIR", "/usr/share/fonts/opentype/inter")
NIGHT, CREAM, ORANGE, FOG, SLATE = "#0E1621", "#F4F1EA", "#FF6B1A", "#8FA0B8", "#24324A"


def font(size, weight="Bold"):
    for name in (f"InterDisplay-{weight}.otf", f"Inter-{weight}.otf"):
        p = os.path.join(FONT_DIR, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def pick_times(shots, total, n=8):
    """Début de chaque plan (hors carton) + 0,5 s, borné avant la fin du plan ; n plans répartis."""
    real = [(i, s) for i, s in enumerate(shots) if s["kind"] != "endcard"]
    ends = [shots[i + 1]["at"] if i + 1 < len(shots) else total for i, _ in real]
    cands = [(min(s["at"] + 0.5, max(s["at"], e - 0.15)), i) for (i, s), e in zip(real, ends)]
    if len(cands) <= n:
        return cands
    idx = sorted(set(round(k * (len(cands) - 1) / (n - 1)) for k in range(n)))
    return [cands[k] for k in idx]


def wrap(draw, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("episode"); ap.add_argument("frames"); ap.add_argument("out")
    ap.add_argument("--times", help="instants (s) séparés par des virgules ; sinon choisis automatiquement")
    ap.add_argument("--list-times", action="store_true", help="n'écrit rien : affiche les instants choisis (pour shoot.mjs)")
    a = ap.parse_args()
    d = load_episode_dir(a.episode)
    ep, res = d["episode"], Resolver(d["words"], d["timeline"])
    bg = res.resolve(ep["background"], "background")
    shots, total = bg["shots"], ep.get("total", d["timeline"]["total"])
    dec_plans = (d["decoupage"] or {}).get("plans", [])
    if a.times:
        picks = []
        for t in map(float, a.times.split(",")):
            i = max((k for k, s in enumerate(shots) if s["at"] <= t), default=0)
            picks.append((t, i))
    else:
        picks = pick_times(shots, total)
    if a.list_times:
        print(",".join(f"{t:.2f}" for t, _ in picks)); return

    W, FW, FH, COLS = 2160, 540, 960, 4
    rows = (len(picks) + COLS - 1) // COLS
    f_h, f_cap, f_txt, f_small = font(46, "Black"), font(26, "Bold"), font(34, "Bold"), font(28, "Bold")
    voice_end = d["words"][-1]["end"]
    n_words = sum(len(l["text"].split()) for l in d["script"]["lines"])
    music = ((ep.get("sound") or {}).get("music") or {}).get("file", "—")
    # hauteur : en-tête + grille + légendes + texte (une ligne par phrase + lignes de plans)
    lines = d["timeline"]["lines"]
    plan_lines = [f"{s['at']:5.1f} s  {s['kind']:9s} {dec_plans[i].get('phrase', '') if i < len(dec_plans) else ''}" for i, s in enumerate(shots)]
    H = 120 + rows * (FH + 70) + 40 + len(lines) * 44 + 60 + ((len(plan_lines) + 1) // 2) * 36 + 60
    im = Image.new("RGB", (W, H), NIGHT)
    dr = ImageDraw.Draw(im)
    dr.text((40, 30), f"{ep['id']}  ·  {ep.get('title', '')}", font=f_h, fill=CREAM)
    dr.text((40, 86), f"voix {voice_end:.1f} s · vidéo {total:.1f} s · {n_words} mots · {n_words / voice_end:.2f} mots/s · {len(shots)} plans · musique {music}", font=f_small, fill=FOG)
    y0 = 130
    for k, (t, i) in enumerate(picks):
        x = 20 + (k % COLS) * (FW + 10); y = y0 + (k // COLS) * (FH + 70)
        p = os.path.join(a.frames, f"t{t:.2f}".replace(".", "_") + ".png")
        if os.path.exists(p):
            fr = Image.open(p).convert("RGB").resize((FW, FH))
            im.paste(fr, (x, y))
        else:
            dr.rectangle([x, y, x + FW, y + FH], fill=SLATE); dr.text((x + 20, y + 20), f"image manquante {p}", font=f_cap, fill=ORANGE)
        s = shots[i]
        ph = dec_plans[i].get("phrase", "") if i < len(dec_plans) else ""
        txt = next((l["text"] for l in d["script"]["lines"] if l["key"] == ph), "")
        dr.text((x, y + FH + 8), f"{k + 1}. t = {t:.1f} s · {s['kind']} · {ph}", font=f_cap, fill=ORANGE)
        for j, ln in enumerate(wrap(dr, txt, f_cap, FW)[:1]):
            dr.text((x, y + FH + 38), ln, font=f_cap, fill=FOG)
    y = y0 + rows * (FH + 70) + 20
    dr.text((40, y), "TEXTE (voix Kore) et minutage", font=f_txt, fill=ORANGE); y += 50
    for l in lines:
        dr.text((40, y), f"{l['start']:5.1f}–{l['end']:4.1f} s  {l['key']:14s} {l['text']}", font=f_txt, fill=CREAM); y += 44
    y += 20
    dr.text((40, y), "PLANS", font=f_txt, fill=ORANGE); y += 44
    half = (len(plan_lines) + 1) // 2
    for j, pl in enumerate(plan_lines):
        dr.text((40 + (j // half) * 1060, y + (j % half) * 36), pl, font=f_small, fill=FOG)
    im.save(a.out, optimize=True)
    print(f"planche : {a.out} ({W}×{H}, {len(picks)} images : {', '.join(f'{t:.1f}' for t, _ in picks)} s)")


if __name__ == "__main__":
    main()
