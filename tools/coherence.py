#!/usr/bin/env python3
"""Un chiffre, un endroit : contrôle que le dépôt ne dit pas deux choses sur la même règle.

  python3 tools/coherence.py            # 0 = aucune contradiction ; 1 = la liste, avec le fichier fautif
  python3 tools/coherence.py --essai    # prouve que chaque contrôle sait échouer (contradictions injectées en mémoire)

À lancer avant toute fusion qui touche une règle, la recette, le rythme, le créneau, le verrou ou la file des sujets
(CLAUDE.md). Né du ménage du 8/12/2026 : la durée d'un Reel s'écrivait en quatre versions, le rythme en quatre, le
calendrier proposait deux créneaux sur trois hors du créneau en vigueur, et sept sorties sur neuf étaient parties
verrou levé sans être comptées.

Où chaque chose s'écrit, une seule fois :
  - repère de mots, de phrases et de durée d'un Reel : editorial/en_vigueur.json → reperes.film (la recette le cite, les outils le lisent) ;
  - rythme de sortie                      : config/publication.json → rythme ;
  - créneau par défaut et raison hors créneau : config/publication.json → creneau_defaut (R28) ;
  - ce que le verrou exige, à quel moment et sur quelle preuve : editorial/regles_film.json → champ « verrou » de chaque
    règle (objet : moment, preuve, bloque, controle, verifie) ; les secondes des relances, du payoff, de l'ouverture
    et de la sortie du hook : editorial/en_vigueur.json → reperes.film.fenetres ;
  - champ d'application du verrou de sortie et règle de baisse : config/publication.json → verrou_sortie, baisse ;
  - passages outre                        : mesures/passages_outre.csv (tools/passages_outre.py, écrit par tools/export.sh) ;
  - sujets déjà en épisode                : dossiers episodes/ et « deja_episodes » de sujets/file_sujets.json ;
  - seuils du verdict du lot, repères de rétention, médianes du compte, bandes du pronostic, pilotes hors lot :
    editorial/en_vigueur.json → reperes.mesure (la recette et l'hypothèse les citent, les outils de mesure les lisent).

Contrôles :
  repère   en_vigueur.json, recette.md (étape 6) et moteur_scripts.py disent le même nombre de mots et la même durée ;
  rythme   aucun autre fichier n'écrit un nombre de Reels par jour différent de la config ;
  créneau  R28, la recette et en_vigueur.json citent le créneau de la config ; le calendrier ne propose rien en dehors ;
  sorties  aucune sortie hors créneau sans raison écrite depuis l'entrée en vigueur (tools/creneau.py) ;
  règles   chaque règle dit son moment et sa preuve ; toute preuve autre qu'une déclaration a son contrôle dans
           tools/verrou_regles.py ; R03, R14 et la recette citent les secondes de reperes.film.fenetres ;
  config   plus de calendrier A, B, C ni de palier ; verrou_sortie et baisse présents ; heure par défaut dans le créneau ;
  promesses  entre deux Reels V2 sortis à la suite, le second est celui que le premier a promis (R30) ;
  sujets   aucun sujet libre de la file n'a déjà son épisode sans être marqué ;
  journal  tout statut.json qui dit « SANS_VERROU » a sa ligne dans mesures/passages_outre.csv.
  mesure   la recette (« Verdict de la V2 », « Les vérifications ») et l'hypothèse de en_vigueur.json citent les seuils
           de reperes.mesure ; tools/double_lecture.py lit le seuil de percée au lieu de l'écrire ; tools/vue_reels.py ne
           compte plus le rythme en jour de New York ; un épisode de la chaîne fixe est un pilote, hors du lot ;
  outils   aucun outil de tools/ ou de studio/ n'écrit en dur une durée ou un nombre de mots visés pour un Reel qui
           diffère du repère (« 24-27 s », « 55-72 words », DUR = (30, 45)…) ; moteur_scripts.py, moteur_realisateur.py,
           check_script.py et lint_episode.py lisent reperes.film. Hors champ, avec la raison : les outils de la
           chaîne longue FR (*_long*) et les tranches d'analyse de double_lecture.py.
Ce script ne juge pas si une règle est bonne : il vérifie qu'elle n'est écrite qu'une fois, ou partout pareil.
"""
import copy, glob, json, os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, "tools"))
P = lambda *a: os.path.join(RACINE, *a)
lire = lambda *a: open(P(*a), encoding="utf-8").read()
MOMENTS = ("export", "sortie", "export et sortie")
PREUVES = ("mesure", "verdict", "fichier", "declaration")


