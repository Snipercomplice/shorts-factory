#!/usr/bin/env python3
"""Sous-titres SRT d'une vidéo longue (chaîne FR), aux normes françaises (ATAA 2022), envoyés à YouTube à côté de la
vidéo, jamais incrustés (checkpoints 4.2, 4.3, 4.4).
  python3 tools/srt_long.py episodes_fr/<id>                 # écrit sous_titres.srt puis le contrôle (code 1 si ALERTE)
  python3 tools/srt_long.py --lint fichier.srt [episodes_fr/<id>]   # contrôle seul (avec l'épisode : texte identique)

Source : `words.json` (calage mot à mot de la voix, align_voice.py) et le texte validé de `script.json` : le SRT dit
exactement le texte validé (jamais la transcription Whisper), les nombres en chiffres (« 4 000 », « 90 km/h » reste
tel quel s'il est écrit ainsi), la voix les dit en lettres.
Règles (ATAA, normes du sous-titrage FR 2022.4, adaptées à l'écran d'ordinateur et de téléphone) :
  ≤ 40 caractères par ligne, 2 lignes au plus ; 15 caractères par seconde visés, 17 au plus (ALERTE au-delà :
  plafond adulte du guide Netflix pour le français ; 15 strict est impossible en verbatim à 2,6 mots/s, la voix
  elle-même parle à ~15 c/s) ; durée 1 s à 5 s (un sous-titre trop court est fusionné avec son voisin) ; ≥ 4 images
  (0,133 s à 30 i/s) entre deux sous-titres ; un sous-titre ne coupe pas une phrase en son milieu sans raison
  (on coupe d'abord à la ponctuation) ; jamais un article, une préposition ou une conjonction en fin de ligne ou de
  sous-titre (« le », « de », « à », « et »…) ; un nombre n'est jamais coupé.
Le contrôle ALERTE sur chaque règle et sur toute différence de texte (hors ponctuation, casse et espaces)."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import long_lib as L
import nombres_fr as N

LINE, LINES, CPS, CPS_MAX, DMIN, DMAX, GAP = 40, 2, 15.0, 17.0, 1.0, 5.0, 4 / 30
FAIBLES = set("""le la les l' un une des de du d' à au aux et ou ni en dans sur sous pour par avec sans chez vers que qu'
qui ne n' se s' ce c' ces cet cette son sa ses ton ta tes mon ma mes leur leurs notre votre nos vos y si car mais donc
or comme quand lorsque puisque plus très tout toute tous toutes on il elle ils elles tu te t' je j' me m' nous vous""".split())


def faible(tok):
    t = tok.lower().strip(".,;:!?«»\"()")
    return t in FAIBLES or t.endswith("'") or t.endswith("’")


def ts(t):
    t = max(0.0, t)
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def parse_ts(s):
    h, m, rest = s.split(":")
    sec, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000


def affiche(tokens):
    return N.en_chiffres(" ".join(tokens))


def split_lines(text):
    """Une ou deux lignes ≤ LINE, coupure la plus centrée qui ne laisse pas un mot faible en fin de ligne."""
    if len(text) <= LINE:
        return [text]
    w = text.split()
    best = None
    for i in range(1, len(w)):
        a, b = " ".join(w[:i]), " ".join(w[i:])
        if len(a) > LINE or len(b) > LINE or faible(w[i - 1]):
            continue
        score = abs(len(a) - len(b)) - (8 if re.search(r"[,;:]$", w[i - 1]) else 0)
        if best is None or score < best[0]:
            best = (score, [a, b])
    return best[1] if best else None


