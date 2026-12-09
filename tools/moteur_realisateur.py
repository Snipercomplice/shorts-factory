#!/usr/bin/env python3
"""Moteur réalisateur (h 18/11/2026 15:29 : « le montage à lui seul ne fait pas péter un Reel, mais un bon scénario avec un
bon montage pète plus qu'un bon scénario avec un mauvais montage ; pareil pour les bruitages »).

ÉTAT AU 9/12/2026 (refonte V2) : en réserve. Ce moteur applique le montage de la recette du 17/11 (R-nuit : aucune
mascotte de 0 à 3 s ; coupe sur « But » ; creux puis pic). Il ne connaît ni le raton de la V2 (R10 : erreur, regard),
ni la pause de prédiction, ni les événements que le verrou lit dans timeline.json (texte_hook, relance1, relance2,
payoff, ouverture) : un film sorti d'ici ne passe pas tools/verrou_regles.py tel quel. Le chemin nominal d'un Reel V2
est le film Canvas fait à la main (skill film-canvas). Seule la durée visée suit le repère (reperes.film.duree_s).
Le refaire à la structure V2 ou le retirer se décide après les pilotes, avec h. Dépendance : spaCy et son modèle
(pip install spacy ; python3 -m spacy download en_core_web_sm), sans quoi le test du « chef » échoue.

Il prend le script dit (sortie de tools/moteur_scripts.py + la prise de voix) et décide, par des règles écrites, le montage :
plans, caméra, coupe de l'objet, nuit éclairée par l'objet, crans de la jauge calés sur les mots appuyés, creux puis pic,
textes, carton, et la bande-son (ambiance, musique, sons nets, bruitages). Claude ne fournit plus que le DESSIN de l'objet
dans ses états (objet.js, contrat en tête de tools/realisateur_canvas.js) et une fiche de quelques lignes (fiche.json).

  python3 tools/moteur_realisateur.py voix fiche.json        # monte la prise (silences, respirations) → voix_montee.wav + reperes.json
  python3 tools/moteur_realisateur.py decouper fiche.json    # → decoupage.json + contrôles des règles (code 1 si une règle casse)
  python3 tools/moteur_realisateur.py film fiche.json        # → film_moteur.html (rendu : node tools/rendu_html.mjs …)
  python3 tools/moteur_realisateur.py son fiche.json         # → mix.wav calé sur le découpage
  python3 tools/moteur_realisateur.py tout fiche.json        # voix, découpage, film, rendu, son, export, contrôles
  python3 tools/moteur_realisateur.py controle fiche.json EXPORT.mp4   # contraste du pic + spectateur (si installé)
  python3 tools/moteur_realisateur.py aveugle DOSSIER CLE.json F1.mp4 F2.mp4   # copies anonymes A/B pour h, clé à part
  python3 tools/moteur_realisateur.py --test                 # cas connus (doit sortir 0 échec)

Fiche (essais/<film>/moteur/fiche.json) : id, script (script.json du moteur à scripts), voix {mp3, mots (faster-whisper)}
ou {montee, reperes}, objet (objet.js), sortie (dossier), jauge {nom, depart, seuil}, question (≤ 5 mots), autorite,
carton [lignes], son {ambiance, ouverture, pas, revele, pic, resultat} (noms de production/banque_sons_mixkit.json ou
chemins sous /mnt/project-files/son, « chemin@début-fin »), papa (seconde d'apparition, ou absent).

Règles appliquées, et d'où elles viennent (une règle sans source n'entre pas) :
 R-coupe   la coupe de l'objet entre sur la phrase « But », par un volet, avant 15 s : 7/7 Reels percés l'ont
           (analyses/2026-11-17_patterns_reels_perces.md, P1).
 R-nuit    tout est nuit, la seule lumière vient de l'objet ou du danger ; aucune mascotte ni décor de jour de 0 à 3 s
           (même analyse, P2-P3 : 5/7 gagnants contre 0/20 flops avec la coupe).
 R-cran    chaque mot appuyé (ton.appui du moteur à scripts) fait bouger l'objet et la jauge, 0,04 s avant le mot ;
           au moins un changement d'état par fenêtre de 5 s, sinon le moteur en ajoute un (recette T5).
 R-jauge   jauge de menace visible de 0,1 s jusqu'au résultat (recette T2).
 R-creux   3 à 5 s de creux avant le pic (lumière ×0,55, musique retirée, ambiance baissée, caméra lente), puis le pic
           casse le cadre : éclair, secousse, poussée de caméra (tools/contraste_pic.py : luminance ≥ ×1,4, mouvement ≥ ×15).
 R-fin     le résultat commence à 82-88 % de la durée et le film finit ≤ 1,5 s après qu'il est acquis (recette T4).
 R-coupes  chaque coupe tombe 0,08 s avant le premier mot de sa phrase ; un seul lieu, la coupe d'objet comme seul
           changement de monde (film-canvas, « un lieu, une caméra »).
 R-son     ambiance dès 0,0 s ; sons nets seulement sur 2-3 moments clés (ouverture si 0 s en est un, pic, résultat),
           calés sur leur attaque mesurée ; musique « Vastness » ≈ −20 dB sous la voix ; bruitages discrets
           (≈ −13 dB) sur les autres crans ; rien de synthétique (h 17/11 : pas de « tink »).
 R-textes  orange seulement sur le mot appuyé ; sous-titres de 1-3 mots hors du cinquième bas ; question ≤ 5 mots
           jusqu'à la croyance ; autorité en étiquette fine dans la coupe (recette T3).
Ce que le moteur ne sait pas : si le dessin est beau, si le film émeut. h juge à l'aveugle (critère écrit : le moteur
gagne s'il est préféré sur au moins 2 paires sur 3, même sujet, même voix).
"""
import json, os, random, re, shutil, subprocess, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SON = "/mnt/project-files/son"
BANQUE = os.path.join(RACINE, "production", "banque_sons_mixkit.json")
MUSIQUE = f"{SON}/essence/musique/292.mp3"          # « Vastness », Mixkit, licence sans crédit (README)
VIDES = {"the", "a", "an", "to", "of", "on", "in", "it", "is", "and", "so", "but", "that", "your", "my", "i", "you", "it's",
         "for", "at", "with", "this", "be", "was", "can", "only", "one", "every", "time", "up", "out", "its", "i'd", "just"}