def c_repere(env, recette, moteur):
    out = []
    rep = (env.get("reperes") or {}).get("film")
    if not rep:
        return ["editorial/en_vigueur.json : « reperes.film » absent (mots, duree_s)"]
    mots, duree = tuple(rep["mots"]), tuple(rep["duree_s"])
    m = re.search(r"repère (\d+)-(\d+) mots, (\d+)-(\d+) s", recette)
    if not m:
        out.append("editorial/recette.md : étape 6 sans « repère N-M mots, N-M s »")
    else:
        if (int(m[1]), int(m[2])) != mots:
            out.append(f"editorial/recette.md dit {m[1]}-{m[2]} mots, en_vigueur.json dit {mots[0]}-{mots[1]}")
        if (int(m[3]), int(m[4])) != duree:
            out.append(f"editorial/recette.md dit {m[3]}-{m[4]} s, en_vigueur.json dit {duree[0]}-{duree[1]}")
    ph = tuple(rep.get("phrases") or ())
    m = re.search(r"soit (\d) ou (\d) phrases", recette)
    if not ph:
        out.append("editorial/en_vigueur.json : « reperes.film.phrases » absent (nombre de phrases d'un Reel)")
    elif not m:
        out.append("editorial/recette.md : « La structure type » sans « soit N ou M phrases »")
    elif (int(m[1]), int(m[2])) != ph:
        out.append(f"editorial/recette.md dit {m[1]} ou {m[2]} phrases, en_vigueur.json dit {ph[0]} ou {ph[1]}")
    for r in env.get("regles", []):
        for a, b in re.findall(r"(\d+)\s*-\s*(\d+) mots", r):
            if (int(a), int(b)) != mots:
                out.append(f"editorial/en_vigueur.json → regles : « {a}-{b} mots » (repère : {mots[0]}-{mots[1]}) dans « {r[:50]}… »")
        for a in re.findall(r">\s*(\d+) mots", r):
            if int(a) != mots[1]:
                out.append(f"editorial/en_vigueur.json → regles : « > {a} mots » (repère : {mots[1]} au plus) dans « {r[:50]}… »")
    if re.search(r"^MOTS_MIN\s*,\s*MOTS_MAX[^\n]*=\s*\d", moteur, re.M) or 'reperes"]["film"]' not in moteur:
        out.append("tools/moteur_scripts.py : bornes de mots écrites en dur au lieu de lire en_vigueur.json → reperes.film")
    return out


def c_rythme(env, cfg, vue):
    out = []
    ry = cfg.get("rythme") or {}
    if "max_par_jour" not in ry:
        return ["config/publication.json : « rythme.max_par_jour » absent"]
    mx = ry["max_par_jour"]
    if "rythme_max_jour" in env:
        out.append("editorial/en_vigueur.json : « rythme_max_jour » réécrit le rythme (il s'écrit dans config/publication.json → rythme)")
    textes = list(env.get("regles", [])) + [env.get("rythme_note", "")]
    for t in textes:
        for n in re.findall(r"(\d+)\s*(?:Reels?|reels?|sorties?|films?)?\s*(?:par jour|/\s*jour)", t):
            if int(n) != mx:
                out.append(f"editorial/en_vigueur.json : « {n} par jour » (config : {mx}) dans « {t[:50]}… »")
    if "rythme_max_jour" in vue:
        out.append("tools/vue_reels.py lit encore « rythme_max_jour » dans en_vigueur.json")
    return out


