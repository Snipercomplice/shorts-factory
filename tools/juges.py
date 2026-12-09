#!/usr/bin/env python3
"""Les juges qui manquaient à la chaîne (h 1/11 : « chaque maille du workflow supervisée par un agent qui va juger »).
Même moteur que tools/critique_planche.py (Gemini, bascule sur 8 modèles, juge Claude en code 3), même dossier de bord
(tools/bord.py) : chaque juge lit les verdicts d'avant, la vue d'ensemble et la référence externe de son étape, et
renvoie chaque défaut à l'étape qui l'a causé.

  python3 tools/juges.py sujet episodes/<id> ["proposition : titre, mécanisme, enjeu"]   # étape 1, AVANT le texte
        (proposition : python3 tools/sujets.py --proposition <id_sujet> ; seuils S+E+D+I ≥ 10, E, D, H ≥ 2 vérifiés par le code ;
         consigne V2 du 9/12 : étape 1 et critères de h lus dans editorial/recette.md, tous les dossiers d'épisodes en
         liste, le raton qui parle et paie l'erreur à l'image)
  python3 tools/juges.py sujet sujets/lots/<lot>/<id_sujet> "$(python3 tools/sujets.py --proposition <id_sujet>)"
        # un sujet d'un lot soumis à h, avant tout dossier d'épisode : le verdict s'écrit dans le dossier du lot
  python3 tools/juges.py voix episodes/<id>             # étape 2, après voix_gemini.py : Gemini ÉCOUTE voix.mp3
  python3 tools/juges.py publication episodes/<id>      # étape 8 : titre, légende, question, exceptions, heure
  python3 tools/juges.py contradicteur episodes/<id> --video export.mp4 [--ref URL_SHORT]
                                                        # sans brief : notre Reel contre un Short d'une chaîne
                                                        # « recette » ; il choisit et dit ce que l'autre fait mieux
  python3 tools/juges.py <juge> episodes/<id> --verdict v.json   # verdict écrit par la session Claude (code 3)

Indépendance : le juge sujet ne voit ni le texte ni la note de grille de l'auteur (seulement la proposition) ; le
contradicteur ne voit ni le brief ni nos règles. Sortie : episodes/<id>/critique_<juge>.json + une ligne dans bord.jsonl ;
code 0 = ok, 1 = à corriger (P0), 2 = erreur, 3 = juge Claude. Le contradicteur ne bloque jamais (code 0) : il nourrit
la veille. Coût Claude ≈ 0 (lire la sortie, ~300 tokens)."""
import base64, glob, json, os, re, subprocess, sys, time
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bord
from critique_planche import appel, juge_claude, grille as grille_images

ROOT = bord.ROOT


def _brief(section):
    """Extrait une section du brief (une seule source de règles)."""
    txt = open(os.path.join(ROOT, "studio/holo3d/BRIEF.md"), encoding="utf-8").read()
    m = re.search(rf"^## {re.escape(section)}\..*?(?=^## )", txt, re.S | re.M)
    return m.group(0) if m else ""


