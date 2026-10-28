#!/usr/bin/env python3
"""Contrôle d'un épisode avant de générer la voix (ou après, avec le vrai minutage).
Lit script.json, timeline.json, words.json et episode.json dans le dossier de l'épisode.
  python3 tools/check_script.py episodes/en_ep03_speed

Ce qu'il vérifie :
  - durée totale (30-45 s visés) et débit ;
  - accroche : temps jusqu'à la fin de sa première phrase (au plus 3 s) ;
  - accroches candidates (script.json "hooks", sinon la première phrase) notées par
    third_party/instagram-agent-skill/hookscore.py (anglais seulement) ;
  - boucle : la dernière phrase reprend-elle un mot fort de l'accroche (revisionnage) ;
  - phrases de plus de 4 s à l'oral (rythme) ;
  - image figée : plus de 3 s sans changement de plan ni nouvel élément, premier changement
    après 3 s, pas de relance (question, chiffre qui surgit) entre 40 et 60 % de la vidéo ;
  - écriture pour l'oreille (anglais) : fin de phrase sur un mot vide, 3 mots répétés d'une phrase
    à l'autre, inversion mentale ou phrase clivée (ALERTE), 6-16 mots, une bascule « but » ;
  - tics d'écriture IA sur le texte entier, via detect.py (anglais seulement).
Code de sortie 1 s'il y a au moins une ALERTE. Les avertissements (ATTENTION) ne bloquent pas."""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VENDOR = os.path.join(ROOT, "third_party", "instagram-agent-skill")
HOOK_MAX, SENT_MAX, STILL_MAX, FIRST_CHANGE, DUR = 3.0, 4.0, 3.0, 3.0, (30.0, 45.0)  # image figée : 3 s depuis le 28/10 (chute de rétention entre 3 et 5 s)
STOP = set("""a an the and or but of to in on at for with from by is are was were be it its it's this that
these those you your we our they their i my me so if then than as into out up down over about what why how
where when who which do does did not no yes more less most very just one le la les un une des et ou de du
au aux en dans sur pour par avec est sont ce cette ces tu ton ta tes vous votre nous il elle on qui que quoi
plus moins pourquoi comment quand très""".split())

ep = sys.argv[1] if len(sys.argv) > 1 else "."
load = lambda f: json.load(open(os.path.join(ep, f), encoding="utf-8")) if os.path.exists(os.path.join(ep, f)) else None
script, timeline, words, episode = load("script.json"), load("timeline.json"), load("words.json"), load("episode.json")
if not script:
    sys.exit(f"pas de script.json dans {ep}")
lang = script.get("lang", "en")
lines = script["lines"]
alerts = []

def say(level, msg):
    if level == "ALERTE":
        alerts.append(msg)
    print(f"  {level:<9} {msg}" if level else f"  {'':<9} {msg}")

def first_sentence(text):
    m = re.match(r"(.+?[.?!])(\s|$)", text)
    return (m.group(1) if m else text).strip()

UNITS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen "
         "fourteen fifteen sixteen seventeen eighteen nineteen".split())}
