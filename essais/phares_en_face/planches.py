#!/usr/bin/env python3
"""Planches du Reel « les phares d'en face qui aveuglent » : images_cles.jpg (ouverture, temps fort, fin, sans texte, R24) et
comparaison_gagnants.jpg (à côté de la pince, du garage et de la buée, R02). Les gagnants sont rendus depuis leur film.html.
  node tools/rendu_html.mjs essais/phares_en_face/film.html x.mp4 --frames 0.5,4.5,5.8,8.8,13.5,16.5,18.5 --out essais/phares_en_face/img --set NOTXT=1
  for f in demarrage garage buee; do node tools/rendu_html.mjs essais/$f/film.html x.mp4 --frames 1.0 --out <dossier>/$f; done
  python3 essais/phares_en_face/planches.py <dossier>"""
import os, sys
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); G = sys.argv[1]
im = lambda t: Image.open(f"{H}/img/t{t}.png")
def planche(ims, noms, sortie, w):
    h = int(w * 16 / 9); P = Image.new("RGB", (w * len(ims), h + 40), "#0E1621"); d = ImageDraw.Draw(P)
    for i, (m, n) in enumerate(zip(ims, noms)): P.paste(m.convert("RGB").resize((w, h)), (i * w, 40)); d.text((i * w + 10, 12), n, fill="#F4F1EA")
    P.save(sortie, quality=88); print(sortie)
gag = [(Image.open(f"{G}/{f}/t1_00.png"), n) for f, n in (("demarrage", "pince 158 k"), ("garage", "garage 103 k"), ("buee", "buee 49 k"))]
planche([gag[0][0], gag[2][0], im("0_50"), im("5_80"), im("18_50")], [gag[0][1], gag[2][1], "phares 0,5 s", "phares 5,8 s", "phares 18,5 s"], f"{H}/images_cles.jpg", 330)
planche([g for g, _ in gag] + [im(t) for t in ("0_50", "5_80", "8_80", "13_50", "18_50")], [n for _, n in gag] + [f"phares {t.replace('_', ',')} s" for t in ("0_50", "5_80", "8_80", "13_50", "18_50")], f"{H}/comparaison_gagnants.jpg", 270)
