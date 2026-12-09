#!/usr/bin/env python3
"""Critique automatique d'une planche (avant h) ou d'un export vidéo (après qa_video), par Gemini vision.

h (30/10) : « le workflow doit pouvoir voir si la planche est ok ou s'il doit y avoir d'autres choses ».
Le juge reçoit l'image (ou la vidéo), le texte (script.json), le découpage (fil rouge, nouveauté) et la grille
§7 du brief (studio/holo3d/BRIEF.md), plus le contrôle « monde réel » (où, quand, sol, sons). Il rend un verdict
JSON : ok, P0 (bloquants), P1, manques (ce qu'un spectateur attendrait et qui n'y est pas), avec le plan visé.
Coût Claude ≈ 0 (seul le verdict est lu, ~300 tokens) ; coût Gemini : une requête.

Usage :
  python3 tools/critique_planche.py episodes/<id> [--times 0.5,2.4,…]    # REFAIT la planche (planche.sh) puis la juge
                                                                        # (--sans-refaire : juger l'image existante)
  python3 tools/critique_planche.py episodes/<id> --image autre.png [--precedente planche_ep_N-1.png]
  python3 tools/critique_planche.py episodes/<id> --video export.mp4    # après le rendu : planche contact 2 i/s (60 vues)
  python3 tools/critique_planche.py episodes/<id> --video export.mp4 --brut   # la vidéo elle-même (≤ 18 Mo, quota)
  python3 tools/critique_planche.py episodes/<id> [--video export.mp4] --verdict v.json   # enregistrer un verdict Claude
  python3 tools/critique_planche.py episodes/<id> --texte               # AVANT la voix : test du spectateur pressé (1/11),
                                                                        # texte seul, sans image (≈ 0 token Claude)
  python3 tools/critique_planche.py episodes/<id> --sans-script         # APRÈS le juge planche ok (2/11) : juge visuel
        # indépendant : 1) lit les 8 images de build/<id>/planche/ SANS le script (ce qu'un spectateur sans le son croit
        # voir affirmer) ; 2) confronte cette lecture au texte et à la ligne « Good to know ». P0 = contradiction
        # substantielle (une image prise seule affirme le contraire du message, ou un fait faux : le graphe de l'ép. 22) ;
        # une ambiguïté mineure = P1, jamais bloquante. Retour arrière : JUGE_AVEUGLE=0 (sort 0 sans rien faire) ;
        # --avis = ne bloque jamais (code 0 même avec P0). Verdict : critique_aveugle.json, bord étape « aveugle ».
Chaque verdict est aussi ajouté au dossier de bord (tools/bord.py : contexte des étapes d'avant, renvoi à l'étape fautive,
non_examine, ecart_reference).
Sortie : episodes/<id>/critique_planche.json (ou critique_video.json, critique_texte.json) ; code 0 = ok, 1 = à corriger, 2 = erreur,
3 = aucun modèle n'a répondu → juge Claude (lire critique_<kind>_a_juger.md, juger, puis --verdict).
Bascule (31/10) : liste MODELS (quota du jour épuisé ou 404 = modèle sauté tout de suite ; 503 = 1 reprise à 10 s ;
2 tours), puis secours OpenAI-compatible si JUGE_SECOURS_URL + JUGE_SECOURS_MODELE sont définis (ex. xAI Grok :
https://api.x.ai/v1/chat/completions, clé injectée par le proxy), puis juge Claude (code 3).
Garder/jeter : chaque essai est ajouté à critique_<planche|video>_essais.jsonl (note + découpage) ; on garde la meilleure
version notée, pas la dernière (decoupage_meilleur.json écrit si l'essai courant fait moins bien).
Boucle prévue (brief §6) : corriger le découpage et relancer, 2 tours au plus, puis h ne voit que la version jugée
ok, verdict joint. Clé : en-tête x-goog-api-key injecté par le proxy dans le cloud (GEMINI_API_KEY ailleurs).
"""
import base64, json, os, re, sys, time, urllib.error, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bord  # dossier de bord commun à tous les juges (1/11)

