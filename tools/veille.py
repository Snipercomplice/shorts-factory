#!/usr/bin/env python3
"""Veille hebdomadaire : comparer une étape de la chaîne à ce que font les chaînes VIRALES EN PERMANENCE (h 1/11 :
« ce qui marche nous montre ce qu'il faut faire […] il y a des chaînes qui sont tout le temps virales car elles ont la
recette » ; « si une technique 10x mieux existe et qu'il ne l'a pas vue, c'est biaisé »).

  python3 tools/veille.py                    # étape de la semaine (rotation), écrit le rapport + REFERENCES.md
  python3 tools/veille.py --etape voix       # forcer une étape
  python3 tools/veille.py --sec              # n'écrit rien (affiche la consigne et la réponse)

Étapes en rotation (une par semaine, numéro de semaine ISO) : sujet, texte, voix, planche (image et découpage), son,
publication. Entrées, toutes déjà sur main : le dernier radar (`recherche/radar/<date>.json` : chaînes à plus haute
médiane et leurs Shorts les plus vus, + Shorts qui explosent), les vidéos elles-mêmes (Gemini les regarde par leur URL
YouTube), nos règles actuelles de l'étape (brief), ce que nos juges ont écrit en `ecart_reference` et le contradicteur
en `techniques` sur les derniers épisodes, le calibrage de l'analyste (mesures/analyste.md).
Sorties :
  - recherche/veille/<date>_<etape>.md : la recette des meilleurs pour cette étape, élément par élément, avec
    « transposable chez nous (sans visage, voix IA, 2D) : oui/non » ; un balayage en une ligne des AUTRES étapes ;
  - recherche/veille/REFERENCES.md, section « ## <etape> » remplacée : c'est ce que chaque juge lit (bord.reference) ;
  - deux listes pour la session qui lance la veille :
      correctifs : améliorations évidentes, appliquées TOUT DE SUITE dans le brief (h 1/11 : « il y a des choses qu'on
        peut changer même sans attendre les résultats ») ; chacune dit la règle qu'elle REMPLACE (sinon refusée) ;
      essai_radical : un changement radical (personnage, format, structure), ajouté à recherche/veille/ESSAIS.md et
        testé sur UN créneau par semaine, jugé sur les stats contre la médiane (mesures/analyste.md).
Coût : Gemini seulement (une requête, 2-3 vidéos) ; la session lit le rapport (~2 k tokens) et applique : ≤ 30 k tokens."""
import argparse, datetime as dt, glob, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bord
from critique_planche import appel

ROOT = bord.ROOT
DIR = os.path.join(ROOT, "recherche", "veille")
ROTATION = ["sujet", "texte", "voix", "planche", "son", "publication"]
SECTION = {"sujet": "0", "texte": "2 ter", "voix": "5", "planche": "4", "son": "5", "publication": "6"}


def regles(etape):
    txt = open(os.path.join(ROOT, "studio/holo3d/BRIEF.md"), encoding="utf-8").read()
    m = re.search(rf"^## {re.escape(SECTION[etape])}\..*?(?=^## )", txt, re.S | re.M)
    return (m.group(0) if m else "")[:5000]


def references_radar(n=3):
    js = sorted(glob.glob(os.path.join(ROOT, "recherche/radar/20*.json")))
    if not js:
        return [], "(aucun radar .json : lancer tools/radar.py sur le Mac)"
    d = json.load(open(js[-1], encoding="utf-8"))
    vids, lignes = [], []
    for c in d.get("recettes", [])[:n]:
        t = c["top"][0]
        vids.append((f"https://www.youtube.com/shorts/{t['id']}", c["channel"]))
        lignes.append(f"- {c['channel']} (median {c['median']:,.0f} views on its last Shorts): \"{t['title']}\" {t['views']:,} views")
    for r in d.get("explose", [])[:1]:
        vids.append((f"https://www.youtube.com/shorts/{r['id']}", r["channel"]))
        lignes.append(f"- breaking out now: {r['channel']} \"{r['title']}\" {r['x']:.1f}x its channel median")
    return vids, f"radar du {d.get('date')}\n" + "\n".join(lignes)


def ce_que_disent_nos_juges(etape, k=6):
    """Écarts à la référence et techniques notés par nos juges sur les derniers épisodes (la veille les trie)."""
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "episodes/*/bord.jsonl")), key=os.path.getmtime)[-k:]:
        for v in bord.lire(os.path.dirname(f)):
            if v.get("ecart_reference") and v["ecart_reference"] != "none known":
                out.append(f"- [{v['etape']}] {v['ecart_reference']}")
    for f in sorted(glob.glob(os.path.join(ROOT, "episodes/*/critique_contradicteur.json")), key=os.path.getmtime)[-3:]:
        for t in json.load(open(f, encoding="utf-8")).get("techniques", []):
            out.append(f"- [contradicteur] {t.get('quoi')} (transposable: {t.get('transposable')})")
    return "\n".join(out[-25:]) or "(rien encore)"


