#!/usr/bin/env python3
"""Nombres français écrits en lettres ⇄ valeurs (chaîne FR, vidéos longues).

Le texte envoyé à la voix écrit les nombres en lettres (« quatre-vingt-dix ») ; les sources, le SRT et les contrôles
les veulent en valeur (90). Ce module sert à check_script.py --long, lint_sources.py, qa_voice.py --long et srt_long.py.

  python3 tools/nombres_fr.py "près de quatre mille intoxications, dont une centaine de morts"   # liste les nombres
  python3 tools/nombres_fr.py --chiffres "quatre-vingt-dix kilomètres à l'heure"                 # → 90 kilomètres…
  python3 tools/nombres_fr.py --lettres 1300                                                     # → mille trois cents

Règles : français de France (soixante-dix, quatre-vingt-dix ; pas septante ni nonante, mais on les lit quand même),
« un » et « une » seuls ne comptent pas comme nombres (articles), « virgule » lit les décimales, « pour cent » donne %.
Les fractions (« un quart », « trois quarts », « un tiers ») sont rendues en pourcentage (25 %, 75 %, 33 %).
Les ordres de grandeur (« une centaine », « des milliers », « une dizaine ») sont rendus avec approx=True.
"""
import re
import sys

UNITES = {"zéro": 0, "zero": 0, "un": 1, "une": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7,
          "huit": 8, "neuf": 9, "dix": 10, "onze": 11, "douze": 12, "treize": 13, "quatorze": 14, "quinze": 15,
          "seize": 16, "vingt": 20, "vingts": 20, "trente": 30, "quarante": 40, "cinquante": 50, "soixante": 60,
          "septante": 70, "huitante": 80, "octante": 80, "nonante": 90}
CENT = {"cent", "cents"}
MULT = {"mille": 1000, "million": 10**6, "millions": 10**6, "milliard": 10**9, "milliards": 10**9}
APPROX = {"dizaine": 10, "dizaines": 10, "douzaine": 12, "quinzaine": 15, "vingtaine": 20, "trentaine": 30,
          "quarantaine": 40, "cinquantaine": 50, "soixantaine": 60, "centaine": 100, "centaines": 100,
          "millier": 1000, "milliers": 1000}
FRACTIONS = {"quart": 25, "quarts": 25, "tiers": 100 / 3}
NUMWORDS = set(UNITES) | CENT | set(MULT) | {"et"}
WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ]+(?:-[A-Za-zÀ-ÖØ-öø-ÿ]+)*|\d+(?:[  .]\d{3})*(?:,\d+)?|%|[^\sA-Za-zÀ-ÖØ-öø-ÿ\d]")


def _value(tokens):
    """Valeur d'une suite de mots-nombres (« quatre », « vingt », « dix ») ; None si la suite est mal formée."""
    total, cur, seen = 0, 0, False
    i = 0
    while i < len(tokens):
        w = tokens[i]
        if w == "et":
            i += 1
            continue
        if w in UNITES:
            v = UNITES[w]
            if w in ("vingt", "vingts") and cur and cur % 100 == 4:   # quatre-vingt(s)
                cur = cur - 4 + 80
            else:
                cur += v
            seen = True
        elif w in CENT:
            cur = (cur or 1) * 100
            seen = True
        elif w in MULT:
            m = MULT[w]
            if m == 1000:
                total += max(cur, 1) * 1000
            else:
                total += max(cur, 1) * m
            cur = 0
            seen = True
        else:
            return None
        i += 1
    return total + cur if seen else None


def _split(word):
    return [p for p in word.lower().split("-") if p]