# Ordre de repli (sondé le 31/10 16:20Z, compte gratuit) : 3.6 / 3.5 / 3-flash-preview répondent ; 3.8 / 3.7 / flash-latest
# souvent 503 « high demand » ; les « pro » = 429 limite 0 sur le gratuit (retirés : ils faisaient perdre 4,5 min) ;
# gemma-4 écarté (500/502 sur une planche, 2 min perdues). Surcharge possible : JUGE_MODELES="m1,m2".
MODELS = os.environ.get("JUGE_MODELES", "gemini-3.6-flash,gemini-3.5-flash,gemini-3-flash-preview,gemini-3.8-flash,"
                        "gemini-3.7-flash,gemini-flash-latest,gemini-3.5-flash-lite,gemini-flash-lite-latest").split(",")
PASSES = 2          # tours complets de la liste ; entre deux tours, pause de 60 s (les 503 sont des pics courts)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def grille():
    txt = open(os.path.join(ROOT, "studio/holo3d/BRIEF.md"), encoding="utf-8").read()
    m = re.search(r"## 7\..*?(?=\n## 8\.)", txt, re.S)
    return m.group(0) if m else ""


def consigne_texte(ep):
    """Juge de CLARTÉ (1/11, h : « des fois je suis embrouillé devant le reel, ça doit être concis, clair, et que le gars
    se rappelle via l'impact »). Texte seul, avant la voix : simule un spectateur qui entend le Reel UNE fois en
    scrollant. Grille : brief §2 ter (C1-C6) et, depuis le 2/11, C0 accroche (brief §2 quater, règle A)."""
    s = json.load(open(os.path.join(ep, "script.json"), encoding="utf-8"))
    lignes = "\n".join(f"- [{l['key']}] {l['text']}" for l in s["lines"])
    hooks = "\n".join(f"   - {h}" for h in (s.get("hooks") or [])) or "   (none: propose three, one per form)"
    if s.get("accroche_variante") == "S":     # essai tiré au sort (2/11) : bras « scène », C0 (a)(b) ne s'appliquent pas
        c0 = """C0 RANDOMISED TRIAL, arm S ("scene" hook): this episode's first sentence must put "you" inside a lived scene
   WITHOUT announcing a loss or attacking a belief (that is the other arm). Do NOT report the absence of a loss or of a
   question as a defect. Report P0 only if (c) it already gives the answer or the mechanism, or (d) it overstates a fact
   (the hook must be true as worded), or if it is not a scene at all. Copy lines[0] unchanged into "accroche"."""
    else:
        c0 = f"""C0 The hook (first sentence; 2/11, our hooks describe the situation instead of opening a gap). P0 if ANY of:
   (a) no precise question in your head after it (a neutral scene like "You change your oil every 3,000 miles, like the
   sticker says." or "On freezing mornings, you start the car and wait." = P0); (b) no loss for "you" (money with an
   amount that matters, body, car) and no belief of the viewer under attack; (c) it already gives the answer or the
   mechanism, so nothing is left to wait for; (d) it is vague clickbait the video does not pay off within 8 s, or it
   overstates the fact (the hook must be true as worded: never stronger than the "Good to know" line of the description
   allows; "That 3,000-mile sticker doesn't know your engine." is fine, "Your 3,000-mile oil change is throwing money
   away." overstates for severe-use cars). Strong references: "That 3,000-mile sticker is costing you
   money every year." (loss + hidden why), "Never wear this while driving in winter." (ban + hidden object), "Premium
   gas is a waste of your money in most cars." (belief attacked + hidden why). No "might", "maybe", "can" hedging.
   Hook candidates from the author (pick the strongest that stays TRUE, or write a better one, in "accroche"):
{hooks}"""
    return f"""You are an ordinary English-speaking driver scrolling Instagram Reels, slightly distracted. You hear this
30-second car explainer ONCE, at speaking pace, no rewind. Then you are a strict viral-shorts script editor.

Title: {s.get('title', '')}
Spoken script:
{lines_or(lignes)}
Line the author wants remembered (ligne_cle): {s.get('ligne_cle', '(none)')}
Impact image the author wants (image_choc): {s.get('image_choc', '(none)')}

Step 0, as the viewer, you hear ONLY the first sentence (about 2.5 s) with the title on screen, thumb on the screen:
do you stop scrolling? Write the precise question it puts in your head (or "none").
Step 1, as the viewer: after one listen, write what you remember in ONE sentence of 12 words max.
Step 2, as the editor, apply this grid (P0 = must fix before recording the voice):
{c0}
C1 More than ONE key number the viewer must hold in mind, or any arithmetic to follow (P0).
C2 More than ONE mechanism or more than one claim to understand; any sentence that brings a second topic (a law, a
   year, an agency, a side case) instead of serving the single idea (P0). Name the sentence to cut.
C3 A sentence that only makes sense if you heard the previous one perfectly, a pronoun with an unclear referent, a
   verbless fragment, a riddle-like line, or two words used for the same thing (P0). Quote it.
C4 Your Step 1 sentence must match the ligne_cle in meaning; if it does not, or if the ligne_cle is missing, P0.
C5 The impact: before 8 s there is a concrete consequence you can SEE for your body, your car or your money
   (legs broken, car stopping past the one ahead, money burning). Abstract quantities (percent, degrees, density,
   efficiency) without that image = P0.
C6 The ending: the viewer knows exactly what to do or what to tell someone, stated plainly. An ending that asks the
   viewer to infer the point = P1.
Use plan = the line number (1-based) and cible = "texte" for every item. If the problem comes from the SUBJECT
itself (nothing surprising, no stake), use cible = "sujet".

Earlier verdicts in this episode's log (read them; do not repeat a fixed issue):
{bord.contexte(ep, "texte")}
What our measured stats say works / does not work (shared by all reviewers):
{bord.vue_ensemble(1800)}
Best current practice outside our channel for this step (weekly watch, compare against it):
{bord.reference("texte")}

Answer ONLY with JSON, in French, no markdown:
{{"ok": true|false, "note_sur_10": n, "retenu": "your Step 1 sentence (English)",
  "question_accroche": "your Step 0 question, or none", "accroche": "the hook to record (English, true as worded)",
{bord.CHAMPS_COMMUNS}
  "idees": ["each distinct idea or number the viewer must hold, one per item"],
  "p0": [{{"plan": n, "probleme": "...", "correction": "rewrite proposal in English", "cible": "texte"}}],
  "p1": [{{"plan": n, "probleme": "...", "correction": "...", "cible": "texte"}}],
  "manques": [], "points_forts": ["..."]}}
{bord.PREVISION_DOC}
ok = true only if there is no P0 at all."""


