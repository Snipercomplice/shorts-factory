#!/usr/bin/env python3
"""Planches du Reel « dix secondes de démarreur (en_ep112_crankten) » : images_cles.jpg (ouverture, temps fort, fin, sans texte, R24) et
comparaison_gagnants.jpg (à côté de la pince, du garage et du rétro dégivrage, R02). Les images des gagnants sont rendues depuis
leur film.html du dépôt (les vidéos de /mnt/project-files/videos/ n'existent pas dans le projet où ce film a été fait).
  node tools/rendu_html.mjs essais/demarreur/film.html x.mp4 --frames 0.5,5.5,12.5,15.5,19.5,23.0,26.4 --out essais/demarreur/img --set NOTXT=1
  for f in demarrage garage retro_degivrage; do node tools/rendu_html.mjs essais/$f/film.html x.mp4 --frames 1.0 --out <dossier>/$f; done
  python3 essais/demarreur/planches.py <dossier>"""
import os, sys
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); G = sys.argv[1]
src = f"{H}/img"
cles = sorted([os.path.join(src, f) for f in os.listdir(src) if f.endswith(".png")], key=lambda f: float(os.path.basename(f)[1:-4].replace("_", ".")))
def planche(ims, noms, sortie, w=360):
    h = int(w * 16 / 9); P = Image.new("RGB", (w * len(ims), h + 40), "#0E1621"); d = ImageDraw.Draw(P)
    for i, (im, n) in enumerate(zip(ims, noms)): P.paste(im.convert("RGB").resize((w, h)), (i * w, 40)); d.text((i * w + 10, 12), n, fill="#F4F1EA")
    P.save(sortie, quality=88); print(sortie)
c = [Image.open(f) for f in cles]; noms = [os.path.basename(f)[1:-4].replace("_", ",") + " s" for f in cles]
gag = [(Image.open(f"{G}/demarrage/t1_00.png"), "pince 158 k"), (Image.open(f"{G}/garage/t1_00.png"), "garage 103 k"), (Image.open(f"{G}/retro_degivrage/t1_00.png"), "retro degivrage 57 k")]
k = {n: i for i, n in enumerate(noms)}; trois = [k["0,50 s"], k["12,50 s"], k["26,40 s"]]
planche([gag[0][0], gag[2][0]] + [c[i] for i in trois], [gag[0][1], gag[2][1]] + ["demarreur " + noms[i] for i in trois], f"{H}/images_cles.jpg", w=330)
cinq = [k["0,50 s"], k["5,50 s"], k["12,50 s"], k["19,50 s"], k["26,40 s"]]
planche([g for g, _ in gag] + [c[i] for i in cinq], [n for _, n in gag] + ["demarreur " + noms[i] for i in cinq], f"{H}/comparaison_gagnants.jpg", w=270)
