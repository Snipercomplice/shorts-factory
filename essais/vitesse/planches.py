#!/usr/bin/env python3
"""Planches du Reel « 20 ou 30 » : images_cles.jpg (images clés sans texte, R24) et comparaison_gagnants.jpg (à côté de la
pince, du garage et du rétro dégivrage, R02).
  node tools/rendu_html.mjs essais/vitesse/film.html x.mp4 --frames 1.0,7.5,14.9,23.8 --out essais/vitesse/img --set NOTXT=1
  python3 essais/vitesse/planches.py"""
import os, sys, subprocess, json
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); V = "/mnt/project-files/videos"
src = f"{H}/img"
cles = sorted([os.path.join(src, f) for f in os.listdir(src) if f.endswith(".png")], key=lambda f: float(os.path.basename(f)[1:-4].replace("_", ".")))
def frame(mp4, t):
    out = f"/tmp/_g_{os.path.basename(mp4)}_{t}.png"
    subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-ss", str(t), "-i", mp4, "-frames:v", "1", out], check=True); return Image.open(out)
def planche(ims, noms, sortie, w=360):
    h = int(w * 16 / 9); P = Image.new("RGB", (w * len(ims), h + 40), "#0E1621"); d = ImageDraw.Draw(P)
    for i, (im, n) in enumerate(zip(ims, noms)): P.paste(im.convert("RGB").resize((w, h)), (i * w, 40)); d.text((i * w + 10, 12), n, fill="#F4F1EA")
    P.save(sortie, quality=88); print(sortie)
c = [Image.open(f) for f in cles]
noms = [os.path.basename(f)[1:-4].replace("_", ",") + " s" for f in cles]
planche(c, noms, f"{H}/images_cles.jpg")
retro = sys.argv[1] if len(sys.argv) > 1 else f"{V}/retro_degivrage/retro_degivrage_v1.mp4"
gag = [(frame(f"{V}/demarrage/Demarrage_voix_v1.mp4", 1.0), "pince 155 k"), (frame(f"{V}/garage/Garage_Instagram.mp4", 1.0), "garage 103 k"),
       (frame(retro, 1.0), "retro 48 k")]
planche([g for g, _ in gag] + c[:3], [n for _, n in gag] + ["20/30 " + n for n in noms[:3]], f"{H}/comparaison_gagnants.jpg", w=300)