def consigne(ep, kind):
    s = json.load(open(os.path.join(ep, "script.json"), encoding="utf-8"))
    d = {}
    if os.path.exists(os.path.join(ep, "decoupage.json")):
        d = json.load(open(os.path.join(ep, "decoupage.json"), encoding="utf-8"))
    lignes = "\n".join(f"- [{l['key']}] {l['text']}" for l in s["lines"])
    desc = ""
    if os.path.exists(os.path.join(ep, "publication.json")):  # h 31/10 : l'exception du sujet doit être dans la description
        pub = json.load(open(os.path.join(ep, "publication.json"), encoding="utf-8"))
        desc = (f"\nYouTube description:\n{pub.get('youtube', {}).get('description', '')}\n"
                f"Instagram/Facebook caption:\n{pub.get('instagram', {}).get('caption', '')}\n"
                "DESCRIPTION CHECK: the claim of this Short has limits. If a well-known exception a viewer would raise in "
                "the comments (diesel, deep cold, older car without the system, a different car type…) is missing from the "
                "\"Good to know:\" line, or a stated exception is false, report it as P0 with plan 0 and cible texte.\n")
    plans = "\n".join(f"- plan {i+1} : scène {p['scene']}, phrase {p.get('phrase')}" for i, p in enumerate(d.get("plans", [])))
    quoi = ("a STORYBOARD SHEET: 8 key frames of a vertical 1080x1920 YouTube Short, each labelled with its time and the "
            "spoken sentence" if kind == "planche" else "a CONTACT SHEET of the FINAL EXPORT of a vertical YouTube "
            "Short: 2 frames per second, read left to right then top to bottom, timestamp in yellow (sound not included)")
    return f"""You are the strict final reviewer of an animated 2D car-explainer YouTube Short (series "Under the Hood").
You receive {quoi}. Judge it like a demanding viral-shorts editor AND like an ordinary viewer with common sense.

Spoken script (English, Kore voice):
{lines_or(lignes)}
Title: {s.get('title', '')}{desc}
Visual thread (fil rouge): {d.get('fil_rouge', '')}
What is new in this episode (must be visible): {d.get('nouveaute', '')}
Shot list:
{plans}

House review grid (French, P0 = must fix before render, P1 = should fix):
{grille()}

Also check the REAL-WORLD test: where are we, what time of day, on what ground, does it look like real life,
is anything obvious missing that a viewer would expect (a background, a road, a seat, a sound, a person, a scale cue)?
Also: is the mechanism SHOWN (hide the subtitle: does the image show the verb of the voice)? Is it clear in 0.5 s
where to look? Would the first frame stop a scroller with the sound off? Is anything drawn physically wrong
(object through a seat, body parts in impossible places, floating car)?

House decisions that are NOT defects (never report them): the final black card "FOLLOW FOR MORE!" (1-2 s, the
owner's explicit choice; the loop is judged between the last shot BEFORE it and the first shot); burned-in subtitles of
2-3 words; the bottom dark band below the subtitles (platform UI area).

Earlier verdicts in this episode's log (subject, text, voice…): read them; a defect caused upstream keeps its cible
(texte, voix), it is not a shot problem.
{bord.contexte(ep, kind)}
What our measured stats say works / does not work (shared by all reviewers):
{bord.vue_ensemble(1800)}
Best current practice outside our channel for this step (weekly watch, compare against it):
{bord.reference(kind)}

Answer ONLY with JSON, in French, no markdown:
{{"ok": true|false, "note_sur_10": n,
{bord.CHAMPS_COMMUNS}
  "p0": [{{"plan": n, "probleme": "...", "correction": "...", "cible": "decoupage|scene|texte|voix"}}],
  "p1": [{{"plan": n, "probleme": "...", "correction": "...", "cible": "decoupage|scene|texte"}}],
  "manques": ["ce qu'il faudrait ajouter, concret"],
  "points_forts": ["..."],
  "drole": 0|1|2}}
"drole" (grid O, 1/11): 0 = nothing funny; 1 = one visual beat makes you smile (the character makes the episode's mistake
and suffers it: slips, gets splashed, blackened by smoke, thrown into the seat, deflates after showing off); 2 = you
would send it for the gag alone. {bord.PREVISION_DOC}
"cible": decoupage = fixable by changing the shot list (timing, camera, which scene, labels); scene = the drawing
itself must change (code of the 2D scene); texte = the spoken script must change.
ok = true only if there is no P0 at all."""


