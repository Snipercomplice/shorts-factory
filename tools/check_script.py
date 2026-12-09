#!/usr/bin/env python3
"""Contrôle d'un épisode avant de générer la voix (ou après, avec le vrai minutage).
Lit script.json, timeline.json, words.json et episode.json dans le dossier de l'épisode.
  python3 tools/check_script.py episodes/en_ep03_speed
  python3 tools/check_script.py --long episodes_fr/<id>     # vidéo longue FR : contrôles de tools/check_long.py

Ce qu'il vérifie :
  - durée totale (repère d'un Reel : editorial/en_vigueur.json → reperes.film.duree_s) et débit ;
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
Section « accroche » (2/11, brief §2 quater, tools/accroche.py) : 1re phrase sans you, sans perte ni croyance attaquée ni interdiction (ALERTE), sans manque visible ou moins de 3 accroches candidates (ATTENTION).
Section « clarté » (1/11, brief §2 ter) : plus de 3 nombres, 9 phrases ou plus, phrase de moins de 5 mots, ligne_cle absente ou non dite (ALERTE), 3 nombres, 8 phrases, image_choc absente (ATTENTION).
Section « envie » (31/10) : moule repris d'un des 5 épisodes précédents (ALERTE), ligne à répéter, personne, source, voix qui doute, clés emotion/moteur/objection (ATTENTION). Code de sortie 1 s'il y a au moins une ALERTE. Les avertissements (ATTENTION) ne bloquent pas."""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VENDOR = os.path.join(ROOT, "third_party", "instagram-agent-skill")
HOOK_MAX, SENT_MAX, STILL_MAX, FIRST_CHANGE = 3.0, 4.0, 3.0, 3.0  # image figée : 3 s depuis le 28/10 (chute de rétention entre 3 et 5 s)
# durée visée : le repère d'un Reel, seul endroit où elle s'écrit (ce script visait encore la durée d'avant le 17/11)
DUR = tuple(float(x) for x in json.load(open(os.path.join(ROOT, "editorial", "en_vigueur.json"), encoding="utf-8"))["reperes"]["film"]["duree_s"])
STOP = set("""a an the and or but of to in on at for with from by is are was were be it its it's this that
these those you your we our they their i my me so if then than as into out up down over about what why how
where when who which do does did not no yes more less most very just one le la les un une des et ou de du
au aux en dans sur pour par avec est sont ce cette ces tu ton ta tes vous votre nous il elle on qui que quoi
plus moins pourquoi comment quand très""".split())

if "--long" in sys.argv:   # vidéo longue de la chaîne FR (1/11) : contrôles propres dans check_long.py
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import check_long
    sys.exit(check_long.main(next((a for a in sys.argv[1:] if a != "--long"), ".")))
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

