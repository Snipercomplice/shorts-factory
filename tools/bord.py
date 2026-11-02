#!/usr/bin/env python3
"""Dossier de bord d'un épisode : chaque juge y écrit son verdict, du sujet aux stats (h 1/11 : « chaque maille du
workflow supervisée par un agent […] et tous communiquent ensemble pour une harmonie »).

  python3 tools/bord.py episodes/<id>               # affiche le dossier (une ligne par verdict, le dernier par étape)
  python3 tools/bord.py episodes/<id> --complet     # code 0 si toutes les étapes avant publication ont un verdict ok
  python3 tools/bord.py episodes/<id> --renvois     # défauts ouverts, rangés par étape qui les a CAUSÉS

Fichier : episodes/<id>/bord.jsonl (une ligne JSON par passage de juge, jamais réécrite). Règles communes à tous les juges :
  1. chaque juge LIT les verdicts des étapes d'avant (contexte(), injecté dans sa consigne) : le juge voix connaît la
     ligne à retenir et ce que le juge texte a retenu après une écoute ; le juge vidéo connaît les réserves sur la voix ;
  2. un défaut est RENVOYÉ à l'étape qui l'a causé (champ `renvoi`), pas à celle qui le voit : une phrase confuse vue
     sur la vidéo repart au texte, un plan illisible au découpage, un décor absent à la scène ;
  3. chaque verdict liste ce qu'il n'a PAS examiné (`non_examine`) et l'écart à la meilleure pratique connue
     (`ecart_reference`) : « c'est bon » ne veut rien dire sans ces deux champs (h 1/11 : « si une technique 10x mieux
     existe et qu'il ne l'a pas vue, c'est biaisé ») ;
  4. tous lisent la même vue d'ensemble (ce qui marche / ne marche pas, mesuré) : vue_ensemble().
Coût Claude : 0 (fichier lu par les juges Gemini ; la session lit seulement --renvois, ~200 tokens)."""
import glob, json, os, re, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ETAPES = ["sujet", "texte", "voix", "planche", "aveugle", "video", "publication", "stats"]
OPTIONNELLES = {"aveugle"}      # juge visuel sans script (2/11) : son absence ne rend pas le dossier incomplet (retour arrière)
AVANT_PUBLICATION = [e for e in ETAPES[:-1] if e not in OPTIONNELLES]
SANS_DEFAUTS = ("planche", "aveugle", "video", "publication")   # ces juges voient les notes d'avant, pas les défauts (pas de recopie, 1/11 soir)
# cible déclarée par un juge → étape qui a causé le défaut (là où on le corrige)
RENVOI = {"texte": "texte", "sujet": "sujet", "voix": "voix", "decoupage": "decoupage", "scene": "scene",
          "son": "son", "publication": "publication", "planche": "decoupage", "video": "decoupage"}
VUE = os.environ.get("VUE_ENSEMBLE", "/mnt/project-files/strategie/vue_ensemble_2026-11-01.md")


def chemin(ep):
    return os.path.join(ep, "bord.jsonl")


def lire(ep):
    p = chemin(ep)
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()] if os.path.exists(p) else []


def derniers(ep):
    """Dernier verdict de chaque étape, dans l'ordre de la chaîne."""
    d = {}
    for v in lire(ep):
        d[v["etape"]] = v
    return {e: d[e] for e in ETAPES if e in d}


def ecrire(ep, etape, v, juge):
    """Ajoute le verdict `v` (format des juges : ok, note_sur_10, p0, p1, retenu…) au dossier de bord."""
    defauts = []
    for niv in ("p0", "p1"):
        for x in v.get(niv, []) or []:
            cible = (x.get("cible") or etape).lower()
            defauts.append({"niveau": niv, "plan": x.get("plan"), "probleme": x.get("probleme"),
                            "correction": x.get("correction"), "vu_par": etape, "renvoi": RENVOI.get(cible, cible)})
    ligne = {"date": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "etape": etape, "juge": juge,
             "ok": bool(v.get("ok")), "note": v.get("note_sur_10"), "retenu": v.get("retenu"),
             "defauts": defauts, "non_examine": v.get("non_examine", []),
             "ecart_reference": v.get("ecart_reference", ""), "resume": v.get("resume", "")}
    for k in ("grille", "mesures", "choix", "prevision", "drole"):
        if k in v:
            ligne[k] = v[k]
    with open(chemin(ep), "a", encoding="utf-8") as f:
        f.write(json.dumps(ligne, ensure_ascii=False) + "\n")
    return ligne


