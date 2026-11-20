#!/usr/bin/env python3
"""Moteur à sujets (h 17/11 : « il nous faut un moteur de sujet qui fasse mieux que toi » ; « il faut que ce soit un sujet
qui fasse partager surtout »). On ne part plus d'une idée de Claude : chaque sujet doit porter une demande déjà prouvée
ailleurs (vues) ET une preuve de partage (partages / vues sur TikTok), puis passer nos portes. Conception, calage et test
contre Claude : sujets/moteur/CONCEPTION.md.

  python3 tools/moteur_sujets.py recolter            # cloud : Shorts qui battent leur chaîne + saisie semi-automatique
                                                     #   -> sujets/moteur/recolte_<date>.json (+ résumé à l'écran)
  python3 tools/moteur_sujets.py partages urls.txt   # MAC : partages TikTok de chaque vidéo (« sujet URL » par ligne)
                                                     #   -> ajoute à sujets/moteur/preuves.csv (le cloud est bloqué par TikTok)
  python3 tools/moteur_sujets.py classer sujets/moteur/lot_<date>.json   # portes + note -> lot_<date>.md (classement)
  python3 tools/moteur_sujets.py aveugle lot.json claude.json --graine 7 # 5 + 5 mélangés pour le jugement à l'aveugle de h
                                                     #   -> aveugle_<date>.md (sans origine) + aveugle_<date>_cle.json

Sources, toutes gratuites, sans compte ni clé (vérifié le 17/11) :
  - YouTube (yt-dlp, cloud ou Mac) : onglet Shorts des chaînes de config/moteur_chaines.txt ; « explose » = vues ≥ 2,5x la
    médiane des Shorts listés de la chaîne et ≥ 200 000 vues. La recherche YouTube par mots-clés est trop bruitée (essai 17/11).
  - TikTok (yt-dlp, Mac seulement : l'IP du cloud est bloquée) : vues, partages, j'aime, enregistrements d'UNE vidéo dont on
    a l'adresse. Les listes (compte, mot-dièse, « discover ») exigent une connexion : on ne les utilise pas. Les adresses
    viennent d'une recherche web restreinte à tiktok.com.
  - Saisie semi-automatique Google/YouTube (cloud) : les questions que les gens tapent.
  - Reddit : refusé sans compte depuis le cloud et le Mac (403) ; l'archive publique arctic-shift répond mais expire sur les
    recherches de titres (17/11). Écarté tant qu'il n'y a pas de voie gratuite stable.
Usage commercial : on lit des chiffres publics pour choisir un sujet ; on ne copie ni vidéo, ni texte, ni image.

Note d'un sujet (sur 14), PARTAGE D'ABORD (h 17/11 22:38) :
  PE preuve de partage ailleurs 0-3 : médiane partages/vues (‰) des vidéos ≥ 100 000 vues du sujet ; ≥ 5 → 3, ≥ 2 → 2,
     ≥ 1 → 1, sinon 0 ; une seule vidéo = note plafonnée à 2 ; aucune = 1 (inconnu, signalé « ? ») ;
  DE demande 0-3 : plus grand nombre de vues (toutes plateformes) ; ≥ 10 M → 3, ≥ 1 M → 2, ≥ 100 k → 1 ;
  GE concerné parce qu'il conduit 0-2 (h 20/11, remplace « geste que tout le monde fait, objet sous la main ») : un truc
     que fait sa voiture sans qu'il le sache (mécanisme caché, bouton mal compris, mythe) ou un geste que tout conducteur
     fait ; 0 = il faut avoir fait le geste soi-même (ouvrir le capot…). Le pitch s'ouvre sur l'intérêt à 1 s (recette § 1) ;
  DS destinataire immédiat (le spectateur pense à quelqu'un qu'il veut protéger ou dépanner : trait commun de nos 3 Reels
     à 5-13 ‰, clé morte, garage, pince) 0-2 ;
  NS surprise 0-2 (h 18/11 01:40, vitres/spray/ceinture notés B : « trop bah oui, logique ») :
     2 = INVERSION : le bon geste est l'inverse de ce qu'un adulte fait spontanément, ou la croyance que presque tout
         le monde a est fausse (pince : pas sur la borne −, garage : chauffer tue, clé morte : la télécommande contre le
         bouton) ; 1 = info nouvelle mais logique dès qu'on l'entend (« bah oui ») : fonction cachée, recette, réglage ;
         0 = connu. NS < 2 BLOQUE (porte « logique »), quel que soit le reste ;
  DV dessin : gros plan d'objet + coupe possible + nuit éclairée par l'objet (patterns du 17/11) 0-2.
Portes bloquantes : source primaire lue (`source_lue`), vrai (`canular` faux), pas déjà fait (`deja_fait` vide),
surprise (NS = 2, avec `inversion` : « on fait X, il faut Y » en une ligne), UNIVERSEL (`universel` = true, raison dans
`universel_pourquoi`) : h 18/11 02:53, « pas que dans ces pays, on s'est compris ». Le geste, l'objet et l'erreur
existent partout où l'on conduit ; ils ne dépendent ni d'une loi ou d'un code de la route national, ni d'un système
de paiement, ni d'une marque, ni d'une convention locale (sens des appels de phares, fermeture éclair, détresse sous la
pluie). Une source nationale est permise si le fait vaut partout (physique, mécanique, manuel constructeur général).
ENJEU (`enjeu` = panne / corps / argent, jamais vide) et pas d'avis ni d'actualité (`type` différent de "avis_actualite") :
corpus du 18/11 (`recherche/corpus_shorts/RESULTATS.md`, 671 Shorts de 20 chaînes voiture, chaque vidéo comparée à sa
propre chaîne) : sans enjeu 33 % des Shorts qui explosent contre 47 % des flops ; avis/actualité 28 % contre 39 % ;
enjeu panne 30 % contre 19 %, problème de toutes les semaines 42 % contre 33 % (tous p < 0,01).
Pourquoi : public touché le 18/11 = États-Unis 33 %, Inde 16 %, Canada 6 %, Royaume-Uni 6 %, Australie 5 %, reste du
monde ; seuls la pince et le frein, deux gestes valables partout, ont percé sur Instagram ET Facebook. Sens de
circulation : écrire « en traversant la circulation » plutôt que « à gauche ».
Le moteur ne remplace pas le pitch : h accepte ou tue chaque sujet ; la recette (editorial/recette.md) écrit le Reel."""
import argparse, csv, datetime as dt, json, os, random, re, statistics, subprocess, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "sujets", "moteur")
CHAINES = os.path.join(ROOT, "config", "moteur_chaines.txt")
PREUVES = os.path.join(DIR, "preuves.csv")
CHAMPS_PREUVE = ["date", "sujet", "plateforme", "url", "vues", "partages", "jaime", "enregistrements", "partages_pm", "titre"]
SEEDS = ["car hack", "car trick", "hidden car feature", "key fob trick", "gas station", "winter car", "never do this car",
         "is it illegal to drive", "what happens if you press", "why you should never"]