# ------------------------------------------------------------------ outils
def charger(fiche):
    f = json.load(open(fiche)); base = os.path.dirname(os.path.abspath(fiche))
    def chemin(p): return p if os.path.isabs(p) else os.path.normpath(os.path.join(RACINE, p))
    f["_dir"] = chemin(f.get("sortie", os.path.relpath(base, RACINE))); os.makedirs(f["_dir"], exist_ok=True)
    f["_script"] = json.load(open(chemin(f["script"])))
    f["_chemin"] = chemin
    return f


def norm(w): return re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))


def silences(mp3, seuil=-32, duree=0.1):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", mp3, "-af", f"silencedetect=n={seuil}dB:d={duree}", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    a = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", e)]; b = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", e)]
    return list(zip(a, b + [9e9] * (len(a) - len(b))))


# ------------------------------------------------------------------ 1. voix : respirations du montage
# Respiration avant chaque phrase (s), par rôle. Calage : la pince (Demarrage_voix_v1) et le tapis (montage à la main) ;
# avant le geste, la place du pic et de son écho (≥ 0,9 s) : le temps fort ne doit pas tomber sur la voix.
SOUFFLE = {"ouverture": 0.06, "croyance": 0.75, "mecanisme": 0.55, "montee": 0.45, "geste": 1.0}


IMPERATIFS = {"rest", "turn", "pull", "push", "press", "put", "hold", "set", "tilt", "move", "open", "close", "unplug", "plug", "take",
              "keep", "leave", "lift", "slide", "tap", "check", "grab", "hook", "flip", "switch", "wait", "shut", "start", "stop", "use",
              "clip", "pop", "twist", "drop", "lean", "crack", "roll", "back", "step", "give", "let", "try", "just", "pump", "rock"}


def roles(lignes, force=None):
    """Rôle de chaque phrase : ouverture, croyance, mécanisme (« But »…), puis deux structures possibles :
    - montée vers le pic, puis geste (le tapis : « So the top one slides… », « Pull the old mat out… ») ;
    - geste dès la phrase qui suit le mécanisme (elle commence par un impératif), puis résultat (le rétroviseur :
      « Rest your head… turn the mirror out », « Now the car slides… ») : le pic tombe alors dans la coupe.
    `force` (fiche « roles ») remplace la détection."""
    if force: return list(force)
    n = len(lignes); r = ["mecanisme"] * n
    r[0] = "ouverture"; r[-1] = "geste"
    but = next((i for i, l in enumerate(lignes) if re.match(r"\s*but\b", l["text"], re.I)), None)
    for i in range(1, (but if but else 2)): r[i] = "croyance"
    debut_imp = lambda l: norm(l["text"].split()[0]) in IMPERATIFS
    if n >= 4 and debut_imp(lignes[-2]) and not debut_imp(lignes[-1]): r[-2] = "geste"; r[-1] = "resultat"
    elif n >= 3: r[-2] = "montee"
    return r


def voix(f):
    v = f["voix"]; lignes = f["_script"]["lines"]; ch = f["_chemin"]
    mp3 = ch(v["mp3"]); mots = []
    for w in json.load(open(ch(v["mots"]))):           # Whisper coupe parfois un mot composé (« drive » + « -thru ») : on le recolle
        if mots and (w["w"].startswith("-") or not norm(w["w"])): mots[-1] = {**mots[-1], "w": mots[-1]["w"] + w["w"], "e": w["e"]}
        else: mots.append(dict(w))
    sil = silences(mp3); rl = roles(lignes, f.get("roles"))
    # attribuer les mots reconnus aux phrases, dans l'ordre, par le nombre de mots de chaque phrase
    # (si Whisper entend autrement le nombre de mots — « car is » pour « car's » — on coupe aux fins de phrase qu'il ponctue)
    fins = lambda txt: len(re.findall(r"[.?!]+(?=\s|$)", txt))
    par_ponct = sum(fins(l["text"]) for l in lignes) == sum(1 for w in mots if re.search(r"[.?!]$", w["w"]))
    par_compte = sum(len([w for w in l["text"].split() if norm(w)]) for l in lignes) == len(mots)
    i = 0; segs = []
    for k, l in enumerate(lignes):
        n = len([w for w in l["text"].split() if norm(w)])
        if not par_compte and par_ponct:
            j, vus = i, 0
            while j < len(mots) and vus < fins(l["text"]): vus += bool(re.search(r"[.?!]$", mots[j]["w"])); j += 1
            n = j - i
        ws = mots[i:i + n] if k < len(lignes) - 1 else mots[i:]; i += n
        jetons = [w for w in l["text"].split() if norm(w)]
        if len(jetons) == len(ws): ws = [{**w, "w": j} for w, j in zip(ws, jetons)]   # sous-titres = texte du script, pas l'oreille de Whisper
        a, b = ws[0]["s"], ws[-1]["e"]
        av = [s for s in sil if s[1] <= a + 0.05 and s[1] >= a - 0.45]; a0 = av[-1][1] - 0.03 if av else a - 0.08
        ap = [s for s in sil if s[0] >= b - 0.2 and s[0] <= b + 0.5]; b0 = ap[0][0] + 0.05 if ap else b + 0.12
        segs.append((l.get("key", f"l{k}"), rl[k], max(0, a0), b0, ws))
    SOUFFLE.setdefault("resultat", 0.6)
    souffle = {**SOUFFLE, **f.get("souffles", {})}          # fiche « souffles » (facultatif) : voix sans silences de la nouvelle forme (h 19/11)
    rep = {"segments": []}; t = 0.0; filt = []; ins = []
    for j, (key, role, a, b, ws) in enumerate(segs):
        gap = souffle[role] + float(lignes[j].get("ton", {}).get("pause_avant_s", 0) or 0) * 0.25 if j else souffle["ouverture"]
        t += gap; d = b - a
        rep["segments"].append({"key": key, "role": role, "a": round(t, 3), "b": round(t + d, 3),
                                "mots": [{"w": w["w"], "t": round(t + max(0, w["s"] - a), 3), "f": round(t + min(d, w["e"] - a), 3)} for w in ws]})
        filt.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d - 0.02:.3f}:d=0.02[s{j}]")
        filt.append(f"aevalsrc=0:d={gap:.3f}:s=24000:c=mono[g{j}]"); ins += [f"[g{j}]", f"[s{j}]"]; t += d
    rep["end"] = round(t, 3)
    filt.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000[o]")
    out = os.path.join(f["_dir"], "voix_montee.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", out], check=True)
    json.dump(rep, open(os.path.join(f["_dir"], "reperes.json"), "w"), indent=1, ensure_ascii=False)
    for s in rep["segments"]: print(f'{s["a"]:6.2f}-{s["b"]:6.2f} {s["role"]:9s} ' + " ".join(f'{m["w"]}@{m["t"]:.2f}' for m in s["mots"]))
    print(f"voix montée : {out} ({rep['end']:.2f} s)")
    return rep