# ---- accroche : règle A du brief §2 quater (2/11, retour externe « les premières secondes doivent créer une
# curiosité presque irrésistible ») : you + perte (ou croyance attaquée, ou interdiction) + manque, vérifiés par tools/accroche.py
if lang == "en":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import accroche
    variante = script.get("accroche_variante")      # essai tiré au sort (tools/essai_accroche.py, 2/11) : S = scène sans perte
    try:                                             # journal de l'essai ≠ script : l'épisode sera exclu du bilan tant que ça diffère
        import essai_accroche
        eid = os.path.basename(os.path.abspath(ep).rstrip("/"))
        jv = next((r["variante"] for r in essai_accroche.journal() if r["episode"] == eid), None)
        if jv and jv != variante:
            say("ALERTE", f"essai accroche : variante tirée au sort {jv} (mesures/essai_accroche.csv) mais script.json porte "
                          f"{variante!r} : relancer `tools/essai_accroche.py attribuer` (recopie) ; sinon l'épisode est exclu du bilan")
    except Exception as e:                           # jamais bloquant par une erreur d'outil
        say("ATTENTION", f"essai accroche : journal illisible ({e})")
    for level, msg in accroche.verdict(hook_first):
        if variante == "S" and level == "ALERTE":
            level = "ATTENTION"; msg = "variante S de l'essai : " + msg
        say(level, f"{msg} : « {hook_first} »" if level else msg)
    if variante == "S" and not any(n == "ALERTE" for n, _ in accroche.verdict(hook_first)):
        say("ATTENTION", "variante S de l'essai mais la 1re phrase annonce une perte ou attaque une croyance : c'est une accroche A, "
                         "l'essai ne compare plus rien (réécrire en scène vécue, règle 1 du §2 bis)")
    if len(script.get("hooks") or []) < 3:
        say("ATTENTION", "accroche-A : moins de 3 accroches candidates dans script.json « hooks » (une par forme : perte chiffrée, "
                         "interdiction, croyance attaquée ; le juge texte choisit, règle A4)")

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
    WEAK_END = set("it them there you more much too around inside either thing things way".split())
    INVERT = re.compile(r"\b(the other way around|the opposite|vice versa|the former|the latter|respectively)\b"
                        r"|\b(is|are|was) what\b|\bit'?s (the )?[a-z/]+ that\b", re.I)
    issues = 0
    for i, s in enumerate(sents):
        t = toks(s)
        if INVERT.search(s):
            issues += 1; say("ALERTE", f"oral : inversion mentale ou phrase clivée, nommer la chose : « {s} »")
        if t and t[-1] in WEAK_END:
            issues += 1; say("ATTENTION", f"oral : finit sur « {t[-1]} », mettre le mot neuf à la fin : « {s} »")
        if len(t) > 16 or (len(t) < 3 and not s.endswith("?")):
            issues += 1; say("ATTENTION", f"oral : {len(t)} mots (6-16 visés, au plus deux lignes courtes de 3-7 mots) : « {s} »")
        if i:
            prev = toks(sents[i - 1])
            tri = {tuple(prev[k:k + 3]) for k in range(len(prev) - 2)} & {tuple(t[k:k + 3]) for k in range(len(t) - 2)}
            if tri:
                issues += 1; say("ATTENTION", f"oral : répète « {' '.join(next(iter(tri)))} » de la phrase d'avant : « {s} »")
    if not any(re.search(r"\bbut\b", s, re.I) for s in sents):
        issues += 1; say("ATTENTION", "oral : aucune bascule « but » (fil And-But-Therefore)")
    if not issues:
        say("", f"oral : {len(sents)} phrases, aucun défaut détecté (relire quand même : neuf à la fin, une image par mécanisme)")

# ---- envie d'écouter et de partager (brief §2 bis, 31/10 ; recherche/ecriture_envie_partager_2026-10-31.md)
if lang == "en":
    import glob as _glob
    allt = [l["text"] for l in lines]
    sents_all = [s.strip() for l in lines for s in re.findall(r"[^.?!]+[.?!]?", l["text"]) if s.strip()]
    toks = lambda s: re.findall(r"[a-z0-9/']+", s.lower())
    def heads(texts):
        ss = [s.strip() for t in texts for s in re.findall(r"[^.?!]+[.?!]?", t) if s.strip()]
        h = [tuple(toks(x)[:2]) for x in ss[:2]]
        last = tuple(toks(ss[-1])[:3]) if ss else ()
        return [x for x in h if len(x) == 2], last
    # moule : 2 premiers mots des phrases 1-2 et 3 premiers mots de la dernière, contre les 5 épisodes précédents (ordre des noms)
    me = os.path.basename(os.path.abspath(ep))
    others = sorted(d for d in _glob.glob(os.path.join(ROOT, "episodes", "en_ep*")) if os.path.basename(d) < me and os.path.exists(os.path.join(d, "script.json")))[-5:]
    my_h, my_last = heads(allt)
    seen_heads, last_forms = set(), []
    for d in others:
        try:
            oh, olast = heads([l["text"] for l in json.load(open(os.path.join(d, "script.json"), encoding="utf-8"))["lines"]])
        except Exception:
            continue
        for h in my_h:
            if h in oh and h not in seen_heads and (h[0] not in STOP | {"you", "your"} or " ".join(h) in ("you'd think", "most drivers", "picture the", "here's a")):
                seen_heads.add(h)
                say("ALERTE", f"envie : moule « {' '.join(h)}… » déjà dans {os.path.basename(d)} (règle 7 : changer les premiers mots)")
        last_forms.append((os.path.basename(d), olast))
    if last_forms and my_last and my_last == last_forms[-1][1]:
        say("ALERTE", f"envie : dernière phrase « {' '.join(my_last)}… » même forme que l'épisode précédent {last_forms[-1][0]} (règle 8 : alterner)")
    if not any(3 <= len(toks(x)) <= 7 for x in sents_all[1:-1]):
        say("ATTENTION", "envie : aucune ligne à répéter (3-7 mots) au milieu (règle 3)")
    PERSON = re.compile(r"\b(dad|mom|buddy|friend|brother|sister|boss|neighbor|cousin|the one who|whoever|someone who|anyone who|that guy|your uncle|your partner)\b", re.I)
    if not any(PERSON.search(x) for x in allt):
        say("ATTENTION", "envie : aucune personne dans le texte (règle 2 : dad, buddy, the one who…)")
    SOURCE = re.compile(r"\b(test|tests|tested|study|measured|engineers?|doctors?|surgeons?|mechanics? call|NHTSA|DOT|the standard|the manual|lab|data|crash tests?|call it|calls it)\b", re.I)
    if not any(SOURCE.search(x) for x in allt):
        say("ATTENTION", "envie : la source du chiffre n'est pas dite (règle 9 : « in NHTSA's tests », « surgeons call it »)")
    HEDGE = re.compile(r"\b(might|maybe|perhaps|some say|probably|could be|may be|kind of|sort of)\b", re.I)
    for x in sents_all:
        if HEDGE.search(x):
            say("ATTENTION", f"envie : voix qui doute (règle 11) : « {x} »")
    for k in ("emotion", "moteur", "objection"):
        if not script.get(k):
            say("ATTENTION", f"envie : script.json sans « {k} » (brief §2 bis)")

