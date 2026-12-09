#!/usr/bin/env python3
"""Contrôles AVANT rendu d'un épisode flat2d (chaîne fixe) : remplace l'inspection d'images par des règles.
  python3 tools/lint_episode.py episodes/<id> [--no-script] [--json rapport.json]
  python3 tools/lint_episode.py --long episodes_fr/<id>   # vidéo longue 16:9 : rythme, texte, risque diaporama (lint_long.py)

Lit decoupage.json (si présent), episode.json, words.json, timeline.json, script.json. Code de sortie 1 s'il y a
au moins une ALERTE (bloquante) ; les ATTENTION ne bloquent pas. Seuils : studio/flat2d/schema.json → "lint".
Ce qu'il refuse (ALERTE) :
  - scène ou paramètre inconnu, heure illisible, mot ou phrase introuvable dans la voix, plans dans le désordre ;
  - voix > 30 s ; silence > 0,5 s dans une phrase, > 1,0 s entre deux phrases (ép. 4 : blancs de 2 s) ;
  - plus de 4 s sans changement visuel calé sur une heure (règle 6) ; premier plan ≠ 0 ;
  - indicateur absent, apparu après 5 s ou visible moins de 40 % du temps ;
  - deux courbes orange dans un graphe ; courbe pointillée sans étiquette ou tracée > 0,4 s avant elle ; deux voies orange dans une vue de dessus (une chose orange par plan) ;
  - musique hors licence Mixkit (h : aucun crédit) ou identique au dernier épisode publié ;
  - carton final hors 1-2 s, sans texte, ou qui porte une formule de la liste noire de tools/verrou_regles.py
    (« FOLLOW FOR MORE! » compris, refonte V2) ; consigne d'envoi « send … to someone » dans le script (interdite depuis le 17/11, h) ;
  - texte : hors du repère de mots d'un Reel (editorial/en_vigueur.json → reperes.film.mots), > 3,0 mots/s, plus d'une bascule « but » ; check_script.py en alerte (hors accroche/durée) ;
  - sous-titres : un groupe plus long que max_chars (18) ;
  - variété (h 31/10) : moins de 4 plans pas vus dans les 5 épisodes précédents (tools/plans_vus.py) ; `flip` sur
    graph/flow/phone ; roulis caméra |r| > 6° ; `tint`/`weather` inconnus ;
  - descriptions (publication.json, dès qu'il existe ; seul avec --publication à l'étape 8) : champ « exceptions »
    absent (liste {texte, source}, ou « exceptions_aucune » : raison), exception sans source, ou une description
    (YouTube, Instagram, Facebook) sans ligne « Good to know: » (h 31/10 : nommer l'exception, ex. diesel par grand froid) ;
  - publication (avec --publication, refonte V2) : ce que le verrou de sortie exigera, lu par les contrôles de
    tools/verrou_regles.py : « serie » incomplet (nom, n, suite en objet), « couverture » sans t ni lignes (R22),
    promesse de série non tenue (R30 : épisode promis sans « ok vidéo » pour « Tomorrow », sans « ok ép. » pour « Next »).
Ce qu'il signale (ATTENTION) : fil rouge sur < 4 plans, plan statique > 2 s avec une seule clé caméra, boucle absente
(première et dernière scène différentes), débit > 2,7 mots/s, musique déjà prise dans les 3 derniers épisodes,
plan < 0,4 s, indicateur visible entre 40 et 50 %, même plan 3 fois ou plus dans l'épisode."""
import argparse, glob, json, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decoupage_lib import ROOT, Resolver, caption_groups, convert_times, load_episode_dir, load_schema, time_events

SCHEMA = load_schema()
L = dict(SCHEMA["lint"])
# mots d'un Reel : le repère, seul endroit où il s'écrit (schema.json ne les porte plus)
L["words_min"], L["words_max"] = json.load(open(os.path.join(ROOT, "editorial", "en_vigueur.json"), encoding="utf-8"))["reperes"]["film"]["mots"]
PACK = os.environ.get("SOUND_PACK") or "/mnt/project-files/son/pack_v1/norm"


