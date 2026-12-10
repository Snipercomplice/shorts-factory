#!/usr/bin/env python3
"""Critique automatique d'une planche (avant h) ou d'un export vidéo (après qa_video), par Gemini vision.

ÉTAT AU 9/12/2026 (refonte V2). Le mode --texte est le juge texte de la recette V2, pour tout Reel. Les modes
planche, --video et --sans-script jugent la chaîne fixe (en réserve) sur la grille du brief holo3d §7. Pour un film
Canvas V2 : images clés = tools/lisibilite_aveugle.py puis verdict_images.json d'un fil séparé (R24, R25), film fini =
tools/relecteur.py (R02, R29). Un verdict n'est jamais rendu par le fil qui fabrique.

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
  python3 tools/critique_planche.py episodes/<id> --texte [--verdict v.json]   # AVANT la voix : le juge TEXTE de la recette V2
        # (9/12/2026). Texte seul, sans image : un spectateur l'entend une fois (les deux premières phrases, son pari
        # avant le payoff, ce qu'il retient), puis un monteur applique la grille T1-T9, avec les passages de
        # editorial/recette.md cités dans la consigne (étapes 2 à 6, budget, « écrire pour l'oreille », fins permises,
        # éthique : un titre changé dans la recette arrête le juge, code 2). Lit aussi episodes/<id>/sources.md (R06 : le
        # juge relit chaque fait dit à ce qui est écrit de sa source ; il n'ouvre pas les liens) et publication.json →
        # serie.suite. Le code ajoute ses propres P0, quel que soit le juge : mots hors repère, formule de la liste
        # noire du verrou, question de prédiction absente, sources.md absent ou sans lien ; P1 : nombre de phrases.
        # Remplace la grille C0-C6 du brief (1/11, 2/11) ; l'essai d'accroche du 2/11 (bras « S ») n'est plus lu ici.
  python3 tools/critique_planche.py --essai                             # la grille du juge texte, sans réseau
  python3 tools/critique_planche.py episodes/<id> --sans-script         # APRÈS le juge planche ok (2/11) : juge visuel
        # indépendant : 1) lit les 8 images de build/<id>/planche/ SANS le script (ce qu'un spectateur sans le son croit
        # voir affirmer) ; 2) confronte cette lecture au texte et à la ligne « Good to know ». P0 = contradiction
        # substantielle (une image prise seule affirme le contraire du message, ou un fait faux : le graphe de l'ép. 22) ;
        # une ambiguïté mineure = P1, jamais bloquante. Retour arrière : JUGE_AVEUGLE=0 (sort 0 sans rien faire) ;
        # --avis = ne bloque jamais (code 0 même avec P0). Verdict : critique_aveugle.json, bord étape « aveugle ».
Chaque verdict est aussi ajouté au dossier de bord (tools/bord.py : contexte des étapes d'avant, renvoi à l'étape fautive,
non_examine, ecart_reference).
Sortie : episodes/<id>/critique_planche.json (ou critique_video.json, critique_texte.json) ; code 0 = ok, 1 = à corriger, 2 = erreur,
3 = aucun modèle n'a répondu → juge Claude (lire critique_<kind>_a_juger.md, juger, puis --verdict ; en mode texte : --texte --verdict).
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


def _recette_texte():
    """Ce que la recette V2 dit du texte, lu dans editorial/recette.md (une chose s'écrit une seule fois) : le ton du
    raton, les étapes 2 à 6, le budget, « Écrire et monter pour l'oreille », les fins permises et l'éthique. Un titre
    qui a changé dans la recette arrête le juge (code 2) : il ne juge pas sur une grille incomplète."""
    txt = open(os.path.join(ROOT, "editorial/recette.md"), encoding="utf-8").read()
    motifs = [("le ton", r"^- \*\*Ton\.\*\*.*$"), ("les étapes 2 à 6", r"(?:^\| [2-6] \| \*\*.*\n){5}"),
              ("le budget", r"^Budget : .*$"), ("écrire pour l'oreille", r"^## Écrire et monter pour l'oreille.*?(?=^## )"),
              ("les fins permises", r"^- \*\*Trois fins permises\.\*\*.*\n- \*\*La promesse nomme.*\n- \*\*Interdits de fin\*\*.*\n- \*\*Aucun appel générique\*\*.*$"),
              ("l'éthique", r"^\*\*Éthique\.\*\*.*$")]
    trouve, manque = [], []
    for nom, rx in motifs:
        m = re.search(rx, txt, re.M | re.S if nom == "écrire pour l'oreille" else re.M)
        (trouve if m else manque).append(m.group(0).strip() if m else nom)
    if manque:
        print("juge texte : introuvable dans editorial/recette.md (titres changés ?) : " + ", ".join(manque)); sys.exit(2)
    return "\n\n".join(trouve)


def _repere():
    return json.load(open(os.path.join(ROOT, "editorial/en_vigueur.json"), encoding="utf-8"))["reperes"]["film"]


def _lignes(s):
    return [(l.get("text") or "").strip() if isinstance(l, dict) else str(l).strip() for l in s.get("lines") or []]


def faits_texte(ep, s):
    """Ce que le code mesure sur le texte, et que le juge n'a pas à compter : mots, phrases, formules de la liste noire
    (la même que le verrou), question de prédiction suivie d'une phrase, sources.md. → (faits, p0, p1)."""
    from verrou_regles import LISTE_NOIRE   # R07 : la liste s'écrit une seule fois, dans le verrou
    rep, lignes = _repere(), _lignes(s)
    tout = " ".join(lignes)
    n = len(tout.split())   # même compte que le verrou (R31)
    p0, p1 = [], []
    if not rep["mots"][0] <= n <= rep["mots"][1]:
        p0.append({"plan": 0, "cible": "texte", "probleme": f"{n} mots, repère {rep['mots'][0]} à {rep['mots'][1]} (editorial/en_vigueur.json → reperes.film)",
                   "correction": "couper une idée ou une phrase, pas des mots au hasard ; hors repère : justification écrite validée par h (R31)"})
    if not rep["phrases"][0] <= len(lignes) <= rep["phrases"][1]:
        p1.append({"plan": 0, "cible": "texte", "probleme": f"{len(lignes)} phrases, repère {rep['phrases'][0]} ou {rep['phrases'][1]}", "correction": "regrouper ou couper"})
    noire = [m[0] for m in (re.search(x, tout, re.I) for x in LISTE_NOIRE) if m]
    for f in noire:
        p0.append({"plan": 0, "cible": "texte", "probleme": f"formule de la liste noire : « {f} » (R07)",
                   "correction": "fin permise : promesse de série, boucle de phrase ou question de prédiction"})
    q = max((i for i, l in enumerate(lignes[:-1]) if i >= 2 and l.rstrip().endswith("?")), default=None)
    if q is None:
        p0.append({"plan": 0, "cible": "texte", "probleme": "aucune question de prédiction entre la croyance et le payoff (relance 2)",
                   "correction": "une phrase qui finit par « ? », suivie de la phrase qui y répond"})
    src = next((f for f in (os.path.join(ep, "sources.md"),) if os.path.exists(f)), None)
    sources = open(src, encoding="utf-8").read().strip() if src else ""
    if not re.search(r"https?://\S+", sources):
        p0.append({"plan": 0, "cible": "texte", "probleme": "sources.md absent du dossier, ou sans lien : aucun fait du texte ne peut être relu à sa source (R06)",
                   "correction": "écrire sources.md (chaque chiffre et chaque fait contre-intuitif, tel qu'il est dit, avec son lien) avant le juge texte"})
    faits = (f"{n} words (house target {rep['mots'][0]}-{rep['mots'][1]}), {len(lignes)} sentences (target {rep['phrases'][0]} or "
             f"{rep['phrases'][1]}), target length {rep['duree_s'][0]:g}-{rep['duree_s'][1]:g} s; banned formulas found by code: "
             f"{', '.join(noire) or 'none'}; prediction question: {'sentence ' + str(q + 1) if q is not None else 'NOT FOUND'}")
    return faits, sources, p0, p1


def consigne_texte(ep):
    """Juge du TEXTE, avant la voix (recette V2, h 8/12/2026 ; « Comment on s'en sert », ligne Texte). Il simule un
    spectateur qui entend le Reel UNE fois en scrollant, puis relit en monteur avec la recette V2 sous les yeux, citée
    depuis editorial/recette.md. Remplace la grille C0-C6 du brief (1/11 et 2/11), écrite pour la recette d'avant :
    accroche « perte ou croyance attaquée », conséquence visible avant 8 s, fin qui dit quoi faire ou à qui le dire."""
    s = json.load(open(os.path.join(ep, "script.json"), encoding="utf-8"))
    lignes = "\n".join(f"{i}. {t}" for i, t in enumerate(_lignes(s), 1))
    faits, sources, _, _ = faits_texte(ep, s)
    suite = ""
    if os.path.exists(os.path.join(ep, "publication.json")):
        serie = (json.load(open(os.path.join(ep, "publication.json"), encoding="utf-8")).get("serie") or {})
        suite = json.dumps(serie.get("suite"), ensure_ascii=False) if serie.get("suite") else ""
    return f"""You are an ordinary English-speaking driver scrolling Instagram Reels, slightly distracted. You hear this
short animated car explainer ONCE, at speaking pace, no rewind. The narrator is a raccoon mechanic who tells, in "I",
a mistake it made itself. Then you are a strict script editor who applies the house recipe quoted below.

Title: {s.get('title', '')}
Text shown on screen during the first 3 seconds (hook text): {s.get('texte_hook') or s.get('hook_texte') or '(not given)'}
Opening image, as the author describes it: {s.get('image_ouverture') or s.get('image_choc') or '(not given)'}
Spoken script, one numbered sentence per line:
{lines_or(lignes)}
Line the author wants remembered (ligne_cle): {s.get('ligne_cle', '(none)')}
Next episode promised at the end (series): {suite or '(none declared)'}
Measured by code, do not recount: {faits}

Sources written by the author for every number and counter-intuitive fact (sources.md):
{sources or '(no sources.md)'}

Step 0, as the viewer, thumb on the screen: you get the hook text and the FIRST TWO sentences only. Answer four things:
do you know what this is about; do you have a reason to stay; has something you expected just been contradicted; is
the answer still hidden. Write the precise question now in your head (or "none").
Step 1, as the viewer: stop at the prediction question, before the sentence that answers it. Write YOUR bet: what do
you think happens or what the right move is. Then read on: was your bet right?
Step 2, as the viewer: after one listen, write what you remember in ONE sentence of 12 words max.
Step 3, as the editor, apply this grid. P0 = must be fixed before the voice is recorded. Quote the sentence each time.
T1 Opening (recipe step 2). P0 if, after two sentences, any of your four Step 0 answers is no: subject unknown, no
   reason to stay (a pain you recognise, a proof or number, a benefit, a surprise), nothing contradicted before about
   5 s, or the answer already given. P0 if the hook overstates the fact beyond what the sources allow.
T2 The belief is the viewer's bet (step 3). Sentence 2 says in "I" what the narrator did for years, and you would have
   done the same. P0 if it blames the viewer ("you're doing it wrong"), or if nobody holds that belief.
T3 The proof (step 4): ONE idea, two steps at most, one number at most. P0 for a second topic, a second key number,
   arithmetic to follow, or a sentence that gives the answer before the prediction question.
T4 The prediction question (relance 2). P0 if it is missing, if it is a quiz or a debate question instead of a
   question about what happens next, or if your Step 1 bet was right at once AND obvious (the viewer says "I know":
   cible "sujet" when the subject itself has no surprise, "texte" when the wording gives it away).
T5 The payoff (step 5): one gesture, its result stated at once, affirmative, no needless conditional, quotable as is.
   P0 if your Step 2 sentence does not match the ligne_cle in meaning, or if the ligne_cle is missing or not said.
T6 The ending. Only three endings are allowed: a series promise naming the next object by an image, a looping sentence
   that the first words of the script complete, or a prediction question the next Reel answers. P0 for an ending that
   announces the end, any generic call (follow, like, comment, share, send, subscribe), or a "Save this" without its
   reason in the same sentence. A series promise that does not match "Next episode promised" above = P0.
T7 Written for the ear. Put "so" or "but" in front of each sentence: where neither fits, the chain of causes breaks
   (P1, name the sentence). P0 for a sentence that only makes sense if the previous one was heard perfectly, a pronoun
   with an unclear referent, a verbless slogan, two words for the same thing. P1 for filler ("basically", "actually",
   "you know") and for a turn of phrase that sounds written rather than said.
T8 Facts (R06). Every number and every counter-intuitive fact that is SAID must be in the sources above, worded no
   stronger than the source. P0 for a number absent from the sources, a rule of thumb said as a law instead of a first
   test, or a claim with a well-known exception left unsaid. You cannot open the links: say so in "non_examine".
T9 Tone and ethics. Warm and competent, "I made this mistake too". P0 for contempt ("too lazy to"), a threat ("you'll
   regret it"), or fear alone with no gain and no "you can do it".
Use plan = the sentence number and cible = "texte" for every item; cible = "sujet" when the problem comes from the
subject itself (nothing surprising, no stake).

The house recipe these checks come from (French, quoted from editorial/recette.md; it wins over this summary):
{_recette_texte()}

Earlier verdicts in this episode's log (read them; do not repeat a fixed issue):
{bord.contexte(ep, "texte")}
What our measured stats say works / does not work (shared by all reviewers):
{bord.vue_ensemble(1800)}
Best current practice outside our channel for this step (weekly watch, compare against it):
{bord.reference("texte")}

Answer ONLY with JSON, in French, no markdown:
{{"ok": true|false, "note_sur_10": n, "retenu": "your Step 2 sentence (English)",
  "deux_phrases": {{"sujet": true|false, "raison_de_rester": true|false, "contre_pied": true|false, "reponse_cachee": true|false}},
  "question_accroche": "your Step 0 question, or none",
  "pari": "your Step 1 bet (English)", "pari_juste": true|false,
{bord.CHAMPS_COMMUNS}
  "idees": ["each distinct idea or number the viewer must hold, one per item"],
  "p0": [{{"plan": n, "probleme": "...", "correction": "rewrite proposal in English", "cible": "texte"}}],
  "p1": [{{"plan": n, "probleme": "...", "correction": "...", "cible": "texte"}}],
  "manques": [], "points_forts": ["..."]}}
{bord.PREVISION_DOC}
ok = true only if there is no P0 at all."""


def regles_texte(ep, v):
    """Ce que le code vérifie lui-même s'ajoute au verdict, quel que soit le juge (Gemini ou fil séparé) : un texte hors
    repère, une formule de la liste noire, une question de prédiction absente ou des sources absentes font un P0."""
    s = json.load(open(os.path.join(ep, "script.json"), encoding="utf-8"))
    _, _, p0, p1 = faits_texte(ep, s)
    deja = {x.get("probleme") for x in (v.get("p0") or []) + (v.get("p1") or [])}
    v["p0"] = (v.get("p0") or []) + [x for x in p0 if x["probleme"] not in deja]
    v["p1"] = (v.get("p1") or []) + [x for x in p1 if x["probleme"] not in deja]
    v["verifie_par_le_code"] = [x["probleme"] for x in p0 + p1] or ["mots, phrases, liste noire, question de prédiction, sources.md : rien à signaler"]
    if v["p0"]:
        v["ok"] = False
    return v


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

House decisions that are NOT defects (never report them): burned-in subtitles of 2-3 words; the bottom dark band
below the subtitles (platform UI area); no final card at all (the default since 9/12/2026). A final card is optional
and may only announce the next episode or state the rule to remember: a card that asks to follow, like, comment,
share or subscribe ("FOLLOW FOR MORE!") is a P0, cible decoupage. The loop is judged between the last shot before
any card and the first shot.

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
                f"{'--video <export> ' if kind == 'video' else '--texte ' if kind == 'texte' else ''}--verdict {ep}/verdict_claude.json`\n\n"
                "Ce verdict se rend dans un fil SÉPARÉ de celui qui fabrique (recette V2 : aucun juge n'est rendu par le fil "
                "qui fabrique). Rester aussi sévère que Gemini : juger texte caché, monde réel, physique ; un doute = P0."
                "\n\n## Consigne (identique à Gemini)\n\n" + prompt + "\n")
    print(f"JUGE CLAUDE : aucun modèle n'a répondu. Un fil séparé lit {media} une fois, juge selon {a_juger}, puis --verdict. "
          "Le fil qui fabrique ne rend pas ce verdict.")
    sys.exit(3)