UNITS.update({w: 10 * i for i, w in enumerate("_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()) if w != "_"})
_TOK = r"(?:(?:hundred|thousand)(?: and(?= ))?|%s)" % "|".join(sorted(UNITS, key=len, reverse=True))
NUM_RE = re.compile(r"\b(?:a |one )?%s(?:[ -]%s)*\b" % (_TOK, _TOK), re.I)

def digits(text):
    """« a hundred and thirty » → « 130 » : les outils anglais ne reconnaissent que les chiffres."""
    def conv(m):
        total = cur = 0
        for w in re.findall(r"[a-z]+", m.group(0).lower()):
            if w in UNITS: cur += UNITS[w]
            elif w == "hundred": cur = max(cur, 1) * 100
            elif w == "thousand": total += max(cur, 1) * 1000; cur = 0
            elif w in ("a", "one") and cur == 0: cur = 0
        return str(total + cur)
    return NUM_RE.sub(conv, text)

def vendor(tool, *args, text):
    """Lance un script de third_party avec --json ; None si python ou le script manque."""
    try:
        r = subprocess.run([sys.executable, os.path.join(VENDOR, tool), *args, "-", "--json"],
                           input=digits(text), capture_output=True, text=True, timeout=30)
        return json.loads(r.stdout)
    except Exception as e:
        print(f"  {'':<9} ({tool} n'a pas tourné : {e})")
        return None

# ---- durée
print(f"\n{os.path.basename(os.path.abspath(ep))}  ({lang}{', minutage ESTIMÉ' if timeline and timeline.get('estimated') else ''})")
n_words = sum(len(l["text"].split()) for l in lines)
if timeline:
    total = timeline["total"]
    level = "" if DUR[0] <= total <= DUR[1] else "ATTENTION"
    say(level, f"durée {total:.1f} s pour {n_words} mots ({n_words / total:.2f} mots/s) ; visé {DUR[0]:.0f}-{DUR[1]:.0f} s")
else:
    say("ATTENTION", f"pas de timeline.json : lancer estimate_words.py d'abord ({n_words} mots)")

# ---- accroche : temps jusqu'à la fin de la première phrase
hook = lines[0]
hook_first = first_sentence(hook["text"])
if words:
    hw = [w for w in words if w["key"] == hook["key"]]
    n = len(hook_first.split())
    if hw and n <= len(hw):
        t = hw[n - 1]["end"] - hw[0]["start"]
        say("ALERTE" if t > HOOK_MAX else "", f"accroche : première phrase dite en {t:.1f} s (au plus {HOOK_MAX:.0f} s) : « {hook_first} »")

# ---- phrases trop longues à l'oral
if words:
    sent, long_ = [], []
    for w in words:
        sent.append(w)
        if re.search(r"[.?!]$", w["w"]) or w is words[-1] or words[words.index(w) + 1]["key"] != w["key"]:
            d = sent[-1]["end"] - sent[0]["start"]
            if d > SENT_MAX:
                long_.append((d, " ".join(x["w"] for x in sent)))
            sent = []
    for d, txt in long_:
        say("ATTENTION", f"rythme : phrase de {d:.1f} s (au plus {SENT_MAX:.0f} s) : « {txt} »")
    if not long_:
        say("", f"rythme : aucune phrase de plus de {SENT_MAX:.0f} s")

# ---- accroches candidates
cands = script.get("hooks") or [hook_first]
if lang == "en":
    res = vendor("hookscore.py", text="\n".join(cands))
    if res is not None:
        for r in sorted(res if isinstance(res, list) else [res], key=lambda r: -r["score"]):
            level = "ALERTE" if r["flags"] else ("ATTENTION" if r["score"] < 70 else "")
            say(level, f"accroche {r['score']:5.1f} {r['verdict']:<6} (point faible : {r['weakest']}) « {r['hook']} »")
            for f in r["flags"]:
                say("", f"  rédhibitoire : {f}")
        say("", "  (nombres convertis en chiffres pour la note : « a hundred and thirty » compte comme « 130 »)")
else:
    say("", "note des accroches : outil en anglais seulement, relire à la main avec le guide script-short")

# ---- boucle : la fin reprend un mot fort de l'accroche
key = lambda t: {w for w in re.findall(r"[a-zà-ÿ0-9]+", t.lower()) if w not in STOP and len(w) > 2}
common = key(hook["text"]) & key(lines[-1]["text"])
say("" if common else "ATTENTION",
    f"boucle : la fin reprend {', '.join(sorted(common))}" if common else "boucle : la dernière phrase ne reprend aucun mot de l'accroche")

# ---- image figée : écarts entre changements visibles
TIME_KEYS = re.compile(r"^(at|.*_at)$")
norm = lambda x: re.sub(r"[^a-zàâäéèêëîïôöùûüç0-9]", "", x.lower())

def absolute(ref):
    if ref.get("word") is not None:
        c = [w for w in words if (ref.get("line") is None or w["key"] == ref["line"]) and norm(w["w"]).startswith(norm(ref["word"]))]
        w = c[ref.get("nth", 0)]
        t = w["end"] if ref.get("end") else w["start"]
    else:
        l = next(l for l in timeline["lines"] if l["key"] == ref["line"])
        t = l["end"] if ref.get("end") else l["start"]
    return t + ref.get("offset", 0)

def times(v, base, key=""):
    if isinstance(v, list):
        for x in v:
            yield from times(x, base, key)
    elif isinstance(v, dict):
        if TIME_KEYS.match(key):
            yield absolute(v)
        else:
            for k, x in v.items():
                yield from times(x, base, k)
    elif isinstance(v, (int, float)) and TIME_KEYS.match(key):
        yield base + v

if episode and timeline and words:
    try:
        total = episode.get("total", timeline["total"])
        events = []
        for i, s in enumerate(episode["shots"]):
            start = 0.0 if i == 0 else (s["from"] if isinstance(s["from"], (int, float)) else absolute(s["from"]))
            events.append((start, f"plan {s['id']}"))
            for e in s.get("elements", []):
                events += [(t, f"{e['type']} ({s['id']})") for t in times(e, start)]
                if "at" not in e:
                    events.append((start, f"{e['type']} ({s['id']})"))
        events = sorted({(round(t, 2), what) for t, what in events if 0 <= t <= total})
        stamps = [0.0] + [t for t, _ in events] + [total]
        gaps = sorted(((b - a, a) for a, b in zip(stamps, stamps[1:])), reverse=True)
        worst = [g for g in gaps if g[0] > STILL_MAX]
        for g, a in worst:
            say("ATTENTION", f"image : {g:.1f} s sans changement à partir de {a:.1f} s (au plus {STILL_MAX:.0f} s)")
        if not worst:
            say("", f"image : au plus {gaps[0][0]:.1f} s sans changement")
        first = min((t for t, _ in events if t > 0.05), default=total)
        say("ATTENTION" if first > FIRST_CHANGE else "", f"image : premier changement à {first:.1f} s (au plus {FIRST_CHANGE:.0f} s)")
        lo, hi = 0.4 * total, 0.6 * total
        kicks = [w["w"] for w in words if lo <= w["start"] <= hi and w["w"].endswith("?")]
        kicks += [what for t, what in events if lo <= t <= hi and what.split()[0] in ("pop", "counter", "bars", "plan")]
        kicks = list(dict.fromkeys(kicks))
        say("" if kicks else "ATTENTION", f"relance entre {lo:.0f} et {hi:.0f} s : " + (", ".join(kicks[:4]) if kicks else "aucune (question, chiffre ou retournement)"))
    except (StopIteration, IndexError, KeyError) as e:
        say("ATTENTION", f"image : episode.json illisible pour ce contrôle ({e!r}) ; build.mjs dira lequel")

# ---- écriture pour l'oreille (script-short §4 bis, recherche/ecriture_orale_2026-10-28.md)
if lang == "en":
    sents = [s.strip() for l in lines[:-1] for s in re.findall(r"[^.?!]+[.?!]?", l["text"]) if s.strip()]
    toks = lambda s: re.findall(r"[a-z0-9/']+", s.lower())
    WEAK_END = set("it them there you more much too around inside either thing things way one".split())
    INVERT = re.compile(r"\b(the other way around|the opposite|vice versa|the former|the latter|respectively)\b"
                        r"|\b(is|are|was) what\b|\bit'?s (the )?[a-z/]+ that\b", re.I)
    issues = 0
    for i, s in enumerate(sents):
        t = toks(s)
        if INVERT.search(s):
            issues += 1; say("ALERTE", f"oral : inversion mentale ou phrase clivée, nommer la chose : « {s} »")
        if t and t[-1] in WEAK_END:
            issues += 1; say("ATTENTION", f"oral : finit sur « {t[-1]} », mettre le mot neuf à la fin : « {s} »")
        if len(t) > 16 or (len(t) < 6 and not s.endswith("?")):
            issues += 1; say("ATTENTION", f"oral : {len(t)} mots (6-16 visés) : « {s} »")
        if i:
            prev = toks(sents[i - 1])
            tri = {tuple(prev[k:k + 3]) for k in range(len(prev) - 2)} & {tuple(t[k:k + 3]) for k in range(len(t) - 2)}
            if tri:
                issues += 1; say("ATTENTION", f"oral : répète « {' '.join(next(iter(tri)))} » de la phrase d'avant : « {s} »")
    if not any(re.search(r"\bbut\b", s, re.I) for s in sents):
        issues += 1; say("ATTENTION", "oral : aucune bascule « but » (fil And-But-Therefore)")
    if not issues:
        say("", f"oral : {len(sents)} phrases, aucun défaut détecté (relire quand même : neuf à la fin, une image par mécanisme)")

# ---- tics d'écriture IA
if lang == "en":
    full = "\n".join(l["text"] for l in lines)
    res = vendor("detect.py", text=full)
    if res is not None:
        say("" if res["verdict"] == "PASS" else "ATTENTION", f"écriture : score humain {res['human_score']} {res['verdict']}")
        for k, c in res["checks"].items():
            if c["score"] < 55:
                say("", f"  {k} {c['score']} : {c['detail']}")

print(f"\n{len(alerts)} alerte(s)." if alerts else "\nAucune alerte.")
sys.exit(1 if alerts else 0)
