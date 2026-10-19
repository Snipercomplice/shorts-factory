#!/usr/bin/env python3
"""Short « le moteur 4 temps » v3 : plans successifs, transitions, caméra fluide,
bloom, flou de mouvement, sous-titres mot à mot.
Usage : python3 engine_v3.py timeline.json words.json sortie.mp4 [--frames t1,t2,...]"""
import json, math, sys, subprocess, random
import numpy as np
import cairo
from PIL import Image

W, H, FPS = 1080, 1920, 60
TL = json.load(open(sys.argv[1]))
WORDS = json.load(open(sys.argv[2]))
L = {x["key"]: x for x in TL["lines"]}
DUR = TL["total"]
def S(k): return L[k]["start"]
def E(k): return L[k]["end"]
def D(k): return E(k) - S(k)

# ---------------------------------------------------------------- outils
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_io(x): x = clamp(x); return 4 * x**3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_back(x, s=1.7):
    x = clamp(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def lerp(a, b, u): return a + (b - a) * u
def mix3(c1, c2, u): return tuple(lerp(a, b, u) for a, b in zip(c1, c2))
def hexc(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

# palette
BG0 = hexc("#07090f"); BG1 = hexc("#101828")
STEEL0 = hexc("#2a3140"); STEEL1 = hexc("#566173"); STEEL2 = hexc("#9aa6b8"); STEEL3 = hexc("#dfe6ef")
CYAN = hexc("#38d6ff"); BLUE = hexc("#2f7bff"); FIRE = hexc("#ff8a1f"); FIRE2 = hexc("#ffd36b")
SMOKE = hexc("#8b93a3"); WHITE = (0.97, 0.97, 0.99); YEL = hexc("#ffd23f"); RED = hexc("#ff3b3b")

def font(ctx, size, face="Inter Display Black"):
    ctx.select_font_face(face, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def text_center(ctx, s, x, y, size, color, alpha=1.0, face="Inter Display Black", stroke=0):
    font(ctx, size, face)
    ext = ctx.text_extents(s)
    ctx.new_path(); ctx.move_to(x - ext.x_advance / 2, y); ctx.text_path(s)
    if stroke:
        ctx.set_source_rgba(0, 0, 0, 0.75 * alpha); ctx.set_line_width(stroke)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgba(*color, alpha); ctx.fill(); ctx.new_path()
    return ext.x_advance

def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()

def lin(x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, c, *a in stops: g.add_color_stop_rgba(o, *c, a[0] if a else 1.0)
    return g

def metal_h(x, w, dark=STEEL0, mid=STEEL1, hi=STEEL3):
    """dégradé métal horizontal (cylindre éclairé de 3/4)"""
    return lin(x, 0, x + w, 0, [(0, dark), (0.28, mid), (0.45, hi), (0.62, mid), (1, dark)])

# ---------------------------------------------------------------- cinématique
R_CRANK, L_ROD = 105, 330
def pin_y(theta, crank_y):
    th = math.radians(theta)
    return crank_y - (R_CRANK * math.cos(th) + math.sqrt(L_ROD ** 2 - (R_CRANK * math.sin(th)) ** 2))

I0, I1 = S("intro"), E("intro")
W0 = 900.0
MOVES = [
    (S("adm") + 0.1, S("adm") + 0.1 + 0.8 * D("adm"), 0, 180),
    (S("comp") + 0.2, S("comp") + 0.2 + 0.75 * D("comp"), 180, 360),
]
import re as _re
def _n(x): return _re.sub(r"[^a-zàâäéèêëîïôöùûüç0-9]", "", x.lower())
def wt(prefix, key, nth=0, end=False):
    """début (ou fin) du n-ième mot de la phrase `key` qui commence par `prefix` ; -1 = dernier"""
    c = [w for w in WORDS if w["key"] == key and _n(w["w"]).startswith(prefix)]
    if not c: return None
    w = c[nth]
    return w["end"] if end else w["start"]
SPARK_T = -100.0                                   # pas d'étincelle dans un diesel
INJ_T = wt("sprays", "power") or (S("power") + 0.3)
IGN_T = wt("ignites", "power") or (INJ_T + 0.8)
HOT = hexc("#ff4a2a")
BOOM_T = wt("boom", "power") or S("power")
MOVES.append((BOOM_T + 0.05, BOOM_T + 1.3, 360, 540))
MOVES.append((S("exh") + 0.3, S("exh") + 0.3 + 0.75 * D("exh"), 540, 720))
C0, M0 = S("crank"), S("math")
FINAL_T = E("math") + 5.0
FLY_T = wt("flywheel", "math") or (M0 + 0.5 * D("math"))
PARCE_T = wt("because", "math") or (M0 + 0.3 * D("math"))

def theta_at(t):
    if t < I0: return -(W0 * (I1 - I0) / 2) - W0 * (I0 - t)
    if t < I1:
        u = t - I0; d = I1 - I0
        return -(W0 * d / 2) + W0 * u - W0 * u * u / (2 * d)
    if t < C0:
        th = 0.0
        for t0, t1, a0, a1 in MOVES:
            if t >= t1: th = a1
            elif t >= t0: return a0 + (a1 - a0) * ease_io((t - t0) / (t1 - t0))
            else: return th
        return th
    def ct(tt):
        u = tt - C0
        return 720 + 220 * u * u if u < 0.6 else 720 + 79.2 + 264 * (u - 0.6)
    if t < M0: return 720.0
    u = t - M0
    base = ct(M0)
    if t < FINAL_T: return base + 300 * u
    v = t - FINAL_T
    return base + 300 * (FINAL_T - M0) + 300 * v + 700 * v * v if v < 0.8 else base + 300 * (FINAL_T - M0) + 240 + 448 + 1420 * (v - 0.8)

# ---------------------------------------------------------------- calques glow
GL_SCALE = 4
class Glow:
    """petite surface où l'on dessine ce qui brille ; floutée puis ajoutée."""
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

def background(ctx, t, tint=0.0):
    g = cairo.RadialGradient(W / 2, H * 0.48, 80, W / 2, H * 0.5, H * 0.75)
    g.add_color_stop_rgb(0, *mix3(BG1, hexc("#1a1410"), tint))
    g.add_color_stop_rgb(1, *BG0)
    ctx.set_source(g); ctx.paint()
    # grille de plan technique, légère
    ctx.set_line_width(1.2)
    off = (t * 12) % 60
    for i in range(-1, W // 60 + 2):
        ctx.set_source_rgba(0.5, 0.7, 1.0, 0.035)
        ctx.move_to(i * 60 + off * 0.2, 0); ctx.line_to(i * 60 + off * 0.2, H); ctx.stroke()
    for j in range(-1, H // 60 + 2):
        ctx.move_to(0, j * 60 + off); ctx.line_to(W, j * 60 + off); ctx.stroke()
    # poussières en suspension
    for x, y, r, p in DUST:
        yy = (y - t * 18 * (0.5 + p)) % H
        ctx.set_source_rgba(0.8, 0.9, 1.0, 0.10 + 0.12 * p)
        ctx.arc(x + 8 * math.sin(t * 0.6 + p * 9), yy, r, 0, 6.283); ctx.fill()

# ---------------------------------------------------------------- plan 1 : la voiture
CAR = [  # profil de berline, coordonnées locales (x vers la droite = avant)
    (-430, 40), (-420, -20), (-380, -55), (-250, -70), (-150, -150), (40, -160), (150, -95),
    (360, -75), (420, -45), (440, 10), (430, 45),
]
def draw_car(ctx, t, cx, cy, sc):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(sc, sc)
    # ombre au sol
    g = cairo.RadialGradient(0, 70, 10, 0, 70, 470); g.add_color_stop_rgba(0, 0, 0, 0, 0.6); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.save(); ctx.scale(1, 0.12); ctx.set_source(g); ctx.arc(0, 70 / 0.12, 470, 0, 6.283); ctx.fill(); ctx.restore()
    # carrosserie
    ctx.new_path(); ctx.move_to(*CAR[0])
    for i in range(1, len(CAR)):
        x0, y0 = CAR[i - 1]; x1, y1 = CAR[i]
        ctx.curve_to(x0 + (x1 - x0) * 0.5, y0, x1 - (x1 - x0) * 0.5, y1, x1, y1)
    ctx.close_path()
    ctx.set_source(lin(0, -160, 0, 50, [(0, hexc("#3b4658")), (0.45, hexc("#1b2230")), (1, hexc("#0b0f17"))]))
    ctx.fill_preserve()
    ctx.set_source_rgba(*CYAN, 0.85); ctx.set_line_width(4); ctx.stroke()
    # vitres
    ctx.new_path(); ctx.move_to(-130, -140); ctx.line_to(30, -148); ctx.line_to(125, -92); ctx.line_to(-200, -80); ctx.close_path()
    ctx.set_source(lin(-200, -150, 120, -80, [(0, hexc("#7fb6ff"), 0.35), (1, hexc("#14243d"), 0.8)])); ctx.fill()
    # zone moteur (avant)
    ctx.set_source_rgba(*FIRE, 0.12 + 0.08 * math.sin(t * 40)); rrect(ctx, 200, -78, 210, 80, 18); ctx.fill()
    # roues
    for wx in (-270, 270):
        ctx.set_source_rgb(0.03, 0.035, 0.05); ctx.arc(wx, 40, 78, 0, 6.283); ctx.fill()
        ctx.set_source(lin(wx - 60, 0, wx + 60, 0, [(0, STEEL0), (0.5, STEEL2), (1, STEEL0)])); ctx.arc(wx, 40, 50, 0, 6.283); ctx.fill()
        ang = -t * 22
        ctx.set_source_rgba(0.05, 0.06, 0.08, 1); ctx.set_line_width(9)
        for k in range(5):
            a = ang + k * 2 * math.pi / 5
            ctx.move_to(wx + 12 * math.cos(a), 40 + 12 * math.sin(a)); ctx.line_to(wx + 46 * math.cos(a), 40 + 46 * math.sin(a)); ctx.stroke()
        ctx.set_source_rgba(0.85, 0.9, 1, 0.12); ctx.set_line_width(14)
        ctx.arc(wx, 40, 64, ang, ang + 1.2); ctx.stroke()
    ctx.restore()
    # phare (glow)
    gc = GLOW.c
    gc.set_source_rgba(*hexc("#bfe6ff"), 1.0); gc.arc(cx + 420 * sc, cy - 30 * sc, 26 * sc, 0, 6.283); gc.fill()
    gc.set_source_rgba(*CYAN, 0.6); gc.set_line_width(10); gc.move_to(cx - 430 * sc, cy + 40 * sc); gc.line_to(cx + 440 * sc, cy + 10 * sc); gc.stroke()

def draw_road(ctx, t, y):
    ctx.set_source(lin(0, y, 0, H, [(0, hexc("#0d121c")), (1, BG0)])); ctx.rectangle(0, y, W, H - y); ctx.fill()
    for k in range(9):
        x = (k * 260 - t * 2600) % 2340 - 260
        ctx.set_source_rgba(1, 1, 1, 0.55); rrect(ctx, x, y + 120, 150, 10, 5); ctx.fill()
    for k in range(26):   # traînées de vitesse
        yy = y - 600 + (k * 97) % 560
        x = (k * 331 - t * (1800 + 60 * (k % 5))) % (W + 600) - 300
        ctx.set_source_rgba(0.6, 0.85, 1.0, 0.10); rrect(ctx, x, yy, 220 + 40 * (k % 4), 3, 1.5); ctx.fill()

# ---------------------------------------------------------------- plan 2 : 4 cylindres « rayons X »
FIRE_OFF = [0, 540, 180, 360]      # ordre d'allumage 1-3-4-2
PIN_OFF = [0, 180, 180, 0]
def draw_inline4(ctx, t, theta, cx, cy, sc, xray=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(sc, sc)
    bw, gap = 150, 26
    x0 = -2 * bw - 1.5 * gap
    # bloc
    rrect(ctx, x0 - 40, -330, 4 * bw + 3 * gap + 80, 560, 34)
    ctx.set_source(lin(0, -330, 0, 230, [(0, hexc("#1e2633")), (1, hexc("#0c1018"))])); ctx.fill_preserve()
    ctx.set_source_rgba(*CYAN, 0.55 * xray); ctx.set_line_width(3); ctx.stroke()
    for i in range(4):
        x = x0 + i * (bw + gap)
        ang = theta + PIN_OFF[i]
        py = pin_y(ang, 300) - 300   # relatif
        top = -250
        ctx.set_source_rgba(0.02, 0.03, 0.05, 0.9); rrect(ctx, x, top, bw, 380, 10); ctx.fill()
        cyc = (theta + FIRE_OFF[i]) % 720
        ptop = top + 40 + (py + 440) * 0.62
        # gaz
        if 360 <= cyc < 470:
            k = 1 - (cyc - 360) / 110
            ctx.set_source(lin(0, top, 0, ptop, [(0, FIRE2, 0.95 * k), (1, FIRE, 0.6 * k)])); ctx.rectangle(x + 4, top + 4, bw - 8, ptop - top - 4); ctx.fill()
            GLOW.c.set_source_rgba(*FIRE, 1.0 * k)
            GLOW.c.rectangle(cx + (x + 4) * sc, cy + (top + 4) * sc, (bw - 8) * sc, (ptop - top) * sc); GLOW.c.fill()
        elif cyc < 180:
            ctx.set_source_rgba(*CYAN, 0.25); ctx.rectangle(x + 4, top + 4, bw - 8, ptop - top - 4); ctx.fill()
        # piston
        ctx.set_source(metal_h(x + 6, bw - 12)); rrect(ctx, x + 6, ptop, bw - 12, 70, 8); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.35)
        for r in range(2): ctx.rectangle(x + 6, ptop + 12 + r * 13, bw - 12, 4); ctx.fill()
    ctx.restore()

# ---------------------------------------------------------------- plan 3 : coupe d'un cylindre
CXS = 540
CRANK_Y = 1480
HEAD_BOT, HEAD_TOP = 925, 760
BORE = 180
IN_X, EX_X = CXS - 95, CXS + 95
PW, PH = BORE * 2 - 14, 132

def valve_lifts(theta):
    m = theta % 720
    li = math.sin(math.pi * m / 180) if m < 180 else 0.0
    le = math.sin(math.pi * (m - 540) / 180) if m >= 540 else 0.0
    return max(0, li), max(0, le)

random.seed(9)
PARTS = [(random.random(), random.random(), random.random() * 6.28, 0.5 + random.random()) for _ in range(120)]

def draw_section(ctx, t, theta, spark_k=0.0):
    pin = pin_y(theta, CRANK_Y)
    ptop = pin - 58
    li, le = valve_lifts(theta)
    m = theta % 720
    cyl_bot = pin_y(180, CRANK_Y) - 58 + PH + 24
    L0, R0 = CXS - BORE, CXS + BORE
    # chemise du cylindre
    ctx.set_source(lin(L0 - 60, 0, L0, 0, [(0, STEEL0), (0.6, STEEL1), (1, STEEL0)]))
    rrect(ctx, L0 - 58, HEAD_BOT - 10, 58, cyl_bot - HEAD_BOT + 10, 10); ctx.fill()
    ctx.set_source(lin(R0, 0, R0 + 60, 0, [(0, STEEL0), (0.4, STEEL1), (1, STEEL0)]))
    rrect(ctx, R0, HEAD_BOT - 10, 58, cyl_bot - HEAD_BOT + 10, 10); ctx.fill()
    ctx.set_source(lin(L0, 0, R0, 0, [(0, hexc("#0a0d14")), (0.5, hexc("#141a26")), (1, hexc("#0a0d14"))]))
    ctx.rectangle(L0, HEAD_BOT, 2 * BORE, cyl_bot - HEAD_BOT); ctx.fill()
    # gaz dans la chambre
    ph = int(m // 180); u = (m % 180) / 180
    chamber_h = max(2, ptop - HEAD_BOT)
    if ph == 0: col, dens, al = CYAN, 0.2 + 0.8 * u, 0.30
    elif ph == 1: col, dens, al = mix3(CYAN, HOT, smooth(u)), 1.0, 0.30 + 0.35 * u
    elif ph == 2 and t < IGN_T:
        col, dens, al = HOT, 1.0, 0.62 + 0.08 * math.sin(t * 9)
    elif ph == 2:
        heat = clamp(1 - u * 1.3); col = mix3(SMOKE, FIRE, heat); dens, al = 1.0, 0.35 + 0.5 * heat
    else: col, dens, al = SMOKE, 1 - 0.85 * u, 0.35
    ctx.save(); ctx.rectangle(L0, HEAD_BOT, 2 * BORE, chamber_h); ctx.clip()
    ctx.set_source(lin(0, HEAD_BOT, 0, ptop, [(0, col, al * 0.9), (1, col, al * 0.35)])); ctx.paint()
    hh = chamber_h
    for i in range(int(len(PARTS) * dens)):
        px, py, p0, sp = PARTS[i]
        x = L0 + 14 + px * (2 * BORE - 28) + 7 * math.sin(t * 3.2 * sp + p0)
        y = HEAD_BOT + 8 + py * max(1, hh - 16) + 7 * math.cos(t * 2.6 * sp + p0)
        ctx.set_source_rgba(*col, min(1, al + 0.4)); ctx.arc(x, y, 5.5, 0, 6.283); ctx.fill()
    ctx.restore()
    # glow de combustion
    fire_k = 0.0
    if spark_k > 0: fire_k = spark_k
    if 360 <= m < 470 and t > IGN_T: fire_k = max(fire_k, 1 - (m - 360) / 110)
    if fire_k > 0 and t < BOOM_T: fire_k *= 0.75 + 0.25 * math.sin(t * 38)
    if fire_k > 0:
        g = cairo.RadialGradient(CXS, HEAD_BOT + 10, 5, CXS, HEAD_BOT + 10, 300)
        g.add_color_stop_rgba(0, 1, 0.95, 0.75, fire_k); g.add_color_stop_rgba(0.45, *FIRE, 0.75 * fire_k); g.add_color_stop_rgba(1, *FIRE, 0)
        ctx.save(); ctx.rectangle(L0, HEAD_BOT, 2 * BORE, chamber_h); ctx.clip(); ctx.set_source(g); ctx.paint(); ctx.restore()
        GLOW.c.set_source_rgba(*FIRE, 0.75 * fire_k); GLOW.c.save(); GLOW.c.translate(CXS, HEAD_BOT + chamber_h / 2); GLOW.c.scale(BORE * 0.92, max(18, chamber_h * 0.6)); GLOW.c.arc(0, 0, 1, 0, 6.283); GLOW.c.restore(); GLOW.c.fill()
    # culasse
    ctx.set_source(lin(0, HEAD_TOP, 0, HEAD_BOT, [(0, STEEL2), (0.15, STEEL1), (1, STEEL0)]))
    rrect(ctx, L0 - 58, HEAD_TOP, 2 * BORE + 116, HEAD_BOT - HEAD_TOP, 22); ctx.fill()
    # conduits (admission à gauche, échappement à droite)
    for side in (-1, 1):
        vx = IN_X if side < 0 else EX_X
        ctx.set_source_rgb(0.035, 0.045, 0.07)
        ctx.new_path()
        if side < 0:
            ctx.move_to(-20, HEAD_TOP + 60); ctx.line_to(vx - 10, HEAD_TOP + 60)
            ctx.curve_to(vx + 40, HEAD_TOP + 60, vx + 44, HEAD_TOP + 110, vx + 44, HEAD_BOT)
            ctx.line_to(vx - 44, HEAD_BOT); ctx.curve_to(vx - 44, HEAD_TOP + 150, vx - 60, HEAD_TOP + 145, vx - 100, HEAD_TOP + 145)
            ctx.line_to(-20, HEAD_TOP + 145)
        else:
            ctx.move_to(W + 20, HEAD_TOP + 60); ctx.line_to(vx + 10, HEAD_TOP + 60)
            ctx.curve_to(vx - 40, HEAD_TOP + 60, vx - 44, HEAD_TOP + 110, vx - 44, HEAD_BOT)
            ctx.line_to(vx + 44, HEAD_BOT); ctx.curve_to(vx + 44, HEAD_TOP + 150, vx + 60, HEAD_TOP + 145, vx + 100, HEAD_TOP + 145)
            ctx.line_to(W + 20, HEAD_TOP + 145)
        ctx.close_path(); ctx.fill()
    # pipes extérieurs (bords métal)
    for y in (HEAD_TOP + 48, HEAD_TOP + 145):
        ctx.set_source(lin(0, y, 0, y + 12, [(0, STEEL2), (1, STEEL0)]))
        ctx.rectangle(-20, y, L0 - 58 + 20, 12); ctx.fill(); ctx.rectangle(R0 + 58, y, W - R0, 12); ctx.fill()
    # flux dans les conduits
    for lift, vx, col, d in ((li, IN_X, CYAN, 1), (le, EX_X, SMOKE, -1)):
        if lift < 0.05: continue
        for i in range(18):
            u2 = (t * 1.1 + i / 18) % 1
            if d > 0:
                x = lerp(0, vx, u2 / 0.65) if u2 < 0.65 else vx
                y = HEAD_TOP + 102 if u2 < 0.65 else lerp(HEAD_TOP + 102, HEAD_BOT + 10, (u2 - 0.65) / 0.35)
            else:
                x = vx if u2 < 0.35 else lerp(vx, W, (u2 - 0.35) / 0.65)
                y = lerp(HEAD_BOT + 10, HEAD_TOP + 102, u2 / 0.35) if u2 < 0.35 else HEAD_TOP + 102
            ctx.set_source_rgba(*col, 0.9 * lift); ctx.arc(x, y + 9 * math.sin(i * 1.7), 6.5, 0, 6.283); ctx.fill()
            if d > 0:
                GLOW.c.set_source_rgba(*CYAN, 0.7 * lift); GLOW.c.arc(x, y, 9, 0, 6.283); GLOW.c.fill()
    # soupapes
    for vx, lift in ((IN_X, li), (EX_X, le)):
        dy = lift * 40
        ctx.set_source(metal_h(vx - 9, 18)); ctx.rectangle(vx - 9, HEAD_TOP - 95 + dy, 18, HEAD_BOT - HEAD_TOP + 90); ctx.fill()
        ctx.new_path(); ctx.move_to(vx - 48, HEAD_BOT + dy); ctx.line_to(vx + 48, HEAD_BOT + dy)
        ctx.line_to(vx + 12, HEAD_BOT - 22 + dy); ctx.line_to(vx - 12, HEAD_BOT - 22 + dy); ctx.close_path()
        ctx.set_source(metal_h(vx - 48, 96)); ctx.fill()
        ctx.set_source_rgba(*STEEL2, 0.9); ctx.set_line_width(6)
        for k in range(6):
            y0 = HEAD_TOP - 92 + dy + k * 12
            ctx.move_to(vx - 26, y0); ctx.line_to(vx + 26, y0 + 7); ctx.stroke()
    # bougie de préchauffage (inclinée, entre l'injecteur et la soupape d'échappement)
    gk = 0.0
    if C0 <= t < M0 + 0.3: gk = clamp((t - C0 - 0.5) / 0.9) * (0.8 + 0.2 * math.sin(t * 7))
    GX0, GY0, GX1, GY1 = CXS + 62, HEAD_TOP - 70, CXS + 28, HEAD_BOT - 2
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgb(*STEEL1); ctx.set_line_width(14); ctx.move_to(GX0, GY0); ctx.line_to(GX1, GY1); ctx.stroke()
    ctx.set_source_rgba(*STEEL2, 0.55); ctx.set_line_width(3); ctx.move_to(GX0 - 3, GY0); ctx.line_to(GX1 - 3, GY1); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    ctx.set_source_rgb(*mix3(STEEL2, hexc("#ff7a1a"), gk)); ctx.arc(GX1, GY1 + 2, 8, 0, 6.283); ctx.fill()
    if gk > 0:
        GLOW.c.set_source_rgba(1, 0.45, 0.1, gk); GLOW.c.arc(GX1, GY1 + 2, 26, 0, 6.283); GLOW.c.fill()
        ctx.set_source_rgba(1, 0.55, 0.15, 0.35 * gk); ctx.arc(GX1, GY1 + 2, 18, 0, 6.283); ctx.fill()
    # injecteur (au centre)
    ctx.set_source(lin(CXS - 24, 0, CXS + 24, 0, [(0, hexc("#2b3240")), (0.5, hexc("#7a8498")), (1, hexc("#2b3240"))]))
    rrect(ctx, CXS - 24, HEAD_TOP - 130, 48, 112, 10); ctx.fill()
    ctx.set_source(lin(CXS - 14, 0, CXS + 14, 0, [(0, hexc("#7a5418")), (0.5, FIRE2), (1, hexc("#7a5418"))]))
    rrect(ctx, CXS - 14, HEAD_TOP - 162, 28, 36, 6); ctx.fill()
    ctx.set_source_rgba(*FIRE2, 0.75); ctx.set_line_width(8)
    ctx.move_to(CXS - 10, HEAD_TOP - 148); ctx.line_to(CXS - 150, HEAD_TOP - 148); ctx.stroke()
    ctx.set_source(metal_h(CXS - 9, 18)); ctx.rectangle(CXS - 9, HEAD_TOP - 20, 18, HEAD_BOT - HEAD_TOP + 16); ctx.fill()
    # jet de gazole pulvérisé (cône large, limité à la chambre)
    if INJ_T <= t < IGN_T + 0.3:
        k = clamp((t - INJ_T) / 0.15) * (1.0 if t < IGN_T else 1 - (t - IGN_T) / 0.3)
        grow = ease_out((t - INJ_T) / 0.45)
        rnd = random.Random(7)
        ctx.save(); ctx.rectangle(L0, HEAD_BOT, 2 * BORE, chamber_h); ctx.clip()
        for i in range(90):
            side = -1 if i % 2 else 1
            ang = math.radians(rnd.uniform(18, 62))
            dist = (0.15 + 0.85 * rnd.random()) * (BORE - 10) * grow
            jit = 3 * math.sin(t * 40 + i)
            x = CXS + side * math.cos(ang) * dist
            y = HEAD_BOT + 6 + math.sin(ang) * dist * 0.55 + jit
            ctx.set_source_rgba(*FIRE2, 0.9 * k); ctx.arc(x, y, 2.6 + 2.2 * rnd.random(), 0, 6.283); ctx.fill()
        ctx.restore()
        GLOW.c.set_source_rgba(*FIRE2, 0.45 * k); GLOW.c.save(); GLOW.c.translate(CXS, HEAD_BOT + chamber_h / 2); GLOW.c.scale(BORE * 0.85, max(16, chamber_h * 0.55)); GLOW.c.arc(0, 0, 1, 0, 6.283); GLOW.c.restore(); GLOW.c.fill()
    # carter + vilebrequin
    th = math.radians(theta)
    g = cairo.RadialGradient(CXS, CRANK_Y, 20, CXS, CRANK_Y, 200)
    g.add_color_stop_rgb(0, *hexc("#161c28")); g.add_color_stop_rgb(1, *hexc("#080b11"))
    ctx.set_source(g); ctx.arc(CXS, CRANK_Y, 182, 0, 6.283); ctx.fill()
    ctx.set_source(lin(0, CRANK_Y - 150, 0, CRANK_Y + 150, [(0, STEEL1), (1, STEEL0)]))
    ctx.move_to(CXS, CRANK_Y); ctx.arc(CXS, CRANK_Y, 148, -th + math.pi / 2 + math.pi - 1.0, -th + math.pi / 2 + math.pi + 1.0); ctx.close_path(); ctx.fill()
    ctx.set_source(metal_h(CXS - 48, 96)); ctx.arc(CXS, CRANK_Y, 48, 0, 6.283); ctx.fill()
    cpx = CXS + R_CRANK * math.sin(th); cpy = CRANK_Y - R_CRANK * math.cos(th)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source(lin(0, CRANK_Y - 120, 0, CRANK_Y + 120, [(0, STEEL2), (1, STEEL1)])); ctx.set_line_width(60)
    ctx.move_to(CXS, CRANK_Y); ctx.line_to(cpx, cpy); ctx.stroke()
    # bielle
    ctx.set_source(lin(0, pin, 0, cpy, [(0, STEEL3), (1, STEEL1)])); ctx.set_line_width(40)
    ctx.move_to(CXS, pin); ctx.line_to(cpx, cpy); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    ctx.set_source_rgb(*STEEL0); ctx.arc(cpx, cpy, 20, 0, 6.283); ctx.fill()
    # piston
    ctx.set_source(metal_h(CXS - PW / 2, PW)); rrect(ctx, CXS - PW / 2, ptop, PW, PH, 12); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.45)
    for k in range(3): ctx.rectangle(CXS - PW / 2, ptop + 14 + k * 15, PW, 5); ctx.fill()
    ctx.set_source_rgb(*STEEL0); ctx.arc(CXS, pin, 22, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.25); ctx.rectangle(CXS - PW / 2 + 10, ptop + 3, PW - 20, 3); ctx.fill()

# ---------------------------------------------------------------- plan 4 : vilebrequin 3D (4 manetons)
def draw_crank3d(ctx, t, theta, cx, cy, sc):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(sc, sc)
    th = math.radians(theta)
    span = 860; n = 4; r = 95
    xs = [-span / 2 + span * (i + 0.5) / n for i in range(n)]
    # tourillons principaux (axe)
    ctx.set_source(lin(0, -34, 0, 34, [(0, STEEL1), (0.4, STEEL3), (1, STEEL0)]))
    rrect(ctx, -span / 2 - 70, -30, span + 140, 60, 30); ctx.fill()
    items = []
    for i, x in enumerate(xs):
        a = th + math.radians(PIN_OFF[i])
        y = -r * math.cos(a); z = r * math.sin(a)
        items.append((z, i, x, y, a))
    items.sort()
    for z, i, x, y, a in items:
        depth = (z / r + 1) / 2   # 0 loin, 1 près
        sh = 0.55 + 0.45 * depth
        # bras (flasques)
        for dx in (-62, 62):
            ctx.save(); ctx.translate(x + dx, 0)
            ctx.set_source(lin(-22, 0, 22, 0, [(0, mix3(STEEL0, STEEL1, sh)), (0.5, mix3(STEEL1, STEEL3, sh)), (1, mix3(STEEL0, STEEL1, sh))]))
            rrect(ctx, -22, min(0, y) - 50, 44, abs(y) + 100, 22); ctx.fill()
            ctx.restore()
        # maneton
        ctx.set_source(lin(0, y - 32, 0, y + 32, [(0, mix3(STEEL1, STEEL3, sh)), (1, mix3(STEEL0, STEEL1, sh))]))
        rrect(ctx, x - 62, y - 30, 124, 60, 26); ctx.fill()
        # bielle vers le haut
        ctx.set_source_rgba(*mix3(STEEL1, STEEL3, sh), 0.95); ctx.set_line_width(30)
        top = -250 - r * math.cos(a) * 0.95
        ctx.move_to(x, y); ctx.line_to(x, top); ctx.stroke()
        ctx.set_source(metal_h(x - 88, 176)); rrect(ctx, x - 88, top - 96, 176, 110, 12); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.4)
        for rr in range(2): ctx.rectangle(x - 88, top - 80 + rr * 16, 176, 5); ctx.fill()
        cyc = (math.degrees(th) + FIRE_OFF[i]) % 720
        if 360 <= cyc < 450:
            k = 1 - (cyc - 360) / 90
            GLOW.c.set_source_rgba(*FIRE, k); GLOW.c.rectangle(cx + (x - 84) * sc, cy + (top - 190) * sc, 168 * sc, 90 * sc); GLOW.c.fill()
            ctx.set_source_rgba(*FIRE2, 0.85 * k); rrect(ctx, x - 84, top - 190, 168, 90, 10); ctx.fill()
    # volant moteur (à droite), mis en valeur pendant la réponse
    fk = clamp((t - FLY_T) / 0.3) * clamp((FINAL_T + 1.2 - t) / 0.4) if t >= FLY_T else 0.0
    ctx.set_source(lin(0, -230, 0, 230, [(0, mix3(STEEL1, YEL, 0.6 * fk)), (1, STEEL0)]))
    rrect(ctx, span / 2 + 60, -230, 56, 460, 18); ctx.fill()
    if fk > 0:
        GLOW.c.set_source_rgba(*YEL, 0.9 * fk)
        GLOW.c.rectangle(cx + (span / 2 + 50) * sc, cy - 240 * sc, 76 * sc, 480 * sc); GLOW.c.fill()
    if t >= M0:
        for i, x in enumerate(xs):
            cyc = (math.degrees(th) + FIRE_OFF[i]) % 720
            on = 360 <= cyc < 450
            ctx.set_source_rgba(*(FIRE if on else STEEL1), 1.0)
            ctx.arc(x, -520, 44, 0, 6.283); ctx.fill()
            text_center(ctx, str(i + 1), x, -500, 54, BG0 if on else WHITE)
    ctx.restore()

# ---------------------------------------------------------------- plan 5 : roue
def draw_wheel(ctx, t, theta, cx, cy, sc):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(sc, sc)
    ctx.set_source_rgb(0.025, 0.03, 0.04); ctx.arc(0, 0, 330, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.05); ctx.set_line_width(26); ctx.arc(0, 0, 300, 0, 6.283); ctx.stroke()
    ctx.set_source(lin(-230, -230, 230, 230, [(0, STEEL3), (0.5, STEEL1), (1, STEEL0)])); ctx.arc(0, 0, 225, 0, 6.283); ctx.fill()
    a0 = math.radians(theta) * 0.35
    ctx.set_source_rgb(0.04, 0.05, 0.07)
    for k in range(5):
        a = a0 + k * 2 * math.pi / 5
        ctx.new_path(); ctx.arc(0, 0, 205, a + 0.22, a + 2 * math.pi / 5 - 0.22); ctx.arc_negative(0, 0, 70, a + 2 * math.pi / 5 - 0.5, a + 0.5); ctx.close_path(); ctx.fill()
    ctx.set_source(metal_h(-45, 90)); ctx.arc(0, 0, 45, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*RED, 0.9); rrect(ctx, 150, -60, 40, 120, 14); ctx.fill()   # étrier
    ctx.restore()
    for k in range(3):
        GLOW.c.set_source_rgba(*CYAN, 0.25); GLOW.c.set_line_width(8)
        GLOW.c.arc(cx, cy, (300 + k * 4) * sc, math.radians(theta) * 0.35 + k, math.radians(theta) * 0.35 + k + 0.8); GLOW.c.stroke()

# ---------------------------------------------------------------- caméra du plan coupe
def section_camera(t):
    """keyframes (temps, x visé, y visé, zoom)"""
    K = [
        (I0, CXS, 1180, 0.80), (I1, CXS, 1150, 0.96),
        (S("adm"), CXS - 70, 1060, 1.10), (E("adm") - 0.2, CXS - 110, 1000, 1.18),
        (S("comp"), CXS, 1080, 1.12), (E("comp") - 0.2, CXS, 1000, 1.30),
        (S("spark"), CXS, 990, 1.36), (E("spark"), CXS, 975, 1.45),
        (INJ_T - 0.15, CXS, 960, 1.55), (IGN_T, CXS, 950, 1.80), (BOOM_T + 0.05, CXS, 990, 1.30),
        (S("power") + 0.3 if S("power") + 0.3 > BOOM_T + 0.05 else BOOM_T + 0.6, CXS, 1080, 1.10), (E("power"), CXS, 1120, 1.02),
        (S("exh"), CXS + 70, 1050, 1.12), (E("exh"), CXS + 100, 1000, 1.20),
        (C0 + 0.1, CXS + 40, 960, 1.35), (C0 + 1.1, CXS + 30, HEAD_BOT - 30, 2.0), (M0, CXS + 30, HEAD_BOT - 30, 2.1),
    ]
    K.sort(key=lambda k: k[0])
    if t <= K[0][0]: return K[0][1:]
    for (t0, *a), (t1, *b) in zip(K, K[1:]):
        if t0 <= t < t1:
            u = ease_io((t - t0) / (t1 - t0))
            return tuple(lerp(x, y, u) for x, y in zip(a, b))
    return K[-1][1:]

def shake(t):
    u = t - BOOM_T
    if 0 <= u < 0.5:
        k = (1 - u / 0.5) ** 2 * 14
        return k * math.sin(u * 90), k * math.cos(u * 77)
    return 0.0, 0.0

# ---------------------------------------------------------------- étiquettes modernes
def tag(ctx, s, x, y, tx, ty, t, t0, t1, col=CYAN):
    if t < t0 or t > t1: return
    a = min(1, (t - t0) / 0.25, (t1 - t) / 0.2)
    u = ease_out((t - t0) / 0.35)
    ctx.set_source_rgba(*col, a); ctx.set_line_width(3)
    ctx.move_to(tx, ty); ctx.line_to(lerp(tx, x, u), lerp(ty, y, u)); ctx.stroke()
    ctx.arc(tx, ty, 8, 0, 6.283); ctx.fill()
    GLOW.c.set_source_rgba(*col, 0.8 * a); GLOW.c.arc(tx, ty, 16, 0, 6.283); GLOW.c.fill()
    font(ctx, 36, "Inter Display ExtraBold")
    ext = ctx.text_extents(s)
    bx = clamp(x - ext.x_advance / 2 - 22, 24, W - 24 - ext.x_advance - 44)
    ctx.set_source_rgba(0.04, 0.06, 0.1, 0.85 * a); rrect(ctx, bx, y - 46, ext.x_advance + 44, 62, 31); ctx.fill()
    ctx.set_source_rgba(*col, 0.9 * a); ctx.set_line_width(2); rrect(ctx, bx, y - 46, ext.x_advance + 44, 62, 31); ctx.stroke()
    ctx.set_source_rgba(*WHITE, a); ctx.move_to(bx + 22, y - 3); ctx.show_text(s); ctx.new_path()

# ---------------------------------------------------------------- sous-titres mot à mot
def caption_groups():
    groups, cur = [], []
    for w in WORDS:
        cur.append(w)
        if len(cur) >= 3 or w["w"][-1] in ".?!" or (w["w"][-1] in ",:" and len(cur) >= 2):
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    out = []
    for i, g in enumerate(groups):
        t0 = g[0]["start"] - 0.05
        t1 = groups[i + 1][0]["start"] - 0.05 if i + 1 < len(groups) else g[-1]["end"] + 0.6
        t1 = min(t1, g[-1]["end"] + 0.7)
        out.append((t0, t1, g))
    return out
GROUPS = caption_groups()

def captions(ctx, t, y=1270):
    for t0, t1, g in GROUPS:
        if not (t0 <= t < t1): continue
        size = 62
        font(ctx, size)
        words = [w["w"].upper() for w in g]
        widths = [ctx.text_extents(w + " ").x_advance for w in words]
        total = sum(widths)
        scale = min(1.0, 980 / total)
        u = ease_back((t - t0) / 0.18, 2.2)
        sc = scale * (0.82 + 0.18 * u)
        ctx.save(); ctx.translate(W / 2, y); ctx.scale(sc, sc)
        x = -total / 2
        ctx.set_source_rgba(0.02, 0.03, 0.05, 0.22); rrect(ctx, -total / 2 - 26, -size * 0.92, total + 32, size * 1.3, 24); ctx.fill()
        for w, wd, wobj in zip(words, widths, g):
            active = wobj["start"] - 0.03 <= t < max(wobj["end"], wobj["start"] + 0.12)
            ctx.new_path(); ctx.move_to(x, 0); ctx.text_path(w)
            ctx.set_source_rgba(0, 0, 0, 0.95); ctx.set_line_width(11); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
            ctx.set_source_rgb(*(YEL if active else WHITE)); ctx.fill()
            x += wd
        ctx.restore()
        return

# ---------------------------------------------------------------- titres de chapitre
CHAPTERS = [(S("adm"), "01", "INTAKE", CYAN), (S("comp"), "02", "COMPRESSION", HOT),
            (S("power"), "03", "POWER", FIRE), (S("exh"), "04", "EXHAUST", SMOKE),
            (S("crank"), "", "GLOW PLUGS", hexc("#ff7a1a"))]
def chapter(ctx, t):
    cur = None
    for i, (t0, num, name, col) in enumerate(CHAPTERS):
        t1 = CHAPTERS[i + 1][0] if i + 1 < len(CHAPTERS) else M0
        if t0 <= t < t1: cur = (t0, t1, num, name, col)
    if not cur: return
    t0, t1, num, name, col = cur
    a = min(1, (t1 - t) / 0.2)
    u = ease_out((t - t0) / 0.45)
    x = lerp(-420, 70, u)
    ctx.set_source_rgba(*col, a); rrect(ctx, x, 330, 10, 112, 5); ctx.fill()
    GLOW.c.set_source_rgba(*col, a); GLOW.c.rectangle(x, 330, 10, 112); GLOW.c.fill()
    font(ctx, 38, "Inter Display ExtraBold")
    ctx.set_source_rgba(*col, a); ctx.move_to(x + 32, 368); ctx.show_text(f"STROKE {num}" if num else "BONUS")
    font(ctx, 80)
    ctx.set_source_rgba(*WHITE, a); ctx.move_to(x + 28, 438); ctx.show_text(name); ctx.new_path()

# ---------------------------------------------------------------- composition d'une image
HOOK_ZOOM0 = 1.45                    # début du zoom vers le capot
HOOK_X4 = 2.05                       # bascule voiture -> 4 cylindres
DIVE0, DIVE1 = I0 - 0.25, I0 + 0.35  # plongée dans le cylindre n°1
WHIP0 = M0 - 0.15; WHIP1 = M0 + 0.30
WHEEL0 = E("crank") - 1.6            # vilebrequin -> roue

TXT2 = (0.70, 0.74, 0.80)
ANS_A = wt("squeezing", "math") or (M0 + 1.5)
ANS_B = wt("liter", "math") or (M0 + 4.0)
def bar_group(ctx, t, t0, y, title, rows, vmax, k=1.0):
    if t < t0 or k <= 0.01: return
    a = clamp((t - t0) / 0.25) * k
    font(ctx, 44, "Inter Display ExtraBold"); ctx.set_source_rgba(*TXT2, a); ctx.move_to(110, y); ctx.show_text(title); ctx.new_path()
    for i, (label, val, txt, col) in enumerate(rows):
        yy = y + 36 + i * 96
        g = ease_out((t - t0 - 0.15 - i * 0.45) / 0.7)
        font(ctx, 42, "Inter Display ExtraBold"); ctx.set_source_rgba(*WHITE, a); ctx.move_to(110, yy + 50); ctx.show_text(label); ctx.new_path()
        x0, wmax = 350, 620
        ctx.set_source_rgba(1, 1, 1, 0.08 * a); rrect(ctx, x0, yy + 8, wmax, 60, 16); ctx.fill()
        if g > 0:
            ww = max(32, wmax * val / vmax * g)
            ctx.set_source_rgba(*col, a); rrect(ctx, x0, yy + 8, ww, 60, 16); ctx.fill()
            GLOW.c.set_source_rgba(*col, 0.45 * a); GLOW.c.rectangle(x0, yy + 8, ww, 60); GLOW.c.fill()
            font(ctx, 40); ctx.set_source_rgba(*BG0, a * clamp(g * 2 - 1)); ctx.move_to(x0 + 20, yy + 52); ctx.show_text(txt); ctx.new_path()

def draw_bars(ctx, t, bg=True):
    if bg: background(ctx, t)
    if t >= ANS_A - 0.3:
        a = clamp((t - ANS_A + 0.3) / 0.25) * (1 - smooth((t - S("next")) / 0.4)); u = ease_back((t - ANS_A + 0.3) / 0.3, 2.0)
        ctx.save(); ctx.translate(540, 470); ctx.scale(0.7 + 0.3 * u, 0.7 + 0.3 * u)
        text_center(ctx, "LESS FUEL", 0, 0, 84, YEL, a, stroke=12)
        ctx.restore()
        font(ctx, 40, "Inter Display ExtraBold"); text_center(ctx, "FOR THE SAME DISTANCE", 540, 545, 44, WHITE, a, face="Inter Display ExtraBold")
    k = 1 - smooth((t - S("next")) / 0.4)
    bar_group(ctx, t, ANS_A - 0.1, 660, "AIR SQUEEZED…", [("Gasoline", 11, "×10–12", CYAN), ("Diesel", 18, "×16–20", HOT)], 20, k)
    bar_group(ctx, t, ANS_B - 0.1, 930, "ENERGY IN 1 LITER", [("Gasoline", 34.2, "34.2 MJ", CYAN), ("Diesel", 38.6, "38.6 MJ  +13%", FIRE)], 40, k)

def scene(ctx, t):
    """dessine la scène (sans post-traitement)"""
    theta = theta_at(t)
    background(ctx, t, tint=0.6 if (S("spark") <= t < S("exh")) else 0.0)
    if t < HOOK_X4:
        # plan voiture, poussée vers le capot
        z = 1.0 + 2.4 * ease_io((t - HOOK_ZOOM0) / (HOOK_X4 - HOOK_ZOOM0)) if t > HOOK_ZOOM0 else 1.0 + 0.04 * t
        fx = lerp(540, 540 + 300 * 0.9, ease_io((t - HOOK_ZOOM0) / (HOOK_X4 - HOOK_ZOOM0))) if t > HOOK_ZOOM0 else 540
        ctx.save(); ctx.translate(540, 1060); ctx.scale(z, z); ctx.translate(-fx, -1060)
        GLOW.c.save(); GLOW.c.translate(540, 1060); GLOW.c.scale(z, z); GLOW.c.translate(-fx, -1060)
        draw_road(ctx, t, 1150)
        draw_car(ctx, t, 540, 1060, 0.9)
        GLOW.c.restore(); ctx.restore()
        if t > HOOK_X4 - 0.25:   # flash de bascule
            ctx.set_source_rgba(*CYAN, 0.6 * (t - (HOOK_X4 - 0.25)) / 0.25); ctx.paint()
    elif t < DIVE1:
        z = 1.0
        if t > DIVE0:
            u = (t - DIVE0) / (DIVE1 - DIVE0)
            z = 1.0 + 7.0 * (u ** 2.2)
        tx = -2 * 150 - 1.5 * 26 + 75   # centre du cylindre 1 (repère local)
        ctx.save(); ctx.translate(540, 1150); ctx.scale(z, z); ctx.translate(-tx * 0.95 * (z - 1) / z * 0 - 0, 0)
        cxl = 540 - tx * 0.95 * (1 - 1 / z) * 0
        ctx.restore()
        # zoom centré sur le cylindre 1
        ox = 540 + tx * 1.25
        ctx.save(); ctx.translate(540, 1340); ctx.scale(z, z); ctx.translate(-lerp(540, ox, smooth((z - 1) / 2)), -1340 + 120 * smooth((z - 1) / 2))
        GLOW.c.save(); GLOW.c.translate(540, 1340); GLOW.c.scale(z, z); GLOW.c.translate(-lerp(540, ox, smooth((z - 1) / 2)), -1340 + 120 * smooth((z - 1) / 2))
        draw_inline4(ctx, t, theta, 540, 1340, 1.25)
        GLOW.c.restore(); ctx.restore()
        if t > DIVE0:   # fondu vers la coupe
            u = clamp((t - DIVE0) / (DIVE1 - DIVE0))
            ctx.set_source_rgba(*BG0, smooth(u)); ctx.paint()
            if u > 0.55:
                draw_section_cam(ctx, t, theta, alpha=smooth((u - 0.55) / 0.45))
    elif t < WHIP1 and t >= WHIP0:
        u = (t - WHIP0) / (WHIP1 - WHIP0)
        off = -H * 1.1 * ease_io(u)
        ctx.save(); ctx.translate(0, off); GLOW.c.save(); GLOW.c.translate(0, off)
        draw_section_cam(ctx, t, theta)
        GLOW.c.restore(); ctx.restore()
        ctx.save(); ctx.translate(0, off + H * 1.1); GLOW.c.save(); GLOW.c.translate(0, off + H * 1.1)
        draw_bars(ctx, t, bg=False)
        GLOW.c.restore(); ctx.restore()
    elif t < WHIP0:
        draw_section_cam(ctx, t, theta)
    else:
        draw_bars(ctx, t)

def draw_section_cam(ctx, t, theta, alpha=1.0):
    fx, fy, z = section_camera(t)
    sx, sy = shake(t)
    spark_k = 0.0
    if SPARK_T <= t < SPARK_T + 0.4: spark_k = 1 - (t - SPARK_T) / 0.4
    def tr(c):
        c.translate(540 + sx, 1010 + sy); c.scale(z, z); c.translate(-fx, -fy)
    if alpha < 1.0:
        ctx.push_group()
    ctx.save(); tr(ctx); GLOW.c.save(); tr(GLOW.c)
    draw_section(ctx, t, theta, spark_k)
    # étiquettes (dans le repère de la scène)
    tag(ctx, "Intake valve", 250, 610, IN_X - 6, HEAD_TOP - 60, t, S("adm") + 0.25, S("comp") - 0.1)
    tag(ctx, "Just air", 230, 1000, 120, HEAD_TOP + 102, t, S("adm") + 0.55, S("comp") - 0.1)
    tag(ctx, "Piston", 230, 1200, CXS - 120, pin_y(theta, CRANK_Y) - 10, t, S("comp") + 0.3, S("spark") - 0.1)
    tag(ctx, "Injector", 330, 700, CXS - 20, HEAD_TOP - 110, t, INJ_T - 0.5, BOOM_T + 0.4, FIRE2)
    tag(ctx, "Glow plug", 600, 700, CXS + 52, HEAD_TOP - 40, t, C0 + 0.9, (wt("cold", "crank") or M0) - 0.05, hexc("#ff7a1a"))
    tag(ctx, "Exhaust valve", 800, 610, EX_X + 6, HEAD_TOP - 60, t, S("exh") + 0.25, C0 + 0.05, SMOKE)
    GLOW.c.restore(); ctx.restore()
    if alpha < 1.0:
        ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)

PHASES = [("INTAKE", "adm", CYAN), ("COMPRESSION", "comp", HOT), ("POWER", "power", FIRE), ("EXHAUST", "exh", SMOKE)]
def progress(ctx, t):
    t0, t1 = S("adm"), C0 + 0.3
    if not (t0 - 0.3 <= t < t1 + 0.3): return
    a = min(1, (t - (t0 - 0.3)) / 0.3, (t1 + 0.3 - t) / 0.3)
    starts = [S(k) for _, k, _ in PHASES] + [C0]
    x0, w, gap, y = 120, 202, 12, 300
    for i, (name, k, col) in enumerate(PHASES):
        fill = clamp((t - starts[i]) / max(0.1, starts[i + 1] - starts[i]))
        x = x0 + i * (w + gap)
        ctx.set_source_rgba(1, 1, 1, 0.14 * a); rrect(ctx, x, y, w, 12, 6); ctx.fill()
        if fill > 0:
            ctx.set_source_rgba(*col, a); rrect(ctx, x, y, max(12, w * fill), 12, 6); ctx.fill()
            if fill < 1:
                GLOW.c.set_source_rgba(*col, a); GLOW.c.rectangle(x, y - 4, w * fill, 20); GLOW.c.fill()

POPS = []
def _pop(prefix, key, text, col, size, nth=0, dur=0.95, y=760):
    tt = wt(prefix, key, nth)
    if tt is not None: POPS.append((tt, text, col, size, dur, y))
_pop("how", "hook", "HOW?", YEL, 140, y=700, dur=0.85)
_pop("twenty", "comp", "×20", HOT, 200, y=640)
_pop("five", "spark", "500 °C", HOT, 170, y=650, dur=1.3)
_t5 = wt("five", "spark")
if _t5 is not None: POPS.append((_t5 + 0.25, "≈ 930 °F", YEL, 110, 1.05, 790))
_ts = wt("all", "power")
if _ts is not None: POPS.append((_ts, "ALL BY ITSELF", YEL, 170, max(0.35, min(0.95, BOOM_T - _ts - 0.03)), 600))
_pop("boum", "power", "BOOM!", FIRE, 230, dur=1.1, y=640)
_pop("cold", "crank", "COLD ENGINE", CYAN, 100, y=600, dur=1.3)
_pop("why", "math", "WHY?", WHITE, 140, y=560, dur=1.1)

def pops(ctx, t):
    for t0, text, col, size, dur, y in POPS:
        if not (t0 - 0.02 <= t < t0 + dur): continue
        u = (t - t0) / dur
        sc = 0.4 + 0.75 * ease_back(min(1, (t - t0) / 0.18), 3.0)
        a = 1.0 if u < 0.75 else (1 - u) / 0.25
        rot = math.radians(-4) * (1 - min(1, (t - t0) / 0.2))
        ctx.save(); ctx.translate(540, y); ctx.rotate(rot); ctx.scale(sc, sc)
        text_center(ctx, text, 0, 0, size, col, a, stroke=18)
        ctx.restore()
        GLOW.c.save(); GLOW.c.translate(540, y); GLOW.c.rotate(rot); GLOW.c.scale(sc, sc)
        text_center(GLOW.c, text, 0, 0, size, col, 0.5 * a)
        GLOW.c.restore(); GLOW.c.new_path()
        if text.startswith("BOOM") and t - t0 < 0.25:
            ctx.set_source_rgba(1, 0.80, 0.55, 0.22 * (1 - (t - t0) / 0.25)); ctx.paint()

def overlays(ctx, t):
    # accroche
    if t < DIVE0 + 0.1:
        a = min(1, t / 0.15, (DIVE0 + 0.1 - t) / 0.25)
        n = int(min(100, 100 * ease_out(t / 1.0)))
        tr_ = wt("how", "hook")
        if tr_ is not None and tr_ - 0.05 <= t < tr_ + 0.9:
            a *= clamp(abs(t - (tr_ + 0.42)) / 0.47 * 0) # masque le titre pendant « RIEN ? »
        u = ease_back(t / 0.35, 2.5)
        ctx.save(); ctx.translate(540, 560); ctx.scale(0.6 + 0.4 * u, 0.6 + 0.4 * u)
        text_center(ctx, "0", 0, 0, 300, YEL, a, stroke=14)
        ctx.restore()
        text_center(ctx, "SPARKS", 540, 680, 92, WHITE, a, stroke=10)
        _te = wt("explodes", "hook")
        if _te is not None and t >= _te:
            ctx.save(); ctx.translate(540, 780); _u = ease_back((t - _te) / 0.25, 2.2); ctx.scale(max(_u, 1e-3), max(_u, 1e-3))
            text_center(ctx, "AND YET…", 0, 0, 80, FIRE, a, stroke=10)
            ctx.restore()
        GLOW.c.set_source_rgba(*YEL, 0.3 * a); GLOW.c.arc(540, 480, 150, 0, 6.283); GLOW.c.fill()
        tp = wt("answer", "hook")
        if tp is not None and t >= tp:
            u = ease_back((t - tp) / 0.3, 2.0)
            ctx.save(); ctx.translate(540, 870); ctx.scale(max(u, 1e-3), max(u, 1e-3))
            ctx.set_source_rgba(*YEL, a); rrect(ctx, -250, -50, 500, 80, 40); ctx.fill()
            text_center(ctx, "ANSWER AT THE END", 0, 8, 40, BG0, a)
            ctx.restore()
    chapter(ctx, t)
    progress(ctx, t)
    pops(ctx, t)
    if t >= S("next"):
        u = ease_back((t - S("next")) / 0.35, 2.0)
        ctx.save(); ctx.translate(540, 1000); ctx.scale(max(u, 1e-3), max(u, 1e-3))
        ctx.set_source_rgb(*RED); rrect(ctx, -260, -66, 520, 112, 56); ctx.fill()
        text_center(ctx, "FOLLOW", 0, 10, 58, WHITE)
        ctx.restore()
        GLOW.c.set_source_rgba(*RED, 0.8 * u); rrect(GLOW.c, 280, 934, 520, 112, 56); GLOW.c.fill()
        a2 = clamp((t - S("next") - 0.5) / 0.3)
        text_center(ctx, "EPISODE 3: 80 OR 70 MPH?", 540, 1105, 50, WHITE, a2, face="Inter Display ExtraBold")
        text_center(ctx, "(130 OR 110 KM/H)", 540, 1162, 42, (0.82, 0.85, 0.90), a2, face="Inter Display ExtraBold")
    captions(ctx, t)

# ---------------------------------------------------------------- post-traitement
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIGN = (1 - 0.55 * np.clip(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2, 0, 1))[..., None]
rng = np.random.default_rng(1)
GRAIN = [rng.normal(0, 4.0, (H // 2, W // 2, 1)).astype(np.float32) for _ in range(6)]

SURF = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
CTX = cairo.Context(SURF)

OSURF = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
OCTX = cairo.Context(OSURF)

def render_scene(t):
    GLOW.clear()
    CTX.identity_matrix()
    CTX.save(); scene(CTX, t); CTX.restore()
    SURF.flush(); GLOW.s.flush()
    img = np.ndarray((H, W, 4), np.uint8, SURF.get_data()).astype(np.float32)[..., :3]
    gl = np.ndarray((H // GL_SCALE, W // GL_SCALE, 4), np.uint8, GLOW.s.get_data()).astype(np.float32)[..., :3]
    return img, gl

def render_overlay(t):
    GLOW.clear()
    OCTX.save(); OCTX.set_operator(cairo.OPERATOR_CLEAR); OCTX.paint(); OCTX.restore()
    OCTX.identity_matrix()
    OCTX.save(); overlays(OCTX, t); OCTX.restore()
    OSURF.flush(); GLOW.s.flush()
    o = np.ndarray((H, W, 4), np.uint8, OSURF.get_data()).astype(np.float32)
    gl = np.ndarray((H // GL_SCALE, W // GL_SCALE, 4), np.uint8, GLOW.s.get_data()).astype(np.float32)[..., :3]
    return o, gl

def motion_samples(t):
    """flou de mouvement : plusieurs sous-images pendant les mouvements rapides (décor seulement)"""
    fast = (HOOK_X4 - 0.3 < t < HOOK_X4 + 0.05) or (DIVE0 < t < DIVE1) or (WHIP0 < t < WHIP1) or (t > FINAL_T + 0.3) or (t < I0 - 0.3)
    return 5 if fast else 1

def frame(t, idx=0):
    n = motion_samples(t)
    acc = None; gacc = None
    for k in range(n):
        tt = t + (k - (n - 1) / 2) * (1 / FPS) / n * 0.9
        img, gl = render_scene(tt)
        acc = img if acc is None else acc + img
        gacc = gl if gacc is None else gacc + gl
    img = acc / n; gl = gacc / n
    o, ogl = render_overlay(t)
    gl = gl + ogl
    b1 = box_blur(gl, 3, 3)
    b2 = box_blur(gl, 10, 3)
    bloom = 0.9 * b1 + 1.1 * b2
    bloom = np.array(Image.fromarray(np.clip(bloom, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), dtype=np.float32)
    a = o[..., 3:4] / 255.0
    img = img * (1 - a) + o[..., :3]          # surface cairo prémultipliée
    img = img + bloom * 0.9
    img = img * VIGN
    g = GRAIN[idx % len(GRAIN)]
    img = img + np.repeat(np.repeat(g, 2, 0), 2, 1) * 0.6
    return np.clip(img, 0, 255).astype(np.uint8)   # BGR

def main():
    out = sys.argv[3]
    if "--frames" in sys.argv:
        for tt in [float(x) for x in sys.argv[sys.argv.index("--frames") + 1].split(",")]:
            f = frame(tt)
            Image.fromarray(f[..., ::-1]).save(f"{out}_{tt:05.2f}.png")
        return
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
                             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                             "-crf", "17", "-preset", "medium", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    N = int(DUR * FPS)
    for i in range(N):
        proc.stdin.write(frame(i / FPS, i).tobytes())
        if i % 300 == 0: print(f"{i}/{N}", flush=True)
    proc.stdin.close(); proc.wait()

if __name__ == "__main__":
    main()