class Report:
    def __init__(self):
        self.items = []

    def alert(self, cat, msg):
        self.items.append(("ALERTE", cat, msg)); print(f"  ALERTE    {cat} : {msg}")

    def warn(self, cat, msg):
        self.items.append(("ATTENTION", cat, msg)); print(f"  ATTENTION {cat} : {msg}")

    def ok(self, cat, msg):
        self.items.append(("ok", cat, msg)); print(f"            {cat} : {msg}")

    @property
    def alerts(self):
        return [i for i in self.items if i[0] == "ALERTE"]


def check_schema(dec, R):
    """Scènes, paramètres, indicateur, heures : tout ce qui est écrit existe-t-il ?"""
    if dec is None:
        R.warn("schéma", "pas de decoupage.json : contrôle des paramètres sauté (episode.json écrit à la main ?)")
        return
    common = set(SCHEMA["plan_common"])
    for i, p in enumerate(dec.get("plans", [])):
        sc = p.get("scene")
        if sc not in SCHEMA["scenes"]:
            R.alert("schéma", f"plan {i} : scène inconnue « {sc} »"); continue
        allowed = common | set(SCHEMA["scenes"][sc]["params"])
        for k in p:
            if k not in allowed:
                R.alert("schéma", f"plan {i} ({sc}) : paramètre inconnu « {k} » (connus : {', '.join(sorted(allowed - common))})")
        for k, spec in SCHEMA["scenes"][sc]["params"].items():
            if spec.get("required") and k not in p:
                R.alert("schéma", f"plan {i} ({sc}) : paramètre obligatoire « {k} » manquant")
        try:
            convert_times(p)
        except ValueError as e:
            R.alert("heure", f"plan {i} ({sc}) : {e}")
    ind = dec.get("indicateur")
    if ind:
        t = ind.get("type")
        if t not in SCHEMA["indicators"]:
            R.alert("schéma", f"indicateur inconnu « {t} »")
        else:
            for k in ind:
                if k != "type" and k not in SCHEMA["indicators"][t]["params"]:
                    R.alert("schéma", f"indicateur {t} : paramètre inconnu « {k} »")
    for k in dec:
        if k not in SCHEMA["top"]:
            R.alert("schéma", f"clé de premier niveau inconnue « {k} » (connues : {', '.join(SCHEMA['top'])})")


def resolve_all(ep, res, R):
    """Résout toutes les heures de episode.json (fond, son) ; signale chaque mot introuvable."""
    bg = ep.get("background") or {}
    try:
        rbg = res.resolve(bg, "background")
    except ValueError as e:
        R.alert("mot", str(e)); rbg = None
    try:
        rsnd = res.resolve(ep.get("sound", {}), "sound")
    except ValueError as e:
        R.alert("mot", str(e)); rsnd = None
    return rbg, rsnd


def check_voice(words, timeline, R):
    end = words[-1]["end"]
    if end > L["voice_max_s"]:
        R.alert("voix", f"voix de {end:.1f} s (au plus {L['voice_max_s']} s pour YouTube)")
    else:
        R.ok("voix", f"{end:.1f} s de voix, {len(words)} mots")
    for a, b in zip(words, words[1:]):
        gap = b["start"] - a["end"]
        lim = L["silence_in_line_max_s"] if a["key"] == b["key"] else L["silence_between_lines_max_s"]
        if gap > lim:
            R.alert("silence", f"{gap:.2f} s entre « {a['w']} » et « {b['w']} » ({a['key']}→{b['key']}, au plus {lim} s) : voix à refaire ou calage faux")
        if a["end"] - a["start"] <= 0 or b["start"] < a["start"]:
            R.alert("calage", f"mot « {a['w']} » ({a['key']}) : horodatage incohérent (mot interpolé ?)")
    return end


