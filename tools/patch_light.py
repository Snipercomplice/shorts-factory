"""Lisibilité des sous-titres + corrections de lumière, appliqué aux 4 moteurs."""
import sys
FILES = ["v4/engine_v4.py", "v5/engine_diesel.py", "en1/engine.py", "en2/engine.py"]
P = [
    # --- sous-titres : plus petits, fond presque invisible, contour net
    ("def captions(ctx, t, y=1250):", "def captions(ctx, t, y=1270):", True),
    ("        size = 74\n", "        size = 62\n", True),
    ("ctx.set_source_rgba(0.02, 0.03, 0.05, 0.55); rrect(ctx, -total / 2 - 30, -size * 0.95, total + 40, size * 1.35, 26); ctx.fill()",
     "ctx.set_source_rgba(0.02, 0.03, 0.05, 0.22); rrect(ctx, -total / 2 - 26, -size * 0.92, total + 32, size * 1.3, 24); ctx.fill()", True),
    ("ctx.set_source_rgba(0, 0, 0, 0.9); ctx.set_line_width(12); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()",
     "ctx.set_source_rgba(0, 0, 0, 0.95); ctx.set_line_width(11); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()", True),
    # --- l'animation remonte pour laisser la place aux sous-titres
    ("c.translate(540 + sx, 1100 + sy)", "c.translate(540 + sx, 1010 + sy)", True),
    ("ctx.save(); ctx.translate(540, 1200); ctx.scale(z, z); ctx.translate(-fx, -1200)",
     "ctx.save(); ctx.translate(540, 1060); ctx.scale(z, z); ctx.translate(-fx, -1060)", True),
    ("GLOW.c.save(); GLOW.c.translate(540, 1200); GLOW.c.scale(z, z); GLOW.c.translate(-fx, -1200)",
     "GLOW.c.save(); GLOW.c.translate(540, 1060); GLOW.c.scale(z, z); GLOW.c.translate(-fx, -1060)", True),
    ("draw_road(ctx, t, 1290)", "draw_road(ctx, t, 1150)", True),
    ("draw_car(ctx, t, 540, 1200, 0.9)", "draw_car(ctx, t, 540, 1060, 0.9)", True),
    # --- halo des mots qui surgissent : épouse les lettres (plus de rectangle lumineux)
    ("        GLOW.c.set_source_rgba(*col, 0.45 * a); GLOW.c.rectangle(140, y - size * 0.8, 800, size); GLOW.c.fill()",
     "        GLOW.c.save(); GLOW.c.translate(540, y); GLOW.c.rotate(rot); GLOW.c.scale(sc, sc)\n"
     "        text_center(GLOW.c, text, 0, 0, size, col, 0.5 * a)\n"
     "        GLOW.c.restore(); GLOW.c.new_path()", True),
    # --- flash du BOUM : plus court et moins blanc
    ("ctx.set_source_rgba(1, 0.95, 0.85, 0.75 * (1 - (t - t0) / 0.25)); ctx.paint()",
     "ctx.set_source_rgba(1, 0.80, 0.55, 0.32 * (1 - (t - t0) / 0.25)); ctx.paint()", True),
    # --- lueur de combustion : ellipse douce au lieu d'un bloc rectangulaire
    ("GLOW.c.set_source_rgba(*FIRE, 0.9 * fire_k); GLOW.c.rectangle(L0, HEAD_BOT, 2 * BORE, chamber_h); GLOW.c.fill()",
     "GLOW.c.set_source_rgba(*FIRE, 0.75 * fire_k); GLOW.c.save(); GLOW.c.translate(CXS, HEAD_BOT + chamber_h / 2); "
     "GLOW.c.scale(BORE * 0.92, max(18, chamber_h * 0.6)); GLOW.c.arc(0, 0, 1, 0, 6.283); GLOW.c.restore(); GLOW.c.fill()", True),
    ("GLOW.c.set_source_rgba(*FIRE2, 0.55 * k); GLOW.c.rectangle(L0, HEAD_BOT, 2 * BORE, chamber_h); GLOW.c.fill()",
     "GLOW.c.set_source_rgba(*FIRE2, 0.45 * k); GLOW.c.save(); GLOW.c.translate(CXS, HEAD_BOT + chamber_h / 2); "
     "GLOW.c.scale(BORE * 0.85, max(16, chamber_h * 0.55)); GLOW.c.arc(0, 0, 1, 0, 6.283); GLOW.c.restore(); GLOW.c.fill()", False),
    # --- bougie de préchauffage : reflet discret au lieu d'un trait blanc
    ("ctx.set_source_rgb(*STEEL3); ctx.set_line_width(4); ctx.move_to(GX0 - 3, GY0)",
     "ctx.set_source_rgba(*STEEL2, 0.55); ctx.set_line_width(3); ctx.move_to(GX0 - 3, GY0)", False),
    # --- halo de l'accroche moins envahissant
    ("GLOW.c.set_source_rgba(*YEL, 0.5 * a); GLOW.c.arc(540, 480, 170, 0, 6.283)",
     "GLOW.c.set_source_rgba(*YEL, 0.3 * a); GLOW.c.arc(540, 480, 150, 0, 6.283)", True),
]
for f in FILES:
    s = open(f).read(); miss = []
    for o, n, required in P:
        if o in s: s = s.replace(o, n)
        elif required: miss.append(o[:60])
    open(f, "w").write(s)
    print(f, "manquants:", miss)