MIN_X, MIN_VUES = 2.5, 200_000


def ytdlp(*args, timeout=240):
    r = subprocess.run(["yt-dlp", *args], capture_output=True, text=True, timeout=timeout)
    return r.stdout


def chaines():
    out = []
    for l in open(CHAINES, encoding="utf-8"):
        l = l.split("#")[0].strip()
        if l:
            out.append(l.split()[0].lstrip("@"))
    return out


def shorts_qui_explosent(handles):
    rows, lues = [], []
    for h in handles:
        try:
            d = json.loads(ytdlp("--flat-playlist", "-J", "--playlist-end", "120", f"https://www.youtube.com/@{h}/shorts"))
        except Exception:
            lues.append(f"@{h} : rien"); continue
        es = [e for e in d.get("entries") or [] if e]
        vs = [e.get("view_count") or 0 for e in es]
        if len(vs) < 15:
            lues.append(f"@{h} : {len(vs)} Shorts, ignorée"); continue
        med = statistics.median(vs)
        lues.append(f"@{h} : médiane {int(med):,}")
        for e in es:
            v = e.get("view_count") or 0
            if v >= MIN_VUES and v >= MIN_X * med:
                rows.append({"chaine": h, "x": round(v / med, 1), "vues": v, "titre": e.get("title"),
                             "url": f"https://www.youtube.com/shorts/{e['id']}"})
    rows.sort(key=lambda r: -r["vues"])
    return rows, lues


def autocomplete():
    out = {}
    for q in SEEDS:
        u = "https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q=" + urllib.parse.quote(q)
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            out[q] = json.loads(urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "replace"))[1]
        except Exception as e:
            out[q] = [f"erreur {e}"]
    return out


