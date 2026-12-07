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
    fragments « Same X. », adjectifs en trois séparés par des virgules, récapitulatif en trois temps à la fin
    (« Pipe first, then engine, then kids. » : tic d'IA d'après le skill anti-ai-writing, h 7/12 « ça fait IA donc le
    skill a raison » ; 6 ratées sur 27 contre 3 virales sur 29 chez les autres, editorial/voix_humaine.md) ;
  - ouverture morte en première phrase (« Let me explain », « Nobody talks about », « Wait till you see »… : viral-hooks), bloquante ;
  - signaux supplémentaires (content-skills, h 7/12 « il le fait peut-être mieux ») : « and then » (storytelling), mot d'IA ou mot
    savant (anti-ai-writing, dumbify), phrase de plus de 25 mots (dumbify) ;
  - signaux, sans blocage (h 7/12) : parallélisme négatif sous toutes ses formes (« aren't X, they're Y »,
    « isn't X. It's Y », « everyone does X… but ») : 12 virales sur 29 l'ont, il passe si Y est concret
    (un objet, un chiffre, un mécanisme) et sonne creux sinon ; on relit Y à la main.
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
    (r"\b(\w+)\. And \1\b", "répétition « X. And X. »"),
    (r"\b(let that sink in|read that again|this changes everything)\b", "appât (anti-ai-writing)"),
    (r"\b(\w+er|\w+ier), (\w+er|\w+ier),? (and )?(\w+er|\w+ier)\b", "adjectifs en trois"),
]


SIGNAUX = [
    (r"(^|[.!?]\s+)(and then|and)\b[^.!?]*\band then\b|\band then\b", "« and then » (storytelling : mettre but ou so, sinon le temps est mou)"),
    (r"\b(delve|realm|unlock|tapestry|leverage|synergy|seamless|robust|elevate|streamline|supercharge|game-changer|cutting-edge|revolutioni[sz]e|transformative|intricate|crucial|pivotal|testament|foster|empower|holistic|utili[sz]e|facilitate|demonstrate|approximately|sufficient|in order to|the fact that|let that sink in|this changes everything|at the end of the day)\b", "mot d'IA ou mot savant (anti-ai-writing, dumbify : prendre le mot qu'on dirait à un ami)"),
    (r"\b(isn't|aren't|wasn't|weren't|doesn't|don't|didn't|is not|are not|not)\b[^.!?]{1,60}[,.;]\s*(it's|it is|they're|that's|he's|she's|you're|it|they)\b", "parallélisme négatif (relire : Y est-il concret ?)"),
    (r"\b(everyone|everybody|most people|most drivers|you'd think|you think)\b[^.!?]{0,80}[.!?,]\s*(but|actually)\b", "« tout le monde pense X… mais »"),
]


OUVERTURES_MORTES = r"^(let me explain|let's talk about|let's dive|nobody talks about|what no one tells you|wait (till|until) you see|you won't believe|in today's|story time|pov:|imagine this)"


def recap_trois(P):
    """Phrases du dernier tiers faites d'au moins trois éléments courts (≤ 3 mots) séparés par des virgules."""
    trouve = []
    for p in P[int(len(P) * 0.6):]:
        corps = re.sub(r"(\d)\s*,\s*(\d)", r"\1\2", p.rstrip(".!?…"))
        if re.search(r"\b(but|because|so|and|until)$", corps, re.I):
            continue  # phrase coupée qui reboucle, pas un récapitulatif
        morceaux = [m.strip() for m in corps.split(",") if m.strip()]
        if len(morceaux) >= 3 and all(len(m.split()) <= 3 for m in morceaux):
            trouve.append(p)
    return trouve


def phrases(texte):
    t = texte.replace("…", ".").replace("...", ".")
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", t) if s.strip()]


def mesurer(texte):
    P = phrases(texte)
    L = [len(p.split()) for p in P]
    debuts = [re.sub(r"[^a-z']", "", p.split()[0].lower()) for p in P if p.split()]
    tics = [nom for motif, nom in NOIRE for _ in re.finditer(motif, texte, re.I)]
    signaux = [(nom, m.group(0)) for motif, nom in SIGNAUX for m in re.finditer(motif, texte, re.I)]
    if P and re.search(OUVERTURES_MORTES, P[0], re.I):
        tics.append(f"ouverture morte (viral-hooks) : « {P[0]} »")
    signaux += [("phrase de plus de 25 mots (dumbify : la couper)", p) for p in P if len(p.split()) > 25]
    tics += [f"récapitulatif en trois temps : « {p} »" for p in recap_trois(P)]
    return {
        "mots": sum(L), "phrases": len(P),
        "fragments": sum(1 for x in L if x <= 3) / max(1, len(P)),
        "ecart": st.pstdev(L) if L else 0.0,
        "liens": sum(1 for d in debuts if d in LIENS) / max(1, len(P)),
        "tics": tics, "signaux": signaux,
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
    for nom, extrait in m["signaux"]:
        print(f"  signal (relire) : {nom} : « {extrait} »")
    if "--strict" in sys.argv and "tics" in rates:
        sys.exit(1)


if __name__ == "__main__":
    main()