def lines_or(x):
    return x or "(no lines)"


def _json_libre(txt):
    """Gemma et les modèles OpenAI-compatibles ne garantissent pas le JSON pur : retirer ```json … ``` et prendre {…}."""
    txt = re.sub(r"^```(?:json)?|```$", "", txt.strip(), flags=re.M).strip()
    return json.loads(txt[txt.find("{"):txt.rfind("}") + 1] if "{" in txt else txt)


def _gemini(model, parts):
    cfg = {"temperature": 0.2}
    if not model.startswith("gemma"):          # gemma refuse responseMimeType
        cfg["responseMimeType"] = "application/json"
    body = json.dumps({"contents": [{"parts": parts}], "generationConfig": cfg}).encode()
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=body,
        headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
    r = json.load(urllib.request.urlopen(req, timeout=300))
    txt = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"] if not p.get("thought"))
    return _json_libre(txt), r.get("usageMetadata", {})


def _secours_openai(parts):
    """Juge de secours hors Google, format OpenAI chat/completions (xAI Grok, OpenRouter…). Inactif tant que
    JUGE_SECOURS_URL et JUGE_SECOURS_MODELE ne sont pas définis ; la clé est injectée par le proxy (jamais dans le dépôt)."""
    url, model = os.environ.get("JUGE_SECOURS_URL"), os.environ.get("JUGE_SECOURS_MODELE")
    if not (url and model):
        return None
    content = []
    for p in parts:
        if "text" in p:
            content.append({"type": "text", "text": p["text"]})
        else:
            d = p["inline_data"]
            content.append({"type": "image_url", "image_url": {"url": f"data:{d['mime_type']};base64,{d['data']}"}})
    body = json.dumps({"model": model, "temperature": 0.2, "messages": [{"role": "user", "content": content}]}).encode()
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json",
                                                          "Authorization": "Bearer " + os.environ.get("JUGE_SECOURS_CLE", "x")})
    r = json.load(urllib.request.urlopen(req, timeout=300))
    u = r.get("usage", {})
    return f"secours:{model}", _json_libre(r["choices"][0]["message"]["content"]), {"totalTokenCount": u.get("total_tokens")}