def check_plans(rbg, voice_end, total, dec, R):
    shots = rbg.get("shots", [])
    if not shots:
        R.alert("plans", "aucun plan"); return
    if shots[0]["at"] != 0:
        R.alert("plans", f"le premier plan commence à {shots[0]['at']} s, pas à 0")
    prev = -1
    for i, s in enumerate(shots):
        if s["at"] < prev:
            R.alert("plans", f"plan {i} ({s['kind']}) commence à {s['at']} s, avant le plan précédent ({prev} s)")
        prev = s["at"]
    ends = [shots[i + 1]["at"] if i + 1 < len(shots) else total for i in range(len(shots))]
    for i, (s, e) in enumerate(zip(shots, ends)):
        if e - s["at"] < 0.4 and s["kind"] != "endcard":
            R.warn("plans", f"plan {i} ({s['kind']}) ne dure que {e - s['at']:.2f} s")
        # mouvement continu : plan > 2 s, scène statique, une seule clé caméra
        sc = SCHEMA["scenes"].get(s["kind"], {})
        if e - s["at"] > 2.0 and not sc.get("bouge_seul") and s["kind"] != "endcard":
            moving = [k for k in s.get("cam", []) if k["at"] > s["at"] + 0.01]
            inner = [t for t in time_events({k: v for k, v in s.items() if k != "cam"}) if s["at"] + 0.3 < t < e - 0.3]
            if not moving and not inner:
                R.warn("mouvement", f"plan {i} ({s['kind']}, {e - s['at']:.1f} s) : une seule clé caméra et rien ne bouge dedans (charte : la caméra ne s'arrête jamais)")
        # une seule chose orange
        if s["kind"] == "graph":
            n = sum(1 for c in s.get("curves", []) if c.get("color") == "orange")
            if n >= 2:
                R.alert("orange", f"plan {i} (graph) : {n} courbes orange (une seule chose orange par plan)")
            # 2/11 (ép. 22, retour externe) : la courbe « premium = plus de puissance » est restée 1,2 s seule, sans
            # étiquette, plus grande que la vraie : une image prise seule disait le contraire du texte.
            pleines = [c for c in s.get("curves", []) if not c.get("dash")]
            for c in s.get("curves", []):
                if not c.get("dash"):
                    continue
                d0, la = c.get("draw_at"), c.get("label_at")
                if not c.get("label"):
                    R.alert("visuel", f"plan {i} (graph) : courbe pointillée sans étiquette (elle se lit comme un fait)")
                elif isinstance(d0, (int, float)) and isinstance(la, (int, float)) and la - d0 > 0.4 and not c.get("label_end"):
                    R.alert("visuel", f"plan {i} (graph) : courbe pointillée « {c['label']} » tracée {la - d0:.1f} s sans son étiquette "
                                      "(label_at ≤ draw_at + 0,4 s)")
                if pleines and c.get("strike_at") is None and c.get("fade_at") is None:
                    R.warn("visuel", f"plan {i} (graph) : courbe pointillée « {c.get('label', '')} » face à la vraie courbe, ni barrée "
                                     "ni pâlie : si c'est la croyance que la voix dément, `strike_at` sur le mot qui la dément")
        if s["kind"] == "top":
            n = sum(1 for l in s.get("lanes", []) if l.get("mode") != "abs" and l.get("label"))
            if n >= 2:
                R.alert("orange", f"plan {i} (top) : {n} voies étiquetées en orange (une seule chose orange par plan)")
    # écran : plus de 4 s sans changement
    ev = sorted(set(t for t in time_events(rbg) if 0 <= t <= voice_end))
    ev = [0.0] + ev + [voice_end]
    worst = max(((b - a), a, b) for a, b in zip(ev, ev[1:]))
    if worst[0] > L["visual_gap_max_s"]:
        R.alert("écran", f"{worst[0]:.1f} s sans changement visuel entre {worst[1]:.1f} et {worst[2]:.1f} s (au plus {L['visual_gap_max_s']} s) : ajouter une clé caméra ou un geste calé sur un mot")
    else:
        R.ok("écran", f"plus long intervalle sans changement : {worst[0]:.1f} s ({worst[1]:.1f}→{worst[2]:.1f})")
    # boucle
    real = [s for s in shots if s["kind"] != "endcard"]
    if len(real) >= 2 and real[0]["kind"] != real[-1]["kind"]:
        R.warn("boucle", f"première scène {real[0]['kind']}, dernière {real[-1]['kind']} : la fin ne reprend pas le cadrage du début")
    # carton
    ends_ = [s for s in shots if s["kind"] == "endcard"]
    if ends_:
        d = total - ends_[-1]["at"]
        if not (L["endcard_min_s"] <= d <= L["endcard_max_s"]):
            R.alert("carton", f"carton final de {d:.2f} s (entre {L['endcard_min_s']} et {L['endcard_max_s']} s)")
        # refonte V2 : le carton ne porte jamais d'appel à suivre, aimer, commenter ou partager (R07, même liste que le texte)
        from verrou_regles import LISTE_NOIRE
        texte = " ".join(str(s.get(k) or "") for s in ends_ for k in ("text", "kicker", "brand")).replace("\n", " ")
        pris = [m for m in LISTE_NOIRE if re.search(m, texte, re.I)]
        if not texte.strip():
            R.alert("carton", "carton final sans texte : écrire « text » dans « fin », ou \"fin\": null")
        elif pris:
            R.alert("carton", f"carton final « {texte.strip()} » : formule de la liste noire ({pris[0]}), R07 ; "
                              "la fin V2 est une boucle de phrase, une question ou l'annonce de la suite (editorial/recette.md)")
        else:
            R.ok("carton", f"carton final de {d:.2f} s, sans formule de la liste noire")
    else:
        R.ok("carton", "pas de carton final (défaut V2)")
    # fil rouge
    if dec and dec.get("fil_rouge"):
        n = sum(1 for p in dec.get("plans", []) if p.get("fil"))
        if n < L["fil_rouge_min_plans"]:
            R.warn("fil rouge", f"« {dec['fil_rouge']} » annoncé mais marqué fil:true sur {n} plan(s) (au moins {L['fil_rouge_min_plans']})")
    elif dec is not None:
        R.warn("fil rouge", "aucun fil_rouge déclaré dans le découpage")


