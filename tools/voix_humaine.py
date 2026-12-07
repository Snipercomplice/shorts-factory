#!/usr/bin/env python3
"""Comptages du profil de voix humaine (editorial/voix_humaine.md, h 7/12/2026).

Usage :
  python3 tools/voix_humaine.py              # corpus des 65 Reels d'autres comptes contre nos scripts ep100-129
  python3 tools/voix_humaine.py episodes/<id> # en plus, les taux d'anti-voix d'un script

Ce qu'il compte :
  - par classe (V = virale, F = ratée du même compte), les Reels anglais qui finissent sur un récapitulatif en
    trois temps et ceux qui ont un parallélisme négatif (« isn't X, it's Y ») ;
  - pour 1 000 mots, les traits d'anti-voix : « I / my », « Same X. », « X. And X. », « …, right? », adverbes en -ly.
Corpus : recherche/2026-12-06_recit_phrases_montage/transcriptions/*.json (mots horodatés par Whisper).
"""
import glob, json, os, re, sys

sys.path.insert(0, os.path.dirname(__file__))
from style_script import phrases, recap_trois, SIGNAUX  # noqa: E402

NEG = next(m for m, nom in SIGNAUX if nom.startswith("parallélisme"))
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANTI = {
    "I / my": r"\bI\b|\bI'm\b|\bmy\b",
    "Same X.": r"\bsame \w+[.,]",
    "X. And X.": r"\b(\w+)\. And \1\b",
    "…, right?": r",? right\?",
    "adverbes -ly": r"\b\w{3,}ly\b",
}


def taux(textes):
    mots = sum(len(t.split()) for t in textes) or 1
    return {k: 1000 * sum(len(re.findall(p, t, re.I)) for t in textes) / mots for k, p in ANTI.items()}


def texte_script(dossier):
    s = json.load(open(os.path.join(dossier, "script.json")))
    return " ".join(l["text"] if isinstance(l, dict) else str(l) for l in s.get("lines", []))


def main():
    corpus = []
    for f in sorted(glob.glob(f"{RACINE}/recherche/2026-12-06_recit_phrases_montage/transcriptions/*.json")):
        d = json.load(open(f))
        if d.get("lang") == "en":
            corpus.append((d["classe"], " ".join(w[2] for w in d["words"])))
    for c in ("V", "F"):
        T = [t for k, t in corpus if k == c]
        rec = sum(1 for t in T if recap_trois(phrases(t)))
        neg = sum(1 for t in T if re.search(NEG, t, re.I))
        print(f"{c} : {len(T)} Reels, récapitulatif en trois temps {rec}, parallélisme négatif {neg}")
    nous = []
    for d in sorted(glob.glob(f"{RACINE}/episodes/en_ep1[0-2]*/")):
        try:
            nous.append(texte_script(d))
        except (OSError, KeyError, ValueError):
            pass
    a, b = taux([t for _, t in corpus]), taux(nous)
    cible = taux([texte_script(sys.argv[1])]) if len(sys.argv) > 1 else None
    print(f"\n{'trait':14s} {'eux':>6s} {'nous':>6s}" + (f" {'script':>7s}" if cible else "") + "   (pour 1 000 mots)")
    for k in ANTI:
        print(f"{k:14s} {a[k]:6.1f} {b[k]:6.1f}" + (f" {cible[k]:7.1f}" if cible else ""))
    print(f"\n({len(corpus)} Reels anglais d'autres comptes, {len(nous)} de nos scripts ep100-129)")


if __name__ == "__main__":
    main()
