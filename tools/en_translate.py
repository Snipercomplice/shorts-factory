"""Applique la version anglaise aux copies en1/ (moteur) et en2/ (diesel)."""
import re
miss = []
def apply(path, pairs):
    s = open(path).read()
    for o, n in pairs:
        if o not in s: miss.append(f"{path}: {o[:60]}"); continue
        s = s.replace(o, n)
    open(path, "w").write(s)

COMMON = [
    ('"TEMPS {num}"', '"STROKE {num}"'),
    ('"ADMISSION"', '"INTAKE"'), ('"COMBUSTION"', '"POWER"'), ('"ÉCHAPPEMENT"', '"EXHAUST"'),
    ('tag(ctx, "Soupape d\'admission"', 'tag(ctx, "Intake valve"'),
    ('tag(ctx, "Soupape d\'échappement"', 'tag(ctx, "Exhaust valve"'),
    ('"RÉPONSE À LA FIN", 0, 8, 44', '"ANSWER AT THE END", 0, 8, 40'),
    ('"ABONNE-TOI"', '"FOLLOW"'),
    ('startswith("BOUM")', 'startswith("BOOM")'),
    ('"BOUM !"', '"BOOM!"'),
    ('wt("boum", "power")', 'wt("boom", "power")'),
    ('wt("volant", "math")', 'wt("flywheel", "math")'),
    ('wt("parce", "math")', 'wt("because", "math")'),
    ('wt("réponse", "hook")', 'wt("answer", "hook")'),
    ('"POURQUOI ?"', '"WHY?"'),
]

# ---------- épisode 1 : moteur
apply("en1/engine.py", COMMON + [
    ('wt("étincelle", "spark")', 'wt("fires", "spark")'),
    ('wt("cent", "math", -1)', 'wt("hundred", "math", -1)'),
    ('"VILEBREQUIN"', '"CRANKSHAFT"'), ('"EN BAS"', '"BELOW"'),
    ('tag(ctx, "Air + essence"', 'tag(ctx, "Air + fuel"'),
    ('tag(ctx, "Bougie"', 'tag(ctx, "Spark plug"'),
    ('_pop("rien", "hook", "RIEN ?", YEL, 220', '_pop("nothing", "hook", "NOTHING?", YEL, 160'),
    ('_pop("dix", "comp"', '_pop("ten", "comp"'),
    ('_pop("seul", "power", "LE SEUL"', '_pop("only", "power", "THE ONLY"'),
    ('_pop("pourquoi", "math"', '_pop("why", "math"'),
    ('wt("rien", "hook")', 'wt("nothing", "hook")'),
    ('"EXPLOSIONS", 540, 680', '"EXPLOSIONS", 540, 680'),
    ('"PAR SECONDE"', '"PER SECOND"'),
    ('"CHACUN SON TOUR", 0, 0, 86', '"ONE AFTER ANOTHER", 0, 0, 74'),
    ('"+ VOLANT MOTEUR"', '"+ FLYWHEEL"'),
    ('"100 EXPLOSIONS / S"', '"100 EXPLOSIONS / SEC"'),
    ('"CONDUITE TOUTE DOUCE"', '"SMOOTH RIDE"'),
    ('"ÉPISODE 2 : LE DIESEL"', '"EPISODE 2: DIESEL"'),
])
apply("en1/sound_v3.py", [
    ('wt("boum", "power")', 'wt("boom", "power")'),
    ('wt("cent", "math", -1)', 'wt("hundred", "math", -1)'),
    ('for k in ("rien", "seul"):', 'for k in ("nothing", "only"):'),
])

