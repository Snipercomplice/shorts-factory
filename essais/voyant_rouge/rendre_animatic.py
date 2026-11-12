#!/usr/bin/env python3
"""Rend scene.html en animatic muet (12 i/s) avec Chrome sans interface, une image par lancement.
Usage : python3 rendre_animatic.py   (secours local ; dans le dépôt, utiliser tools/rendu_html.mjs)"""
import subprocess, os, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); FPS = 12; DUR = 34
CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
out = os.path.join(D, "images"); os.makedirs(out, exist_ok=True)
prof = tempfile.mkdtemp(prefix="chr_vr_")
def shot(i):
    t = i / FPS
    subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=540,960",
        f"--user-data-dir={prof}/{i % 6}", f"--screenshot={out}/{i:04d}.png", f"file://{D}/scene.html?t={t:.4f}"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
with ThreadPoolExecutor(6) as ex: list(ex.map(shot, range(FPS * DUR)))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-r", str(FPS), "-i", f"{out}/%04d.png", "-c:v", "libx264", "-pix_fmt", "yuv420p",
    "-crf", "18", "-movflags", "+faststart", os.path.join(D, "animatic_muet.mp4")], check=True)
print("images :", len(os.listdir(out)))