def _script(ep):
    p = os.path.join(ep, "script.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def _commun(ep, etape):
    return f"""Earlier verdicts in this episode's log (read them first):
{bord.contexte(ep, etape)}

What our own measured stats say works / does not work (shared by all reviewers, French):
{bord.vue_ensemble(2000)}

Best current practice OUTSIDE our channel for this step (weekly watch of the channels that are viral all the time):
{bord.reference(etape)}
If you know a technique clearly better than what this episode does at this step, say it in ecart_reference even if
our house rules are respected: respecting our rules is not the goal, being as good as the best Shorts is."""


def _format(cibles):
    return f"""Answer ONLY with JSON, in French, no markdown:
{{"ok": true|false, "note_sur_10": n, "resume": "one sentence",
{bord.CHAMPS_COMMUNS}
  "p0": [{{"plan": n, "probleme": "...", "correction": "...", "cible": "{cibles}"}}],
  "p1": [{{"plan": n, "probleme": "...", "correction": "...", "cible": "{cibles}"}}]
{bord.PREVISION_DOC}"""


# ------------------------------------------------------------------ sujet (étape 0)
def _recette_sujet():
    """Ce que la recette V2 dit du sujet, lu dans editorial/recette.md (une chose s'écrit une seule fois) : la ligne de
    l'étape 1 et les trois paragraphes qui la suivent (compensation, « je sais », critères de h)."""
    txt = open(os.path.join(ROOT, "editorial/recette.md"), encoding="utf-8").read()
    motifs = [r"^\| 1 \| \*\*Le sujet et l'enjeu\*\*.*$", r"^\*\*Sujet et récit se compensent\*\*.*$",
              r"^\*\*Du « je sais ».*$", r"^\*\*Critères de sujet de h.*$"]
    trouve = [m.group(0) for m in (re.search(x, txt, re.M) for x in motifs) if m]
    if len(trouve) != len(motifs):
        print("juge sujet : étape 1 ou critères de sujet introuvables dans editorial/recette.md (titres changés ?)")
        sys.exit(2)
    return "\n".join(trouve)


def _episodes_faits(sauf=""):
    """Une ligne par dossier d'épisode (id, titre ou premiers mots) : ce que le juge doit connaître pour dire « déjà
    traité ». episodes/CATALOGUE.md s'arrête à l'ép. 32 : le juge ne voyait aucun des films faits depuis."""
    out, base = [], os.path.join(ROOT, "episodes")
    for e in sorted(os.listdir(base)):
        d = os.path.join(base, e)
        if not os.path.isdir(d) or e == sauf:
            continue
        sc = _script(d)
        t = " ".join((l.get("text") or "") if isinstance(l, dict) else str(l) for l in sc.get("lines") or []).strip()
        titre = sc.get("title") or ""
        if not t and os.path.exists(os.path.join(d, "publication.json")):
            pub = json.load(open(os.path.join(d, "publication.json"), encoding="utf-8"))
            titre = titre or next((str(v.get(k)) for v in pub.values() if isinstance(v, dict)
                                   for k in ("title", "caption") if v.get(k)), "")
        out.append(f"{e}: {titre + ' | ' if titre else ''}{t[:150]}".rstrip(" :|"))
    return "\n".join(out)


def consigne_sujet(ep, proposition):
    cfg = json.load(open(os.path.join(ROOT, "config/publication.json"), encoding="utf-8"))
    rep = json.load(open(os.path.join(ROOT, "editorial/en_vigueur.json"), encoding="utf-8"))["reperes"]["film"]
    serie, (d0, d1) = cfg["serie"]["nom"], rep["duree_s"]
    radar = sorted(glob.glob(os.path.join(ROOT, "recherche/radar/20*.md")))
    tendances = open(radar[-1], encoding="utf-8").read()[:2500] if radar else "(no trend report)"
    return f"""You are an INDEPENDENT topic editor for "Under the Hood": a series of {d0}-{d1}-second hand-drawn 2D animated
Reels called "{serie}" (Instagram and Facebook), for English-speaking drivers. You did not write this proposal and you
are paid to kill weak topics before any drawing starts.

Proposal:
{proposition}

House rules for a topic (recipe V2, French). The owner's criteria in the last paragraph are binding:
{_recette_sujet()}

Every episode already made, one line each (id, then title or first words). A mechanism already explained = P0
"déjà traité". A close neighbour = P1: name it.
{_episodes_faits(os.path.basename(ep))}

This week's trend report (what rises now):
{tendances}

{_commun(ep, "sujet")}

Our character: a raccoon who TALKS to the viewer ("I", "you"), a curious friend who made the same mistake yesterday.
He lives the problem, bets on the wrong cause like the viewer, pays for it on screen (money, time, a breakdown, mild
embarrassment), then the object shows him the hidden cause and one simple gesture fixes it. Adult tone, one subtle joke
at most, never slapstick. A topic where he cannot visibly make the viewer's mistake and pay for it is weak for us.

Answer the two tests of step 1 yourself: would a viewer show their phone to someone for this? Does the raccoon pay
for the mistake on screen?

Score the grid YOURSELF, 0-3 each, without trusting any score the author may have given:
S surprise (0 = nothing to contradict, 3 = most people believe the opposite), E stake for "you" (0 = pure curiosity,
3 = body, being stranded or money, with a gesture to change tomorrow), D a precise person to send it to (0 = nobody,
3 = one person comes to mind at once), I one image (3 = the mechanism is seen in one image with the text hidden),
H the raccoon can make the mistake himself and pay for it visibly (0 = nothing to do, 3 = one clear gesture and a
visible price).
P0 if S+E+D+I < 10, if E, D or H < 2, if the topic is already covered, if there is no false belief a viewer would
really bet on, if the proposal has no primary source (manufacturer manual, regulator, insurer, automobile-club
research) or states a number or a mechanism that its source does not support, if the topic is niche (it does not hold
for almost any car and any driver), or if the opening image would not be understood at once with the sound off (a dark
cabin with a small lit object fails).
P1 if it is a rare accident rather than an ordinary gesture that goes wrong, if nothing shows the belief is widespread
(say what would prove it), if the loss is not visible in the opening image, if it is too close to a previous episode.
{_format("sujet")},
  "grille": {{"S": n, "E": n, "D": n, "I": n, "H": n, "total": n}},
  "tests": {{"montrer_telephone": true|false, "raton_paie": true|false, "pourquoi": "one sentence"}},
  "fausse_intuition": "what most people wrongly believe", "destinataire": "who the viewer sends it to",
  "meilleur_angle": "a stronger angle on the same topic if any"}}
total = S+E+D+I (out of 12). ok = true only if total >= 10, E, D, H >= 2 and no P0."""


def regles_sujet(v):
    """Les seuils se vérifient dans le code (leçon du 1/11 : le juge ne compte pas) : un juge qui écrit ok avec une
    grille sous les seuils est corrigé."""
    g = v.get("grille") or {}
    try:
        total = sum(int(g.get(k, 0)) for k in "SEDI")
        bas = [k for k in "EDH" if int(g.get(k, 0)) < 2]
    except (TypeError, ValueError):
        return
    g["total"] = total
    if total < 10 or bas:
        v["ok"] = False
        v.setdefault("p0", []).append({"plan": 0, "probleme": f"grille {total}/12" + (f", {'/'.join(bas)} < 2" if bas else ""),
                                       "correction": "autre sujet (tools/sujets.py --prochain)", "cible": "sujet"})


# ------------------------------------------------------------------ voix (étape 2)
def consigne_voix(ep):
    s = _script(ep)
    lignes = "\n".join(f"{i+1}. {l['text']}" for i, l in enumerate(s.get("lines", [])))
    duree, mps = mesure_voix(ep)
    return f"""Measured by script (trust these, do not estimate them yourself): duration {duree:.1f} s,
{mps:.2f} words per second (house target 2.6-3.0).

You are a voice director for viral 30-second explainer Shorts. LISTEN to the attached voice-over (AI voice,
Gemini TTS "Kore", storyteller profile). You hear it as a viewer scrolling Reels would, then as a director.

Script it must say, word for word:
{lignes}
Line the viewer must remember (ligne_cle), must be said word for word and STAND OUT: {s.get('ligne_cle', '(none)')}
Key number(s) of the episode: see the script.

House voice rules (French):
{_brief("5")[:1500]}

{_commun(ep, "voix")}

Check, with plan = line number (1-based):
V1 every word of the script is said, nothing added, nothing garbled, numbers said clearly (P0, cible voix).
V2 the ligne_cle stands out: slower, stressed, a short pause before it; said flat like the rest = P0 (cible voix).
V3 the first sentence grabs: energy, no slow start, first word within 0.3 s (P0 if dull).
V4 rhythm: no sentence rushed, no pause > 0.5 s inside a sentence, no monotone stretch longer than two sentences (P1).
V5 credibility: mispronounced word, robotic artefact, wrong stress on a key word, tone that contradicts the meaning (P0).
V6 if a defect comes from the WRITING (sentence too long to breathe, tongue-twister, number hard to say), cible texte.
{_format("voix|texte")},
  "mesures": {{"duree_s": n, "mots_par_seconde": n, "ligne_cle_appuyee": true|false}}}}
ok = true only if no P0."""


def mesure_voix(ep):
    """Durée (ffprobe) et débit réels : Gemini les estimait mal (3,65 mots/s annoncés pour 2,9 mesurés, ép. 21)."""
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                        os.path.join(ep, "voix.mp3")], capture_output=True, text=True)
    duree = float(r.stdout.strip() or 0)
    mots = sum(len(l["text"].split()) for l in _script(ep).get("lines", []))
    return duree, (mots / duree if duree else 0)