def trouver(texte):
    """Liste des nombres d'un texte : dicts {valeur, texte, debut, fin, approx, pourcent}.
    « un »/« une » isolés sont ignorés (articles) ; « un million » ou « vingt et un » comptent."""
    out = []
    toks = [(m.group(0), m.start(), m.end()) for m in WORD_RE.finditer(texte)]
    i = 0
    while i < len(toks):
        w, s, e = toks[i]
        lw = w.lower()
        # chiffres déjà écrits en chiffres
        if re.fullmatch(r"\d+(?:[  .]\d{3})*(?:,\d+)?", w):
            v = float(re.sub(r"[  .]", "", w).replace(",", "."))
            j = i + 1
            pc = j < len(toks) and toks[j][0] == "%"
            if pc:
                e = toks[j][2]; j += 1
            out.append({"valeur": int(v) if v.is_integer() else v, "texte": texte[s:e], "debut": s, "fin": e,
                        "approx": False, "pourcent": pc, "chiffres": True})
            i = j
            continue
        # ordres de grandeur : « une centaine », « des milliers », « plusieurs dizaines »
        if lw in APPROX:
            out.append({"valeur": APPROX[lw], "texte": w, "debut": s, "fin": e, "approx": True, "pourcent": False, "chiffres": False})
            i += 1
            continue
        parts = _split(w)
        if parts and all(p in NUMWORDS for p in parts) and lw != "et":
            j, seq, end = i, [], e
            while j < len(toks):
                pj = _split(toks[j][0])
                if pj and all(p in NUMWORDS for p in pj):
                    if pj == ["et"] and not (seq and j + 1 < len(toks) and _split(toks[j + 1][0]) and _split(toks[j + 1][0])[0] in ("un", "une", "onze")):
                        break
                    seq += pj; end = toks[j][2]; j += 1
                else:
                    break
            # fractions dites : « un quart » → 25 %, « trois quarts » → 75 %, « un tiers » → 33 % (2/11 : « plus des
            # trois quarts » comptait 3, un nombre faux qui ne pouvait jamais correspondre à la source « 75 % »)
            if j < len(toks) and toks[j][0].lower() in FRACTIONS:
                v = _value(seq)
                if v is not None:
                    fr = toks[j][0].lower()
                    out.append({"valeur": round(v * FRACTIONS[fr]), "texte": texte[s:toks[j][2]], "debut": s,
                                "fin": toks[j][2], "approx": False, "pourcent": True, "chiffres": False, "fraction": True})
                    i = j + 1
                    continue
            # « un » / « une » seuls = articles
            if seq in (["un"], ["une"]):
                i = j
                continue
            # « un » / « une » suivi d'autre chose qu'un multiplicateur : article (« une pièce », pas « un million »)
            if seq and seq[0] in ("un", "une") and len(seq) > 1 and seq[1] not in MULT and seq[1] not in CENT:
                seq = seq[1:]
                s = toks[i + 1][1] if i + 1 < len(toks) else s
            v = _value(seq)
            k = j
            dec = None
            if v is not None and k + 1 < len(toks) and toks[k][0].lower() == "virgule":
                pd = _split(toks[k + 1][0])
                if pd and all(p in NUMWORDS for p in pd):
                    dv = _value(pd)
                    if dv is not None:
                        dec = dv; end = toks[k + 1][2]; k += 2
            pc = False
            if v is not None and k + 1 < len(toks) and toks[k][0].lower() == "pour" and toks[k + 1][0].lower() == "cent":
                pc = True; end = toks[k + 1][2]; k += 2
            if v is not None:
                val = v if dec is None else float(f"{v}.{dec}")
                out.append({"valeur": val, "texte": texte[s:end], "debut": s, "fin": end, "approx": False,
                            "pourcent": pc, "chiffres": False})
                i = k
                continue
            i = j
            continue
        i += 1
    return out


def en_chiffres(texte):
    """Remplace chaque nombre en lettres par ses chiffres, à la française (« 4 000 », « 2,5 », « 30 % »)."""
    res, pos = [], 0
    for n in trouver(texte):
        if n["chiffres"] or n["approx"] or n.get("fraction"):   # « trois quarts » reste en lettres dans le SRT
            continue
        res.append(texte[pos:n["debut"]])
        res.append(format_fr(n["valeur"]) + (" %" if n["pourcent"] else ""))
        pos = n["fin"]
    res.append(texte[pos:])
    return "".join(res)


def format_fr(v):
    if isinstance(v, float) and not v.is_integer():
        a, b = f"{v}".split(".")
        return format_fr(int(a)) + "," + b
    s = str(int(v))
    if len(s) <= 4:   # « 1300 » se lit mieux que « 1 300 » sous 10 000 (usage typographique FR)
        return s
    return re.sub(r"\B(?=(\d{3})+(?!\d))", " ", s)


_U = "zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize".split()
_D = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}


def _lt100(n):
    if n < 17:
        return _U[n]
    if n < 20:
        return "dix-" + _U[n - 10]
    d, u = divmod(n, 10)
    if d == 7:
        return "soixante et onze" if u == 1 else "soixante-" + _lt100(10 + u)
    if d == 9:
        return "quatre-vingt-" + _lt100(10 + u)
    if d == 8:
        return "quatre-vingts" if u == 0 else "quatre-vingt-" + _U[u]
    return _D[d] + ("" if u == 0 else " et un" if u == 1 else "-" + _U[u])


def _lt1000(n):
    c, r = divmod(n, 100)
    if c == 0:
        return _lt100(r)
    head = "cent" if c == 1 else _U[c] + " cent" + ("s" if r == 0 else "")
    return head if r == 0 else head + " " + _lt100(r)


def en_lettres(n):
    """Entier → lettres, orthographe traditionnelle (celle que la voix lit le mieux) : 1300 → « mille trois cents »."""
    n = int(n)
    if n < 1000:
        return _lt1000(n)
    parts = []
    for val, nom in ((10**9, "milliard"), (10**6, "million")):
        q, n = divmod(n, val)
        if q:
            parts.append(f"{_lt1000(q)} {nom}{'s' if q > 1 else ''}")
    q, n = divmod(n, 1000)
    if q:
        parts.append("mille" if q == 1 else _lt1000(q).removesuffix("s") + " mille")
    if n:
        parts.append(_lt1000(n))
    return " ".join(parts)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "--chiffres":
        print(en_chiffres(" ".join(a[1:])))
    elif a[0] == "--lettres":
        print(en_lettres(int(a[1])))
    else:
        for n in trouver(" ".join(a)):
            print(f"{n['texte']!r:40} → {n['valeur']}{' %' if n['pourcent'] else ''}{' (ordre de grandeur)' if n['approx'] else ''}")
