#!/usr/bin/env python3
"""Planches du Reel « la main à midi » : images_cles.jpg (3 images clés, R24) et comparaison_gagnants.jpg (les 3 images à côté
de garage, buée et volant v2, R02). v4 (24/11, trois volants) : les images clés sont rendues sans texte par :
  node tools/rendu_html.mjs essais/main_midi/film.html x.mp4 --frames 1.0,13.3,23.6 --out essais/main_midi/img4 --set NOTXT=1
  python3 essais/main_midi/planches.py essais/main_midi/img4"""
import os, sys, subprocess
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); V = "/mnt/project-files/videos"
src = sys.argv[1] if len(sys.argv) > 1 else f"{H}/img4"
cles = sorted([os.path.join(src, f) for f in os.listdir(src) if f.endswith(".png")], key=lambda f: float(os.path.basename(f)[1:-4].replace("_", ".")))[:3]
def frame(mp4, t):
    out = f"/tmp/_g_{os.path.basename(mp4)}_{t}.png"
    subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-ss", str(t), "-i", mp4, "-frames:v", "1", out], check=True); return Image.open(out)
def planche(ims, noms, sortie, w=360):
    h = int(w * 16 / 9); P = Image.new("RGB", (w * len(ims), h + 40), "#0E1621"); d = ImageDraw.Draw(P)
    for i, (im, n) in enumerate(zip(ims, noms)): P.paste(im.convert("RGB").resize((w, h)), (i * w, 40)); d.text((i * w + 10, 12), n, fill="#F4F1EA")
    P.save(sortie, quality=88); print(sortie)
c = [Image.open(f) for f in cles]
planche(c, ["v4 1,0 s : trois volants", "v4 13,3 s : main en haut", "v4 23,6 s : 9 & 3"], f"{H}/images_cles.jpg")
gag = [(frame(f"{V}/demarrage/Demarrage_voix_v1.mp4", 1.0), "pince 155 k"), (frame(f"{V}/garage/Garage_Instagram.mp4", 1.0), "garage 103 k"),
       (frame(f"{V}/volant_v2/VolantV2_Instagram.mp4", 6.0), "volant v2 79 k")]
planche([g for g, _ in gag] + c, [n for _, n in gag] + ["main v4 1 s", "main v4 ralenti", "main v4 9 & 3"], f"{H}/comparaison_gagnants.jpg", w=300)