def cues_for(words, phrase_keys):
    """Découpe phrase par phrase ; dans une phrase, ajoute des mots tant que le sous-titre tient (2 × 40 caractères,
    5 s, mots insécables des nombres), puis coupe au meilleur endroit (ponctuation, jamais après un mot faible)."""
    cues = []
    for key in phrase_keys:
        ws = [w for w in words if w["key"] == key]
        if not ws:
            continue
        text = " ".join(w["w"] for w in ws)
        # mots insécables : ceux d'un même nombre
        spans, pos = [], 0
        starts = []
        for w in ws:
            starts.append(pos)
            pos += len(w["w"]) + 1
        nb = [(n["debut"], n["fin"]) for n in N.trouver(text) if not n["chiffres"]]
        glue = [any(a <= starts[i] < b and a <= starts[i + 1] < b for a, b in nb)
                or bool(re.fullmatch(r"[?!:;»…]+", ws[i + 1]["w"])) or ws[i]["w"] in ("«", "—", "-")
                for i in range(len(ws) - 1)] + [False]
        # découpage optimal de la phrase (programmation dynamique) : sous-titres qui tiennent (2 × 40 caractères,
        # 5 s), de longueurs proches, coupés de préférence à la ponctuation, jamais après un mot faible ni dans un nombre
        n = len(ws)
        total_chars = len(affiche([w["w"] for w in ws]))
        parts = max(1, -(-total_chars // (LINE * LINES - 6)))
        target = total_chars / parts
        ok_end = [k == n - 1 or (not glue[k] and not faible(ws[k]["w"])) for k in range(n)]
        INF = float("inf")
        best = [INF] * (n + 1)
        prev = [None] * (n + 1)
        best[0] = 0.0
        for j in range(1, n + 1):
            if not ok_end[j - 1]:
                continue
            for i in range(j - 1, -1, -1):
                if best[i] == INF:
                    continue
                txt = affiche([w["w"] for w in ws[i:j]])
                if len(txt) > LINE * LINES:
                    break
                dur = ws[j - 1]["end"] - ws[i]["start"]
                if dur > DMAX or (len(txt) > LINE and split_lines(txt) is None):
                    continue
                cost = ((len(txt) - target) / 10) ** 2
                if j < n and not re.search(r"[.!?…]$", ws[j - 1]["w"]):
                    cost += 1.0 if re.search(r"[,;:]$", ws[j - 1]["w"]) else 3.0
                if dur < 1.2:
                    cost += 20
                cps = len(txt) / max(0.3, dur + GAP)
                if cps > CPS:
                    cost += (2 * (cps - CPS)) ** 2
                if best[i] + cost < best[j]:
                    best[j], prev[j] = best[i] + cost, i
        if best[n] == INF:   # rien de propre : coupe au mot près
            cuts, i = [], 0
            while i < n:
                j = i + 1
                while j < n and len(affiche([w["w"] for w in ws[i:j + 1]])) <= LINE * LINES:
                    j += 1
                cuts.append((i, j))
                i = j
        else:
            cuts, j = [], n
            while j > 0:
                cuts.append((prev[j], j))
                j = prev[j]
            cuts.reverse()
        for i, j in cuts:
            cues.append({"start": ws[i]["start"], "end": ws[j - 1]["end"], "text": affiche([w["w"] for w in ws[i:j]]), "key": key})
    # sous-titre de moins de 1 s : fusionné avec le suivant (ou le précédent) si l'ensemble tient
    k = 0
    while k < len(cues):
        c = cues[k]
        if c["end"] - c["start"] < DMIN:
            for j in (k + 1, k - 1):
                if 0 <= j < len(cues):
                    a, b = (c, cues[j]) if j > k else (cues[j], c)
                    txt = a["text"] + " " + b["text"]
                    if len(txt) <= LINE * LINES and split_lines(txt) and b["end"] - a["start"] <= DMAX:
                        cues[min(j, k)] = {"start": a["start"], "end": b["end"], "text": txt, "key": a["key"]}
                        del cues[max(j, k)]
                        k = min(j, k) - 1
                        break
        k += 1
    # durées : au moins le temps de lecture à 15 c/s et 1 s, au plus 5 s, 4 images avant le suivant ; un sous-titre
    # encore trop dense peut apparaître jusqu'à 0,25 s avant la parole, si le précédent a fini (usage courant)
    for k, c in enumerate(cues):
        nxt = cues[k + 1]["start"] - GAP if k + 1 < len(cues) else c["end"] + 2.0
        need = max(DMIN, len(c["text"]) / CPS)
        c["end"] = min(max(c["end"], c["start"] + need), nxt, c["start"] + DMAX)
    for k, c in enumerate(cues):
        if len(c["text"]) / (c["end"] - c["start"]) > CPS:
            prev_end = cues[k - 1]["end"] + GAP if k else 0.0
            c["start"] = max(prev_end, c["start"] - 0.25, c["end"] - DMAX)
    return cues


def write(cues, path):
    with open(path, "w", encoding="utf-8") as f:
        for k, c in enumerate(cues, 1):
            lines = split_lines(c["text"]) or [c["text"]]
            f.write(f"{k}\n{ts(c['start'])} --> {ts(c['end'])}\n" + "\n".join(lines) + "\n\n")


def read(path):
    out = []
    for block in re.split(r"\n\s*\n", open(path, encoding="utf-8").read().strip()):
        ln = block.strip().splitlines()
        if len(ln) < 3:
            continue
        a, b = [parse_ts(x.strip()) for x in ln[1].split("-->")]
        out.append({"start": a, "end": b, "lines": ln[2:]})
    return out


def comparable(text):
    t = text.lower().replace(" ", "").replace("\xa0", "")
    t = re.sub(r"(\d) (\d{3})\b", r"\1\2", t)
    return re.sub(r"[^\w%]+", "", t)


def lint(path, ep_dir=None):
    cues = read(path)
    alerts, warns = [], []

    def say(msg):
        alerts.append(msg)
        print("  ALERTE    " + msg)

    for k, c in enumerate(cues, 1):
        d = c["end"] - c["start"]
        chars = sum(len(x) for x in c["lines"])
        if len(c["lines"]) > LINES:
            say(f"n° {k} : {len(c['lines'])} lignes (au plus {LINES})")
        for x in c["lines"]:
            if len(x) > LINE:
                say(f"n° {k} : ligne de {len(x)} caractères (au plus {LINE}) : « {x} »")
            if faible(x.split()[-1]) and not re.search(r"[.!?…]$", x):
                say(f"n° {k} : ligne qui finit sur « {x.split()[-1]} » (mot faible)")
        if d < DMIN - 0.01 or d > DMAX + 0.01:
            say(f"n° {k} : {d:.2f} s (entre {DMIN} et {DMAX} s)")
        if d > 0 and chars / d > CPS_MAX + 0.05:
            say(f"n° {k} : {chars / d:.1f} caractères/s (au plus {CPS_MAX:.0f})")
        elif d > 0 and chars / d > CPS + 0.05:
            warns.append(k)
        if k < len(cues) and cues[k]["start"] - c["end"] < GAP - 0.002:
            say(f"n° {k} : {1000 * (cues[k]['start'] - c['end']):.0f} ms avant le suivant (au moins 4 images, {1000 * GAP:.0f} ms)")
    if ep_dir:
        s = L.load(ep_dir)
        want = comparable(N.en_chiffres(" ".join(p["dit"] for p in L.phrases(s))))
        got = comparable(" ".join(" ".join(c["lines"]) for c in cues))
        if want != got:
            import difflib
            sm = difflib.SequenceMatcher(a=want, b=got, autojunk=False)
            diffs = [f"« {want[i1:i2]} » → « {got[j1:j2]} »" for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal"][:5]
            say("le SRT ne dit pas exactement le texte validé : " + " ; ".join(diffs))
    if warns:
        print(f"  ATTENTION {len(warns)} sous-titre(s) entre {CPS:.0f} et {CPS_MAX:.0f} caractères/s (lisibles, mais denses)")
    tot = sum(sum(len(x) for x in c["lines"]) for c in cues) / max(1e-6, sum(c["end"] - c["start"] for c in cues))
    print(f"{path} : {len(cues)} sous-titres, {tot:.1f} caractères/s en moyenne, {len(alerts)} ALERTE")
    return 1 if alerts else 0


def main(argv):
    if "--lint" in argv:
        a = [x for x in argv if x != "--lint"]
        return lint(a[0], a[1] if len(a) > 1 else None)
    ep_dir = argv[0]
    s = L.load(ep_dir)
    words = json.load(open(os.path.join(ep_dir, "words.json"), encoding="utf-8"))
    tl = json.load(open(os.path.join(ep_dir, "timeline.json"), encoding="utf-8"))
    if tl.get("estimated"):
        print("ATTENTION : minutage ESTIMÉ (pas de voix calée) : SRT provisoire, à refaire après align_voice.py")
    cues = cues_for(words, [p["key"] for p in L.phrases(s)])
    out = os.path.join(ep_dir, "sous_titres.srt")
    write(cues, out)
    return lint(out, ep_dir)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