def reperes(f):
    v = f["voix"]; ch = f["_chemin"]
    p = ch(v["reperes"]) if v.get("reperes") else os.path.join(f["_dir"], "reperes.json")
    rep = json.load(open(p)); rl = roles(f["_script"]["lines"], f.get("roles"))
    for s, r in zip(rep["segments"], rl): s.setdefault("role", r)
    return rep



# ------------------------------------------------------------------ 2 bis. le chef : ce que le script oblige à MONTRER
# h 18/11 17:07 (paire 1 perdue) : « il faut pas quelque chose qui recopie un script, il faut un véritable chef qui sait lui-même
# quoi ajouter et où ». Le chef lit chaque phrase (spaCy, en_core_web_sm, licence MIT) et en tire les détails obligatoires,
# chacun calé sur son mot : chaque chose nommée → une étiquette fine sur l'objet au moment où elle est dite (ou la preuve
# qu'elle est déjà nommée, ou une raison écrite de ne pas la montrer) ; chaque verbe d'action → un mouvement de l'objet sur
# le mot et son bruit ; une conséquence dangereuse → un insert de la conséquence au pic ; la source → l'étiquette d'autorité.
# Il REFUSE le film tant qu'un mot concret n'a pas de décision dans la fiche (« vocabulaire »). Cas d'école : le tapis remonté
# avait perdu l'étiquette WINTER MAT à 0-3 s ; le chef l'exige (« second mat » sans image).
SANS_IMAGE = {"anything", "something", "nothing", "everything", "time", "way", "thing", "years", "year", "lot", "bit", "one"}
DETS = {"the", "a", "an", "that", "this", "these", "those", "your", "my", "our", "their", "his", "her", "its", "every"}
VERBES_VIDES = {"be", "have", "do", "get", "can", "will", "would", "could", "should", "let", "go", "know", "think", "want", "need", "use", "make", "say"}


def chef(f, segs, lignes):
    """Le carnet du chef : pour chaque chose nommée et chaque verbe d'action, la décision prise et où elle tombe.
    Décisions par défaut (le chef décide seul quand il sait où est la chose dans le dessin, fiche « ancres ») :
      chose dite pour la 1re fois dans un plan où elle est dessinée → étiquette sur elle, au mot (texte = les mots dits, ou
      fiche « textes » pour un nom plus juste) ; redite dans le même plan → rien ; « one » renvoie à la dernière chose nommée ;
      verbe d'action que l'objet sait jouer (fiche « actions ») → mouvement sur le mot + son bruit ;
      sinon → EXIGÉ : dessiner la chose (ancre) ou l'action, ou écrire dans « vocabulaire » pourquoi on ne la montre pas."""
    try:
        import spacy
        nlp = spacy.load("en_core_web_sm")
    except Exception as e:
        return [], [f"chef indisponible ({e}) : pip install spacy && python3 -m spacy download en_core_web_sm"]
    voc = {k.lower(): v for k, v in f.get("vocabulaire", {}).items()}
    ancres = {k.lower(): v for k, v in f.get("ancres", {}).items()}; textes = {k.lower(): v for k, v in f.get("textes", {}).items()}
    actions = {k.lower(): v for k, v in (f.get("actions") or {}).items()} if isinstance(f.get("actions"), dict) else {k: k for k in f.get("actions", [])}
    carnet = []; exige = []; derniere = None; nommees = set()
    for seg, l in zip(segs, lignes):
        doc = nlp(l["text"]); mots = seg["mots"]; role = seg["role"]; phase = role          # « resultat » reste une phase : la même chose peut y porter un autre nom
        bornes = []; pos = 0
        for w in l["text"].split():
            i = l["text"].index(w, pos); bornes.append((i, i + len(w))); pos = i + len(w)
        def mot_de(tok):
            for k, (a, b) in enumerate(bornes):
                if a <= tok.idx < b: return mots[min(k, len(mots) - 1)]
            return mots[-1]
        items = []
        for c in doc.noun_chunks:
            if c.root.pos_ not in ("NOUN", "PROPN"): continue
            dit = " ".join(t.text.lower() for t in c if t.text.lower() not in DETS and t.pos_ != "PRON").strip(" ,.")
            lem = c.root.lemma_.lower()
            if lem == "one" and derniere: lem = derniere
            if not dit or lem in SANS_IMAGE: continue
            items.append((c.root.idx, "chose", lem, dit, mot_de(c.root))); derniere = lem
        for tok in doc:
            if tok.pos_ == "VERB" and tok.lemma_.lower() not in VERBES_VIDES:
                items.append((tok.idx, "action", tok.lemma_.lower(), tok.text.lower(), mot_de(tok)))
        for _, typ, lem, dit, m in sorted(items):
            d = {"type": typ, "cle": lem, "dit": dit, "mot": m["w"], "t": round(m["t"], 3), "role": role}
            v = voc.get(dit) if dit in voc else voc.get(lem)
            if isinstance(v, str) and v.startswith("ignorer"): d["decision"] = v
            elif isinstance(v, dict) and "ancre" in v:            # la fiche précise de quoi il s'agit (« old one » = l'ancien tapis)
                k = (v["ancre"], phase, v.get("texte"))
                d["decision"] = "déjà nommée dans ce plan" if k in nommees else {"ancre": v["ancre"], "texte": v.get("texte", dit.upper())}; nommees.add(k)
            elif isinstance(v, dict) and "action" in v: d["decision"] = v
            elif typ == "chose" and lem in ancres and phase in ancres[lem]:
                tx = textes.get(lem, dit.upper()); tx = tx.get(phase, tx.get("*", dit.upper())) if isinstance(tx, dict) else tx
                if (lem, phase, tx) in nommees: d["decision"] = "déjà nommée dans ce plan"
                else: d["decision"] = {"ancre": lem, "texte": tx}; nommees.add((lem, phase, tx))
            elif typ == "chose" and lem in ancres: d["decision"] = f"dessinée, pas dans ce plan ({phase}) : dite sans étiquette"
            elif typ == "action" and lem in actions: d["decision"] = {"action": actions[lem]}
            else: d["decision"] = None; exige.append(f"{lem} ({'chose' if typ == 'chose' else 'action'}, {d['t']:.1f} s)")
            carnet.append(d)
    if any(DANGER_EN.search(l["text"]) for l in lignes) and not f.get("insert_pic"):
        exige.append("conséquence dite sans insert au pic (fiche insert_pic + OBJET.inserts.pic)")
    if not f.get("autorite"): exige.append("aucune source à l'écran (fiche autorite)")
    return carnet, exige


