import sys
p = '/home/claude/v5/engine_diesel.py'; s = open(p).read()
miss = []
def rep(o, n):
    global s
    if o not in s: miss.append(o[:80]); return
    s = s.replace(o, n, 1)
def cut(a, b, new, b_inclusive_line=False):
    global s
    if a not in s: miss.append("CUT " + a[:60]); return
    i0 = s.index(a)
    if b not in s[i0:]: miss.append("CUTEND " + b[:60]); return
    i1 = s.index(b, i0)
    s = s[:i0] + new + s[i1:]

# repères diesel
rep('SPARK_T = wt("étincelle", "spark") or (S("spark") + 0.6 * D("spark"))',
'''SPARK_T = -100.0                                   # pas d'étincelle dans un diesel
INJ_T = wt("pulvérise", "power") or (S("power") + 0.3)
IGN_T = wt("enflamme", "power") or (INJ_T + 0.8)
HOT = hexc("#ff4a2a")''')
rep('FINAL_T = wt("cent", "math", -1) or (M0 + 0.7 * D("math"))', 'FINAL_T = E("math") + 5.0')
rep("    if t < M0: return ct(t)", "    if t < M0: return 720.0")

# gaz : air seul qui chauffe
rep('''    elif ph == 1: col, dens, al = CYAN, 1.0, 0.30 + 0.35 * u
    elif ph == 2:''', '''    elif ph == 1: col, dens, al = mix3(CYAN, HOT, smooth(u)), 1.0, 0.30 + 0.35 * u
    elif ph == 2 and t < IGN_T:
        col, dens, al = HOT, 1.0, 0.62 + 0.08 * math.sin(t * 9)
    elif ph == 2:''')
rep("if 360 <= m < 470 and t > BOOM_T: fire_k", "if 360 <= m < 470 and t > IGN_T: fire_k")

exec(open('/home/claude/v5/patch_diesel2.py').read())