def _diagnostic(e):
    """→ (raison, attente_s). raison : 'mort' (passer au modèle suivant pour tout l'appel), 'pic' (réessayer plus tard)."""
    code = getattr(e, "code", 0)
    corps = ""
    try:
        corps = e.read().decode("utf-8", "replace") if hasattr(e, "read") else ""
    except Exception:
        pass
    if code in (400, 403, 404):
        return "mort", 0
    if code == 429:
        if "PerDay" in corps or "limit: 0" in corps:
            return "mort", 0                     # quota du jour épuisé (ou modèle absent du gratuit) : inutile d'attendre
        m = re.search(r'"retryDelay":\s*"(\d+)', corps)
        attente = int(m.group(1)) + 2 if m else 30
        return ("pic", attente) if attente <= 65 else ("mort", 0)
    return "pic", 10                              # 500/502/503, délai, réponse illisible


def appel(parts):
    """Bascule automatique : chaque modèle Gemini (1 essai + 1 reprise si pic court), PASSES tours, puis le secours
    OpenAI-compatible s'il est configuré. Rien n'a répondu → None (main() passe en mode « juge Claude »)."""
    morts, err = set(), None
    for tour in range(PASSES):
        if tour:
            print("  (tour suivant de la liste dans 60 s)", file=sys.stderr); time.sleep(60)
        for model in MODELS:
            if model in morts:
                continue
            for essai in range(2):
                try:
                    v, usage = _gemini(model, parts)
                    return model, v, usage
                except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, KeyError, IndexError,
                        json.JSONDecodeError, ValueError) as e:
                    raison, attente = _diagnostic(e)
                    err = f"{model}: {getattr(e, 'code', '')} {e}"[:160]
                    print(f"  ({raison} · {err})", file=sys.stderr)
                    if raison == "mort":
                        morts.add(model); break
                    if essai == 0:
                        time.sleep(attente)
        if len(morts) == len(MODELS):
            break
    try:
        r = _secours_openai(parts)
        if r:
            return r
    except Exception as e:
        print(f"  (secours : {str(e)[:160]})", file=sys.stderr)
    print(f"Gemini indisponible ({err})", file=sys.stderr)
    return None