def recolter(a):
    os.makedirs(DIR, exist_ok=True)
    rows, lues = shorts_qui_explosent(chaines())
    sug = autocomplete()
    date = dt.date.today().isoformat()
    path = os.path.join(DIR, f"recolte_{date}.json")
    json.dump({"date": date, "chaines": lues, "explosent": rows, "saisie": sug}, open(path, "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("\n".join(lues))
    for r in rows[:40]:
        print(f"{r['x']:>6}x {r['vues']:>12,}  @{r['chaine']:<20} {r['titre'][:80]}")
    print(f"-> {os.path.relpath(path, ROOT)}  (étape suivante : chercher les mêmes sujets sur tiktok.com, puis `partages` sur le Mac)")


def partages(a):
    """Lit « sujet URL » par ligne ; écrit une ligne par vidéo TikTok dans preuves.csv."""
    neuf = not os.path.exists(PREUVES)
    with open(PREUVES, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, CHAMPS_PREUVE)
        if neuf:
            w.writeheader()
        for l in open(a.urls, encoding="utf-8"):
            p = l.split()
            if len(p) < 2 or p[0].startswith("#"):
                continue
            sujet, url = p[0], p[1]
            try:
                e = json.loads(ytdlp("-j", "--skip-download", url, timeout=90))
            except Exception:
                print(f"{sujet} : échec {url}"); continue
            v, s = e.get("view_count") or 0, e.get("repost_count") or 0
            row = {"date": dt.date.today().isoformat(), "sujet": sujet, "plateforme": "tiktok", "url": url, "vues": v,
                   "partages": s, "jaime": e.get("like_count"), "enregistrements": e.get("save_count"),
                   "partages_pm": round(1000 * s / max(v, 1), 2), "titre": (e.get("title") or "")[:90].replace("\n", " ")}
            w.writerow(row)
            print(f"{sujet:<16} {v:>12,} vues {s:>8,} partages {row['partages_pm']:>6} ‰")


def note_pe(pms):
    """pms : partages ‰ des vidéos ≥ 100 k vues du sujet."""
    if not pms:
        return 1, "?"
    m = statistics.median(pms)
    n = 3 if m >= 5 else 2 if m >= 2 else 1 if m >= 1 else 0
    if len(pms) == 1:
        n = min(n, 2)
    return n, f"{m:.1f} ‰ (n={len(pms)})"


def note_de(vues):
    return 3 if vues >= 10_000_000 else 2 if vues >= 1_000_000 else 1 if vues >= 100_000 else 0


def evaluer(s):
    preuves = s.get("preuves", [])
    pms = [p["partages_pm"] for p in preuves if p.get("partages_pm") is not None and p.get("vues", 0) >= 100_000]
    pe, pe_txt = note_pe(pms)
    de = note_de(max([p.get("vues", 0) for p in preuves] or [0]))
    j = s.get("juge", {})
    total = pe + de + sum(int(j.get(k, 0)) for k in ("GE", "DS", "NS", "DV"))
    portes = []
    if not s.get("source_lue"):
        portes.append("source primaire à lire")
    if s.get("canular"):
        portes.append("canular")
    if s.get("deja_fait"):
        portes.append(f"déjà fait ({s['deja_fait']})")
    if int(j.get("NS", 0)) < 2 or not s.get("inversion"):
        portes.append("logique (« bah oui »)")
    if not s.get("enjeu"):
        portes.append("enjeu à juger (panne / corps / argent / aucun)")
    elif s["enjeu"].lower() in ("aucun", "none"):
        portes.append("sans enjeu (corpus 18/11 : 47 % des flops, 33 % des Shorts qui explosent)")
    if s.get("type") == "avis_actualite":
        portes.append("avis ou actualité (corpus 18/11 : 39 % des flops, 28 % des Shorts qui explosent)")
    if s.get("universel") is None:
        portes.append("universel à juger")
    elif not s.get("universel"):
        portes.append(f"pas universel ({s.get('universel_pourquoi', '')})")
    return {"PE": pe, "PE_txt": pe_txt, "DE": de, "total": total, "portes": portes}


def classer(a):
    lot = json.load(open(a.lot, encoding="utf-8"))
    rows = []
    for s in lot["sujets"]:
        e = evaluer(s)
        rows.append((not e["portes"], e["total"], s, e))
    rows.sort(key=lambda r: (-r[0], -r[1]))
    j = lambda s, k: s.get("juge", {}).get(k, 0)
    out = [f"# Lot du moteur à sujets, {lot['date']}", "",
           "Généré par `python3 tools/moteur_sujets.py classer`. Note sur 14, partage d'abord (barème en tête de l'outil).",
           "Les sujets bloqués par une porte sont en bas, avec la raison.", "",
           "| # | Sujet | Note | PE partage ailleurs | DE | GE | DS | NS | DV | Portes |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for i, (ok, tot, s, e) in enumerate(rows, 1):
        out.append(f"| {i} | **{s['titre']}** | {tot}/14 | {e['PE']} · {e['PE_txt']} | {e['DE']} | {j(s,'GE')} | {j(s,'DS')} | "
                   f"{j(s,'NS')} | {j(s,'DV')} | {'ok' if ok else ' ; '.join(e['portes'])} |")
    out.append("")
    for i, (ok, tot, s, e) in enumerate(rows, 1):
        out += [f"## {i}. {s['titre']} ({tot}/14)", "", f"- **Geste** : {s.get('geste','')}",
                f"- **Inversion** (on fait / il faut) : {s.get('inversion') or '— aucune : logique'}",
                f"- **Universel** : {'oui' if s.get('universel') else 'non' if s.get('universel') is False else 'à juger'} · {s.get('universel_pourquoi', '')}",
                f"- **Ce que l'adulte ignore** : {s.get('ignore','')}",
                f"- **À qui il pense à 3 s** (cible d'écriture, jamais dite) : {s.get('destinataire','')}",
                f"- **Source primaire** : {s.get('source','')} {'(lue)' if s.get('source_lue') else '(À LIRE avant pitch)'}",
                f"- **Image** : {s.get('image','')}"]
        if s.get("risques"):
            out.append(f"- **Risques** : {s['risques']}")
        out.append("- **Preuves** :")
        for p in s.get("preuves", []):
            pm = f", {p['partages']:,} partages = {p['partages_pm']} ‰" if p.get("partages") is not None else ""
            out.append(f"  - {p['plateforme']} [{p.get('titre','')[:70]}]({p['url']}) : {p['vues']:,} vues{pm}")
        out.append("")
    path = a.lot[:-5] + ".md"
    open(path, "w", encoding="utf-8").write("\n".join(out))
    print("\n".join(out[:len(rows) + 7]))
    print(f"-> {os.path.relpath(path, ROOT)}")


def aveugle(a):
    """Mélange les 5 premiers éligibles du moteur et les 5 sujets de Claude, sans origine ni note."""
    lot = json.load(open(a.lot, encoding="utf-8"))
    claude = json.load(open(a.claude, encoding="utf-8"))
    el = sorted([s for s in lot["sujets"] if not evaluer(s)["portes"]], key=lambda s: -evaluer(s)["total"])[:5]
    items = [("moteur", s) for s in el] + [("claude", s) for s in claude["sujets"][:5]]
    random.Random(a.graine).shuffle(items)
    date = dt.date.today().isoformat()
    lignes = [f"# Dix sujets à juger à l'aveugle ({date})", "",
              "Pour chacun : **garder** ou **tuer**, puis classe tes gardés du plus au moins partageable. "
              "L'origine (moteur ou Claude) est cachée jusqu'à ta réponse.", ""]
    cle = {}
    for i, (orig, s) in enumerate(items):
        L = "ABCDEFGHIJ"[i]
        cle[L] = {"origine": orig, "id": s["id"]}
        lignes += [f"**{L}. {s['titre']}**", f"{s.get('geste','')} — {s.get('ignore','')}", ""]
    base = os.path.join(DIR, f"aveugle_{date}")
    open(base + ".md", "w", encoding="utf-8").write("\n".join(lignes))
    json.dump({"graine": a.graine, "cle": cle}, open(base + "_cle.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"-> {os.path.relpath(base, ROOT)}.md (à montrer) et _cle.json (à NE PAS montrer avant la réponse de h)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("recolter").set_defaults(f=recolter)
    p = sp.add_parser("partages"); p.add_argument("urls"); p.set_defaults(f=partages)
    p = sp.add_parser("classer"); p.add_argument("lot"); p.set_defaults(f=classer)
    p = sp.add_parser("aveugle"); p.add_argument("lot"); p.add_argument("claude"); p.add_argument("--graine", type=int, default=7)
    p.set_defaults(f=aveugle)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