def essai():
    """La grille du juge texte, sans réseau : la consigne cite la recette V2 et le repère, et le code refuse seul ce
    qu'il mesure. Chaque cas cassé doit donner un P0, le cas sain aucun."""
    import shutil, tempfile
    rep = _repere()
    sain = ["My car door bit me again this morning.",
            "I used to blame my cheap seat covers, so I'd swap them out every winter.",
            "But the spark isn't hiding in the seat.",
            "It builds on me every time I slide out, and it's waiting for metal.",
            "So what happens if my hand's already on the metal when I step out?",
            "The charge drains away quietly, because I hold the door frame while I stand up."]
    d = tempfile.mkdtemp(prefix="juge_texte_")
    ko = 0

    def cas(nom, lignes, attendu, sources="Static shock when leaving a car: https://example.org/source\n"):
        nonlocal ko
        ep = os.path.join(d, re.sub(r"\W+", "_", nom)[:40]); os.makedirs(ep)
        json.dump({"title": "essai", "ligne_cle": lignes[-1], "lines": [{"key": f"l{i}", "text": t} for i, t in enumerate(lignes)]},
                  open(os.path.join(ep, "script.json"), "w", encoding="utf-8"))
        if sources:
            open(os.path.join(ep, "sources.md"), "w", encoding="utf-8").write(sources)
        v = regles_texte(ep, {"ok": True, "p0": [], "p1": []})
        vus = " | ".join(x["probleme"] for x in v["p0"])
        bon = (attendu in vus) if attendu else (v["ok"] and not v["p0"] and not v["p1"])
        ko += not bon
        print(("  ok    " if bon else "  ÉCHEC ") + nom + ("" if bon else f"  ({vus or 'aucun P0'} ; p1 {v['p1']})"))
        return ep

    ep = cas(f"texte au repère ({len(' '.join(sain).split())} mots, {len(sain)} phrases, une question, une source) : le code n'ajoute rien", sain, None)
    cas("texte trop long : P0", sain + ["And I keep doing this every single winter morning, again and again, until it finally stops."], "mots, repère")
    cas("« Follow for more » en fin : P0 (liste noire du verrou)", sain[:5] + [sain[5].rstrip(".") + ", follow for more."], "liste noire")
    cas("sans question de prédiction : P0", sain[:4] + [sain[4].rstrip("?") + "."] + sain[5:], "question de prédiction")
    cas("sans sources.md : P0 (R06)", sain, "sources.md absent", sources="")
    cas("sources.md sans lien : P0 (R06)", sain, "sources.md absent", sources="Static shock: seen in a manual.\n")
    c = consigne_texte(ep)
    for nom, bon in [
            ("la consigne cite la recette V2 (étapes 2 à 6, oreille, fins, éthique)", all(x in c for x in ("**Le moment, ouvert en trois fonctions.**", "**La peau et la fin**", "Écrire et monter pour l'oreille", "**Trois fins permises.**", "**Éthique.**"))),
            ("la consigne donne le repère lu dans en_vigueur.json", f"house target {rep['mots'][0]}-{rep['mots'][1]}" in c and f"target {rep['phrases'][0]} or {rep['phrases'][1]}" in c),
            ("la consigne porte les sources du film et le pari du spectateur", "https://example.org/source" in c and '"pari"' in c and '"deux_phrases"' in c),
            ("la grille d'avant n'y est plus (C0 du 2/11, fin « what to tell someone »)", "3,000-mile sticker" not in c and "what to tell someone" not in c and "C0 " not in c)]:
        ko += not bon
        print(("  ok    " if bon else "  ÉCHEC ") + nom)
    try:                                        # le dossier remis au fil séparé donne la commande du mode texte (10/12)
        import contextlib, io
        with contextlib.redirect_stdout(io.StringIO()):
            juge_claude(ep, "texte", c, "script.json (texte seul, aucune image)")
    except SystemExit:
        pass
    remis = open(os.path.join(ep, "critique_texte_a_juger.md"), encoding="utf-8").read()
    bon = f"critique_planche.py {ep} --texte --verdict" in remis
    ko += not bon
    print(("  ok    " if bon else "  ÉCHEC ") + "sans modèle : le dossier remis au fil séparé enregistre le verdict avec --texte")
    shutil.rmtree(d, ignore_errors=True)
    print(f"{ko} échec(s)" if ko else "juge texte : 11 sur 11 comme attendu")
    return 1 if ko else 0


