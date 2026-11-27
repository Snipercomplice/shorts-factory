#!/usr/bin/env python3
"""Planches du Reel « la vitre qui redescend » : images_cles.jpg (images clés sans texte, R24) et comparaison_gagnants.jpg (à côté
de la pince, du garage et du rétro dégivrage, R02). Les images des gagnants sont rendues depuis leur film.html du dépôt
(les vidéos de /mnt/project-files/videos/ n'existent pas dans le projet où ce film a été fait).
  node tools/rendu_html.mjs essais/vitre_gel/film.html x.mp4 --frames 0.5,1.2,3.5,7.2,14.9,16.7,20.5,23.2,25.2 --out essais/vitre_gel/img --set NOTXT=1
  for f in demarrage garage retro_degivrage; do node tools/rendu_html.mjs essais/$f/film.html x.mp4 --frames 1.0 --out <dossier>/$f; done
  python3 essais/vitre_gel/planches.py <dossier>"""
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
gag = [(Image.open(f"{G}/demarrage/t1_00.png"), "pince 155 k"), (Image.open(f"{G}/garage/t1_00.png"), "garage 103 k"), (Image.open(f"{G}/retro_degivrage/t1_00.png"), "retro degivrage 48 k")]
k = {n: i for i, n in enumerate(noms)}; trois = [k["0,50 s"], k["14,90 s"], k["23,20 s"]]
planche([gag[0][0], gag[2][0]] + [c[i] for i in trois], [gag[0][1], gag[2][1]] + ["vitre " + noms[i] for i in trois], f"{H}/images_cles.jpg", w=330)
planche([g for g, _ in gag] + [c[i] for i in (k["0,50 s"], k["1,20 s"], k["14,90 s"], k["16,70 s"], k["25,20 s"])], [n for _, n in gag] + ["vitre " + noms[i] for i in (k["0,50 s"], k["1,20 s"], k["14,90 s"], k["16,70 s"], k["25,20 s"])], f"{H}/comparaison_gagnants.jpg", w=270)