def check_indicator(rbg, voice_end, R):
    ind = next(((k, rbg[k]) for k in SCHEMA["indicators"] if k in rbg), None)
    if not ind:
        R.alert("indicateur", "aucun indicateur persistant (watch ou brake)"); return
    name, p = ind
    at, out = p.get("at", 0), p.get("out", voice_end)
    if at > L["indicator_first_s"]:
        R.alert("indicateur", f"{name} apparaît à {at:.1f} s (avant {L['indicator_first_s']} s)")
    vis = max(0, min(out, voice_end) - at)
    for h in p.get("hide", []):
        a, b = max(h["at"], at), min(h["out"], out, voice_end)
        vis -= max(0, b - a)
    frac = vis / voice_end
    if frac < L["indicator_visible_min"]:
        R.alert("indicateur", f"{name} visible {frac:.0%} du temps (au moins {L['indicator_visible_min']:.0%})")
    elif frac < 0.5:
        R.warn("indicateur", f"{name} visible {frac:.0%} du temps (viser ≥ 50 %)")
    else:
        R.ok("indicateur", f"{name} de {at:.1f} à {min(out, voice_end):.1f} s, visible {frac:.0%}")


def previous_music(ep_dir):
    """Musiques des derniers épisodes validés ou publiés (statut.json avec publish_at ou etape publie/video_validee)."""
    out = []
    for d in glob.glob(os.path.join(ROOT, "episodes", "*")):
        if os.path.abspath(d) == os.path.abspath(ep_dir) or not os.path.isdir(d):
            continue
        st = os.path.join(d, "statut.json"); e = os.path.join(d, "episode.json")
        if not (os.path.exists(st) and os.path.exists(e)):
            continue
        s = json.load(open(st, encoding="utf-8"))
        if not (s.get("publish_at") or s.get("etape") in ("publie", "video_validee", "programme")):
            continue
        m = (json.load(open(e, encoding="utf-8")).get("sound") or {}).get("music") or {}
        if m.get("file"):
            out.append((s.get("publish_at") or "", os.path.basename(d), m["file"]))
    return [x[1:] for x in sorted(out, reverse=True)]