def juge_claude(ep, kind, prompt, media):
    """Dernier recours (31/10) : aucun modèle n'a répondu. On prépare le dossier pour qu'un fil Claude SÉPARÉ juge à la
    place de Gemini (V2, 9/12 : jamais le fil qui fabrique ; cahier de refonte, « ne jamais te juger toi-même ») : il lit
    l'image UNE fois (≈ 1,5 k tokens), applique la même consigne, écrit le JSON et l'enregistre par --verdict (même
    journal garder/jeter). Code de sortie 3."""
    a_juger = os.path.join(ep, f"critique_{kind}_a_juger.md")
    with open(a_juger, "w", encoding="utf-8") as f:
        f.write(f"# Juge Claude, fil séparé : Gemini indisponible ({time.strftime('%Y-%m-%d %H:%MZ', time.gmtime())})\n\n"
                f"Image à lire une seule fois : `{media}`\n\nÉcrire le verdict JSON (format ci-dessous) dans "
                f"`{ep}/verdict_claude.json` puis lancer :\n`python3 tools/critique_planche.py {ep} "
                f"{'--video <export> ' if kind == 'video' else ''}--verdict {ep}/verdict_claude.json`\n\n"
                "Ce verdict se rend dans un fil SÉPARÉ de celui qui fabrique (recette V2 : aucun juge n'est rendu par le fil "
                "qui fabrique). Rester aussi sévère que Gemini : juger texte caché, monde réel, physique ; un doute = P0."
                "\n\n## Consigne (identique à Gemini)\n\n" + prompt + "\n")
    print(f"JUGE CLAUDE : aucun modèle n'a répondu. Un fil séparé lit {media} une fois, juge selon {a_juger}, puis --verdict. "
          "Le fil qui fabrique ne rend pas ce verdict.")
    sys.exit(3)


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith("-"):
        print(__doc__); sys.exit(2)
    ep = a[0].rstrip("/"); eid = os.path.basename(ep)
    opt = {a[i]: a[i + 1] for i in range(1, len(a) - 1) if a[i].startswith("--")}
    kind = "texte" if "--texte" in a else ("video" if "--video" in opt else "planche")
    if kind == "texte":                         # avant la voix : texte seul, aucune image
        prompt = consigne_texte(ep)
        if opt.get("--verdict"):
            return rendre(ep, eid, kind, json.load(open(opt["--verdict"], encoding="utf-8")), "claude-session", "script.json", 0, {})
        t0 = time.time()
        r = appel([{"text": prompt}])
        if r is None:
            juge_claude(ep, kind, prompt, "script.json (texte seul, aucune image)")
        model, v, usage = r
        return rendre(ep, eid, kind, v, model, "script.json", time.time() - t0, usage)
    if "--sans-script" in a:
        return juge_aveugle(ep, eid, "--avis" in a)
    media = opt.get("--video") or opt.get("--image") or f"/mnt/project-files/videos/{eid}/planche.png"
    if kind == "planche" and not opt.get("--image") and not opt.get("--verdict") and "--sans-refaire" not in a:
        # 1/11 soir (ép. 23) : le 2e tour avait jugé l'ANCIENNE image ; la planche est toujours refaite avant le juge
        import subprocess
        cmd = ["bash", os.path.join(ROOT, "tools/planche.sh"), ep, media] + (["--times", opt["--times"]] if opt.get("--times") else [])
        if subprocess.run(cmd).returncode:
            print("planche non refaite : corriger le lint ou le rendu avant le juge"); sys.exit(2)
    mime = "video/mp4" if kind == "video" else "image/png"
    if kind == "video" and "--brut" not in a:
        # par défaut, planche contact 2 i/s (≈ 15 fois moins de jetons qu'une vidéo, quota gratuit 429 le 30/10)
        import subprocess, tempfile
        sheet = os.path.join(tempfile.mkdtemp(), "contact.jpg")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", media, "-vf",
                        "fps=2,scale=180:-1,drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=14:fontcolor=yellow,tile=10x6",
                        "-frames:v", "1", "-q:v", "4", sheet], check=True)
        media, mime = sheet, "image/jpeg"
    prompt = consigne(ep, kind)
    if opt.get("--verdict"):                    # verdict écrit par la session Claude (mode juge Claude)
        v = json.load(open(opt["--verdict"], encoding="utf-8"))
        return rendre(ep, eid, kind, v, "claude-session", media, 0, {})
    parts = [{"text": prompt},
             {"inline_data": {"mime_type": mime, "data": base64.b64encode(open(media, "rb").read()).decode()}}]
    if opt.get("--precedente"):
        parts += [{"text": "For the variety check (grid M), here is the PREVIOUS episode's storyboard: frame 1 and music "
                           "must differ, and two consecutive episodes must not look alike."},
                  {"inline_data": {"mime_type": "image/png",
                                   "data": base64.b64encode(open(opt["--precedente"], "rb").read()).decode()}}]
    t0 = time.time()
    r = appel(parts)
    if r is None:
        juge_claude(ep, kind, prompt, media)
    model, v, usage = r
    rendre(ep, eid, kind, v, model, media, time.time() - t0, usage)


def consigne_aveugle_1(n):
    return f"""You are an ordinary viewer scrolling vertical short videos with the SOUND OFF. You know nothing about this
video's topic, title or script. You receive {n} frames of one short, in time order (a 2-3 word burned-in subtitle may be
visible: it is part of what a muted viewer sees). Read them like that viewer.
For EACH frame, say what you see and what CLAIM a viewer would take from it on its own (a cause and effect, a
comparison, a "more / less / better / worse", a danger, a rule). Then give the message of the whole video as this
muted viewer would state it, and list every factual assertion the images make on their own.
Answer ONLY with JSON, in English, no markdown:
{{"frames": [{{"n": 1, "voit": "what is shown", "affirme": "what this frame alone asserts, or 'nothing'"}}],
  "message_global": "one sentence", "affirmations": ["each factual claim the images make, as a viewer would state it"]}}"""