def c_creneau(cfg, regles, textes, planning):
    out = []
    c = cfg.get("creneau_defaut")
    if not c:
        return ["config/publication.json : « creneau_defaut » absent"]
    de, a = int(c["de"][:2]), int(c["a"][:2])
    r28 = next((r["regle"] for r in regles if r["id"] == "R28"), "")
    m = re.search(r"entre (\d+) h et (\d+) h", r28)
    if not m or (int(m[1]), int(m[2])) != (de, a):
        out.append(f"editorial/regles_film.json R28 ne cite pas le créneau de la config ({de} h à {a} h)")
    for nom, t in textes.items():
        for x, y in re.findall(r"(\d{1,2})\s*-\s*(\d{1,2}) h Bruxelles", t):
            if (int(x), int(y)) != (de, a):
                out.append(f"{nom} : « {x}-{y} h Bruxelles » (config : {de}-{a} h)")
    if "dans_creneau(" not in planning or 'cfg["rythme"]' not in planning:
        out.append("tools/planning.py ne lit pas son calendrier dans config → rythme, ou ne le passe pas par creneau_defaut (dans_creneau)")
    return out


def c_sorties(lignes):
    return [f"episodes/{ep}/statut.json : sortie hors créneau ({d}) sans « heure_hors_creneau »"
            for ep, v, d in lignes if v == "hors créneau, sans raison"]


def c_regles(regles, code, env, recette):
    """Chaque règle dit quand et sur quelle preuve le verrou l'applique ; une preuve autre qu'une déclaration a son
    contrôle dans tools/verrou_regles.py (code = ses CONTROLES) ; les secondes de R03 et R14 sont celles des repères."""
    out = []
    ids = [r["id"] for r in regles]
    attendu = [f"R{i:02d}" for i in range(1, len(ids) + 1)]
    if ids != attendu:
        out.append(f"editorial/regles_film.json : ids {ids} (attendu R01 à R{len(ids):02d}, une fois chacun, dans l'ordre)")
    for r in regles:
        v = r.get("verrou")
        if not isinstance(v, dict) or v.get("moment") not in MOMENTS or v.get("preuve") not in PREUVES \
                or v.get("bloque") is not True or not v.get("controle") or not v.get("verifie"):
            out.append(f"editorial/regles_film.json {r['id']} : champ « verrou » incomplet (moment, preuve, bloque, controle, verifie) : {v!r}"[:230])
            continue
        if v["preuve"] != "declaration" and r["id"] not in code:
            out.append(f"editorial/regles_film.json {r['id']} : preuve « {v['preuve']} » sans contrôle dans tools/verrou_regles.py (CONTROLES) : une règle sans code est une intention")
        if v["preuve"] == "declaration" and r["id"] in code:
            out.append(f"editorial/regles_film.json {r['id']} : dite « declaration » alors que tools/verrou_regles.py la contrôle")
        if "AVIS NON BLOQUANT" in r["regle"]:
            out.append(f"editorial/regles_film.json {r['id']} : le texte dit « avis non bloquant », la V2 n'a que des règles qui bloquent")
    for rid in sorted(set(code) - set(ids)):
        out.append(f"tools/verrou_regles.py contrôle {rid}, qui n'est pas dans editorial/regles_film.json")
    fen = ((env.get("reperes") or {}).get("film") or {}).get("fenetres")
    if not fen:
        return out + ["editorial/en_vigueur.json : « reperes.film.fenetres » absent (relances, payoff, ouverture, sortie du hook, musique)"]
    textes = {r["id"]: r["regle"] for r in regles}
    num = lambda x: float(str(x).replace(",", "."))
    lus = [("R14", nom, re.search(motif, textes.get("R14", ""))) for nom, motif in (
               ("relance1", r"relance 1 entre (\d+) et (\d+) s"), ("relance2", r"relance 2 entre (\d+) et (\d+) s"),
               ("payoff", r"payoff entre (\d+) et (\d+) s"), ("ouverture", r"ouverture entre (\d+) et (\d+) s"))]
    lus.append(("R03", "texte_hook_fin", re.search(r"disparu entre ([\d,]+) et ([\d,]+) s", textes.get("R03", ""))))
    lus += [("editorial/recette.md", nom, re.search(motif, recette)) for nom, motif in (
                ("relance1", r"Relance 1\*\* entre (\d+) et (\d+) s"), ("relance2", r"Relance 2\*\* entre (\d+) et (\d+) s"),
                ("payoff", r"se ferme entre (\d+) et (\d+) s"), ("texte_hook_fin", r"sorti entre ([\d,]+) et ([\d,]+) s"))]
    for ou, nom, m in lus:
        if not m:
            out.append(f"{ou} : fenêtre « {nom} » introuvable dans le texte")
        elif [num(m[1]), num(m[2])] != [float(x) for x in fen[nom]]:
            out.append(f"{ou} dit {m[1]} à {m[2]} s pour « {nom} », en_vigueur.json → reperes.film.fenetres dit {fen[nom][0]} à {fen[nom][1]}")
    return out