DANGER_EN = re.compile(r"\b(slide\w*|crash\w*|stuck|hidden|gap|against|fire|burn\w*|dead|dies|fail\w*|leak\w*|lose|lost|hit\w*|blind|break\w*|crack\w*)\b", re.I)


def etiquettes(carnet, plans):
    """Étiquettes que le moteur pose lui-même : à la 1re mention, sur le mot, 1,8 s, jamais au-delà du plan, 2 à la fois au plus."""
    out = []
    for d in carnet:
        v = d["decision"]
        if d["type"] != "chose" or not isinstance(v, dict) or "ancre" not in v: continue
        p = next((p for p in plans if p["a"] <= d["t"] < p["b"]), plans[-1])
        a = d["t"] - 0.05; b = min(d["t"] + 1.8, p["b"] - 0.05)
        vis = [e for e in out if e["a"] < b and e["b"] > a]
        if len(vis) >= 2: vis[0]["b"] = a
        out.append({"ancre": v["ancre"], "texte": v.get("texte", d["cle"].upper()), "a": round(a, 3), "b": round(b, 3), "phase": p["type"]})
    return out


# ------------------------------------------------------------------ 2. découpage
def appuis(ligne, seg):
    """Indices des mots appuyés (ton.appui, un ou plusieurs mots) dans le segment."""
    cible = [norm(w) for w in str(ligne.get("ton", {}).get("appui", "")).split() if norm(w)]
    ws = [norm(m["w"]) for m in seg["mots"]]
    for i in range(len(ws)):
        if cible and ws[i:i + len(cible)] == cible: return list(range(i, i + len(cible)))
    for i, w in enumerate(ws):
        if cible and w == cible[0]: return [i]
    pleins = [i for i, w in enumerate(ws) if w not in VIDES and len(w) > 3]
    return [pleins[-1]] if pleins else [len(ws) - 1]


def sous_titres(segs, lignes):
    out = []
    for seg, l in zip(segs, lignes):
        ap = set(appuis(l, seg)); ms = seg["mots"]; groupes = [[]]
        for i, m in enumerate(ms):
            g = groupes[-1]
            if g and (len(g) >= 3 or re.search(r"[,.;:?!]$", ms[g[-1]]["w"]) or m["t"] - ms[g[-1]]["f"] > 0.25): groupes.append([]); g = groupes[-1]
            g.append(i)
        for j, g in enumerate(groupes):
            a = ms[g[0]]["t"]; b = ms[groupes[j + 1][0]]["t"] - 0.02 if j + 1 < len(groupes) else seg["b"] + 0.12
            txt = " ".join(f"*{ms[i]['w']}*" if i in ap else ms[i]["w"] for i in g).replace("* *", " ")
            out.append([round(a, 3), round(b, 3), txt])
    return out