def consigne_aveugle_2(ep, lecture):
    s = json.load(open(os.path.join(ep, "script.json"), encoding="utf-8"))
    lignes = "\n".join(f"- [{l['key']}] {l['text']}" for l in s["lines"])
    exc = s.get("exceptions") or ""
    pub = os.path.join(ep, "publication.json")
    if os.path.exists(pub):
        d = json.load(open(pub, encoding="utf-8")).get("youtube", {}).get("description", "")
        m = re.search(r"Good to know:.*", d)
        exc = m.group(0) if m else exc
    return f"""You are the independent scientific reviewer of a 2D car-explainer short. A first reader described the frames
WITHOUT knowing the script (sound off, no title). Now confront that reading with what the voice actually says.

What the muted reader understood (JSON, written before seeing the script):
{json.dumps(lecture, ensure_ascii=False, indent=1)}

Spoken script:
{lignes}
Title: {s.get('title', '')}
Key line to remember: {s.get('ligne_cle', '')}
Known limits of the claim (description): {exc or '(none written)'}

Judge ONLY this: does any frame, taken on its own, assert the OPPOSITE of the video's message, or a fact that is false
(a curve rising when the voice says it stays flat, a label that states the myth as truth, a quantity shown bigger when
it is smaller)? That is a SUBSTANTIAL contradiction = P0 (we published a chart whose "premium = more power" dotted curve
drew alone for 1.3 s without a label: that is the P0 we must catch). A frame that is merely ambiguous, incomplete, or
shows the belief clearly labelled as a belief before it is struck out = P1 at most, never P0. Do not judge style,
rhythm, drawing quality or the hook: other judges do. Is the muted reader's "message_global" the same as the script's
message? If it is the opposite, P0; if it is vaguer, P1.
cible: decoupage = fixable by timing, labels or camera; scene = the drawing must change; texte = the script contradicts itself.
{bord.contexte(ep, "aveugle")}

Answer ONLY with JSON, in French, no markdown:
{{"ok": true|false, "note_sur_10": n, "lecture_sans_son": "the muted reader's message, copied",
  "meme_message": true|false,
{bord.CHAMPS_COMMUNS}
  "p0": [{{"plan": n, "probleme": "...", "correction": "...", "cible": "decoupage|scene|texte"}}],
  "p1": [{{"plan": n, "probleme": "...", "correction": "...", "cible": "decoupage|scene|texte"}}],
  "manques": [], "points_forts": ["..."]}}
{bord.PREVISION_DOC}
ok = true only if there is no P0 at all."""


def juge_aveugle(ep, eid, avis):
    """Juge visuel indépendant (2/11, regard extérieur : « interpréter les images sans connaître le script, puis confronter
    au message scientifique ; bloquer les contradictions substantielles, pas chaque ambiguïté »). Deux appels Gemini."""
    import glob
    if os.environ.get("JUGE_AVEUGLE", "1") == "0":
        print(f"{eid} · juge sans script désactivé (JUGE_AVEUGLE=0)"); sys.exit(0)
    frames = sorted(glob.glob(os.path.join(ROOT, "build", eid, "planche", "t*.png")),
                    key=lambda f: float(re.search(r"t([\d_.]+)\.png$", f).group(1).replace("_", ".")))
    if not frames:
        print(f"{eid} · aucune image dans build/{eid}/planche/ : lancer planche.sh (ou le juge planche) d'abord")
        sys.exit(0 if avis else 2)
    parts = [{"text": consigne_aveugle_1(len(frames))}]
    for f in frames[:12]:
        parts.append({"inline_data": {"mime_type": "image/png", "data": base64.b64encode(open(f, "rb").read()).decode()}})
    t0 = time.time()
    r1 = appel(parts)
    if r1 is None:
        print(f"{eid} · juge sans script : aucun modèle n'a répondu (étape 1) ; non bloquant, à relancer")
        sys.exit(0)
    m1, lecture, u1 = r1
    r2 = appel([{"text": consigne_aveugle_2(ep, lecture)}])
    if r2 is None:
        print(f"{eid} · juge sans script : aucun modèle n'a répondu (étape 2) ; non bloquant, à relancer")
        sys.exit(0)
    m2, v, u2 = r2
    v["lecture_images"] = lecture
    usage = {"totalTokenCount": (u1.get("totalTokenCount") or 0) + (u2.get("totalTokenCount") or 0)}
    if avis:
        v["_avis_seulement"] = True
    try:
        rendre(ep, eid, "aveugle", v, f"{m1}+{m2}", f"build/{eid}/planche/ ({len(frames)} images, sans script)", time.time() - t0, usage)
    except SystemExit as e:
        if v.get("lecture_sans_son"):
            print(f"  LU SANS LE SON : {v['lecture_sans_son']} ({'même message' if v.get('meme_message') else 'MESSAGE DIFFÉRENT'})")
        sys.exit(0 if avis else e.code)


