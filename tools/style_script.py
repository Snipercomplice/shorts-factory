#!/usr/bin/env python3
"""Le script sonne-t-il parlé ou IA ? Mesures de style d'un script.json (règles 1 et 3 d'écriture de la recette, h 6/12/2026).

Usage :
  python3 tools/style_script.py episodes/<id>            # un script
  python3 tools/style_script.py episodes/<id> --strict    # code 1 si un tic ou une formule interdite est présent (avant la voix)
  python3 tools/style_script.py --essai                   # un script par formule interdite : chacune doit être vue

Mesures (repères tirés de 65 Reels d'autres comptes transcrits le 6/12, recherche/2026-12-06_recit_phrases_montage.md) :
  - phrases de 3 mots ou moins : au plus 10 % (eux 11-14 %, nous jusqu'à 30 %) ;
  - écart-type de la longueur des phrases : au moins 4 mots (eux 4,5-4,8, nous 3,0) ;
  - mots du script : contre le repère de editorial/en_vigueur.json → reperes.film (recette V2 : le seul endroit où ce
    nombre s'écrit ; l'ancien repère 120-180 mots pour 40-60 s est retiré) ; c'est le verrou qui bloque (R31) ;
  - part de phrases ouvertes par un lien de cause (so, but, because, now, then, and, when, until, if) : affichée, sans seuil ;
  - liste noire de tics (0 occurrence) : « right? », « anyone would », « here's the thing », « it's not X, it's Y »,
    fragments « Same X. », adjectifs en trois séparés par des virgules ;
  - formules interdites par R07 (0 occurrence) : appel générique à s'abonner, envoyer, commenter ou partager,
    « follow for more », « in conclusion », « thanks for watching ». La liste est celle de tools/verrou_regles.py
    (LISTE_NOIRE), lue ici pour être vue avant la voix ; « Save this » n'est permis que dans les deux dernières
    phrases, avec sa raison dans la même phrase (8 mots au moins).
Les deux premiers seuils sont des repères, pas des verrous : howitactually perce (×60) avec 24 % de fragments
(format duel en rafale), et nos câbles (23 857 vues) ratent les deux. Les tics et les formules interdites bloquent en --strict.
Ne mesure ni le sens ni la chaîne de causes : la relecture « donc / mais devant chaque phrase » reste à faire à la main.
"""
import json, os, re, statistics as st, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from verrou_regles import LISTE_NOIRE  # noqa: E402  (R07 : la liste s'écrit une seule fois, dans le verrou)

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


def interdits(texte):
    """Formules interdites par R07, telles que le verrou les cherchera à l'export."""
    P, out = phrases(texte), []
    for motif in LISTE_NOIRE:
        out += [f"« {m[0]} »" for m in re.finditer(motif, texte, re.I)]
    for i, p in enumerate(P):
        if re.search(r"\bsave this\b", p, re.I):
            if i < len(P) - 2:
                out.append("« save this » avant les deux dernières phrases")
            elif len(p.split()) < 8:
                out.append("« save this » sans sa raison dans la même phrase")
    return out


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
        "tics": tics, "interdits": interdits(texte),
        "courtes": [p for p in P if len(p.split()) <= 3],
    }


def repere_mots():
    return tuple(json.load(open(os.path.join(os.path.dirname(ICI), "editorial", "en_vigueur.json"), encoding="utf-8"))["reperes"]["film"]["mots"])


def essai():
    base = ("My car door bit me again this morning. I used to blame the seat covers, so I swapped them out. "
            "But the spark builds on me every time I slide out of the seat. ")
    cas = [("Follow for more.", True), ("In conclusion, hold the frame.", True), ("Thanks for watching.", True),
           ("Subscribe before the next one.", True), ("Send this to a friend who needs it.", True),
           ("Comment below if it bit you too.", True), ("Tag a friend with a shocking car.", True),
           ("Share this with your dad.", True), ("Link in bio for the full list.", True),
           ("Save this.", True), ("Save this for the first dry cold morning of the winter.", False),
           ("So now I hold the door frame while I step out.", False), ("Follow the cable down to the frame.", False)]
    rate = 0
    for fin, attendu in cas:
        vu = bool(interdits(base + fin))
        rate += vu != attendu
        print(f"  {'ok ' if vu == attendu else 'RATÉ'} « {fin} » : {'interdite' if attendu else 'permise'}, rendu {'interdite' if vu else 'permise'}")
    avant = bool(interdits("Save this for later, it matters a lot to me. " + base + "So I hold the frame."))
    rate += not avant
    print(f"  {'ok ' if avant else 'RATÉ'} « Save this » en première phrase : interdite, rendu {'interdite' if avant else 'permise'}")
    print(f"== essai de tools/style_script.py : {len(cas) + 1 - rate} sur {len(cas) + 1}")
    return 1 if rate else 0


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    if sys.argv[1] == "--essai":
        sys.exit(essai())
    s = json.load(open(f"{sys.argv[1].rstrip('/')}/script.json"))
    texte = " ".join(l["text"] if isinstance(l, dict) else str(l) for l in s.get("lines", []))
    m = mesurer(texte)
    rates = []
    print(f"{m['mots']} mots, {m['phrases']} phrases")
    ok = m["fragments"] <= 0.10; rates += [] if ok else ["fragments"]
    print(f"  phrases de 3 mots ou moins : {m['fragments']:.0%} (repère ≤ 10 %) {'ok' if ok else 'au-dessus : ' + ' | '.join(m['courtes'])}")
    ok = m["ecart"] >= 4; rates += [] if ok else ["ecart"]
    print(f"  écart-type des longueurs : {m['ecart']:.1f} mots (repère ≥ 4) {'ok' if ok else 'en dessous'}")
    m0, m1 = repere_mots()
    ok = m0 <= m["mots"] <= m1; rates += [] if ok else ["mots"]
    print(f"  longueur : {m['mots']} mots (repère {m0}-{m1}, editorial/en_vigueur.json → reperes.film ; le verrou bloque hors repère, R31) {'ok' if ok else 'hors repère'}")
    print(f"  phrases ouvertes par un lien (so, but, because, now…) : {m['liens']:.0%}")
    ok = not m["tics"]; rates += [] if ok else ["tics"]
    print(f"  tics : {', '.join(m['tics']) if m['tics'] else 'aucun'} {'ok' if ok else 'RATÉ'}")
    ok = not m["interdits"]; rates += [] if ok else ["interdits"]
    print(f"  formules interdites (R07) : {', '.join(m['interdits']) if m['interdits'] else 'aucune'} {'ok' if ok else 'RATÉ'}")
    if "--strict" in sys.argv and ("tics" in rates or "interdits" in rates):
        sys.exit(1)


if __name__ == "__main__":
    main()
