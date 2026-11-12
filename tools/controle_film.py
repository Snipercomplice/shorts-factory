#!/usr/bin/env python3
"""Contrôle mesuré d'un film exporté : coupes, sauts involontaires, images figées, zone la plus lumineuse.
Ce n'est pas un visionnage : il dit où regarder, pas si c'est beau.

  python3 tools/controle_film.py film.mp4 --coupes 3.9,6.9,10,13.5 [--planche raccords.png]
                                 [--lum 18.5:moon=430,300,650,520:jasmin=0,1150,560,1700]

- Mouvement : différence moyenne entre images consécutives (gris 90×160, échelle 0-255).
  À chaque coupe déclarée : le saut, comparé au mouvement médian du film (×1 = invisible, ×10 = franc).
  Ailleurs : toute image dont le saut dépasse 8 × la médiane est signalée (saut involontaire).
- Images figées : toute plage de plus de 0,5 s où rien ne bouge (différence < 0,15).
- --planche : pour chaque coupe, la dernière image avant et la première après, côte à côte.
- --lum t:nom=x0,y0,x1,y1:... : luminosité moyenne (0-255) de zones nommées à l'instant t, en pixels de la vidéo.
Dépendances : ffmpeg, numpy, Pillow.
"""
import argparse, json, subprocess, sys
import numpy as np


def probe(f):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                            "stream=width,height,r_frame_rate,nb_frames", "-of", "json", f]))["streams"][0]
    a, b = j["r_frame_rate"].split("/"); return int(j["width"]), int(j["height"]), int(a) / int(b)


def gris(f, w=90, h=160):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"])
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)


def image(f, t):
    from PIL import Image
    import io
    png = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", f"{max(t, 0):.4f}", "-i", f, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"])
    return Image.open(io.BytesIO(png)).convert("RGB")


def image_n(f, n):                                        # image numéro n (exact, sans dépendre de la recherche temporelle)
    from PIL import Image
    import io
    png = subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-vf", f"select=eq(n\\,{n})", "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"])
    return Image.open(io.BytesIO(png)).convert("RGB")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("film"); ap.add_argument("--coupes", default=""); ap.add_argument("--planche"); ap.add_argument("--lum")
    a = ap.parse_args()
    W, H, fps = probe(a.film); G = gris(a.film); n = len(G)
    d = np.abs(G[1:] - G[:-1]).mean((1, 2)); med = float(np.median(d)) or 1e-6
    coupes = [float(c) for c in a.coupes.split(",") if c]
    print(f"{a.film} : {n} images, {fps:g} i/s, {n / fps:.2f} s ; mouvement médian {med:.2f}")
    idx = set()
    for c in coupes:
        i = int(np.ceil(c * fps - 1e-6)) - 1; i = min(max(i, 0), len(d) - 1); idx.update((i - 1, i, i + 1))   # d[i] = entre la dernière image avant c et la première à partir de c
        print(f"  coupe {c:g} s : saut {d[i]:.2f} = ×{d[i] / med:.1f} le mouvement médian")
    hors = [(i, d[i]) for i in range(len(d)) if d[i] > 8 * med and i not in idx]
    print("  sauts hors coupes : " + (", ".join(f"{(i + 1) / fps:.2f} s (×{v / med:.1f})" for i, v in hors) if hors else "aucun"))
    fige, run = [], 0
    for i, v in enumerate(list(d) + [9]):
        if v < 0.15: run += 1
        else:
            if run / fps > 0.5: fige.append(((i - run) / fps, i / fps))
            run = 0
    print("  images figées > 0,5 s : " + (", ".join(f"{x:.2f}-{y:.2f} s" for x, y in fige) if fige else "aucune"))
    lent = [s for s in range(int(n / fps)) if d[int(s * fps):int((s + 1) * fps)].mean() < 0.35 * med]
    print("  secondes presque immobiles (< 35 % du mouvement médian) : " + (", ".join(f"{s}-{s + 1} s" for s in lent) if lent else "aucune"))
    if a.lum:
        t, *zones = a.lum.split(":"); im = np.asarray(image(a.film, float(t)).convert("L"), np.float32)
        for z in zones:
            nom, box = z.split("="); x0, y0, x1, y1 = map(int, box.split(","))
            print(f"  luminosité à {float(t):g} s, {nom} : {im[y0:y1, x0:x1].mean():.0f} (max {im[y0:y1, x0:x1].max():.0f})")
    if a.planche and coupes:
        from PIL import Image, ImageDraw
        w, h = 270, 480; out = Image.new("RGB", (w * 2 * len(coupes), h + 26), (14, 22, 33)); dr = ImageDraw.Draw(out)
        for k, c in enumerate(coupes):
            n0 = np.ceil(c * fps - 1e-6)                       # première image du plan suivant
            for j, nf in enumerate((int(n0) - 1, int(n0))):
                out.paste(image_n(a.film, nf).resize((w, h)), ((2 * k + j) * w, 26))
                dr.text(((2 * k + j) * w + 6, 7), f"{'avant' if j == 0 else 'après'} {c:g} s", fill="white")
        out.save(a.planche); print("  planche des raccords →", a.planche)


if __name__ == "__main__":
    sys.exit(main())