def main():
    a = sys.argv[1:]
    if a and a[0] == "--essai":
        sys.exit(essai())
    if not a or a[0].startswith("-"):
        print(__doc__); sys.exit(2)
    ep = a[0].rstrip("/"); eid = os.path.basename(ep)
    opt = {a[i]: a[i + 1] for i in range(1, len(a) - 1) if a[i].startswith("--")}
    kind = "texte" if "--texte" in a else ("video" if "--video" in opt else "planche")
    if kind == "texte":                         # avant la voix : texte seul, aucune image
        prompt = consigne_texte(ep)
        if opt.get("--verdict"):
            v = regles_texte(ep, json.load(open(opt["--verdict"], encoding="utf-8")))
            return rendre(ep, eid, kind, v, "claude-session", "script.json", 0, {})
        t0 = time.time()
        r = appel([{"text": prompt}])
        if r is None:
            juge_claude(ep, kind, prompt, "script.json (texte seul, aucune image)")
        model, v, usage = r
        return rendre(ep, eid, kind, regles_texte(ep, v), model, "script.json", time.time() - t0, usage)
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
        print(f"  OUVERTURE → question du spectateur : {v['question_accroche']}"
              + (f" ; accroche proposée : {v['accroche']}" if v.get("accroche") else ""))
    if isinstance(v.get("deux_phrases"), dict):
        print("  DEUX PREMIÈRES PHRASES : " + ", ".join(f"{k} {'oui' if x else 'NON'}" for k, x in v["deux_phrases"].items()))
    if v.get("pari"):
        print(f"  PARI du spectateur avant le payoff : {v['pari']} ({'trouvé du premier coup' if v.get('pari_juste') else 'pas trouvé'})")
    for x in v.get("verifie_par_le_code", []):
        print(f"  CODE : {x}")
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
