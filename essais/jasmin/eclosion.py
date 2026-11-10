#!/usr/bin/env python3
"""Éclosion du jasmin à partir d'images clés photographiques (bouton, mi-ouverte, ouverte, nuit).
Usage : python3 essais/jasmin/eclosion.py dossier_cles sortie.mp4 [--fps 30] [--halo 0.08] [--coupe 3.4]
Le dossier contient les clés d'éclosion dans l'ordre bud, q1, half, q3, q4, hero (q1, q3, q4 facultatives)
puis night.png, toutes de même cadrage (944x1680 ou plus).
Méthode : morphing par flot optique (OpenCV DIS, Apache 2.0) entre images clés, travelling avant
lent, poussières lumineuses, halo, grain. Aucune image n'est inventée entre les clés : le flot
déplace la matière des deux clés voisines et les fond.
--coupe T : la clé hero n'est plus atteinte par morphing (elle est vue de face alors que les autres sont de profil) ;
à T secondes, coupe franche vers un plan plus serré de la fleur ouverte, puis la nuit tombe.
Dépendances : numpy, opencv-python-headless, ffmpeg.
"""
import sys, os, subprocess, numpy as np, cv2

src, out = sys.argv[1], sys.argv[2]
FPS = int(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 30
W, H, DUR = 1080, 1920, 7.6
HALO = float(sys.argv[sys.argv.index("--halo") + 1]) if "--halo" in sys.argv else 0.08
T = dict(bloom0=0.5, bloom1=4.2, night0=4.2, night1=7.0)

def charge(n):
    im = cv2.imread(os.path.join(src, n + ".png")).astype(np.float32) / 255
    s = W / im.shape[1]
    im = cv2.resize(im, (W, round(im.shape[0] * s)), interpolation=cv2.INTER_LANCZOS4)
    y = (im.shape[0] - H) // 2
    return np.clip(im[y:y + H], 0, 1)

NOMS = [n for n in ("bud", "q1", "half", "q3", "q4", "hero") if os.path.exists(os.path.join(src, n + ".png"))] + ["night"]
K = [charge(n) for n in NOMS]
COUPE = float(sys.argv[sys.argv.index("--coupe") + 1]) if "--coupe" in sys.argv else None
NB = len(K) - 2 - (1 if COUPE else 0)             # nombre d'intervalles d'éclosion (sans hero si coupe)
if COUPE: T.update(bloom1=COUPE + 0.5, night0=COUPE + 1.0, night1=7.2)   # la fleur s'ouvre encore au moment de la coupe
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
dis.setFinestScale(1)

def flot(a, b):
    ga = cv2.cvtColor((a * 255).astype(np.uint8), cv2.COLOR_BGR2GRAY)
    gb = cv2.cvtColor((b * 255).astype(np.uint8), cv2.COLOR_BGR2GRAY)
    ga, gb = (cv2.resize(g, (W // 2, H // 2), interpolation=cv2.INTER_AREA) for g in (ga, gb))
    f = dis.calc(ga, gb, None)
    f = cv2.GaussianBlur(f, (0, 0), 9)          # flot lisse : la matière glisse, elle ne se déchire pas
    return cv2.resize(f, (W, H), interpolation=cv2.INTER_LINEAR) * 2

PAIRES = [(flot(K[i], K[i + 1]), flot(K[i + 1], K[i])) for i in range(len(K) - 1)]
gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))

def morph(i, u):
    if u <= 0: return K[i]
    if u >= 1: return K[i + 1]
    fab, fba = PAIRES[i]
    a = cv2.remap(K[i], gx - u * fab[..., 0], gy - u * fab[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    b = cv2.remap(K[i + 1], gx - (1 - u) * fba[..., 0], gy - (1 - u) * fba[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if i == len(K) - 2: w = u                                                 # la nuit tombe lentement : fondu sur toute la durée
    else: v = min(1, max(0, (u - 0.28) / 0.44)); w = v * v * (3 - 2 * v)   # éclosion : fondu resserré, moins de double exposition
    return a * (1 - w) + b * w

def lisse(x): x = min(1, max(0, x)); return x * x * x * (x * (x * 6 - 15) + 10)
rng = np.random.default_rng(7)
N = 46
P = dict(x=rng.uniform(0, W, N), y=rng.uniform(0, H, N), r=rng.uniform(2.0, 9.0, N) ** 1.0,
         vx=rng.uniform(-10, 14, N), vy=rng.uniform(-34, -8, N), ph=rng.uniform(0, 6.28, N), a=rng.uniform(0.25, 0.9, N))
VIG = 1 - 0.38 * np.clip((((gx - W * 0.55) / (W * 0.85)) ** 2 + ((gy - H * 0.36) / (H * 0.75)) ** 2), 0, 1)[..., None]

ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-crf", "15", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
n = round(DUR * FPS)
for k in range(n):
    t = k / FPS
    e = (t - T["bloom0"]) / (T["bloom1"] - T["bloom0"]); e = min(1, max(0, e))
    p = NB * (0.25 * lisse(e) + 0.75 * e)             # avance presque régulière, départ et arrivée adoucis
    nu = lisse((t - T["night0"]) / (T["night1"] - T["night0"]))
    apres = COUPE is not None and t >= COUPE
    if apres: im = morph(len(K) - 2, nu)
    elif nu > 0 and not COUPE: im = morph(NB, nu)
    else: i = min(NB - 1, int(p)); im = morph(i, p - i)
    # travelling avant vers la fleur, léger flottement
    z = 1.0 + 0.20 * lisse(t / DUR) ** 0.9
    cx, cy = W * (0.555 + 0.004 * np.sin(t * 0.9)), H * (0.335 + 0.003 * np.sin(t * 0.7 + 1))
    if apres: z = 1.50 + 0.10 * (t - COUPE) / (DUR - COUPE); cx, cy = W * 0.545, H * 0.325     # plan serré, la caméra continue d'avancer
    M = np.float32([[z, 0, cx - z * cx + 6 * np.sin(t * 0.5)], [0, z, cy - z * cy]])
    im = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    # halo : la fleur irradie un peu plus à mesure qu'elle s'ouvre et que la nuit tombe
    lum = np.clip(im.max(axis=2, keepdims=True) - 0.72, 0, 1) * 3.2
    halo = cv2.GaussianBlur(im * lum, (0, 0), 38)
    im = im + halo * HALO                        # diffusion d'optique constante : la fleur est éclairée, elle n'éclaire pas
    # poussières / pollens hors foyer, chauds puis froids
    buf = np.zeros((H // 2, W // 2), np.float32)
    for j in range(N):
        x = (P["x"][j] + P["vx"][j] * t + 18 * np.sin(t * 0.8 + P["ph"][j])) % W
        y = (P["y"][j] + P["vy"][j] * t) % H
        a = P["a"][j] * (0.55 + 0.45 * np.sin(t * 1.7 + P["ph"][j] * 3))
        cv2.circle(buf, (int(x / 2), int(y / 2)), max(1, int(P["r"][j] / 2)), float(a), -1, cv2.LINE_AA)
    buf = cv2.resize(cv2.GaussianBlur(buf, (0, 0), 2.2), (W, H))[..., None]
    teinte = np.float32([0.45, 0.72, 1.0]) * (1 - nu) + np.float32([1.0, 0.86, 0.72]) * nu   # BGR
    im = im + buf * teinte * 0.30
    im = im * VIG
    im = im + rng.normal(0, 0.011, (H, W, 1)).astype(np.float32)                           # grain
    im = im * min(1, t / 0.45) * min(1, (DUR - t) / 0.35 + 0.0)
    ff.stdin.write((np.clip(im, 0, 1) * 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
print(out, n, "images")
