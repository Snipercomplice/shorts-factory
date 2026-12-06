#!/usr/bin/env python3
"""Le script sonne-t-il parlé ou IA ? Mesures de style d'un script.json (règles 1 et 3 d'écriture de la recette, h 6/12/2026).

Usage :
  python3 tools/style_script.py episodes/<id>            # un script
  python3 tools/style_script.py episodes/<id> --strict    # code de sortie 1 si un tic de la liste noire est présent (avant la voix)

Mesures (repères tirés de 65 Reels d'autres comptes transcrits le 6/12, recherche/2026-12-06_recit_phrases_montage.md) :
  - phrases de 3 mots ou moins : au plus 10 % (eux 11-14 %, nous jusqu'à 30 %) ;
  - écart-type de la longueur des phrases : au moins 4 mots (eux 4,5-4,8, nous 3,0) ;
  - mots du script : 120 à 180 pour 40-60 s (eux 100-270, nous 70-80) ; durée 40-60 s retirée des règles le 6/12
    (méta-audit : aucun de nos Reels au-delà de 45 s, 32-45 s : 1 percée sur 8), le nombre de mots est affiché seulement ;
  - part de phrases ouvertes par un lien de cause (so, but, because, now, then, and, when, until, if) : affichée, sans seuil ;
  - liste noire de tics (0 occurrence) : « right? », « anyone would », « here's the thing », « it's not X, it's Y »,
    fragments « Same X. », adjectifs en trois séparés par des virgules.
Les trois premiers seuils sont des repères, pas des verrous : howitactually perce (×60) avec 24 % de fragments
(format duel en rafale), et nos câbles (23 857 vues) ratent les trois. Seuls les tics bloquent en --strict.
Ne mesure ni le sens ni la chaîne de causes : la relecture « donc / mais devant chaque phrase » reste à faire à la main.
"""
import json, re, statistics as st, sys

LIENS = {"so", "but", "because", "now", "then", "and", "when", "until", "if", "once", "while", "even"}
NOIRE = [
    (r",\s*right\?", "« …, right? »"),
    (r"\banyone would\b", "« anyone would »"),
    (r"\bhere'?s the thing\b", "« here's the thing »"),
    (r"\b(it|that)'?s not [^.,;!?]{1,40}[,.;] (it|that)'?s\b", "« it's not X, it's Y »"),
    (r"(^|[.!?]\s+)same \w+\.", "fragment « Same X. »"),
    (r"\b(\w+er|\w+ier), (\w+er|\w+ier),? (and )?(\w+er|\w+ier)\b", "adjectifs en trois"),
]


def phrases(texte):
    t = texte.replace("…", ".").replace("...", ".")
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", t) if s.strip()]


def mesurer(texte):
    P = phrases(texte)
    L = [len(p.split()) for p in P]
    debuts = [re.sub(r"[^a-z']", "", p.split()[0].lower()) for p in P if p.split()]
    tics = [nom for motif, nom in NOIRE for _ in re.finditer(motif, texte, re.I)]
    return {
        "mots": sum(L), "phrases": len(P),
        "fragments": sum(1 for x in L if x <= 3) / max(1, len(P)),
        "ecart": st.pstdev(L) if L else 0.0,
        "liens": sum(1 for d in debuts if d in LIENS) / max(1, len(P)),
        "tics": tics,
        "courtes": [p for p in P if len(p.split()) <= 3],
    }


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    s = json.load(open(f"{sys.argv[1].rstrip('/')}/script.json"))
    texte = " ".join(l["text"] if isinstance(l, dict) else str(l) for l in s.get("lines", []))
    m = mesurer(texte)
    rates = []
    print(f"{m['mots']} mots, {m['phrases']} phrases")
    ok = m["fragments"] <= 0.10; rates += [] if ok else ["fragments"]
    print(f"  phrases de 3 mots ou moins : {m['fragments']:.0%} (repère ≤ 10 %) {'ok' if ok else 'au-dessus : ' + ' | '.join(m['courtes'])}")
    ok = m["ecart"] >= 4; rates += [] if ok else ["ecart"]
    print(f"  écart-type des longueurs : {m['ecart']:.1f} mots (repère ≥ 4) {'ok' if ok else 'en dessous'}")
    ok = 120 <= m["mots"] <= 180; rates += [] if ok else ["mots"]
    print(f"  longueur : {m['mots']} mots (repère 120-180, non prouvé chez nous) {'ok' if ok else 'hors repère'}")
    print(f"  phrases ouvertes par un lien (so, but, because, now…) : {m['liens']:.0%}")
    ok = not m["tics"]; rates += [] if ok else ["tics"]
    print(f"  tics : {', '.join(m['tics']) if m['tics'] else 'aucun'} {'ok' if ok else 'RATÉ'}")
    if "--strict" in sys.argv and "tics" in rates:
        sys.exit(1)


if __name__ == "__main__":
    main()