def rendre(ep, eid, kind, v, model, media, duree, usage):
    v["_meta"] = {"modele": model, "media": media, "secondes": round(duree, 1),
                  "tokens_gemini": usage.get("totalTokenCount"), "date": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    out = os.path.join(ep, f"critique_{kind}.json")
    json.dump(v, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{eid} · critique {kind} ({model}, {v['_meta']['secondes']} s) : {'OK' if v.get('ok') else 'À CORRIGER'}"
          f" · note {v.get('note_sur_10')}/10")
    if v.get("question_accroche"):
        print(f"  ACCROCHE → question du spectateur : {v['question_accroche']} ; accroche retenue : {v.get('accroche')}")
    if v.get("retenu"):
        print(f"  RETENU après une écoute : {v['retenu']}")
        for x in v.get("idees", []):
            print(f"  IDÉE : {x}")
    for niv in ("p0", "p1"):
        for x in v.get(niv, []):
            print(f"  {niv.upper()} plan {x.get('plan')} [{x.get('cible')}] : {x.get('probleme')} → {x.get('correction')}")
    for x in v.get("manques", []):
        print(f"  MANQUE : {x}")
    print(f"→ {out}")
    bord.ecrire(ep, kind, v, model)
    for x in v.get("non_examine", []):
        print(f"  NON EXAMINÉ : {x}")
    if v.get("ecart_reference"):
        print(f"  ÉCART À LA RÉFÉRENCE : {v['ecart_reference']}")
    if v.get("drole") is not None:
        print(f"  DRÔLE : {v['drole']}/2")
    if isinstance(v.get("prevision"), dict):
        print(f"  PRÉVISION : {v['prevision'].get('pct_regarde')} % regardé, {v['prevision'].get('partages_pm')} ‰ partages")
    garder_jeter(ep, kind, v)
    sys.exit(0 if v.get("ok") else 1)


def garder_jeter(ep, kind, v):
    """Règle garder/jeter (30/10, boucle autoresearch de Karpathy) : chaque essai jugé est journalisé avec sa note et une
    copie du découpage ; on garde la MEILLEURE version notée, pas la dernière. Si l'essai courant fait moins bien qu'un
    essai précédent, l'outil le dit et écrit le découpage gagnant à côté (decoupage_meilleur.json) pour y revenir."""
    log = os.path.join(ep, f"critique_{kind}_essais.jsonl")
    dec_p = os.path.join(ep, "decoupage.json")
    dec = json.load(open(dec_p, encoding="utf-8")) if os.path.exists(dec_p) else None
    essais = [json.loads(l) for l in open(log, encoding="utf-8")] if os.path.exists(log) else []
    essais.append({"n": len(essais) + 1, "date": v["_meta"]["date"], "ok": bool(v.get("ok")), "note": v.get("note_sur_10"),
                   "p0": len(v.get("p0", [])), "decoupage": dec})
    with open(log, "w", encoding="utf-8") as f:
        for e in essais:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
    rang = lambda e: (e["ok"], -e["p0"], e["note"] or 0, e["n"])   # ok d'abord, puis moins de P0, puis la note
    best = max(essais, key=rang)
    if best["n"] == essais[-1]["n"]:
        print(f"GARDER : essai {best['n']} = meilleur jugé ({best['note']}/10)")
    else:
        json.dump(best["decoupage"], open(os.path.join(ep, "decoupage_meilleur.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"JETER : essai {essais[-1]['n']} ({essais[-1]['note']}/10) moins bon que l'essai {best['n']} ({best['note']}/10) ; "
              f"découpage gagnant → {ep}/decoupage_meilleur.json (le remettre en decoupage.json avant le rendu)")


if __name__ == "__main__":
    main()
