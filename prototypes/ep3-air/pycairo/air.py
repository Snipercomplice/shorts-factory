#!/usr/bin/env python3
"""Prototype épisode 3 : scène « l'air freine » en pycairo, pilotée par scene_air.json.
Même recette que engine.py (lueur, vignette, grain, flou de mouvement).
Usage : python3 air.py scene_air.json sortie.mp4 [--frames t1,t2,...]"""
import json, math, sys, subprocess, random
import numpy as np
import cairo
from PIL import Image

SC = json.load(open(sys.argv[1]))
W, H, FPS = 1080, 1920, SC["fps"]
DUR = SC["duration"]
A, B, TR = SC["a"], SC["b"], SC["transition"]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_io(x): x = clamp(x); return 4 * x**3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_expo(x): x = clamp(x); return 1 if x >= 1 else 1 - 2 ** (-10 * x)
def ease_back(x, s=1.7):
    x = clamp(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def lerp(a, b, u): return a + (b - a) * u
def hexc(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

COL = {k: hexc(v) for k, v in SC["colors"].items()}
BG0 = COL["bg"]; BG1 = hexc("#1a2440"); WHITE = COL["white"]; TXT2 = COL["text2"]; YEL = COL["yellow"]; CYAN = COL["cyan"]

def font(ctx, size, face="Inter Display Black"):
    ctx.select_font_face(face, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def text_at(ctx, s, x, y, size, color, alpha=1.0, face="Inter Display Black", stroke=0, align="left"):
    font(ctx, size, face)
    ext = ctx.text_extents(s)
    x0 = x - ext.x_advance / 2 if align == "center" else (x - ext.x_advance if align == "right" else x)
    ctx.new_path(); ctx.move_to(x0, y); ctx.text_path(s)
    if stroke:
        ctx.set_source_rgba(0, 0, 0, 0.75 * alpha); ctx.set_line_width(stroke)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgba(*color, alpha); ctx.fill(); ctx.new_path()
    return ext.x_advance

def text_width(ctx, s, size, face="Inter Display Black"):
    font(ctx, size, face); return ctx.text_extents(s).x_advance

def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()

# ---------------------------------------------------------------- calque lueur
GL_SCALE = 4
class Glow:
    def __init__(self):
        self.s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // GL_SCALE, H // GL_SCALE)
        self.c = cairo.Context(self.s)
    def clear(self):
        self.c.save(); self.c.set_operator(cairo.OPERATOR_CLEAR); self.c.paint(); self.c.restore()
        self.c.identity_matrix(); self.c.scale(1 / GL_SCALE, 1 / GL_SCALE)
GLOW = Glow()

def box_blur(a, r, passes=3):
    for _ in range(passes):
        k = 2 * r + 1
        c = np.cumsum(np.pad(a, ((r + 1, r), (0, 0), (0, 0)), mode="edge"), axis=0)
        a = (c[k:] - c[:-k]) / k
        c = np.cumsum(np.pad(a, ((0, 0), (r + 1, r), (0, 0)), mode="edge"), axis=1)
        a = (c[:, k:] - c[:, :-k]) / k
    return a

# ---------------------------------------------------------------- décor
random.seed(5)
DUST = [(random.random() * W, random.random() * H, random.random() * 2 + 0.6, random.random()) for _ in range(70)]

def background(ctx, t):
    g = cairo.RadialGradient(W / 2, H * 0.48, 80, W / 2, H * 0.5, H * 0.75)
    g.add_color_stop_rgb(0, *BG1); g.add_color_stop_rgb(1, *BG0)
    ctx.set_source(g); ctx.paint()
    ctx.set_line_width(1.2)
    off = (t * 12) % 60
    ctx.set_source_rgba(0.5, 0.7, 1.0, 0.05)
    for i in range(-1, W // 60 + 2):
        ctx.move_to(i * 60 + off * 0.2, 0); ctx.line_to(i * 60 + off * 0.2, H); ctx.stroke()
    for j in range(-1, H // 60 + 2):
        ctx.move_to(0, j * 60 + off); ctx.line_to(W, j * 60 + off); ctx.stroke()
    for x, y, r, p in DUST:
        yy = (y - t * 18 * (0.5 + p)) % H
        ctx.set_source_rgba(0.8, 0.9, 1.0, 0.10 + 0.12 * p)
        ctx.arc(x + 8 * math.sin(t * 0.6 + p * 9), yy, r, 0, 6.283); ctx.fill()

# ---------------------------------------------------------------- scène A : la résistance de l'air
def scene_a(ctx, t, dx):
    # barre de progression + chapitre
    u = ease_expo((t - A["chapter"]["t"]) / 0.8)
    ctx.set_source_rgb(*hexc("#1b2232")); rrect(ctx, 110 + dx, 300, 860, 8, 4); ctx.fill()
    if u > 0:
        ctx.set_source_rgb(*CYAN); rrect(ctx, 110 + dx, 300, 860 * 0.25 * u, 8, 4); ctx.fill()
    c = ease_expo((t - A["chapter"]["t"] - 0.05) / 0.6)
    if c > 0:
        x = 110 + dx - 80 * (1 - c)
        nw = text_width(ctx, A["chapter"]["num"], 30) + 36
        ctx.set_source_rgba(*CYAN, c); rrect(ctx, x, 352, nw, 56, 14); ctx.fill()
        text_at(ctx, A["chapter"]["num"], x + 18, 391, 30, BG0, c)
        text_at(ctx, A["chapter"]["title"], x + nw + 26, 408, 76, WHITE, c)
    # titre du groupe
    g = ease_out((t - A["group_title"]["t"]) / 0.45)
    if g > 0:
        text_at(ctx, A["group_title"]["text"], 110 + dx, 820 + 24 * (1 - g), 44, TXT2, g, face="Inter Display ExtraBold")
    # barres
    for i, r in enumerate(A["bars"]):
        y = 830 + i * 110
        col = COL[r["color"]]
        text_at(ctx, r["label"], 110 + dx, y + 56, 42, WHITE, 1.0 if t > A["group_title"]["t"] else 0, face="Inter Display ExtraBold")
        x0 = 360 + dx
        ctx.set_source_rgba(1, 1, 1, 0.08); rrect(ctx, x0, y + 8, 610, 60, 16); ctx.fill()
        k = ease_back((t - r["t"]) / 0.8, 1.2) if t >= r["t"] else 0
        ww = max(32, 32 + (610 * r["value"] / A["vmax"] - 32) * k)
        ctx.set_source_rgb(*col); rrect(ctx, x0, y + 8, ww, 60, 16); ctx.fill()
        GLOW.c.set_source_rgba(*col, 0.5); GLOW.c.rectangle(x0, y + 8, ww, 60); GLOW.c.fill()
        a = clamp((t - r["t"] - 0.45) / 0.25)
        if a > 0:
            ctx.save(); rrect(ctx, x0, y + 8, ww, 60, 16); ctx.clip()
            text_at(ctx, r["text"], x0 + 20, y + 54, 38, BG0, a); ctx.restore()
    # mot qui surgit
    tp = A["pop"]["t"]
    if t >= tp:
        a = clamp((t - tp) / 0.45)
        s = 0.6 + 0.4 * ease_back((t - tp) / 0.45, 2.2)
        s *= 1 + 0.06 * math.sin(math.pi * clamp((t - tp - 0.5) / 0.36))
        ctx.save(); ctx.translate(540 + dx, 650); ctx.scale(s, s)
        text_at(ctx, A["pop"]["text"], 0, 50, 150, YEL, a, stroke=20, align="center")
        ctx.restore()
        GLOW.c.save(); GLOW.c.translate(540 + dx, 650); GLOW.c.scale(s, s)
        font(GLOW.c, 150); e = GLOW.c.text_extents(A["pop"]["text"])
        GLOW.c.move_to(-e.x_advance / 2, 50); GLOW.c.text_path(A["pop"]["text"])
        GLOW.c.set_source_rgba(1.0, 0.75, 0.2, 0.8 * a); GLOW.c.fill(); GLOW.c.restore()
    # formule
    f = ease_out((t - A["formula"]["t"]) / 0.5)
    if f > 0:
        y = 1130 + 30 * (1 - f)
        l1 = A["formula"]["line1"]; pre, post = l1.split("CARRÉ")
        sz = 40; fe = "Inter Display ExtraBold"
        w = text_width(ctx, pre, sz, fe) + text_width(ctx, "CARRÉ", sz) + text_width(ctx, post, sz, fe)
        x = 540 + dx - w / 2
        x += text_at(ctx, pre, x, y, sz, WHITE, f, face=fe)
        x += text_at(ctx, "CARRÉ", x, y, sz, YEL, f)
        text_at(ctx, post, x, y, sz, WHITE, f, face=fe)
        text_at(ctx, A["formula"]["line2"], 540 + dx, y + 78, 54, CYAN, f, align="center")

# ---------------------------------------------------------------- scène B : le temps gagné
def scene_b(ctx, t, dx):
    g = ease_expo((t - B["title"]["t"]) / 0.5)
    if g > 0:
        text_at(ctx, B["title"]["text"], 540 + dx, 640 - 40 * (1 - g), 80, WHITE, g, align="center")
    mx = max(r["minutes"] for r in B["rows"])
    for i, r in enumerate(B["rows"]):
        y = 760 + i * 150
        col = COL[r["color"]]
        k = ease_out((t - r["t"]) / 0.9) if t >= r["t"] else 0
        text_at(ctx, r["label"], 110 + dx, y + 42, 42, TXT2, face="Inter Display ExtraBold")
        s = round(r["minutes"] * 60 * k)
        text_at(ctx, f"{s // 60} min {s % 60:02d} s", 970 + dx, y + 46, 64, WHITE, align="right")
        if k > 0:
            ww = 860 * r["minutes"] / mx * k
            ctx.set_source_rgb(*col); rrect(ctx, 110 + dx, y + 76, ww, 22, 11); ctx.fill()
            GLOW.c.set_source_rgba(*col, 0.6); GLOW.c.rectangle(110 + dx, y + 76, ww, 22); GLOW.c.fill()
    tp = B["punch"]["t"]
    if t >= tp:
        a = clamp((t - tp) / 0.45)
        s = 0.6 + 0.4 * ease_back((t - tp) / 0.45, 2.2)
        ctx.save(); ctx.translate(540 + dx, 1110); ctx.scale(s, s)
        text_at(ctx, B["punch"]["line1"], 0, 34, 96, YEL, a, stroke=16, align="center"); ctx.restore()
        GLOW.c.save(); GLOW.c.translate(540 + dx, 1110); GLOW.c.scale(s, s)
        font(GLOW.c, 96); e = GLOW.c.text_extents(B["punch"]["line1"])
        GLOW.c.move_to(-e.x_advance / 2, 34); GLOW.c.text_path(B["punch"]["line1"])
        GLOW.c.set_source_rgba(1.0, 0.75, 0.2, 0.7 * a); GLOW.c.fill(); GLOW.c.restore()
        b = ease_out((t - tp - 0.3) / 0.4)
        if b > 0:
            text_at(ctx, B["punch"]["line2"], 540 + dx, 1200 + 20 * (1 - b), 42, WHITE, b, face="Inter Display ExtraBold", align="center")

def scene(ctx, t):
    background(ctx, t)
    t0, d = TR["t"], TR["duration"]
    u = ease_io((t - t0) / d)            # balayage horizontal (whip-pan)
    if u < 1: scene_a(ctx, t, -W * u)
    if u > 0: scene_b(ctx, t, W * (1 - u))

# ---------------------------------------------------------------- post-traitement (comme engine.py)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIGN = (1 - 0.55 * np.clip(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2, 0, 1))[..., None]
rng = np.random.default_rng(1)
GRAIN = [rng.normal(0, 4.0, (H // 2, W // 2, 1)).astype(np.float32) for _ in range(6)]
SURF = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
CTX = cairo.Context(SURF)

def render_scene(t):
    GLOW.clear()
    CTX.identity_matrix()
    CTX.save(); scene(CTX, t); CTX.restore()
    SURF.flush(); GLOW.s.flush()
    img = np.ndarray((H, W, 4), np.uint8, SURF.get_data()).astype(np.float32)[..., :3]
    gl = np.ndarray((H // GL_SCALE, W // GL_SCALE, 4), np.uint8, GLOW.s.get_data()).astype(np.float32)[..., :3]
    return img, gl

def motion_samples(t):
    return 7 if TR["t"] - 0.02 < t < TR["t"] + TR["duration"] + 0.02 else 1

def frame(t, idx=0):
    n = motion_samples(t)
    acc = None; gacc = None
    for k in range(n):
        tt = t + (k - (n - 1) / 2) * (1 / FPS) / n * 0.9 * 2.5   # obturateur large pendant le balayage
        img, gl = render_scene(tt if n > 1 else t)
        acc = img if acc is None else acc + img
        gacc = gl if gacc is None else gacc + gl
    img = acc / n; gl = gacc / n
    bloom = 0.9 * box_blur(gl, 3, 3) + 1.1 * box_blur(gl, 10, 3)
    bloom = np.array(Image.fromarray(np.clip(bloom, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), dtype=np.float32)
    img = (img + bloom * 0.9) * VIGN
    g = GRAIN[idx % len(GRAIN)]
    img = img + np.repeat(np.repeat(g, 2, 0), 2, 1) * 0.6
    return np.clip(img, 0, 255).astype(np.uint8)   # BGR

def main():
    out = sys.argv[2]
    if "--frames" in sys.argv:
        for tt in [float(x) for x in sys.argv[sys.argv.index("--frames") + 1].split(",")]:
            Image.fromarray(frame(tt)[..., ::-1]).save(f"{out}_{tt:05.2f}.png")
        return
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
                             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                             "-crf", "17", "-preset", "medium", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    N = int(DUR * FPS)
    for i in range(N):
        proc.stdin.write(frame(i / FPS, i).tobytes())
        if i % 120 == 0: print(f"{i}/{N}", flush=True)
    proc.stdin.close(); proc.wait()

if __name__ == "__main__":
    main()
