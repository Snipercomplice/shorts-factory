#!/usr/bin/env python3
"""Bande-son de « How long is that white line? » V2 (en_ep159_whiteline). Dialogue (Kore et Puck) + enregistrements Mixkit seulement
(provenance : episodes/en_ep159_whiteline/sons.json ; fichiers : /mnt/project-files/son/en_ep159_whiteline/). Aucun son de synthèse.
usage : python3 essais/ligne_blanche/son.py timeline.json mix.wav [--sans-voix]"""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from son_canvas import SR, lire, bande, rms, db, boucle, poser, courbe
H = os.path.dirname(os.path.abspath(__file__)); TL = json.load(open(sys.argv[1])); DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
E = {e["name"]: e["t"] for e in TL["events"]}; D = "/mnt/project-files/son/en_ep159_whiteline"
rec = lambda n, x="wav": (lambda y: y / np.abs(y).max())(lire(f"{D}/{n}.{x}"))
fx, amb = np.zeros((N, 2)), np.zeros((N, 2)); C = {}
def coup(nom, t, g, att=None, lo=None, hi=None, v=1.0, dur=None, fi=.004, fo=.08):
    """pose le son : son attaque (ou la seconde `att` du fichier) tombe sur t"""
    x = C.setdefault((nom, lo, hi), (lambda y: y / np.abs(y).max())(bande(rec(nom), lo, hi) if lo or hi else rec(nom)))
    if att is None: m = np.abs(x).max(1); att = float(np.argmax(m > .25 * m.max())) / SR
    a = max(0, att - t * v) if t * v < att else 0
    poser(fx, x, t - (att - a) / v, a, None if dur is None else a + dur, g, fi=fi, fo=fo, vitesse=v)
g0, ext, cam, des, fo, sept = (E[k] for k in ("gel", "exterieur", "camion", "dessus", "fonce", "sept")); T1 = 40 / 88
# habitacle à 60 mph sous le dialogue ; le temps figé le coupe net
r = bande(rec("roule"), 40, 1500); amb += boucle(r, 1.0, 9.4, N, xf=.6)[:N] * courbe([(0, -20), (ext - .03, -22), (ext + .05, -50), (cam - .02, -50), (cam + .05, -21), (des - .02, -19), (des + .05, -32), (E["fonce0"], -30), (fo, -14), (fo + T1, -9), (fo + T1 + .05, -70), (21.1, -70), (21.2, -24), (sept, -24), (sept + .1, -34), (24.85, -34), (24.95, -23), (DUR - .05, -20), (DUR, -20)], T)[:, None]
# musique : absente pendant le pari, elle monte avec la ligne et culmine sur la colonnade
m = rec("music_night", "mp3"); a = max(0, 10.0 - E["toutes"] + 1.0)
amb += m[int(a * SR):int(a * SR) + N] * courbe([(0, -30), (ext, -28), (E["leve0"], -22), (E["toutes"], -19), (E["toutes"] + .5, -11), (cam - .25, -11), (cam + .05, -34), (E["fonce0"], -34), (fo - .1, -60), (sept - .1, -60), (sept + .4, -21), (24.8, -20), (DUR - .5, -26), (DUR, -40)], T)[:, None]
coup("clic", g0, -20)
coup("whoosh_rapide", ext, -18, att=.75)
coup("pierres", E["leve0"] - .05, -14, att=1.7, dur=2.2, fo=.5); coup("poussiere", E["leve0"] + .35, -16); coup("envol", E["leve0"] + .1, -12, dur=1.2, fo=.25)
coup("whoosh_b", E["leve1"], -14, att=2.0, fo=.2); coup("bois", E["leve1"], -10, hi=2500, v=.7); coup("basse", E["leve1"], -9)
coup("clic", E["dix"], -18)
coup("whoosh", E["panier"], -18, att=1.12, fo=.05); coup("metal", E["panier"], -14, hi=6000); coup("bois", E["panier"], -11, hi=1500, v=.55); coup("filet", E["ball"], -8)
coup("inverse", E["toutes"] + .1, -23, att=.1, dur=1.8, fo=.9)
for k in range(1, 16):
    if f"debout{k}" in E: coup("bois", E[f"debout{k}"], -10 - 1.0 * k, hi=3500, v=.72 + .045 * k)
for k in (1, 2, 4): coup("basse", E[f"debout{k}"], -11 - k)
coup("whoosh", des, -20, att=1.12); coup("clic", E["uneligne"], -16); coup("clic", E["untrou"], -16, v=.85)
coup("whoosh_b", fo + T1, -6, att=2.0, fo=.05); coup("impact_b", fo + T1, -6, att=1.4, dur=2.3, fo=1.6, fi=.3); coup("basse", fo + T1, -4)
coup("air", sept + .8, -13, att=.75)
for k in range(7): coup("clic", sept + .35 + .17 * k, -15, v=.9 + .07 * k)
vx = lire(f"{H}/voix_v2/voix_montee.wav", mono=True); vx = np.pad(vx[:N], (0, max(0, N - len(vx)))); vx = vx / rms(vx[np.abs(vx) > .01]) * db(-15)
n = int(.05 * SR); env = np.sqrt(np.convolve(vx ** 2, np.ones(n) / n, "same")); act = np.clip(env / db(-26), 0, 1); k = int(.12 * SR); act = np.convolve(act, np.ones(k) / k, "same")
mix = amb * db(-4.5 * act)[:, None] * db(1.5) + fx * db(-3.0 * act)[:, None]
if "--sans-voix" not in sys.argv: mix = mix + np.stack([vx, vx], 1)
mix[:240] *= np.linspace(0, 1, 240)[:, None]; mix[-960:] *= np.linspace(1, 0, 960)[:, None]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "alimiter=limit=0.8:level=false:attack=3:release=60", "-ar", "48000", "-c:a", "pcm_s16le", sys.argv[2]], input=mix.astype(np.float32).tobytes(), check=True)
on = act > .5; o = (amb * db(-4.5 * act)[:, None] * db(1.5) + fx * db(-3.0 * act)[:, None]).mean(1)
print("voix moins fond pendant la voix : %.1f dB" % (20 * np.log10(rms(vx[on]) / rms(o[on]))))
for a_, b_ in [(i, i + 2) for i in range(0, 26, 2)]:
    s = slice(a_ * SR, b_ * SR); print(a_, "voix %.0f musique+route %.0f bruitages %.0f" % tuple(20 * np.log10(rms(q[s]) + 1e-6) for q in (vx, amb.mean(1), fx.mean(1))))