def consigne(etape, radar_txt, nb_videos):
    calib = open(os.path.join(ROOT, "mesures/analyste.md"), encoding="utf-8").read()[-2500:] \
        if os.path.exists(os.path.join(ROOT, "mesures/analyste.md")) else "(pas encore)"
    essais = open(os.path.join(DIR, "ESSAIS.md"), encoding="utf-8").read()[:1500] if os.path.exists(os.path.join(DIR, "ESSAIS.md")) else ""
    return f"""You run the weekly benchmark of "Under the Hood": 30-second animated 2D car explainers (no face, AI voice "Kore",
SVG motion design), English-speaking drivers, Reels/Shorts. Our numbers: ~2,000 Instagram views per Reel, 46 % watched,
shares ~0.7 per 1,000 views: the shares are what blocks us.

This week's step: **{etape}**. Attached are {nb_videos} Shorts from channels that are viral ALL THE TIME (highest median
views on their recent Shorts) or breaking out now:
{radar_txt}

Watch them for THIS step only and decompose their recipe into concrete, checkable elements (what exactly, at which
second, how often). Then compare with our current rules for this step (French):
{regles(etape)}

What our own reviewers noted as gaps on recent episodes:
{ce_que_disent_nos_juges(etape)}

How well our reviewers' scores predicted retention (French):
{calib}

Radical trials already queued (do not propose them again):
{essais}

Rules for your answer:
- A "correctif" is an obvious improvement we can apply now without waiting for stats. Each one MUST name the existing
  rule it replaces or removes (quote it); a correctif that only adds a rule is rejected (our rules already pile up).
- "essai_radical": at most ONE radical change (format, character, structure) worth testing on one slot per week.
- Be concrete (seconds, counts, wording), and mark each element transposable true/false for a faceless AI-voice 2D channel.
- "balayage": for EACH other step (sujet, texte, voix, planche, son, publication, minus this week's), one line: the
  single technique of these channels most likely to be 10x better than ours at that step, or "rien vu".
Answer ONLY with JSON, in French, no markdown:
{{"etape": "{etape}", "recette": [{{"element": "...", "preuve": "which video, which second", "transposable": true|false,
   "chez_nous": "what we do today"}}],
  "reference": "8-12 lines, the best practice for this step, written as the reference our reviewers will compare against",
  "correctifs": [{{"regle_remplacee": "quoted rule", "nouvelle_regle": "...", "pourquoi": "...", "controle": "how a script or reviewer checks it"}}],
  "essai_radical": {{"quoi": "...", "pourquoi": "...", "mesure": "what stat, vs which baseline, after how many slots"}},
  "balayage": {{"step": "one line"}}, "non_examine": ["..."]}}"""


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--etape", choices=ROTATION)
    ap.add_argument("--sec", action="store_true")
    a = ap.parse_args()
    today = dt.date.today()
    etape = a.etape or ROTATION[today.isocalendar()[1] % len(ROTATION)]
    vids, radar_txt = references_radar()
    if not vids:
        print(radar_txt); sys.exit(2)
    prompt = consigne(etape, radar_txt, len(vids))
    parts = [{"text": prompt}] + [{"file_data": {"file_uri": u, "mime_type": "video/mp4"}} for u, _ in vids]
    r = appel(parts)
    if r is None:
        print("Gemini indisponible : relancer plus tard (la veille n'a pas de juge de secours : elle doit VOIR les vidéos)")
        sys.exit(3)
    modele, v, _ = r
    v["correctifs"] = [c for c in v.get("correctifs", []) if (c.get("regle_remplacee") or "").strip()]
    L = [f"# Veille {today} : {etape} ({modele})", "", "Références regardées :", radar_txt, "", "## Recette des meilleurs", "",
         "| Élément | Preuve | Transposable | Chez nous |", "|---|---|---|---|"]
    L += [f"| {x.get('element')} | {x.get('preuve')} | {'oui' if x.get('transposable') else 'non'} | {x.get('chez_nous')} |"
          for x in v.get("recette", [])]
    L += ["", "## Correctifs à appliquer tout de suite (chacun remplace une règle)", ""]
    L += [f"- **Remplace** « {c['regle_remplacee']} » **par** « {c.get('nouvelle_regle')} » ({c.get('pourquoi')} ; contrôle : {c.get('controle')})"
          for c in v["correctifs"]] or ["- aucun"]
    e = v.get("essai_radical") or {}
    L += ["", "## Essai radical proposé (1 créneau par semaine)", "", f"- {e.get('quoi')} : {e.get('pourquoi')} ; mesure : {e.get('mesure')}",
          "", "## Balayage des autres étapes (une technique 10x possible)", ""]
    L += [f"- {k} : {x}" for k, x in (v.get("balayage") or {}).items()]
    L += ["", "Non examiné : " + "; ".join(v.get("non_examine", []))]
    rapport = "\n".join(L) + "\n"
    print(rapport)
    if a.sec:
        return
    os.makedirs(DIR, exist_ok=True)
    out = os.path.join(DIR, f"{today}_{etape}.md")
    open(out, "w", encoding="utf-8").write(rapport)
    refs = os.path.join(DIR, "REFERENCES.md")
    t = open(refs, encoding="utf-8").read() if os.path.exists(refs) else (
        "# Références externes par étape (tenues par tools/veille.py, lues par tous les juges)\n")
    sec = f"## {etape}\n_Veille du {today}, {modele} : {', '.join(c for _, c in vids)}_\n\n{v.get('reference', '').strip()}\n\n"
    t = re.sub(rf"^## {etape}\n.*?(?=^## |\Z)", lambda m: sec, t, flags=re.S | re.M) if f"## {etape}\n" in t else t.rstrip() + "\n\n" + sec
    open(refs, "w", encoding="utf-8").write(t)
    print(f"→ {out}\n→ {refs} (section {etape})")


if __name__ == "__main__":
    main()