# ---------- épisode 2 : diesel
apply("en2/engine.py", COMMON + [
    ('wt("pulvérise", "power")', 'wt("sprays", "power")'),
    ('wt("senflamme", "power")', 'wt("ignites", "power")'),
    ('wt("écrasant", "math")', 'wt("squeezing", "math")'),
    ('wt("litre", "math")', 'wt("liter", "math")'),
    ('wt("froid", "crank")', 'wt("cold", "crank")'),
    ('wt("seul", "power")', 'wt("all", "power")'),
    ('"TOUT SEUL"', '"ALL BY ITSELF"'),
    ('wt("comment", "hook")', 'wt("how", "hook")'),
    ('wt("explose", "hook")', 'wt("explodes", "hook")'),
    ('_pop("comment", "hook", "COMMENT ?"', '_pop("how", "hook", "HOW?"'),
    ('_pop("vingt", "comp"', '_pop("twenty", "comp"'),
    ('_pop("cinq", "spark"', '_pop("five", "spark"'),
    ('_pop("froid", "crank", "MOTEUR FROID"', '_pop("cold", "crank", "COLD ENGINE"'),
    ('_pop("pourquoi", "math"', '_pop("why", "math"'),
    ('"PRÉCHAUFFAGE"', '"GLOW PLUGS"'),
    ('tag(ctx, "Que de l\'air"', 'tag(ctx, "Just air"'),
    ('tag(ctx, "Injecteur"', 'tag(ctx, "Injector"'),
    ('tag(ctx, "Bougie de préchauffage"', 'tag(ctx, "Glow plug"'),
    ('"ÉTINCELLE"', '"SPARKS"'),
    ('"ET POURTANT…"', '"AND YET…"'),
    ('"MOINS DE GAZOLE"', '"LESS FUEL"'),
    ('"POUR LE MÊME TRAJET"', '"FOR THE SAME DISTANCE"'),
    ('"L\'AIR EST ÉCRASÉ…"', '"AIR SQUEEZED…"'),
    ('"ÉNERGIE DANS 1 LITRE"', '"ENERGY IN 1 LITER"'),
    ('"Essence"', '"Gasoline"'),
    ('"Gazole"', '"Diesel"'),
    ('"×10 à 12"', '"×10–12"'), ('"×16 à 20"', '"×16–20"'),
    ('"34,2 MJ"', '"34.2 MJ"'), ('"38,6 MJ  +13 %"', '"38.6 MJ  +13%"'),
    ('"ÉPISODE 3 : 130 OU 110 KM/H ?"', '"EPISODE 3: 80 OR 70 MPH?"'),
])
apply("en2/sound_v3.py", [
    ('wt("boum", "power")', 'wt("boom", "power")'),
    ('wt("pulvérise", "power")', 'wt("sprays", "power")'),
    ('wt("senflamme", "power")', 'wt("ignites", "power")'),
    ('wt("écrasant", "math")', 'wt("squeezing", "math")'),
    ('wt("litre", "math")', 'wt("liter", "math")'),
    ('(("comment", "hook"), ("vingt", "comp"), ("cinq", "spark"), ("seul", "power"), ("froid", "crank"))',
     '(("how", "hook"), ("twenty", "comp"), ("five", "spark"), ("all", "power"), ("cold", "crank"))'),
])

L1 = '''LINES = [
    ("hook",  "Your engine explodes. A hundred times a second. And you feel... nothing. Why? Answer at the end."),
    ("intro", "Let's go inside a cylinder."),
    ("adm",   "The piston goes down and sucks in air mixed with fuel. Like a syringe."),
    ("comp",  "Everything closes. It comes back up, and squeezes that mix about ten times."),
    ("spark", "And then... the spark plug fires."),
    ("power", "BOOM! The mix ignites and slams the piston down. That's the ONLY moment your engine makes power."),
    ("exh",   "It comes back up, and pushes the burnt gas out. Straight to your exhaust."),
    ("crank", "Underneath, the crankshaft turns this up-and-down into rotation. And that's what turns your wheels."),
    ("math",  "So why don't you feel anything? Because your four cylinders fire one after another, and a heavy flywheel smooths it all out. A hundred explosions a second, and a perfectly smooth ride."),
    ("next",  "Follow for more. Next time: diesel. It doesn't even need a spark."),
]
'''
L2 = '''LINES = [
    ("hook",  "A diesel engine has no spark. And yet, it explodes. How? And why does it burn less fuel? Answer at the end."),
    ("intro", "Let's go inside the cylinder."),
    ("adm",   "The piston goes down and sucks in air. Just air. No fuel."),
    ("comp",  "Everything closes. It comes back up, and squeezes that air up to twenty times."),
    ("spark", "Result: the air heats up to over five hundred degrees Celsius."),
    ("power", "Then the injector sprays in diesel, which ignites ALL BY ITSELF. BOOM! The piston gets slammed down."),
    ("exh",   "It comes back up, and pushes out the burnt gas."),
    ("crank", "And glow plugs? They just help it start when the engine is cold."),
    ("math",  "So why does a diesel burn less fuel? Because squeezing the air much harder pulls more energy out of every drop. And a liter of diesel holds over ten percent more energy than a liter of gasoline."),
    ("next",  "Follow for more. Next time: why your car burns way more fuel at eighty miles an hour than at seventy."),
]
'''
for d, L in (("en1", L1), ("en2", L2)):
    p = f"{d}/align_voice.py"; s = open(p).read()
    i0 = s.index("LINES = ["); i1 = s.index("]\n", i0) + 2
    s = s[:i0] + L + s[i1:]
    s = s.replace('language="fr"', 'language="en"')
    open(p, "w").write(s)

print("MISSING:", *miss, sep="\n  ")
leftover = re.findall(r'"[^"\n]*[ÀÂÉÈÊÎÔÛÇ][^"\n]*"', open("en1/engine.py").read() + open("en2/engine.py").read())
print("accents restants :", [x for x in leftover if len(x) < 40])