def check_music(ep, ep_dir, R):
    m = (ep.get("sound") or {}).get("music") or {}
    f = m.get("file")
    if not f:
        R.alert("musique", "aucune musique du pack (sound.music.file)"); return
    cred = os.path.join(os.path.dirname(PACK.rstrip("/")), "credits.json")
    if os.path.exists(cred):
        info = json.load(open(cred, encoding="utf-8")).get("files", {}).get(f + ".wav")
        if not info:
            R.alert("musique", f"« {f} » absent de {cred}")
        elif not any(ok.lower() in (info.get("license") or "").lower() for ok in SCHEMA["sound"]["music_license_ok"]):
            R.alert("musique", f"« {f} » : licence « {info.get('license')} » ({info.get('author')}) ; h : aucun crédit en description → Mixkit seulement")
        else:
            R.ok("musique", f"« {f} » : {info.get('license')}")
    else:
        R.warn("musique", f"credits.json introuvable ({cred}) : licence non vérifiée")
    prev = previous_music(ep_dir)
    if prev and prev[0][1] == f:
        R.alert("musique", f"même musique que le dernier épisode ({prev[0][0]})")
    elif f in [p[1] for p in prev[:L["music_distinct_last"]]]:
        R.warn("musique", f"déjà prise dans les {L['music_distinct_last']} derniers épisodes ({', '.join(p[0] for p in prev[:3] if p[1] == f)})")


def check_text(script, words, voice_end, ep_dir, R, run_script=True):
    text = " ".join(l["text"] for l in script["lines"])
    n = len(text.split())
    rate = n / voice_end if voice_end else 0
    if not (L["words_min"] <= n <= L["words_max"]):
        R.alert("texte", f"{n} mots (entre {L['words_min']} et {L['words_max']})")
    if rate > L["rate_max"]:
        R.alert("texte", f"{rate:.2f} mots/s (au plus {L['rate_max']})")
    elif rate > L["rate_warn"]:
        R.warn("texte", f"{rate:.2f} mots/s (viser ≤ {L['rate_warn']})")
    else:
        R.ok("texte", f"{n} mots, {rate:.2f} mots/s")
    buts = len(re.findall(r"\bbut\b", text, re.I))
    if buts > 1:
        R.alert("texte", f"{buts} « but » (une seule bascule)")
    # h 17/11 16:30 : l'envie d'envoyer vient du film, jamais d'une consigne (recette § 2-3).
    consigne = [l["text"] for l in script["lines"]
                if re.search(r"\b(send|share|tag|forward)\b.*\b(someone|anyone|a friend|your|this)\b", l["text"], re.I)]
    if consigne:
        R.alert("texte", f"consigne d'envoi dans le script (interdite, recette § 3) : « {consigne[-1]} »")
    else:
        R.ok("texte", "aucune consigne d'envoi")
    if run_script:
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "check_script.py"), ep_dir], capture_output=True, text=True)
        for line in r.stdout.splitlines():
            if line.strip().startswith("ALERTE"):
                cat = line.split("ALERTE", 1)[1].strip().split(" ")[0].rstrip(":")
                # accroche en 3,2 s et durée < 30 s : validés par h sur l'ép. 10 (recette Zack D Films) → avertissement
                (R.warn if cat in ("accroche", "durée") else R.alert)("check_script", line.strip()[len("ALERTE"):].strip())


def check_captions(ep, words, R):
    c = ep.get("captions") or {}
    mx = c.get("max_chars", L["captions_max_chars"])
    for g in caption_groups(words, mx, c.get("group", 3)):
        s = " ".join(w["w"] for w in g)
        if len(s) > mx:
            R.alert("sous-titres", f"groupe « {s} » ({len(s)} > {mx} caractères) : un mot trop long, déborde de la zone sûre")