def contexte(ep, avant=None):
    """Texte (anglais, pour les consignes Gemini) des verdicts des étapes précédentes. avant = étape du juge courant."""
    d = derniers(ep)
    if avant in ETAPES:
        d = {e: v for e, v in d.items() if ETAPES.index(e) < ETAPES.index(avant)}
    if not d:
        return "(no earlier verdict in the episode log)"
    if avant in SANS_DEFAUTS:
        head = ("(Earlier steps, scores only. Their defects may already be FIXED: report only what you see in the material "
                "you receive now; never repeat a defect from an earlier verdict that you cannot see yourself.)\n")
    else:
        head = ""
    out = []
    for e, v in d.items():
        s = f"- {e}: {'OK' if v['ok'] else 'NOT OK'}, {v.get('note')}/10"
        if v.get("retenu"):
            s += f"; what a viewer remembered: \"{v['retenu']}\""
        if isinstance(v.get("prevision"), dict):
            s += f"; forecast: {v['prevision'].get('pct_regarde')} % watched, {v['prevision'].get('partages_pm')} ‰ shares"
        if avant not in SANS_DEFAUTS:   # 1/11 soir : les juges vidéo et publication recopiaient des P0 déjà corrigés
            for x in v.get("defauts", [])[:4]:
                s += f"\n    {x['niveau'].upper()} (fix at: {x['renvoi']}): {x['probleme']}"
        out.append(s)
    return head + "\n".join(out)


def vue_ensemble(max_chars=3500):
    """Ce qui marche / ne marche pas (mesuré) : la même page pour tous les juges."""
    if not os.path.exists(VUE):
        return "(overview page unavailable)"
    txt = open(VUE, encoding="utf-8").read()
    m = re.search(r"## Ce qui marche.*?(?=\n## Méthode|\Z)", txt, re.S)
    return (m.group(0) if m else txt)[:max_chars]


REFS = os.path.join(ROOT, "recherche", "veille", "REFERENCES.md")


def reference(etape, max_chars=1500):
    """Référence EXTERNE à jour pour une étape (section « ## <étape> » de recherche/veille/REFERENCES.md, tenue par
    tools/veille.py chaque semaine à partir des Shorts qui battent leur chaîne) : le juge compare à ce que font les
    meilleurs, pas seulement à nos règles."""
    if not os.path.exists(REFS):
        return "(no external reference yet: rely on what you know of the best viral Shorts of 2026)"
    m = re.search(rf"^## {re.escape(etape)}\b.*?(?=^## |\Z)", open(REFS, encoding="utf-8").read(), re.S | re.M)
    return m.group(0)[:max_chars] if m else "(no external reference for this step yet)"


CHAMPS_COMMUNS = """  "non_examine": ["what you could NOT check with what you received (e.g. sound, motion between frames, facts)"],
  "ecart_reference": "the best current practice you know for THIS step (top viral Shorts, best creators) that this
     episode does not use, in one sentence; write \\"none known\\" only if you truly know nothing better",
  "prevision": {"pct_regarde": n, "partages_pm": n},"""
# Prévision (1/11 soir, écart au viral §4 point 4) : chaque juge annonce le % regardé moyen et les partages pour 1 000 vues
# qu'il attend sur Instagram à H+24 ; l'analyste les compare aux vrais chiffres (tools/analyste.py, « Prévisions des
# juges ») pour calibrer chaque juge. Une note ne vaudra une probabilité de viralité qu'une fois ρ ≥ 0,6 sur ~20 épisodes.
PREVISION_DOC = """"prevision" = your FORECAST for this episode on Instagram at H+24, as it stands now: pct_regarde = average
share of the video watched, in % (our median so far 46 %, best 72 %, worst 31 %); partages_pm = shares per 1,000 views
(our median 0.7, best 3.3; Reels that break out of the first batch sit at 10-30). Commit to numbers: they are compared
with the real stats to calibrate you. Do not hedge them to the median."""


def renvois(ep):
    """Défauts encore ouverts (dernier verdict de chaque étape), rangés par étape à corriger."""
    par = {}
    for e, v in derniers(ep).items():
        for x in v.get("defauts", []):
            par.setdefault(x["renvoi"], []).append(x)
    return par


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith("-"):
        print(__doc__); sys.exit(2)
    ep = a[0].rstrip("/")
    d = derniers(ep)
    if "--complet" in a:
        manque = [e for e in AVANT_PUBLICATION if e not in d]
        rouges = [e for e, v in d.items() if (e in AVANT_PUBLICATION or e in OPTIONNELLES) and not v["ok"]]
        for e in manque:
            print(f"MANQUE : aucun verdict « {e} »")
        for e in rouges:
            print(f"ROUGE : « {e} » pas ok (dernier verdict {d[e]['date']}, {d[e].get('note')}/10)")
        print("COMPLET" if not manque and not rouges else "INCOMPLET")
        sys.exit(0 if not manque and not rouges else 1)
    if "--renvois" in a:
        for etape, xs in renvois(ep).items():
            print(f"→ {etape} ({len(xs)})")
            for x in xs:
                print(f"   {x['niveau'].upper()} vu par {x['vu_par']} : {x['probleme']} → {x.get('correction')}")
        return
    for e, v in d.items():
        p0 = sum(1 for x in v.get("defauts", []) if x["niveau"] == "p0")
        print(f"{e:12} {'OK ' if v['ok'] else 'NON'} {str(v.get('note')):>4}/10  P0 {p0}  {v['juge']}  {v['date']}")
        if v.get("ecart_reference"):
            print(f"{'':12} écart à la référence : {v['ecart_reference']}")
        if v.get("non_examine"):
            print(f"{'':12} non examiné : {'; '.join(v['non_examine'])}")


if __name__ == "__main__":
    main()