def regles_voix(ep, v):
    """P0 posés par le code, pas laissés à l'humeur du juge : ligne_cle non appuyée, débit hors plage."""
    duree, mps = mesure_voix(ep)
    v.setdefault("mesures", {}).update({"duree_s": round(duree, 2), "mots_par_seconde": round(mps, 2)})
    p0 = v.setdefault("p0", [])
    if _script(ep).get("ligne_cle") and v["mesures"].get("ligne_cle_appuyee") is False:
        p0.append({"plan": 0, "probleme": "la ligne à retenir est dite aussi plat que le reste",
                   "correction": "régénérer cette phrase seule (avec la phrase d'avant) en la ralentissant, pause avant",
                   "cible": "voix"})
    if mps > 3.1:
        p0.append({"plan": 0, "probleme": f"débit {mps:.2f} mots/s (> 3,1)", "correction": "atempo 0,95 (brief §5, leçon 30/10)",
                   "cible": "voix"})
    if p0:
        v["ok"] = False


# ------------------------------------------------------------------ publication (étape 8)
def controles_publication(ep):
    """Contrôles sans IA (P0 directs) : longueurs, question, heure, sorties du même jour (config → rythme), lint."""
    p0, pub, st = [], {}, {}
    try:
        pub = json.load(open(os.path.join(ep, "publication.json"), encoding="utf-8"))
        st = json.load(open(os.path.join(ep, "statut.json"), encoding="utf-8"))
    except (OSError, ValueError) as e:
        return [{"plan": 0, "probleme": f"fichier illisible : {e}", "correction": "écrire publication.json et statut.json",
                 "cible": "publication"}], pub, st
    yt, ig = pub.get("youtube", {}), pub.get("instagram", {})
    def err(m, c):
        p0.append({"plan": 0, "probleme": m, "correction": c, "cible": "publication"})
    # le juge publication passe EN DERNIER (h 1/11 18:39Z « faut pas sortir s'il est pas nickel ») : planche et vidéo ok,
    # verdict vidéo plus récent que la planche, sinon P0 (la publication ne rattrape jamais une vidéo pas ok)
    d = bord.derniers(ep)
    for e in ("planche", "video"):
        if e not in d or not d[e]["ok"]:
            err(f"juge {e} pas ok ({d[e].get('note') if e in d else 'aucun verdict'}/10) : pas de publication",
                f"corriger puis relancer le juge {e} ; le juge publication passe en dernier")
    if "planche" in d and "video" in d and d["video"]["date"] < d["planche"]["date"]:
        err("verdict vidéo plus ancien que la dernière planche", "rendre la vidéo et relancer le juge vidéo")
    if not yt.get("title") or len(yt["title"]) > 100:
        err(f"titre YouTube absent ou > 100 caractères ({len(yt.get('title', ''))})", "titre ≤ 70 caractères, la question du Short")
    if len(ig.get("caption", "")) > 2200:
        err("légende Instagram > 2 200 caractères", "raccourcir")
    q = pub.get("commentaire") or _script(ep).get("description_question", "")
    for nom, txt in (("description YouTube", yt.get("description", "")), ("légende Instagram", ig.get("caption", ""))):
        if q and q.split("?")[0][:25] not in txt:
            err(f"question du public absente de la {nom}", "ajouter la question oui/non")
        if "Good to know" not in txt:
            err(f"ligne « Good to know: » absente de la {nom}", "nommer l'exception du sujet (champ exceptions)")
        if re.search(r"\b(music|musique|credit|crédit)\b.*\b(by|par|mixkit|macleod)\b", txt, re.I):
            err(f"ligne de crédit dans la {nom}", "aucun crédit (décision de h 29/10)")
    pa = st.get("publish_at")
    if not pa:
        err("statut.json sans publish_at", "python3 tools/planning.py --assigner")
    else:
        from zoneinfo import ZoneInfo
        ryt = json.load(open(os.path.join(ROOT, "config/publication.json"), encoding="utf-8"))["rythme"]   # seul endroit où le rythme s'écrit
        ny = ZoneInfo(ryt["jour"])
        jour = datetime.fromisoformat(pa.replace("Z", "+00:00")).astimezone(ny).date()
        meme = []
        for f in glob.glob(os.path.join(ROOT, "episodes/*/statut.json")):
            try:
                o = json.load(open(f, encoding="utf-8"))
            except ValueError:
                continue
            if o.get("publish_at") and o.get("etape") != "abandonne" and \
                    datetime.fromisoformat(o["publish_at"].replace("Z", "+00:00")).astimezone(ny).date() == jour:
                meme.append(os.path.basename(os.path.dirname(f)))
        if len(meme) > ryt["max_par_jour"]:
            err(f"{len(meme)} sorties le même jour de {ryt['jour']} ({jour}) : {', '.join(sorted(meme))}",
                f"{ryt['max_par_jour']} sortie par jour au plus (config/publication.json → rythme ; planning.py --assigner)")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "tools/lint_episode.py"), "--publication", ep],
                       capture_output=True, text=True)
    for l in r.stdout.splitlines():
        if "ALERTE" in l:
            err("lint publication : " + l.strip()[:200], "corriger publication.json")
    return p0, pub, st


