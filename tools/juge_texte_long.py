#!/usr/bin/env python3
"""Juges du texte d'une vidéo longue, avant la voix (chaîne FR, checkpoint 2.11) : clarté par chapitre, puis contradicteur.
  python3 tools/juge_texte_long.py episodes_fr/<id>              # 2 tours ; écrit episodes_fr/<id>/juge_texte.json
  python3 tools/juge_texte_long.py episodes_fr/<id> --tours 3

Clarté (un appel par chapitre) : le « spectateur pressé » qui écoute sans image ; note /10, P0 (bloquants : faux,
embrouillé, forme écrite, nombre non traduit, conseil sans autorité, narrateur qui se pose en expert), P1, phrase la plus
faible. Contradicteur (un appel, texte entier + sources.md) : cherche ce qui est faux, exagéré ou non sourcé, et l'écart à
une chaîne FR de référence (Doc Seven, Science Étonnante, Balade Mentale). Les juges Gemini sont instables : seuls les
signaux répétés sur ≥ 2 tours comptent (DEMARRAGE §2) ; le verdict liste les P0 répétés, chacun est vérifié par la session.
Clé : en-tête x-goog-api-key injecté par le proxy du cloud (GEMINI_API_KEY ailleurs). Coût Claude ≈ 0."""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import long_lib as L

MODELS = os.environ.get("JUGE_MODELES", "gemini-3.8-flash,gemini-3.6-flash,gemini-3.5-flash,gemini-flash-latest").split(",")

GRILLE_CLARTE = """Tu es un spectateur français de 35 ans, pressé, qui ÉCOUTE (sans image) un chapitre d'une vidéo YouTube
de 15 minutes sur les objets du quotidien. Juge avec sévérité, sans complaisance. Rends UNIQUEMENT un JSON :
{"note": 0-10, "p0": ["…"], "p1": ["…"], "phrase_faible": "…", "a_retenu": "ce que tu retiens en une phrase"}
P0 (bloquant) = information fausse ou exagérée ; passage embrouillé (tu ne peux pas le redire) ; phrase écrite, pas parlée ;
nombre non traduit pour toi ; conseil de santé sans autorité nommée dans la phrase ; narrateur qui se présente comme
une personne ou un expert ; réponse donnée avant la question. P1 = ce qui rendrait le chapitre nettement meilleur.
Chapitre :"""

GRILLE_CONTRA = """Tu es un vérificateur de faits et un critique de vidéos de vulgarisation françaises (niveau Doc Seven,
Science Étonnante, Balade Mentale). Voici le texte entier d'une vidéo de 15 min, puis le tableau de ses sources.
Cherche : (1) toute affirmation fausse, exagérée, ou qui va au-delà de ce que disent les sources citées ; (2) tout conseil
de santé contraire aux autorités ou non attribué ; (3) l'écart principal avec les meilleures chaînes FR du format.
Sois précis et sévère, sans complaisance. Rends UNIQUEMENT un JSON :
{"note": 0-10, "p0": ["affirmation exacte citée → problème"], "p1": ["…"], "ecart_reference": "…"}
"""


def appel(prompt):
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0.4, "responseMimeType": "application/json"}}
    for model in MODELS:
        req = urllib.request.Request(
            f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
            data=json.dumps(body).encode(),
            headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
        for essai in range(2):
            try:
                d = json.load(urllib.request.urlopen(req, timeout=180))
                txt = "".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"])
                return model, json.loads(re.sub(r"^```(json)?|```$", "", txt.strip()))
            except urllib.error.HTTPError as e:
                corps = e.read().decode(errors="ignore")
                if e.code == 503 and essai == 0:
                    time.sleep(10)
                    continue
                print(f"  {model} : HTTP {e.code} {corps[:120]}", file=sys.stderr)
                break
            except Exception as e:  # réponse non JSON : modèle suivant
                print(f"  {model} : {e}", file=sys.stderr)
                break
    return None, None


def norm(t):
    return re.sub(r"\W+", " ", t.lower())[:60]


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    ep = sys.argv[1]
    tours = int(sys.argv[sys.argv.index("--tours") + 1]) if "--tours" in sys.argv else 2
    s = L.load(ep)
    chapitres = [(c["id"], c["titre"], " ".join(L.clean(ph["text"]) for p in c["paragraphes"] for ph in p["phrases"]))
                 for c in s["chapitres"]]
    sources = open(os.path.join(ep, "sources.md"), encoding="utf-8").read() if os.path.exists(os.path.join(ep, "sources.md")) else ""
    res = {"clarte": {}, "contradicteur": []}
    for cid, titre, texte in chapitres:
        res["clarte"][cid] = []
        for t in range(tours):
            m, v = appel(f"{GRILLE_CLARTE}\n« {titre} »\n{texte}")
            if v:
                v["modele"] = m
                res["clarte"][cid].append(v)
        notes = [v.get("note") for v in res["clarte"][cid]]
        print(f"{cid} clarté {notes}")
        for v in res["clarte"][cid]:
            for p in v.get("p0", []):
                print(f"    P0 {p}")
    entier = "\n\n".join(f"## {t}\n{x}" for _, t, x in chapitres)
    for t in range(tours):
        m, v = appel(f"{GRILLE_CONTRA}\nTEXTE :\n{entier}\n\nSOURCES :\n{sources}")
        if v:
            v["modele"] = m
            res["contradicteur"].append(v)
            print(f"contradicteur ({m}) note {v.get('note')} ; écart : {v.get('ecart_reference', '')[:200]}")
            for p in v.get("p0", []):
                print(f"    P0 {p}")
    json.dump(res, open(os.path.join(ep, "juge_texte.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"→ {ep}/juge_texte.json (P0 à vérifier un par un ; ne retenir que les signaux répétés)")


if __name__ == "__main__":
    main()