def decouper(f, rep=None, ecrire=True):
    rep = rep or reperes(f); lignes = f["_script"]["lines"]; segs = rep["segments"]
    R = {s["role"]: [] for s in segs}
    for s, l in zip(segs, lignes): R[s["role"]].append((s, l))
    un = lambda r: R[r][0] if R.get(r) else None
    debut = lambda s: s["mots"][0]["t"] if s["mots"] else s["a"]
    fin_voix = segs[-1]["b"]
    ev = []; crans = []; J = f.get("jauge", {}); m0 = float(J.get("depart", 0.3))
    def E(nom, t, **k): ev.append({"name": nom, "t": round(t, 3), **k})
    # ouverture : le problème déjà en cours dès 0,25 s, un cran sur le mot appuyé
    so, lo = un("ouverture"); ia = appuis(lo, so)
    E("ouverture", 0.25, kind="net"); crans.append({"t": 0.25, "d": 0.07})
    ta = so["mots"][ia[0]]["t"] - 0.04; E("appui_ouverture", ta, kind="cran", mot=so["mots"][ia[0]]["w"]); crans.append({"t": ta, "d": 0.07})
    # croyance (plans B) : jouée à l'image, la menace ne recule pas
    croy = None
    if un("croyance"):
        sb = R["croyance"][0][0]; sb2 = R["croyance"][-1][0]; lb = R["croyance"][0][1]; ib = appuis(lb, sb)
        croy = [debut(sb) + 0.3, sb["mots"][ib[-1]]["f"] + 0.3]; E("croyance", croy[0], kind="etat"); E("appui_croyance", sb["mots"][ib[0]]["t"] - 0.04, kind="etat", mot=sb["mots"][ib[0]]["w"])
    # mécanisme (coupe) sur « But »
    sc, lc = un("mecanisme"); ic = appuis(lc, sc); sc_fin = R["mecanisme"][-1][0]["b"]
    rev = [debut(sc) + 0.6, sc["mots"][ic[0]]["t"] + 0.2]
    E("coupe", debut(sc) - 0.08, kind="volet"); E("revele", rev[0], kind="etat"); tc = sc["mots"][ic[0]]["t"] - 0.04
    def crans_vers_pic(seg, apres, pic, nom):
        """Crans sur les mots pleins avant le pic, espacés d'au moins 0,7 s (chacun doit se voir), puis le contact et le pic."""
        pleins = [m for m in seg["mots"] if apres < m["t"] < pic - 0.5 and norm(m["w"]) not in VIDES and len(norm(m["w"])) > 3]
        espaces = []
        for m in pleins:
            if not espaces or m["t"] - espaces[-1]["t"] >= 0.7: espaces.append(m)
        pleins = espaces[:3]
        reste = 1.0 - (m0 + sum(c["d"] for c in crans)); part = reste * 0.6 / max(1, len(pleins))
        for j, m in enumerate(pleins): E(f"{nom}{j + 1}", m["t"] - 0.04, kind="cran", mot=m["w"]); crans.append({"t": m["t"] - 0.04, "d": round(part, 3)})
        crans.append({"t": pic - 0.25, "d": round(reste * 0.4, 3)}); E("touche", pic - 0.25, kind="cran"); E("pic", pic, kind="net")
    if un("montee"):
        E("appui_mecanisme", tc, kind="cran", mot=sc["mots"][ic[0]]["w"]); crans.append({"t": tc, "d": 0.08})
        sd, ld = un("montee"); idd = appuis(ld, sd)
        pic = sd["mots"][idd[0]]["t"] - 0.04
        crans_vers_pic(sd, -1, pic, "monte")
        creux_a = max(pic - 5.0, min(debut(sd) - 0.1, pic - 3.0))
    else:                                                 # pas de montée : le pic tombe dans la coupe, sur le mot appuyé du mécanisme
        sl, ll = R["mecanisme"][-1]; il = appuis(ll, sl)
        pic = sl["mots"][il[0]]["t"] - 0.04; rev[1] = min(rev[1], pic - 0.3)
        crans_vers_pic(sl, rev[0], pic, "monte")
        creux_a = max(pic - 5.0, min(debut(sc) - 0.1, pic - 3.0))
    E("creux", creux_a, kind="ambiance")
    # geste et résultat
    se, le = un("geste"); ie = appuis(le, se)
    ge_a = debut(se) - 0.08
    if un("resultat"):                                    # le geste a sa phrase, le résultat la sienne : il se fait pendant qu'elle est dite
        sr, lr = un("resultat"); ir = appuis(lr, sr)
        r0 = debut(sr) - 0.08; r1 = max(sr["mots"][ir[-1]]["f"] + 0.25, fin_voix - 1.1)
        geste = [ge_a + 0.1, r0]; anim = [r0 + 0.25, r1]
    else:
        r1 = max(se["mots"][ie[-1]]["f"] + 0.25, fin_voix - 1.1); r0 = ge_a + 0.25
        geste = [ge_a + 0.1, r1]; anim = [r1 - 0.4, r1]
    dur = round(max(fin_voix + 0.45, r1 + 0.6), 2)
    if r1 < dur - 1.5: anim[1] = r1 = dur - 1.5
    E("geste", ge_a + 0.1, kind="etat"); E("resultat", r1, kind="net"); E("carton", r1 + 0.05, kind="texte")
    if un("resultat"): E("resultat_debut", anim[0], kind="etat")
    # T5 : une fenêtre de 5 s sans changement d'état reçoit un cran discret (le mot le plus long de la fenêtre)
    etats = lambda: sorted(e["t"] for e in ev if e["kind"] in ("cran", "etat", "net", "volet"))
    tous = [m for s in segs for m in s["mots"]]
    ajouts = []
    for w0 in range(0, int(dur // 5) + 1):
        a, b = w0 * 5, min(dur, w0 * 5 + 5)
        if b - a < 2.5 or any(a <= t < b for t in etats()): continue
        cand = [m for m in tous if a <= m["t"] < b]
        if cand:
            m = max(cand, key=lambda m: len(norm(m["w"]))); t = m["t"] - 0.04
            E(f"cran_t5_{w0}", t, kind="cran", mot=m["w"]); crans.append({"t": t, "d": 0.03}); ajouts.append(f"{a}-{b} s : cran ajouté sur « {m['w']} »")
    crans.sort(key=lambda c: c["t"])
    # plans
    cut = lambda s: round(debut(s) - 0.08, 3)
    plans = [{"id": "A", "type": "ouverture", "a": 0.0}]
    if un("croyance"): plans.append({"id": "B", "type": "croyance", "a": cut(R["croyance"][0][0])})
    plans.append({"id": "C", "type": "mecanisme", "a": cut(sc)})
    if un("montee"): plans.append({"id": "D", "type": "montee", "a": cut(un("montee")[0])})
    plans.append({"id": "E", "type": "geste", "a": ge_a})
    for p, q in zip(plans, plans[1:] + [{"a": dur}]): p["b"] = q["a"]
    Z = {"ouverture": lambda p: [[p["a"], 1.06], [p["b"], 1.13]],
         "croyance": lambda p: [[p["a"], 1.0], [p["a"] + 1.2, 0.9], [p["b"], 0.9]],
         "mecanisme": lambda p: [[p["a"], 1.0], [p["b"], 1.05]] if un("montee") else [[p["a"], 1.0], [pic - 0.1, 1.08], [p["b"], 1.08]],
         "montee": lambda p: [[p["a"], 1.0], [max(p["a"], creux_a + 0.8), 1.02], [pic - 0.1, 1.14], [p["b"], 1.14]],
         "geste": lambda p: [[p["a"], 1.06], [r1, 1.0], [p["b"], 0.98]]}
    for p in plans: p["zoom"] = [[round(t, 3), z] for t, z in Z[p["type"]](p)]
    lumiere = [[0, 1], [creux_a, 1], [creux_a + 0.8, 0.58], [pic - 0.05, 0.5], [pic + 0.02, 1], [dur, 1]]
    if creux_a < plans[-2]["a"]: lumiere = [[0, 1], [creux_a, 1], [creux_a + 0.8, 0.62], [pic - 0.05, 0.5], [pic + 0.02, 1], [dur, 1]]
    q = f.get("question"); sb0 = next((p["a"] for p in plans if p["type"] == "croyance"), plans[1]["a"])
    D = {"id": f.get("id"), "dur": dur, "plans": plans, "coupes": [p["a"] for p in plans[1:]], "events": sorted(ev, key=lambda e: e["t"]),
         "menace": {"depart": m0, "crans": crans}, "lumiere": [[round(a, 3), b] for a, b in lumiere], "pic": round(pic, 3),
         "apres_pic": ge_a, "creux": [round(creux_a, 3), round(pic, 3)], "resultat": [round(r0, 3), round(r1, 3)], "resultat_anim": [round(anim[0], 3), round(anim[1], 3)],
         "croyance": [round(x, 3) for x in croy] if croy else None, "revele": [round(x, 3) for x in rev], "geste": [round(geste[0], 3), round(geste[1], 3)],
         "jauge": {"nom": J.get("nom", "DANGER"), "a": 0.1, "b": round(r1 + 0.3, 3), "seuil": float(J.get("seuil", 0.25))},
         "textes": {"question": {"texte": q, "a": 0.15, "b": round(sb0 + 0.2, 3)} if q else None,
                    "autorite": {"texte": f["autorite"], "a": round(plans[[p["type"] for p in plans].index("mecanisme")]["a"] + 0.6, 3),
                                 "b": round(plans[[p["type"] for p in plans].index("mecanisme")]["b"], 3)} if f.get("autorite") else None,
                    "carton": {"lignes": f["carton"], "a": round(r1 + 0.05, 3)} if f.get("carton") else None,
                    "sous_titres": sous_titres(segs, lignes)},
         "voix_fin": fin_voix, "ajouts_t5": ajouts, "nuit_forte": bool(f.get("nuit_forte")),
         "jour": bool(f.get("jour")), "sous_titres_y": f.get("sous_titres_y")}   # facultatifs (nouvelle forme, h 19/11) : décor de jour sans nuit, sous-titres dans le tiers haut
    carnet, exige = chef(f, segs, lignes)
    for d in carnet:                                      # chaque verbe d'action devient un événement sur son mot (mouvement + bruit)
        if d["type"] == "action" and isinstance(d["decision"], dict) and d["decision"].get("action"):
            D["events"].append({"name": "act_" + d["decision"]["action"], "t": round(d["t"] - 0.04, 3), "kind": "action", "mot": d["mot"]})
    D["events"].sort(key=lambda e: e["t"])
    D["carnet"] = carnet; D["exige"] = exige; D["textes"]["etiquettes"] = etiquettes(carnet, plans)
    D["controles"] = controles(D, f)
    if ecrire:
        json.dump(D, open(os.path.join(f["_dir"], "decoupage.json"), "w"), indent=1, ensure_ascii=False)
        imprimer(D)
    return D


def controles(D, f):
    """Chaque règle du moteur, vérifiée sur le découpage. Retour : liste de (règle, ok, constat)."""
    dur = D["dur"]; P = {p["type"]: p for p in D["plans"]}; c = []
    ok = lambda r, b, s: c.append([r, bool(b), s])
    m = P.get("mecanisme"); ok("R-coupe", m and m["a"] < 15, f"coupe de l'objet à {m['a']:.2f} s" if m else "pas de coupe")
    papa = f.get("papa"); ok("R-nuit", papa is None or papa >= 15, "aucune mascotte" if papa is None else f"papa à {papa} s (≥ 15 s)")
    et = sorted(e["t"] for e in D["events"] if e["kind"] in ("cran", "etat", "net", "volet"))
    vides = [f"{a}-{min(dur, a + 5):.0f}" for a in range(0, int(dur), 5) if min(dur, a + 5) - a >= 2.5 and not any(a <= t < a + 5 for t in et)]
    ok("R-cran", not vides, "un changement d'état par fenêtre de 5 s" + (f" ; {len(D['ajouts_t5'])} ajouté(s)" if D["ajouts_t5"] else "") if not vides else f"fenêtres vides : {vides}")
    cr = D["creux"][1] - D["creux"][0]; ok("R-creux", 3.0 <= cr <= 5.0 + 1e-6, f"creux {cr:.1f} s avant le pic à {D['pic']:.2f} s (3-5 s)")
    r0, r1 = D["resultat"]; ok("R-fin", 0.82 <= r0 / dur <= 0.88 and dur - r1 <= 1.5 + 1e-6, f"résultat commence à {100 * r0 / dur:.0f} % (82-88), acquis à {r1:.2f} s, fin {dur - r1:.2f} s après (≤ 1,5)")
    ok("R-jauge", D["jauge"]["a"] <= 0.1 and D["jauge"]["b"] >= r1, f"jauge {D['jauge']['a']}-{D['jauge']['b']} s")
    q = D["textes"]["question"]; ok("R-textes", (not q or len(q["texte"].split()) <= 5) and all(len(s[2].replace('*', '')) <= 28 for s in D["textes"]["sous_titres"]),
                                    f"question {len(q['texte'].split()) if q else 0} mots ; sous-titre le plus long {max(len(s[2].replace('*', '')) for s in D['textes']['sous_titres'])} car.")
    ok("Chef", not D.get("exige"), "chaque mot concret a son image" if not D.get("exige") else f"{len(D['exige'])} détail(s) exigé(s) : " + " ; ".join(D["exige"]))
    d0, d1 = json.load(open(os.path.join(RACINE, "editorial", "en_vigueur.json"), encoding="utf-8"))["reperes"]["film"]["duree_s"]
    ok("Recette durée", d0 <= dur <= d1, f"{dur:.1f} s (repère {d0:g} à {d1:g} s, editorial/en_vigueur.json → reperes.film ; écart signalé, pas bloquant)")
    return c


def imprimer(D):
    print(f"== découpage {D['id']} · {D['dur']:.2f} s")
    for p in D["plans"]: print(f"  plan {p['id']} {p['type']:9s} {p['a']:6.2f}-{p['b']:6.2f}  zoom {p['zoom'][0][1]}→{p['zoom'][-1][1]}")
    for e in D["events"]: print(f"    {e['t']:6.2f} {e['kind']:8s} {e['name']}" + (f"  « {e['mot']} »" if e.get("mot") else ""))
    for d in D.get("carnet", []):
        v = d["decision"]; v = v if isinstance(v, str) else (f"étiquette « {v.get('texte')} »" if v and "ancre" in v else (f"action {v.get('action')}" if v else "— EXIGÉ"))
        print(f"    chef {d['t']:6.2f} {d['type']:6s} {d['dit']:18s} → {v}")
    for r, b, s in D["controles"]: print(f"  {'ok  ' if b else 'ÉCHEC'} {r:14s} {s}")


# ------------------------------------------------------------------ 3. film
GABARIT = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>{id} · moteur réalisateur</title>
<style>html,body{{margin:0;background:#000}}canvas{{display:block}}</style></head><body>
<!-- Écrit par tools/moteur_realisateur.py film : NE PAS RETOUCHER À LA MAIN (changer la fiche, l'objet ou le moteur). -->
<canvas id="c" width="1080" height="1920"></canvas>
<script>const cv = document.getElementById('c'); let g = cv.getContext('2d'); const TAU = Math.PI * 2;</script>
<script src="{univers}"></script>
<script>window.DECOUPAGE = {decoupage};</script>
<script src="{runtime}"></script>
<script src="{objet}"></script>
<script>REALISATEUR.demarrer();</script>
</body></html>"""


def film(f):
    D = json.load(open(os.path.join(f["_dir"], "decoupage.json"))); rel = lambda p: os.path.relpath(p, f["_dir"])
    html = GABARIT.format(id=f.get("id"), univers=rel(f"{RACINE}/tools/univers_canvas.js"), runtime=rel(f"{RACINE}/tools/realisateur_canvas.js"),
                          decoupage=json.dumps(D, ensure_ascii=False), objet=rel(f["_chemin"](f["objet"])))
    out = os.path.join(f["_dir"], "film_moteur.html"); open(out, "w").write(html); print(out); return out


# ------------------------------------------------------------------ 4. son
def son(f, sortie=None):
    sys.path.insert(0, os.path.join(RACINE, "tools"))
    import numpy as np
    from son_canvas import SR, lire, bande, courbe, rms, db, boucle, poser, ducking, ecrire
    from banque_sons import profil
    D = json.load(open(os.path.join(f["_dir"], "decoupage.json"))); S = f.get("son", {})
    banque = json.load(open(BANQUE)) if os.path.exists(BANQUE) else {}
    def source(spec):
        """« nom » (banque, calé sur l'attaque mesurée) ou « chemin[@a-b] » sous /mnt/project-files/son."""
        nom, _, plage = spec.partition("@"); a, b = (plage.split("-") + [None])[:2] if plage else (0, None)
        fich = banque[nom]["fichier"] if nom in banque else (nom if os.path.isabs(nom) else f"{SON}/{nom}")
        prof = banque.get(nom) or next((v for v in banque.values() if v.get("fichier") == fich), None) or profil(fich) or {}
        att = (prof.get("attaques_s") or [prof.get("pic_s", 0)])[0]      # caler sur l'ATTAQUE mesurée, pas sur le début du fichier
        return lire(fich), float(a or 0), (float(b) if b else None), att
    N = int(SR * D["dur"]); T = np.arange(N) / SR; fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    t = {e["name"]: e["t"] for e in D["events"]}; pic = D["pic"]; ca = D["creux"][0]; r1 = D["resultat"][1]; ge = D["apres_pic"]
    VOIX_DB = -15; R0 = VOIX_DB - 21
    bruit = np.zeros((N, 2))                               # bruitages discrets : baissés sous la voix, contrairement aux sons nets
    vx = lire(os.path.join(f["_dir"], "voix_montee.wav") if not f["voix"].get("montee") else f["_chemin"](f["voix"]["montee"]), mono=True)[:N]
    vx = np.pad(vx, (0, N - len(vx)))
    def plafond(x, cap_db=-10, libre=None):
        """Un son net ne couvre jamais un mot : trame par trame (50 ms), pendant que la voix parle, il reste ≥ 10 dB sous elle,
        sauf dans la fenêtre `libre` (l'éclat du pic). Paire 2 : le souffle de voiture d'ouverture à −3 dB masquait « but a car »."""
        h = int(0.05 * SR); n = len(x) // h; gs = np.ones(n)
        seuil = 0.1 * np.sqrt(np.mean(vx[np.abs(vx) > 0.01] ** 2))
        for i in range(n):
            if libre and libre[0] <= i * h / SR < libre[1]: continue
            v = np.sqrt(np.mean(vx[i * h:(i + 1) * h] ** 2)); l = np.sqrt(np.mean(x[i * h:(i + 1) * h] ** 2))
            if v > seuil and l > 0: gs[i] = min(1.0, v / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB) * db(cap_db) / l)
        gs = np.minimum(gs, np.minimum(np.r_[gs[1:], 1], np.r_[1, gs[:-1]]))   # descend une trame avant le mot, remonte une trame après
        return x * np.interp(np.arange(len(x)), np.arange(n) * h + h / 2, gs)[:, None]
    def net(spec, at, gain, hp=None, piste=None, libre=None):
        cible = fx if piste is None else piste; tmp = np.zeros_like(cible)
        x, a, b, att = source(spec)
        if hp: x = bande(x, hp, None)
        if a: poser(tmp, x, at, a, b, gain, fi=0.55, fo=0.6)                 # plage choisie à la main (une montée) : entrée lente, le mot passe d'abord
        else:
            a0 = max(0.0, att - 0.03); depart = at - (att - a0)               # 30 ms avant l'attaque, pas la longue entrée du fichier
            if depart < 0: a0 -= depart; depart = 0.0
            poser(tmp, x, depart, a0, b, gain, fi=0.003, fo=0.1)
        cible += plafond(tmp, libre=libre) if piste is None else tmp
    # ambiance : dès 0,0 s, baisse dans le creux, revient au pic
    x, a, b, _ = source(S.get("ambiance", "moteur_hum")); x = bande(x, 35, 400)
    lg = len(x) / SR; hum = boucle(x, min(2.0, lg * 0.1), min(lg, 30.0), N, xf=0.5); hum /= rms(hum)
    amb += hum * courbe([(0, R0), (ca, R0), (ca + 0.6, R0 - 6), (pic - 0.05, R0 - 8), (pic + 0.1, R0 - 2), (D["dur"] - 0.4, R0 - 4), (D["dur"], -60)], T)[:, None]
    # nets : 2-3 moments clés
    if S.get("ouverture"): net(S["ouverture"], t["ouverture"], -3, 250)
    for spec in S.get("pic", ["impact_blow", "gear_lock_tap"]): net(spec, pic, 4 if "@" not in spec else -6, None if "@" in spec else 900, libre=(pic - 0.1, pic + 0.45))
    for spec in S.get("resultat", ["gear_lock", "gear_lock_tap"]): net(spec, r1, 4, 700)
    # bruitages discrets sur les autres crans, souffle sur le volet de la coupe
    for e in D["events"]:
        if e["kind"] in ("cran", "etat", "action") and e["name"] not in ("croyance",) and abs(e["t"] - pic) > 0.4:
            spec = S.get("actions", {}).get(e["name"][4:]) if e["kind"] == "action" else None
            net(spec or S.get("pas", "cloth_slide"), e["t"], -16 if e["kind"] == "cran" else -13, 250, bruit)
    if S.get("revele"): net(S["revele"], t["revele"], -8, 400, bruit)
    if "coupe" in t: net(S.get("volet", "fast_whoosh"), t["coupe"] - 0.25, -20, 600, bruit)
    # musique : Vastness ≈ −20 dB sous la voix, se retire dans le creux, coupée au pic, revient au carton
    m = lire(MUSIQUE); o = int(20 * SR); m = m[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m); MB = VOIX_DB - 22   # −22 avant le ducking de −4 sous la voix : ≈ −20 mesuré dans les respirations
    musq = m * courbe([(0, -80), (0.5, -80), (2.0, MB), (ca, MB), (ca + 0.8, MB - 6), (pic - 0.1, MB - 8), (pic + 0.2, -80), (ge, -80),
                       (ge + 0.8, MB), (r1 + 0.3, MB), (r1 + 0.9, MB + 4), (D["dur"] - 0.5, MB + 4), (D["dur"], -55)], T)[:, None]
    ducking(musq, amb, vx, amb_db=-5, fx_db=-6)
    ducking(bruit, np.zeros_like(bruit), vx, amb_db=-6, fx_db=0); fx += bruit
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm; mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    for nom, a0, a1 in [("ouverture", 0.2, 0.6), ("pic", pic, pic + 0.6), ("résultat", r1, r1 + 0.15), ("ambiance", 1, 3), ("creux", pic - 1.5, pic - 0.2)]:
        print(f"  {nom:10s} fx {mes(a0, a1, fx):6.1f} · amb {mes(a0, a1, amb):6.1f} · mus {mes(a0, a1, musq):6.1f} dB / voix")
    sortie = sortie or os.path.join(f["_dir"], "mix.wav"); ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.6:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie); return sortie


# ------------------------------------------------------------------ 5. contrôle, aveugle
def controle(f, export):
    D = json.load(open(os.path.join(f["_dir"], "decoupage.json"))); res = 0
    for r, b, s in D["controles"]: print(f"  {'ok  ' if b else 'ÉCHEC'} {r:14s} {s}")
    res |= subprocess.run([sys.executable, f"{RACINE}/tools/contraste_pic.py", export, str(D["pic"]), "--json", os.path.join(f["_dir"], "contraste.json")]).returncode
    try:
        import faster_whisper  # noqa: F401
        sp = [sys.executable, f"{RACINE}/tools/spectateur.py", export, "--voix", os.path.join(f["_dir"], "voix_montee.wav"),
              "--script", f["_chemin"](f["script"]), "--sortie", os.path.join(f["_dir"], "spectateur"), "--sans-emotion"]
        try: import torch  # noqa: F401
        except ImportError: sp.append("--sans-evenements")   # détecteur de sons absent (torch) : le reste du spectateur tourne
        subprocess.run(sp)
    except ImportError: print("  spectateur.py : dépendances absentes (pip install faster-whisper soundfile), non lancé")
    return res


def aveugle(dossier, cle_json, films):
    """Copies anonymes A, B… (ordre tiré au hasard) dans DOSSIER ; la clé va dans CLE_JSON, hors du dossier que h ouvre."""
    os.makedirs(dossier, exist_ok=True); lettres = "ABCDEFGH"; ordre = films[:]; random.SystemRandom().shuffle(ordre)
    cle = {}
    for l, src in zip(lettres, ordre): shutil.copy(src, os.path.join(dossier, f"{l}.mp4")); cle[l] = src
    json.dump(cle, open(cle_json, "w"), indent=1)
    print(f"{len(films)} films anonymes dans {dossier} ; clé : {cle_json} (ne pas montrer à h)")


# ------------------------------------------------------------------ tests
def test():
    """Un script synthétique de 5 phrases aux timings du tapis : toutes les règles doivent passer, et un T5 vide est comblé."""
    lignes = [{"key": "hook", "text": "That second mat isn't locked to anything on your floor.", "ton": {"appui": "locked"}},
              {"key": "belief", "text": "Every winter, I'd lay my rubber mat right over the old one.", "ton": {"appui": "right over"}},
              {"key": "but", "text": "But that little post on the floor can only hold one mat.", "ton": {"appui": "one"}},
              {"key": "reveal", "text": "So the top one slides a bit every time you brake, until it's up against the gas pedal.", "ton": {"appui": "gas pedal"}},
              {"key": "geste", "text": "Pull the old mat out, and hook the winter one on that post.", "ton": {"appui": "hook"}}]
    def seg(key, a, texte, pas=0.3):
        ws = texte.split(); return {"key": key, "a": a, "b": a + pas * len(ws), "mots": [{"w": w, "t": round(a + i * pas, 2), "f": round(a + (i + 0.9) * pas, 2)} for i, w in enumerate(ws)]}
    segs = [seg("hook", 0.06, lignes[0]["text"]), seg("belief", 4.0, lignes[1]["text"]), seg("but", 8.9, lignes[2]["text"]),
            seg("reveal", 12.9, lignes[3]["text"], 0.28), seg("geste", 19.0, lignes[4]["text"], 0.27)]
    rl = roles(lignes)
    for s, r in zip(segs, rl): s["role"] = r
    f = {"id": "test", "_script": {"lines": lignes}, "jauge": {"nom": "GAP", "depart": 0.3}, "question": "WHAT HOLDS THIS MAT?"}
    D = decouper(f, {"segments": segs}, ecrire=False); echecs = 0
    def verif(nom, cond):
        nonlocal echecs; print(f"  {'ok' if cond else 'ÉCHEC'}  {nom}"); echecs += not cond
    verif("rôles", rl == ["ouverture", "croyance", "mecanisme", "montee", "geste"])
    verif("appui multi-mots « gas pedal »", appuis(lignes[3], segs[3]) == [16, 17])
    verif("pic sur « gas »", abs(D["pic"] - (segs[3]["mots"][16]["t"] - 0.04)) < 1e-6)
    verif("coupe sur « But »", abs(D["plans"][2]["a"] - (8.9 - 0.08)) < 1e-6 and D["plans"][2]["type"] == "mecanisme")
    verif("menace atteint 1 au pic", abs(D["menace"]["depart"] + sum(c["d"] for c in D["menace"]["crans"] if c["t"] <= D["pic"]) - 1.0) < 0.05)
    verif("toutes les règles du découpage passent (hors chef)", all(b for r, b, s in D["controles"] if r not in ("Recette durée", "Chef")))
    verif("sans ancres, le chef refuse : « mat » exige une image", any("mat" in e for e in D.get("exige", [])))
    verif("mot appuyé en orange", any("*locked*" in s[2] for s in D["textes"]["sous_titres"]))
    verif("question ≤ 5 mots", len(D["textes"]["question"]["texte"].split()) <= 5)
    print(f"== {echecs} échec(s)"); return echecs


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"): print(__doc__); return
    if a[0] == "--test": sys.exit(1 if test() else 0)
    if a[0] == "aveugle": aveugle(a[1], a[2], a[3:]); return
    f = charger(a[1])
    if a[0] == "voix": voix(f)
    elif a[0] == "decouper": D = decouper(f); sys.exit(0 if all(b for r, b, s in D["controles"] if r != "Recette durée") else 1)
    elif a[0] == "film": film(f)
    elif a[0] == "son": son(f)
    elif a[0] == "controle": sys.exit(controle(f, a[2]))
    elif a[0] == "tout":
        if f["voix"].get("mp3") and not f["voix"].get("reperes"): voix(f)
        decouper(f); html = film(f); d = f["_dir"]
        subprocess.run(["node", f"{RACINE}/tools/rendu_html.mjs", html, f"{d}/muet.mp4", "--timeline", f"{d}/timeline.json"], check=True)
        mix = son(f); nom = f.get("nom_export", "Moteur")
        subprocess.run(["bash", f"{RACINE}/tools/export.sh", f"{d}/muet.mp4", mix, nom, f"{d}/export", d], check=True)
        controle(f, f"{d}/export/{nom}_Instagram.mp4")
    else: print(__doc__); sys.exit(2)


if __name__ == "__main__":
    main()