def c_config(cfg):
    """Le rythme ne s'écrit que dans « rythme » ; la sortie a son champ d'application et sa règle de baisse."""
    out = [f"config/publication.json : ancienne clé « {k} » (le rythme et le calendrier ne s'écrivent que dans « rythme »)"
           for k in ("shorts_par_jour", "creneaux", "palier") if k in cfg]
    vs, b = cfg.get("verrou_sortie") or {}, cfg.get("baisse") or {}
    try:
        from datetime import datetime
        datetime.fromisoformat(str(vs.get("depuis")).replace("Z", "+00:00"))
    except ValueError:
        out.append("config/publication.json → verrou_sortie.depuis absent ou illisible : le verrou de sortie retient alors tout")
    if not isinstance(vs.get("chaine_fixe"), list):
        out.append("config/publication.json → verrou_sortie.chaine_fixe absent (liste, vide ou non)")
    if any(not isinstance(b.get(k), (int, float)) for k in ("fenetre", "vues_mediane", "duree_regardee", "releve_h")):
        out.append("config/publication.json → baisse incomplet (fenetre, vues_mediane, duree_regardee, releve_h)")
    from creneau import dans_creneau
    from datetime import datetime
    from zoneinfo import ZoneInfo
    ryt = cfg.get("rythme") or {}
    try:
        h, m = map(int, ryt["heure_defaut"].split(":"))
        if not dans_creneau(datetime(2026, 1, 15, h, m, tzinfo=ZoneInfo(ryt["jour"])), cfg["creneau_defaut"]):
            out.append(f"config/publication.json : rythme.heure_defaut ({ryt['heure_defaut']}) hors de creneau_defaut")
    except (KeyError, ValueError):
        out.append("config/publication.json → rythme sans heure_defaut ou sans jour")
    return out


def c_promesses(statuts, publications, cfg):
    """Entre deux Reels V2 sortis à la suite, le second est celui que le premier a promis (R30)."""
    depuis = str((cfg.get("verrou_sortie") or {}).get("depuis") or "9999")
    sortis = sorted((s["publish_at"], ep) for ep, s in statuts.items()
                    if s.get("publish_at") and s["publish_at"] >= depuis and (s.get("instagram_id") or s.get("facebook_id")))
    out = []
    for (_, a), (_, b) in zip(sortis, sortis[1:]):
        suite = ((publications.get(a) or {}).get("serie") or {}).get("suite")
        if isinstance(suite, dict) and suite.get("episode") and suite["episode"] != b:
            out.append(f"episodes/{a} a promis {suite['episode']}, et c'est {b} qui est sorti ensuite")
    return out


def c_sujets(file, eps):
    import sujets
    out = []
    for c in file["candidats"]:
        if c.get("statut", "libre") != "libre":
            continue
        deja = sujets.deja_en_episode(c, eps)
        rate, _ = sujets.portes(c, set(c.get("scenes", [])), set(), frozenset(), eps)
        if deja and not any(x.startswith("P7") for x in rate):
            out.append(f"sujets/file_sujets.json : « {c['id']} » est libre alors que {', '.join(deja)} existe, et tools/sujets.py ne l'écarte pas")
        for e in c.get("deja_episodes", []):
            if e not in eps:
                out.append(f"sujets/file_sujets.json : « {c['id']} » cite l'épisode {e}, qui n'existe pas")
    return out


def c_journal(statuts, journal):
    notes = {l["episode"] for l in journal if l["controle"] == "verrou"}
    return [f"episodes/{ep}/statut.json dit « SANS_VERROU » et mesures/passages_outre.csv n'a pas de ligne « verrou » pour lui"
            for ep, s in sorted(statuts.items()) if "SANS_VERROU" in json.dumps(s, ensure_ascii=False) and ep not in notes]