def check_publication(ep_dir, R, requis=False):
    f = os.path.join(ep_dir, "publication.json")
    if not os.path.exists(f):
        (R.alert if requis else R.warn)("descriptions", "pas de publication.json (étape 8) : relancer avec --publication une fois écrit")
        return
    pub = json.load(open(f, encoding="utf-8"))
    exc = pub.get("exceptions")
    if not exc and not (pub.get("exceptions_aucune") or "").strip():
        R.alert("descriptions", "champ « exceptions » vide : nommer les cas où l'affirmation ne tient pas (diesel, grand froid, "
                                "vieille voiture…), vérifiés aux sources, ou « exceptions_aucune » avec la raison")
    for x in exc or []:
        if not (x.get("texte") or "").strip() or not (x.get("source") or "").strip():
            R.alert("descriptions", f"exception sans texte ou sans source : {x}")
    if requis:   # refonte V2 : ce que le verrou de sortie exigera (R22 série et couverture, R30 promesse), vu dès l'étape 8
        import verrou_regles as V
        film = V.Film(episode=ep_dir)
        for m in V.c_r22(film) + V.c_r30(film):
            (R.warn if "couverture.jpg" in m else R.alert)("publication", m)
    textes = {"youtube": pub.get("youtube", {}).get("description", ""),
              "instagram": pub.get("instagram", {}).get("caption", ""),
              "facebook": pub.get("facebook", pub.get("instagram", {})).get("caption", "")}
    for plat, t in textes.items():
        if exc and "Good to know:" not in t:
            R.alert("descriptions", f"{plat} : aucune ligne « Good to know: » (l'exception doit être dans chaque description)")
    if exc and all("Good to know:" in t for t in textes.values()):
        R.ok("descriptions", f"{len(exc)} exception(s) sourcée(s), présentes sur YouTube, Instagram et Facebook")


def check_variete(dec, ep_dir, R):
    """h 31/10 : « au moins 4 nouveaux plans par reel ». Plans pas vus dans les 5 épisodes précédents (tools/plans_vus.py),
    leviers de variété bien écrits (flip, r, tint, weather)."""
    import plans_vus
    for i, p in enumerate(dec.get("plans", [])):
        sc = p.get("scene")
        if p.get("flip") and sc in L.get("flip_interdit", []):
            R.alert("variété", f"plan {i} ({sc}) : `flip` interdit sur cette scène (sens de lecture du graphe ou du texte)")
        for k in ("tint", "weather", "decor"):
            vals = SCHEMA["plan_common"][k]["values"]
            if p.get(k) is not None and p[k] not in vals:
                R.alert("schéma", f"plan {i} ({sc}) : {k} « {p[k]} » inconnu ({', '.join(vals)})")
        for c in p.get("cam") or []:
            if isinstance(c, dict) and abs(c.get("r", 0) or 0) > L.get("cam_roll_max", 6):
                R.alert("variété", f"plan {i} ({sc}) : roulis r={c['r']}° > {L.get('cam_roll_max', 6)}° (les bords du décor se voient)")
    prev = plans_vus.previous(ep_dir)
    if not prev:
        R.ok("variété", "aucun épisode précédent : porte des plans nouveaux sautée")
        return
    # décor (1/11 soir, h : « c'est toujours la même ») : au moins un décor street/road/station pas vu dans les 3 derniers épisodes
    mine = plans_vus.decors(dec)
    if mine:
        seen = set()
        for pd in prev[-3:]:
            dd = plans_vus.load_dec(pd)
            if dd:
                seen |= plans_vus.decors(dd)
        if mine <= seen:
            R.warn("variété", f"décor : {', '.join(sorted(mine))} déjà vu(s) dans les 3 derniers épisodes ({', '.join(sorted(seen))}) ; "
                   "choisir un `decor` selon le mood (12 ambiances, SCENES.md §4 ter)")
        else:
            R.ok("variété", f"décor nouveau : {', '.join(sorted(mine - seen))}")
    rows, new_sigs = plans_vus.analyse(dec, prev)
    need = L.get("plans_nouveaux_min", 4)
    vus = [f"{i} {plans_vus.label(s)} (vu dans {hit})" for i, s, nouveau, hit in rows if not nouveau]
    msg = f"{len(new_sigs)} plan(s) nouveau(x) sur {len(rows)}, pas vus dans {len(prev)} épisodes précédents"
    if len(new_sigs) < need:
        R.alert("variété", f"{msg} ; minimum {need} (h 31/10). Déjà vus : " + " ; ".join(vus) +
                f". Idées : python3 tools/plans_vus.py {ep_dir} --idees ; leviers SCENES.md §4 bis")
    else:
        R.ok("variété", msg)
    vn = plans_vus.vraiment_nouveaux(dec, ep_dir)
    need2 = L.get("plans_vraiment_nouveaux_min", 2)
    if len(vn) < need2:
        R.warn("variété", f"{len(vn)} plan(s) vraiment nouveau(x) (scène ou action jamais vue dans les 10 derniers) ; brief §4.5 en veut {need2} : "
               "dessiner la scène du mécanisme ou de la scène vécue (consigne point 1 bis) avant de rendre")
    else:
        R.ok("variété", f"{len(vn)} plan(s) vraiment nouveau(x) : " + "; ".join(plans_vus.label(q) for q in vn))
    for s, n in plans_vus.repeats(dec):
        R.warn("variété", f"même plan ×{n} dans l'épisode : {plans_vus.label(s)}")


