# --- étape 2 (exécutée dans le contexte de patch_diesel.py : s, rep, cut, miss, p)

# injecteur + jet + bougie de préchauffage à la place de la bougie d'allumage
cut("    # bougie\n", "    # carter + vilebrequin", '''    # bougie de préchauffage (inclinée, entre l'injecteur et la soupape d'échappement)
    gk = 0.0
    if C0 <= t < M0 + 0.3: gk = clamp((t - C0 - 0.5) / 0.9) * (0.8 + 0.2 * math.sin(t * 7))
    GX0, GY0, GX1, GY1 = CXS + 62, HEAD_TOP - 70, CXS + 28, HEAD_BOT - 2
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgb(*STEEL1); ctx.set_line_width(14); ctx.move_to(GX0, GY0); ctx.line_to(GX1, GY1); ctx.stroke()
    ctx.set_source_rgb(*STEEL3); ctx.set_line_width(4); ctx.move_to(GX0 - 3, GY0); ctx.line_to(GX1 - 3, GY1); ctx.stroke()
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
        GLOW.c.set_source_rgba(*FIRE2, 0.55 * k); GLOW.c.rectangle(L0, HEAD_BOT, 2 * BORE, chamber_h); GLOW.c.fill()
''')
# flamme qui palpite entre « enflamme » et « boum » (piston encore en haut)
rep("    if fire_k > 0:\n        g = cairo.RadialGradient",
    "    if fire_k > 0 and t < BOOM_T: fire_k *= 0.75 + 0.25 * math.sin(t * 38)\n    if fire_k > 0:\n        g = cairo.RadialGradient")

# caméra : chaleur, injection, puis zoom sur la bougie de préchauffage
cut("    K = [\n", "    if t <= K[0][0]", '''    K = [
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
''')

# étiquettes
rep('tag(ctx, "Air + essence", 230, 1000, 120, HEAD_TOP + 102, t, S("adm") + 0.55, S("comp") - 0.1)',
    'tag(ctx, "Que de l\'air", 230, 1000, 120, HEAD_TOP + 102, t, S("adm") + 0.55, S("comp") - 0.1)')
rep('tag(ctx, "Bougie", 760, 640, CXS + 14, HEAD_TOP - 80, t, S("spark") + 0.15, S("power") + 0.2, FIRE)',
    'tag(ctx, "Injecteur", 330, 700, CXS - 20, HEAD_TOP - 110, t, INJ_T - 0.5, BOOM_T + 0.4, FIRE2)\n'
    '    tag(ctx, "Bougie de préchauffage", 600, 640, CXS + 52, HEAD_TOP - 40, t, C0 + 0.9, M0 - 0.1, hexc("#ff7a1a"))')
rep('tag(ctx, "Soupape d\'échappement", 800, 610, EX_X + 6, HEAD_TOP - 60, t, S("exh") + 0.25, C0 - 0.15, SMOKE)',
    'tag(ctx, "Soupape d\'échappement", 800, 610, EX_X + 6, HEAD_TOP - 60, t, S("exh") + 0.25, C0 + 0.05, SMOKE)')

# chapitres et barre de progression
cut("CHAPTERS = [", "def chapter(ctx, t):", '''CHAPTERS = [(S("adm"), "01", "ADMISSION", CYAN), (S("comp"), "02", "COMPRESSION", HOT),
            (S("power"), "03", "COMBUSTION", FIRE), (S("exh"), "04", "ÉCHAPPEMENT", SMOKE),
            (S("crank"), "", "PRÉCHAUFFAGE", hexc("#ff7a1a"))]
''')
rep('ctx.show_text(f"TEMPS {num}" if num else "EN BAS")', 'ctx.show_text(f"TEMPS {num}" if num else "BONUS")')
rep('PHASES = [("ADMISSION", "adm", CYAN), ("COMPRESSION", "comp", CYAN), ("COMBUSTION", "spark", FIRE), ("ÉCHAPPEMENT", "exh", SMOKE)]',
    'PHASES = [("ADMISSION", "adm", CYAN), ("COMPRESSION", "comp", HOT), ("COMBUSTION", "power", FIRE), ("ÉCHAPPEMENT", "exh", SMOKE)]')