# Cibles de durée (s) ou de mots écrites en dur : une plage « N-M s », « N to M words », « N <= dur <= M » ou DUR = (N, M)
CIBLE_S = re.compile(r"(?<![\d.,])(\d{2})\s*(?:-|–| to | à )\s*(\d{2})[\s-]*(?:seconds?\b|secondes?\b|s\b)")
CIBLE_MOTS = re.compile(r"(?<![\d.,])(\d{2,3})\s*(?:-|–| to | à )\s*(\d{2,3})\s*(?:words|mots)\b")
CIBLE_PHRASES = re.compile(r"(?<![\d.,])(\d)\s*(?:or|ou)\s*(\d)\s*(?:short |courtes )?(?:sentences|phrases)\b")
CIBLE_CODE = re.compile(r"(\d{2})\s*<=\s*dur\w*\s*<=\s*(\d{2})|\bDUR\w*\s*=\s*\(\s*(\d{2})(?:\.0)?\s*,\s*(\d{2})(?:\.0)?\s*\)")
HORS_CHAMP_OUTILS = {"tools/coherence.py": "ses propres cas d'essai", "tools/double_lecture.py": "tranches d'analyse des durées, pas une cible"}
def c_mesure(env, cfg, recette, outils):
    m = (env.get("reperes") or {}).get("mesure")
    if not m:
        return ["editorial/en_vigueur.json : « reperes.mesure » absent (seuils du lot, repères de rétention)"]
    try:
        L, R, F, C, S, B, pv = m["lot"], m["retention"], m["frein_sujet"], m["compte"], m["serie"], m["bandes_pronostic"], m["percee_vues"]
        L["taille"], L["confirme"], L["aucun_gain"], L["arret_sur"], L["arret_percees"], L["clos_h"], L["pilotes"]
    except (KeyError, TypeError) as e:
        return [f"editorial/en_vigueur.json → reperes.mesure incomplet : {e}"]
    out, n = [], lambda x: int(str(x).replace(" ", "").replace("\u202f", ""))
    v = recette.split("## Verdict de la V2", 1)[1].split("\n## ", 1)[0] if "## Verdict de la V2" in recette else ""
    def cite(texte, motif, attendu, ou, quoi):
        x = re.search(motif, texte)
        if not x:
            out.append(f"{ou} : {quoi} introuvable")
        elif tuple(n(g) if re.fullmatch(r"[\d \u202f]+", g) else float(g.replace(",", ".")) for g in x.groups()) != tuple(attendu):
            out.append(f"{ou} dit {' / '.join(x.groups())} pour {quoi} (reperes.mesure : {' / '.join(str(a) for a in attendu)})")
    R1, ou = "editorial/recette.md", "editorial/en_vigueur.json → hypothese"
    cite(recette, r"## Verdict de la V2, sur (\d+) Reels", [L["taille"]], R1, "la taille du lot")
    cite(v, r"(\d+) ou plus au-dessus de ([\d \u202f]+) vues", [L["confirme"], pv], R1, "le seuil de confirmation et la percée")
    cite(v, r"(\d+) ou moins : aucun gain", [L["aucun_gain"]], R1, "le seuil « aucun gain »")
    cite(v, r"si (\d+) ou moins sur les (\d+) premiers", [L["arret_percees"], L["arret_sur"]], R1, "le critère d'arrêt")
    cite(recette, r"abandon sous (\d+) %, plus de (\d+) % regardé, moins de ([\d \u202f]+) vues, moins de (\d+) partage", [R["abandon_3s_max"], R["part_regardee_min"], F["vues_max"], F["partages_pm_vues_max"]], R1, "les repères de rétention")
    cite(recette, r"médianes du compte : (\d+) % regardé, (\d+) % d'abandon, ([\d,]+) partage", [C["part_regardee"], C["abandon_3s"], C["partages_pm_vues"]], R1, "les médianes du compte")
    cite(recette, r"les (\d+) premiers Reels de la V2 contre les (\d+) d'avant", [S["films"], S["avant"]], R1, "les groupes de la mesure de série")
    if not all(b in recette for b in B):
        out.append(f"{R1} ne cite pas les bandes du pronostic ({', '.join(B)})")
    h = env.get("hypothese", "")
    cite(h, r"sur (\d+) Reels", [L["taille"]], ou, "la taille du lot")
    cite(h, r"(\d+) ou plus au-dessus de ([\d \u202f]+) vues", [L["confirme"], pv], ou, "le seuil de confirmation et la percée")
    cite(h, r"(\d+) ou moins : aucun gain", [L["aucun_gain"]], ou, "le seuil « aucun gain »")
    cite(h, r"si (\d+) ou moins sur les (\d+) premiers", [L["arret_percees"], L["arret_sur"]], ou, "le critère d'arrêt")
    dl = outils.get("tools/double_lecture.py", "")
    if re.search(r"^PERCEE\s*=\s*\d", dl, re.M) or '["reperes"]["mesure"]' not in dl:
        out.append("tools/double_lecture.py : seuil de percée écrit en dur au lieu de lire en_vigueur.json → reperes.mesure")
    if "America/New_York" in outils.get("tools/vue_reels.py", ""):
        out.append("tools/vue_reels.py compte encore le rythme en jour de New York (config/publication.json → rythme.jour)")
    for eid in (cfg.get("verrou_sortie") or {}).get("chaine_fixe") or []:
        if eid not in L["pilotes"]:
            out.append(f"{eid} : épisode de la chaîne fixe (config → verrou_sortie.chaine_fixe) absent de reperes.mesure.lot.pilotes ; le lot se lit sur les films Canvas")
    return out


