#!/usr/bin/env python3
"""Assemble essais/galette/film.html : film_src.html + le compteur (speedo) du Reel frein de secours, sans le recopier à la main.
Usage : python3 essais/galette/assemble.py"""
import os, re
H = os.path.dirname(os.path.abspath(__file__)); src = open(f"{H}/film_src.html").read()
frein = open(f"{H}/../frein_secours/film.html").read()
a = frein.index("const A0 = Math.PI * 0.75"); b = frein.index("// ------------------------------------------------------------------ la pédale de frein")
open(f"{H}/film.html", "w").write(src.replace("/*SPEEDO*/", "// compteur repris de essais/frein_secours/film.html (assemble.py)\n" + frein[a:b]))
print("film.html")