# ---- clarté (brief §2 ter, 1/11 ; recherche/clarte_impact_ep07-21_2026-11-01.md)
# Mesuré sur ép. 3-21 : les textes que h a trouvés confus (ép. 3 : 13 nombres, ép. 4 : 7, ép. 19 : 6, ép. 20 : 5) sont
# ceux qui disent plus de 3 nombres ; les mieux regardés (ép. 7 73 %, ép. 18 65 %, ép. 10 62 %) en disent 1 ou 2.
if lang == "en":
    allt = [l["text"] for l in lines]
    full_d = digits(" ".join(allt))
    nums = {n for n in re.findall(r"\d+(?:\.\d+)?", re.sub(r"(?<=\d),(?=\d{3})", "", full_d)) if n != "1"}
    nums |= {m.lower() for m in re.findall(r"\b(half|third|quarter|twice|double|triple)\b", full_d, re.I)}
    if len(nums) >= 4:
        say("ALERTE", f"clarté : {len(nums)} nombres différents dits ({', '.join(sorted(nums))}) ; un chiffre-clé, deux au plus (C1)")
    elif len(nums) == 3:
        say("ATTENTION", f"clarté : 3 nombres dits ({', '.join(sorted(nums))}) ; garder le chiffre-clé, traduire les autres en image (C1)")
    sents_c = [s.strip() for t in allt for s in re.findall(r"[^.?!]+[.?!]?", t) if s.strip()]
    if len(sents_c) >= 9:
        say("ALERTE", f"clarté : {len(sents_c)} phrases pour ~30 s ; 7 au plus, une idée par phrase (C2)")
    elif len(sents_c) == 8:
        say("ATTENTION", "clarté : 8 phrases ; 7 visées (C2)")
    for x in sents_c:
        if len(re.findall(r"[a-z0-9']+", x.lower())) < 5:
            say("ALERTE", f"clarté : phrase de moins de 5 mots, ça sonne écrit et ça perd l'oreille (h 23/10, C3) : « {x} »")
    cle = script.get("ligne_cle")
    if not cle:
        say("ALERTE", "clarté : script.json sans « ligne_cle » = LA phrase qu'on doit retenir, dite telle quelle dans la voix (C4)")
    elif cle.strip().lower() not in " ".join(allt).lower():
        say("ALERTE", f"clarté : ligne_cle « {cle} » n'est pas dite mot pour mot dans la voix (C4)")
    if not script.get("image_choc"):
        say("ATTENTION", "clarté : script.json sans « image_choc » = la conséquence visible pour le corps ou le portefeuille (C5)")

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