def main():
    if "--long" in sys.argv:   # vidéo longue 16:9 de la chaîne FR (1/11) : rythme, texte à l'écran, risque diaporama (B2)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import lint_long
        sys.exit(lint_long.main(next(a for a in sys.argv[1:] if a != "--long")))
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("episode")
    ap.add_argument("--no-script", action="store_true", help="ne pas lancer check_script.py")
    ap.add_argument("--publication", action="store_true", help="ne contrôler que publication.json (étape 8, descriptions)")
    ap.add_argument("--json", help="écrit le rapport (liste niveau/catégorie/message)")
    a = ap.parse_args()
    if a.publication:
        R = Report()
        print(f"lint descriptions ({a.episode})")
        check_publication(a.episode, R, requis=True)
        print(f"{len(R.alerts)} alerte(s)" if R.alerts else "0 alerte : descriptions bonnes à publier")
        sys.exit(1 if R.alerts else 0)
    d = load_episode_dir(a.episode)
    ep = d["episode"]
    if ep is None:
        raise SystemExit("episode.json manquant : lancer tools/make_episode.py d'abord")
    R = Report()
    print(f"lint {ep.get('id')} ({a.episode})")
    check_schema(d["decoupage"], R)
    res = Resolver(d["words"], d["timeline"])
    voice_end = check_voice(d["words"], d["timeline"], R)
    rbg, rsnd = resolve_all(ep, res, R)
    total = ep.get("total", d["timeline"]["total"])
    if rbg and rbg.get("type") == "flat2d":
        check_plans(rbg, voice_end, total, d["decoupage"], R)
        check_indicator(rbg, voice_end, R)
    elif rbg:
        R.warn("fond", f"fond « {rbg.get('type')} » : contrôles de plans flat2d sautés")
    check_music(ep, a.episode, R)
    if d.get("decoupage") is not None:
        check_variete(d["decoupage"], a.episode, R)
        if (d["decoupage"].get("nouveaute") or "").strip():
            R.ok("variété", f"nouveauté déclarée : {d['decoupage']['nouveaute']}")
        else:
            R.warn("variété", "aucune « nouveaute » déclarée dans decoupage.json (brief §4.5 : une chose qu'aucun autre épisode n'a)")
    check_text(d["script"], d["words"], voice_end, a.episode, R, not a.no_script)
    check_captions(ep, d["words"], R)
    check_publication(a.episode, R)
    n = len(R.alerts)
    print(f"{n} alerte(s)" if n else "0 alerte : bon pour la planche")
    if a.json:
        json.dump([{"niveau": l, "categorie": c, "message": m} for l, c, m in R.items], open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.exit(1 if n else 0)


if __name__ == "__main__":
    main()