LISENT_LE_REPERE = ("tools/moteur_scripts.py", "tools/moteur_realisateur.py", "tools/check_script.py", "tools/lint_episode.py")


def c_outils(env, outils):
    rep = (env.get("reperes") or {}).get("film") or {}
    mots, duree, ph = tuple(rep.get("mots") or ()), tuple(rep.get("duree_s") or ()), tuple(rep.get("phrases") or ())
    out = []
    for f, texte in sorted(outils.items()):
        if f in HORS_CHAMP_OUTILS or "_long" in f:
            continue
        for n, l in enumerate(texte.splitlines(), 1):
            trouves = [(int(a), int(b), "s") for a, b in CIBLE_S.findall(l)] + [(int(a), int(b), "mots") for a, b in CIBLE_MOTS.findall(l)]
            trouves += [(int(m[0] or m[2]), int(m[1] or m[3]), "s") for m in CIBLE_CODE.findall(l)]
            for a, b, u in trouves:
                if u == "s" and 15 <= a < b <= 60 and (a, b) != duree:
                    out.append(f"{f}:{n} écrit une durée visée de {a} à {b} s (repère : {duree[0]} à {duree[1]} s, editorial/en_vigueur.json → reperes.film)")
                if u == "mots" and 40 <= a < b <= 130 and (a, b) != mots:
                    out.append(f"{f}:{n} écrit {a} à {b} mots (repère : {mots[0]} à {mots[1]}, editorial/en_vigueur.json → reperes.film)")
            for a, b in CIBLE_PHRASES.findall(l):
                if ph and (int(a), int(b)) != ph:
                    out.append(f"{f}:{n} écrit {a} ou {b} phrases (repère : {ph[0]} ou {ph[1]}, editorial/en_vigueur.json → reperes.film.phrases)")
    for f in LISENT_LE_REPERE:
        if f in outils and not re.search(r'reperes"\]\["film"\]', outils[f]):
            out.append(f"{f} ne lit plus editorial/en_vigueur.json → reperes.film")
    return out