def consigne_publication(ep, pub, st):
    s = _script(ep)
    lignes = " ".join(l["text"] for l in s.get("lines", []))
    return f"""You are the packaging editor of a viral Shorts channel (title, caption, first comment, posting time).

Spoken script: {lignes}
Facts and sources the author checked: {json.dumps(s.get('facts', []), ensure_ascii=False)[:2500]}
Publication texts: {json.dumps(pub, ensure_ascii=False)[:4000]}
Planned time (UTC): {st.get('publish_at')}

{_commun(ep, "publication")}

Check: P1 the title makes a scroller curious within 2 seconds and promises exactly what the video delivers (no bait);
P2 every number in the title/caption matches the script (mph AND km/h when both appear, same rounding); P3 the
"Good to know:" line names the exception a commenter would raise, and it is TRUE; P4 the yes/no question is about the
viewer's own habit, not a fact given in the video; P5 hashtags 3-5, relevant; P6 nothing a platform would flag
(misleading medical/legal claim, unsafe advice). A false fact or a broken promise = P0.
{_format("publication|texte")}}}
ok = true only if no P0."""


# ------------------------------------------------------------------ contradicteur (sans brief)
def ref_par_defaut():
    """1er Short des chaînes « recette » du dernier radar (.json), sinon None."""
    js = sorted(glob.glob(os.path.join(ROOT, "recherche/radar/20*.json")))
    for f in reversed(js):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except ValueError:
            continue
        for c in d.get("recettes", []):
            if c.get("top"):
                return f"https://www.youtube.com/shorts/{c['top'][0]['id']}", c["channel"]
    return None, None