# mots qui surgissent
cut('_pop("rien", "hook"', "\ndef pops(ctx, t):", '''_pop("comment", "hook", "COMMENT ?", YEL, 200, y=700, dur=0.85)
_pop("vingt", "comp", "×20", HOT, 220, y=600)
_pop("cinq", "spark", "500 °C", HOT, 200, y=600, dur=1.3)
_ts = wt("seul", "power")
if _ts is not None: POPS.append((_ts, "TOUT SEUL", YEL, 170, max(0.35, min(0.95, BOOM_T - _ts - 0.03)), 600))
_pop("boum", "power", "BOUM !", FIRE, 230, dur=1.1, y=640)
_pop("froid", "crank", "MOTEUR FROID", CYAN, 120, y=600, dur=1.3)
_pop("pourquoi", "math", "POURQUOI ?", WHITE, 140, y=560, dur=1.1)
''')

# accroche : « 0 ÉTINCELLE… ET POURTANT »
rep('''        text_center(ctx, f"{n}", 0, 0, 300, YEL, a, stroke=14)
        ctx.restore()
        text_center(ctx, "EXPLOSIONS", 540, 680, 92, WHITE, a, stroke=10)
        text_center(ctx, "PAR SECONDE", 540, 780, 92, WHITE, a, stroke=10)''',
'''        text_center(ctx, "0", 0, 0, 300, YEL, a, stroke=14)
        ctx.restore()
        text_center(ctx, "ÉTINCELLE", 540, 680, 92, WHITE, a, stroke=10)
        _te = wt("explose", "hook")
        if _te is not None and t >= _te:
            ctx.save(); ctx.translate(540, 780); _u = ease_back((t - _te) / 0.25, 2.2); ctx.scale(_u, _u)
            text_center(ctx, "ET POURTANT…", 0, 0, 80, FIRE, a, stroke=10)
            ctx.restore()''')
rep('tr_ = wt("rien", "hook")', 'tr_ = wt("comment", "hook")')

# réponse finale : on retire les textes « vilebrequin » du 1er épisode
cut("    if t >= PARCE_T and t < FINAL_T + 0.2:", '    if t >= S("next"):', "")
rep('"ÉPISODE 2 : LE DIESEL"', '"ÉPISODE 3 : 130 OU 110 KM/H ?"')

# graphiques de réponse
BARS = '''
TXT2 = (0.70, 0.74, 0.80)
ANS_A = wt("écrasant", "math") or (M0 + 1.5)
ANS_B = wt("litre", "math") or (M0 + 4.0)
def bar_group(ctx, t, t0, y, title, rows, vmax):
    if t < t0: return
    a = clamp((t - t0) / 0.25)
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
    bar_group(ctx, t, ANS_A - 0.1, 660, "L'AIR EST ÉCRASÉ…", [("Essence", 10, "×10", CYAN), ("Diesel", 20, "×20", HOT)], 20)
    bar_group(ctx, t, ANS_B - 0.1, 930, "ÉNERGIE DANS 1 LITRE", [("Essence", 34.2, "34,2 MJ", CYAN), ("Gazole", 38.6, "38,6 MJ  +13 %", FIRE)], 40)
    if t >= S("next"):
        ctx.set_source_rgba(*BG0, 0.8 * smooth((t - S("next")) / 0.4)); ctx.paint()

def scene(ctx, t):'''
rep("\ndef scene(ctx, t):", BARS)

# transitions : coupe -> (balayage) -> graphiques
rep("WHIP0 = C0 - 0.15; WHIP1 = C0 + 0.30", "WHIP0 = M0 - 0.15; WHIP1 = M0 + 0.30")
rep("        draw_crank3d(ctx, t, theta, 540, 1250, 1.08)\n        GLOW.c.restore(); ctx.restore()\n    elif t < WHIP0:",
    "        draw_bars(ctx, t, bg=False)\n        GLOW.c.restore(); ctx.restore()\n    elif t < WHIP0:")
cut("    else:\n        # vilebrequin 3D, puis roue", "\ndef draw_section_cam", "    else:\n        draw_bars(ctx, t)\n")

open(p, 'w').write(s)
print("MISSING:", *miss, sep="\n  ")