def donnees():
    import creneau, passages_outre
    env = json.loads(lire("editorial", "en_vigueur.json"))
    cfg = json.loads(lire("config", "publication.json"))
    regles = json.loads(lire("editorial", "regles_film.json"))["regles"]
    statuts = {os.path.basename(os.path.dirname(f)): json.load(open(f, encoding="utf-8"))
               for f in glob.glob(P("episodes", "*", "statut.json"))}
    eps = sorted(e for e in os.listdir(P("episodes")) if os.path.isdir(P("episodes", e)))
    publications = {}
    for f in glob.glob(P("episodes", "*", "publication.json")):
        try:
            publications[os.path.basename(os.path.dirname(f))] = json.load(open(f, encoding="utf-8"))
        except ValueError:
            pass
    return {"env": env, "cfg": cfg, "regles": regles, "statuts": statuts, "eps": eps, "publications": publications,
            "recette": lire("editorial", "recette.md"), "moteur": lire("tools", "moteur_scripts.py"),
            "vue": lire("tools", "vue_reels.py"), "planning": lire("tools", "planning.py"),
            "code": sorted(__import__("verrou_regles").CONTROLES), "file": json.loads(lire("sujets", "file_sujets.json")),
            "sorties": creneau.bilan(), "journal": passages_outre.lire(),
            "outils": {os.path.relpath(f, RACINE): open(f, encoding="utf-8", errors="replace").read()
                       for motif in ("tools/*.py", "tools/*.js", "tools/*.mjs", "tools/*.sh", "studio/*.py", "studio/*.sh", "studio/*.mjs")
                       for f in glob.glob(P(*motif.split("/")))}}


def controles(d):
    textes = {"editorial/recette.md": d["recette"], "editorial/en_vigueur.json": json.dumps(d["env"], ensure_ascii=False)}
    return [("repère", c_repere(d["env"], d["recette"], d["moteur"])),
            ("rythme", c_rythme(d["env"], d["cfg"], d["vue"])),
            ("créneau", c_creneau(d["cfg"], d["regles"], textes, d["planning"])),
            ("sorties", c_sorties(d["sorties"])),
            ("règles", c_regles(d["regles"], d["code"], d["env"], d["recette"])),
            ("config", c_config(d["cfg"])),
            ("promesses", c_promesses(d["statuts"], d["publications"], d["cfg"])),
            ("sujets", c_sujets(d["file"], d["eps"])),
            ("journal", c_journal(d["statuts"], d["journal"])),
            ("mesure", c_mesure(d["env"], d["cfg"], d["recette"], d["outils"])),
            ("outils", c_outils(d["env"], d["outils"]))]