def consigne_contradicteur(chaine):
    return f"""Two vertical short videos. VIDEO A = a contact sheet (2 frames per second, read left to right, sound
missing) of a car explainer. VIDEO B = a Short from {chaine or 'a channel'} that is viral all the time.
You have no rules to apply: you are a 22-year-old who scrolls Reels two hours a day, then a brutally honest editor.
1. Which one do you keep watching to the end, and at which second would you swipe A away? 2. List the 3 techniques B
uses that A does not (hook, pacing, framing, story, character, sound if you can infer it, ending), most important first.
For each: can it be done WITHOUT a face, with an AI voice and 2D motion design? (transposable true/false).
3. One thing A does better than B, if any.
Answer ONLY with JSON, in French, no markdown:
{{"ok": true, "note_sur_10": n_for_A, "choix": "A|B", "swipe_s": n, "resume": "one sentence",
  "techniques": [{{"quoi": "...", "transposable": true|false, "comment": "how we could do it"}}],
  "a_mieux": "...", "non_examine": ["..."], "ecart_reference": "the single most important technique from the list",
  "p0": [], "p1": [{{"plan": 0, "probleme": "technique manquante", "correction": "...", "cible": "decoupage|texte|voix|sujet"}}]}}"""


def planche_contact(video):
    import tempfile
    sheet = os.path.join(tempfile.mkdtemp(), "contact.jpg")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", video, "-vf",
                    "fps=2,scale=180:-1,drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=14:fontcolor=yellow,tile=10x6",
                    "-frames:v", "1", "-q:v", "4", sheet], check=True)
    return sheet


def b64(path):
    return base64.b64encode(open(path, "rb").read()).decode()