def essai(d):
    """Chaque contrôle doit échouer quand on lui injecte la contradiction qu'il garde : sinon il ne prouve rien."""
    def casse(nom, change):
        x = copy.deepcopy(d)
        change(x)
        return nom, dict(controles(x))[nom]
    cas = [
        casse("repère", lambda x: x["env"]["reperes"]["film"].update(mots=[55, 72])),
        casse("repère", lambda x: x["env"]["regles"].append("Film : 5 temps, 24-27 s, 55-72 mots")),
        casse("repère", lambda x: x.update(moteur="MOTS_MIN, MOTS_MAX, MOTS_PHRASE_MAX = 55, 72, 18\n")),
        casse("rythme", lambda x: x["env"].update(rythme_max_jour=24)),
        casse("rythme", lambda x: x["env"]["regles"].append("programme seul les acceptés, 4 par jour au plus")),
        casse("créneau", lambda x: x["cfg"]["creneau_defaut"].update(de="12:00")),
        casse("créneau", lambda x: x.update(planning="# calendrier sans filtre")),
        casse("sorties", lambda x: x["sorties"].append(("en_epXX", "hors créneau, sans raison", "09/12 23:00"))),
        casse("règles", lambda x: x["regles"][1].update(verrou="ligne et verdict")),
        casse("règles", lambda x: x["regles"][3].pop("verrou")),
        casse("règles", lambda x: x["code"].remove("R05")),
        casse("règles", lambda x: x["regles"][0]["verrou"].update(preuve="mesure")),
        casse("règles", lambda x: x["env"]["reperes"]["film"]["fenetres"].update(relance1=[8, 10])),
        casse("règles", lambda x: x.update(recette=x["recette"].replace("entre 19 et 21 s", "entre 17 et 19 s"))),
        casse("config", lambda x: x["cfg"].update(shorts_par_jour=3)),
        casse("config", lambda x: x["cfg"]["verrou_sortie"].pop("depuis")),
        casse("config", lambda x: x["cfg"]["rythme"].update(heure_defaut="23:00")),
        casse("promesses", lambda x: (x["statuts"].update(en_epX1={"publish_at": "2026-12-20T17:00:00Z", "instagram_id": "1"},
                                                            en_epX2={"publish_at": "2026-12-21T17:00:00Z", "instagram_id": "2"}),
                                      x["publications"].update(en_epX1={"serie": {"suite": {"episode": "en_epX9", "mot": "Next"}}}))),
        casse("sujets", lambda x: x["file"]["candidats"].append({"id": "zz", "statut": "libre", "deja_episodes": ["en_ep999_absent"]})),
        casse("journal", lambda x: x["statuts"].update(en_epXX={"video": "export avec SANS_VERROU"})),
        casse("outils", lambda x: x["outils"].update({"tools/moteur_scripts.py": x["outils"]["tools/moteur_scripts.py"] + '\nprompt = "a 24-27 second Reel (55-72 words)"\n'})),
        casse("outils", lambda x: x["outils"].update({"tools/check_script.py": x["outils"]["tools/check_script.py"] + "\nDUR = (30.0, 45.0)\n"})),
        casse("outils", lambda x: x["outils"].update({"tools/moteur_realisateur.py": 'ok("Recette durée", 24 <= dur <= 27, "")\n'})),
        casse("outils", lambda x: x["outils"].update({"tools/lint_episode.py": "L = SCHEMA['lint']\n"})),
        casse("repère", lambda x: x["env"]["reperes"]["film"].update(phrases=[6, 7])),
        casse("outils", lambda x: x["outils"].update({"tools/moteur_scripts.py": x["outils"]["tools/moteur_scripts.py"] + '\nprompt = "65-80 words, 6 or 7 sentences"\n'})),
        casse("mesure", lambda x: x["env"]["reperes"].pop("mesure")),
        casse("mesure", lambda x: x["env"]["reperes"]["mesure"]["lot"].update(confirme=8)),
        casse("mesure", lambda x: x["env"]["reperes"]["mesure"].update(percee_vues=5000)),
        casse("mesure", lambda x: x["env"]["reperes"]["mesure"]["retention"].update(abandon_3s_max=30)),
        casse("mesure", lambda x: x["env"]["reperes"]["mesure"]["compte"].update(part_regardee=60)),
        casse("mesure", lambda x: x["env"]["reperes"]["mesure"]["serie"].update(films=10)),
        casse("mesure", lambda x: x.update(recette=x["recette"].replace("si 1 ou moins sur les 10 premiers", "si 2 ou moins sur les 10 premiers"))),
        casse("mesure", lambda x: x["env"].update(hypothese=x["env"]["hypothese"].replace("5 ou moins : aucun gain", "6 ou moins : aucun gain"))),
        casse("mesure", lambda x: x["outils"].update({"tools/double_lecture.py": "SEUIL_FB = 3000\nPERCEE = 10000\n"})),
        casse("mesure", lambda x: x["outils"].update({"tools/vue_reels.py": 'NY = ZoneInfo("America/New_York")\n'})),
        casse("mesure", lambda x: x["cfg"]["verrou_sortie"].update(chaine_fixe=["en_ep143_wheelshake", "en_ep150_autre"])),
        casse("mesure", lambda x: x["env"]["reperes"]["mesure"].update(bandes_pronostic=["< 2 k", "2-10 k", "> 10 k"])),
    ]
    rates = [(nom, i) for i, (nom, res) in enumerate(cas, 1) if not res]
    for i, (nom, res) in enumerate(cas, 1):
        print(f"  {'ok   ' if res else 'ÉCHEC'} cas {i:>2} ({nom}) : {res[0][:110] if res else 'contradiction injectée non vue'}")
    return rates, len(cas)


if __name__ == "__main__":
    d = donnees()
    if "--essai" in sys.argv:
        rates, n = essai(d)
        print(f"{len(rates)} contrôle(s) aveugle(s) sur {n} cas" if rates else f"{n} contradictions injectées, {n} vues")
        sys.exit(1 if rates else 0)
    total = 0
    for nom, res in controles(d):
        print(f"{'ok        ' if not res else 'CONTREDIT '}{nom}")
        for r in res:
            print(f"    - {r}")
        total += len(res)
    print(f"{total} contradiction(s)")
    sys.exit(1 if total else 0)