# ------------------------------------------------------------------ commun
def rendre(ep, juge, v, modele, bloquant=True):
    v["_meta"] = {"modele": modele, "date": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    out = os.path.join(ep, f"critique_{juge}.json")
    json.dump(v, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    etape = juge if juge in bord.ETAPES else None
    if etape:
        bord.ecrire(ep, etape, v, modele)
    print(f"{os.path.basename(ep)} · juge {juge} ({modele}) : {'OK' if v.get('ok') else 'À CORRIGER'} · {v.get('note_sur_10')}/10")
    if v.get("resume"):
        print(f"  {v['resume']}")
    if v.get("grille"):
        print(f"  GRILLE : {v['grille']}")
    for t in v.get("techniques", []):
        print(f"  TECHNIQUE {'transposable' if t.get('transposable') else 'non transposable'} : {t.get('quoi')} → {t.get('comment')}")
    for niv in ("p0", "p1"):
        for x in v.get(niv, []):
            print(f"  {niv.upper()} [{x.get('plan')}] → {bord.RENVOI.get(x.get('cible'), x.get('cible'))} : {x.get('probleme')} → {x.get('correction')}")
    for x in v.get("non_examine", []):
        print(f"  NON EXAMINÉ : {x}")
    if v.get("ecart_reference"):
        print(f"  ÉCART À LA RÉFÉRENCE : {v['ecart_reference']}")
    if isinstance(v.get("prevision"), dict):
        print(f"  PRÉVISION : {v['prevision'].get('pct_regarde')} % regardé, {v['prevision'].get('partages_pm')} ‰ partages")
    print(f"→ {out}")
    sys.exit(0 if (v.get("ok") or not bloquant) else 1)


def main():
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ("sujet", "voix", "publication", "contradicteur"):
        print(__doc__); sys.exit(2)
    juge, ep = a[0], a[1].rstrip("/")
    opt = {a[i]: a[i + 1] for i in range(2, len(a) - 1) if a[i].startswith("--")}
    if opt.get("--verdict"):
        v = json.load(open(opt["--verdict"], encoding="utf-8"))
        if juge == "sujet":
            regles_sujet(v)
        return rendre(ep, juge, v, "claude-session", juge != "contradicteur")
    media, extra_p0 = "texte seul", []
    if juge == "sujet":
        prop = a[2] if len(a) > 2 and not a[2].startswith("--") else None
        if not prop:
            s = _script(ep)
            prop = f"Title: {s.get('title')}\nImpact image: {s.get('image_choc')}\nMain fact: {(s.get('facts') or [''])[0][:400]}"
        parts = [{"text": consigne_sujet(ep, prop)}]
    elif juge == "voix":
        media = os.path.join(ep, "voix.mp3")
        parts = [{"text": consigne_voix(ep)}, {"inline_data": {"mime_type": "audio/mp3", "data": b64(media)}}]
    elif juge == "publication":
        extra_p0, pub, st = controles_publication(ep)
        parts = [{"text": consigne_publication(ep, pub, st)}]
    else:
        if "--video" not in opt:
            print("contradicteur : --video export.mp4 requis"); sys.exit(2)
        ref, chaine = opt.get("--ref"), None
        if not ref:
            ref, chaine = ref_par_defaut()
        if not ref:
            print("contradicteur : aucune référence (lancer tools/radar.py sur le Mac, ou --ref URL)"); sys.exit(2)
        media = planche_contact(opt["--video"])
        parts = [{"text": consigne_contradicteur(chaine)}, {"text": "VIDEO A:"},
                 {"inline_data": {"mime_type": "image/jpeg", "data": b64(media)}}, {"text": "VIDEO B:"},
                 {"file_data": {"file_uri": ref, "mime_type": "video/mp4"}}]
    r = appel(parts)
    if r is None:
        prompt = parts[0]["text"]
        if juge == "voix":
            prompt += ("\n\n(Juge Claude : Claude n'entend pas l'audio. Retranscrire voix.mp3 avec "
                       "tools/whisper_cloud (V1), mesurer la durée et le débit ; V2-V5 → non_examine.)")
        juge_claude(ep, juge, prompt, media)
    modele, v, _ = r
    if juge == "voix":
        regles_voix(ep, v)
    if juge == "sujet":
        regles_sujet(v)
    if extra_p0:
        v["p0"] = extra_p0 + (v.get("p0") or [])
        v["ok"] = False
    rendre(ep, juge, v, modele, juge != "contradicteur")


if __name__ == "__main__":
    main()
