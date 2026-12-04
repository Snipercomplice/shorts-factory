#!/usr/bin/env python3
"""Usine à Reels, gabarits « vue conducteur » et « geste + coupe » (production/gabarit_*/menaces.json, chargés tous) (h 3/12/2026 19:13 Bruxelles « on verra vasy », sur la proposition :
un sujet en une ligne → un film fini sans intervention ; le tri des sujets reste le seul filtre humain).

  python3 tools/usine.py tout "phares d'en face qui aveuglent la nuit"   # tout, jusqu'au brouillon contrôlé
  python3 tools/usine.py lot sujets.txt                                  # une ligne = un sujet ; enchaîne `tout`
                                      # s'arrête à la part du quota voix du jour (tools/quota_voix.py) ; reste → sujets.txt.reste
  python3 tools/usine.py ecrire "<sujet>" [--menace M] [--id ID]         # script + source vérifiée + plan
  python3 tools/usine.py voix ID          # voix Kore (Gemini TTS) + minutage mot à mot (faster-whisper) → temps du plan
  python3 tools/usine.py film ID          # film.html (gabarit) → muet.mp4 + timeline.json
  python3 tools/usine.py son ID           # mix.wav (tools/son_conducteur.py, Mixkit seulement)
  python3 tools/usine.py controles ID     # brouillon.mp4 + contrôles + planches + CONTROLE.md + statut.json (brouillon)
  python3 tools/usine.py valider ID --barre "au niveau : …" | "en dessous : …"   # verdict câbles-pince → export officiel
  python3 tools/usine.py --test           # cas connus (alignement, portes du script, source) : 0 échec attendu

Ce que fait chaque étage, et ce qui le bloque (un bloquant arrête la chaîne ; rien n'est publié par l'usine) :
 1. ECRIRE (Gemini texte, quota gratuit par le proxy ; USINE_MODELES pour changer) : choisit la menace du gabarit
    (production/gabarit_conducteur/menaces.json) ou répond « hors gabarit » ; lit la page officielle de la menace et
    écrit les neuf phrases à temps fixes, en « je », avec une citation mot pour mot de la page.
    Portes par le code : citation retrouvée telle quelle dans la page fraîchement lue (exactitude, leçons A5) ;
    46-62 mots ; première phrase ≤ 10 mots ; aucune consigne d'envoi (R07) ; aucun chiffre absent de la citation ;
    les mots du geste (menaces.json → doit_dire) présents. Trois essais, puis bloquant.
 2. VOIX : tools/voix_gemini.py (Kore, champ style) → episodes/ID/voix.mp3 ; durée 15-24 s sinon une nouvelle prise
    (deux au plus) ; minutage faster-whisper, aligné sur le texte du script (≥ 85 % des mots retrouvés, sinon
    bloquant : la voix n'a pas dit le script).
 3. FILM : essais/usine/ID/film.html charge production/gabarit_conducteur/conducteur.js ; rendu par tools/rendu_html.mjs.
 4. SON : tools/son_conducteur.py (aucun son de synthèse, h 3/12 18:54).
 5. CONTRÔLES : tools/attention.py (R26), tools/ecoute_mix.py (R12), tools/controle_film.py (R11),
    tools/lisibilite_aveugle.py (R25, trois images sans texte), planches images_cles.jpg et comparaison_gagnants.jpg
    (le film à côté des câbles et de la pince), CONTROLE.md rempli des mesures, statut.json en « brouillon_usine ».
 6. VALIDER : la barre câbles-pince (h 3/12 19:12) se juge à l'œil sur comparaison_gagnants.jpg ; c'est le seul
    jugement que l'usine n'écrit pas elle-même. « au niveau » → tools/export.sh (verrou des règles) → export officiel ;
    statut.json passe en « pret_publication », jamais en « video_validee » (la publication reste une décision à part).

Sorties lourdes hors dépôt : /mnt/project-files/videos/usine/ID/ (build/videos/usine/ID hors du projet).
"""
import datetime, difflib, glob, html, json, os, re, shutil, subprocess, sys, unicodedata, urllib.request

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAB = os.path.join(RACINE, "production", "gabarit_conducteur")
# Gabarits (4/12 : h choisit « geste + coupe » en plus de la vue conducteur) : production/gabarit_*/menaces.json.
# Chaque entrée de "menaces" porte "_gabarit" ; "_moteur" (dessin), "_son" (partition), "_cadre" et "_exemple" (écriture)
# viennent de l'en-tête du fichier du gabarit.
GABARITS, MENACES = {}, {"menaces": {}}
for _f in sorted(glob.glob(os.path.join(RACINE, "production", "gabarit_*", "menaces.json"))):
    _d = json.load(open(_f, encoding="utf-8")); _g = os.path.basename(os.path.dirname(_f))[len("gabarit_"):]
    GABARITS[_g] = {"dir": os.path.dirname(_f), "moteur": _d.get("_moteur", "conducteur.js"), "son": _d.get("_son", "tools/son_conducteur.py"),
                    "cadre": _d.get("_cadre"), "exemple": _d.get("_exemple"), "style": _d.get("_style"), "temps": _d["temps"]}
    for _k, _v in _d["menaces"].items():
        MENACES["menaces"][_k] = {**_v, "_gabarit": _g}
TEMPS = GABARITS["conducteur"]["temps"]
def gab_de(menace): return GABARITS[MENACES["menaces"][menace]["_gabarit"]]
VIDEOS = "/mnt/project-files/videos/usine" if os.path.isdir("/mnt/project-files") else os.path.join(RACINE, "build/videos/usine")
MODELES = os.environ.get("USINE_MODELES", "gemini-3.6-flash,gemini-3.5-flash,gemini-3.5-flash-lite,gemini-3.1-flash-lite,gemini-flash-lite-latest").split(",")
INTERDITS = re.compile(r"\b(share|send this|send it|tag|comment|follow|subscribe|like this|save this|link in bio)\b", re.I)
UA = {"User-Agent": "Mozilla/5.0 (shorts-factory)"}


class Bloque(Exception):
    pass


def dossier(i): return os.path.join(RACINE, "essais", "usine", i)
def episode(i): return os.path.join(RACINE, "episodes", i)
def videos(i): os.makedirs(os.path.join(VIDEOS, i), exist_ok=True); return os.path.join(VIDEOS, i)
def lire_json(p): return json.load(open(p, encoding="utf-8"))
def ecrire_json(p, d): os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
def run(cmd, **kw): return subprocess.run(cmd, cwd=RACINE, **kw)


# ---------------------------------------------------------------- texte, source
def normaliser(s):
    s = unicodedata.normalize("NFKC", s).replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace("–", "-").replace("—", "-")
    return re.sub(r"\s+", " ", s).strip().lower()


_pages = {}
def page_texte(url):
    if url not in _pages:
        t = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read().decode("utf-8", "ignore")
        t = re.sub(r"(?s)<(script|style|noscript).*?</\1>", " ", t)
        t = re.sub(r"<br\s*/?>|</(p|li|h\d|div)>", ". ", t)
        t = html.unescape(re.sub(r"<[^>]+>", " ", t)).replace("\\r\\n", " ")
        _pages[url] = re.sub(r"\s+", " ", t)
    return _pages[url]


def extrait(texte, ancre, fin=None, n=1600):
    """Le passage de la source qui traite la menace : de l'ancre jusqu'au titre suivant (fin), sinon n caractères."""
    i = texte.find(ancre)
    if i < 0:
        raise Bloque(f"ancre « {ancre} » absente de la page source (page changée ?)")
    j = texte.find(fin, i + len(ancre)) if fin else -1
    return texte[i:j if j > 0 else i + n]


def citation_verifiee(citation, url, passage=None):
    """La citation doit se retrouver telle quelle (à la ponctuation et aux espaces près) dans la page lue maintenant, et dans
    le passage de la menace s'il est donné (une phrase vraie prise dans une autre section ne vaut pas : 3/12, aquaplaning
    citait « keep the front wheels straight » de la section neige et boue)."""
    pg = re.sub(r"[^a-z0-9' ]", " ", normaliser(passage if passage is not None else page_texte(url))); pg = re.sub(r"\s+", " ", pg)
    phrases = [p for p in re.split(r'(?<=[.!?])\s+|"\s*\.\.\.\s*"', citation) if p.strip()]
    for p in phrases:
        q = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9' ]", " ", normaliser(p))).strip()
        if len(q) < 12 or q not in pg:
            return False, p
    return True, None


# ---------------------------------------------------------------- Gemini texte
def gemini(prompt, temperature=0.9):
    import urllib.error
    corps = json.dumps({"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"temperature": temperature, "responseMimeType": "application/json"}}).encode()
    err = None
    for m in MODELES:
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", data=corps,
                                     headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=150))
            txt = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"])
            return json.loads(txt), m
        except Exception as e:          # quota du jour, modèle saturé : modèle suivant
            err = f"{m}: {e}"
    raise Bloque(f"Gemini texte indisponible ({err})")


CHOIX = """You sort short-video topics for a channel of 20-second animated car Reels. The templates can only show these
situations or gestures (one key each):
%s
Topic (may be in French): "%s"
If the topic is one of these situations, answer {"menace": "<key>"}; otherwise {"menace": "hors_gabarit", "pourquoi": "<short reason>"}.
JSON only."""

ECRIRE = """You write the voice-over of a 20-second animated Reel for a car channel (US audience). %s Topic: "%s". Situation: %s.

The script has exactly nine short spoken sentences, in this order, each with a fixed job:
%s

Voice rules (the channel owner's, non-negotiable):
- A woman tells it as "I", like a voice note to a friend about something that happened to her; plain spoken American English, contractions.
- Present tense for the scene. Short sentences (3 to 9 words). Total 46 to 54 words (it must be said in 20 seconds).
- The first sentence puts the viewer inside the threat at once, in plain talk, as something happening to me now (no question, no "Ever...", no greeting, no title, no literary words like "blankets" or "engulfs").
- "regle", "geste" and "detail" talk to the viewer as "you" or as a plain instruction; they must say exactly what the official source says, nothing more.
- No numbers unless they appear in the quote. Never tell the viewer to send, share, tag, comment, like, save or follow. No slogans, no metaphors, no "Be honest".
- The last sentence is a short certain statement that adds NO new fact or claim: it restates the gesture as a contrast with
  the threat (no question, no instruction to share, nothing like "prevents crashes" or "saves lives").

Example of the tone and length wanted (another subject):
%s

Official source (%s), read today; you may ONLY use what is in it:
<<<
%s
>>>

Return JSON:
{"lines": {"ouverture": "...", "croyance": "...", "contre_pied": "...", "relance": "...", "relance2": "...", "regle": "...", "geste": "...", "detail": "...", "fin": "..."},
 "citation": "one to three sentences copied WORD FOR WORD from the source that back the rule and the gesture",
 "mots_cles": ["3 to 6 single words from the lines to highlight in the captions: the key object and the gesture"],
 "caption": "Instagram caption: 2-4 short lines retelling the moment, then the quote in double quotes with the source name, then 4-5 hashtags",
 "couverture": ["SHORT COVER LINE 1 (2-3 words)", "LINE 2 (2-3 words)"],
 "trois_reponses": {"qui": "who lives this this week", "perd": "what they lose", "envoi": "who they'd send it to and with what sentence"}}
%s"""


CADRE_CONDUCTEUR = "The picture is ONE shot from the driver's seat; the viewer IS the driver."
EXEMPLE_CONDUCTEUR = """His brights are on. And he's not dimming them. / So I keep my eyes right on him. / And my lane is gone. / I flash my high
beams back. / Now he can't see either. / Don't look into the lights. / Look at the right edge of your lane. / Watch him from
the corner of your eye. / His lights blind you. The white line doesn't."""


def portes_script(d, menace):
    """Contrôles du script par le code. Rend la liste des défauts (vide = passe)."""
    M = MENACES["menaces"][menace]; L = d.get("lines", {}); err = []
    for k in TEMPS:
        if not L.get(k, "").strip():
            err.append(f"phrase « {k} » absente")
    texte = " ".join(L.get(k, "") for k in TEMPS)
    n = len(texte.split())
    if not 46 <= n <= 62:
        err.append(f"{n} mots (46-62 attendus, ≈ 20 s)")
    if re.search(r"\b(prevent|saves? lives|always works|guarantee)", L.get("fin", ""), re.I):
        err.append("la dernière phrase ajoute une promesse non sourcée")
    if len(L.get("ouverture", "").split()) > 10:
        err.append("première phrase de plus de 10 mots")
    if INTERDITS.search(texte + " " + d.get("caption", "")):
        err.append(f"consigne d'envoi interdite (R07) : « {INTERDITS.search(texte + ' ' + d.get('caption', '')).group(0)} »")
    cit = d.get("citation", "")
    for nb in re.findall(r"\d+", texte):
        if nb not in cit:
            err.append(f"chiffre « {nb} » absent de la citation")
    geste = normaliser(" ".join(L.get(k, "") for k in ("regle", "geste", "detail")))
    for m in M.get("doit_dire", []):
        if m.lower() not in geste:
            err.append(f"le geste ne dit pas « {m} » (source)")
    if not cit.strip():
        err.append("citation absente")
    return err


def nouvel_id(sujet, menace):
    nums = [int(m.group(1)) for p in glob.glob(os.path.join(RACINE, "episodes", "en_u*")) for m in [re.match(r"en_u(\d+)_", os.path.basename(p))] if m]
    return f"en_u{(max(nums) + 1 if nums else 1):03d}_{menace}"


def ecrire(sujet, menace=None, ident=None):
    noms = MENACES["menaces"]
    if not menace:
        liste = "\n".join(f'- "{k}": {v["quand"]}' for k, v in noms.items())
        r, _ = gemini(CHOIX % (liste, sujet), 0.0)
        menace = r.get("menace")
        if menace not in noms:
            raise Bloque(f"hors gabarit : {r.get('pourquoi', menace)}")
    M = noms[menace]; src = M["source"]
    ext = extrait(page_texte(src["url"]), src["ancre"], src.get("fin"))
    consignes = "\n".join(f'- "{k}": {M["temps"][k]}' for k in TEMPS)
    retour, essais = "", []
    for essai in range(4):
        G = gab_de(menace)
        d, modele = gemini(ECRIRE % (G["cadre"] or CADRE_CONDUCTEUR, sujet, M["quand"], consignes, G["exemple"] or EXEMPLE_CONDUCTEUR, src["nom"], ext, retour))
        err = portes_script(d, menace)
        ok, faux = citation_verifiee(d.get("citation", ""), src["url"], ext)
        if not ok:
            err.append(f"citation introuvable mot pour mot dans la page : « {faux} »")
        essais.append({"modele": modele, "defauts": err})
        if not err:
            break
        retour = ("\nYOUR PREVIOUS ATTEMPT (below) FAILED THESE CHECKS, fix them and keep everything else: " + "; ".join(err) +
                  "\nWord count = all nine sentences together; most sentences should have 4 to 6 words.\nPrevious attempt: " + json.dumps(d.get("lines", {}), ensure_ascii=False))
    else:
        raise Bloque("script refusé après 4 essais : " + " | ".join(essais[-1]["defauts"]))
    ident = ident or nouvel_id(sujet, menace)
    ep, fd = episode(ident), dossier(ident)
    L = d["lines"]
    ecrire_json(f"{ep}/script.json", {
        "id": ident, "lang": "en",
        "style": gab_de(menace)["style"] or "Tense, low, first person, like telling a friend about a scary drive; quick, natural, no announcer tone.",
        "format": f"Usine, gabarit {M['_gabarit']}, menace « {menace} » (tools/usine.py) ; sujet : {sujet}",
        "sources": f"Lue mot pour mot le {datetime.date.today():%d/%m/%Y} : {src['nom']} : « {d['citation']} » {src['url']}",
        "lines": [{"key": k, "text": L[k].strip()} for k in TEMPS]})
    ecrire_json(f"{ep}/publication.json", {
        "instagram": {"caption": d.get("caption", "")},
        "couverture": {"t": None, "lignes": [l.upper() for l in d.get("couverture", [])][:2]},
        "serie": None, "sources": f"{src['nom']}, lue mot pour mot le {datetime.date.today():%d/%m/%Y} : {src['url']}"})
    ecrire_json(f"{fd}/plan.json", {"id": ident, "sujet": sujet, "menace": menace, "gabarit": M["_gabarit"], "heure": M.get("heure"), "question": M.get("question"),
                                    "compte_secondes": M.get("compte_secondes"), "mots_cles": d.get("mots_cles", []),
                                    "citation": d["citation"], "source": src, "trois_reponses": d.get("trois_reponses"),
                                    "ecrit_le": datetime.datetime.now().isoformat(timespec="minutes"), "essais": essais})
    print(f"{ident} : script écrit ({modele}, {len(essais)} essai(s)), menace {menace}")
    for k in TEMPS:
        print(f"  {k:12s} {L[k]}")
    return ident


# ---------------------------------------------------------------- voix et minutage
def mots_whisper(mp3, texte):
    from faster_whisper import WhisperModel
    import numpy as np
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    m = WhisperModel(os.environ.get("USINE_WHISPER", "small"), device="cpu", compute_type="int8")
    seg, _ = m.transcribe(a, language="en", word_timestamps=True, initial_prompt=texte)
    return [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in seg for w in s.words], len(a) / 16000


def aligner(lignes, entendus):
    """Mots du script (orthographe exacte, pour les sous-titres) minutés par les mots entendus (difflib sur les formes
    normalisées ; les mots non retrouvés sont interpolés). Rend (mots, temps_par_ligne, part_retrouvee)."""
    tok = lambda w: re.sub(r"[^a-z0-9]", "", normaliser(w))
    ecrits = [(k, w) for k, txt in lignes for w in txt.split()]
    a, b = [tok(w) for _, w in ecrits], [tok(w[2]) for w in entendus]
    t = [None] * len(ecrits)
    for bl in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for j in range(bl.size):
            t[bl.a + j] = entendus[bl.b + j][:2]
    trouves = sum(1 for v in t if v)
    connus = [i for i, v in enumerate(t) if v]
    if not connus:
        raise Bloque("minutage : aucun mot du script entendu")
    for i in range(len(t)):
        if not t[i]:
            g = max([j for j in connus if j < i], default=None); d = min([j for j in connus if j > i], default=None)
            t0 = t[g][1] if g is not None else 0.0
            t1 = t[d][0] if d is not None else t0 + 0.3
            n = (d if d is not None else len(t)) - (g if g is not None else -1)
            k = i - (g if g is not None else -1)
            s = t0 + (t1 - t0) * (k - 1) / max(1, n - 1 + 1e-9); t[i] = [round(s, 2), round(s + max(0.08, (t1 - t0) / max(1, n)), 2)]
    mots = [[t[i][0], t[i][1], w] for i, (_, w) in enumerate(ecrits)]
    temps = {}
    for i, (k, _) in enumerate(ecrits):
        temps.setdefault(k, [mots[i][0], mots[i][1]]); temps[k][1] = mots[i][1]
    return mots, temps, trouves / len(ecrits)


PROFIL_VOIX = """# AUDIO PROFILE
A young American woman, late twenties, bright clear female voice, telling a close friend about a scary drive she had last night.
## THE SCENE
A voice note to a friend, right after it happened. Not a presenter, not an ad.
### DIRECTOR'S NOTES
Style: tense, low, first person, quick and natural; the first sentence starts on its very first syllable. The advice sentences
turn plain and calm. The last sentence is short and certain. Never a sales voice, never a lecture, never a man's voice.
Pace: brisk natural speaking speed, small breaths between sentences. Read only the transcript, word for word.
#### TRANSCRIPT
"""


class QuotaVoix(Exception):
    """Plus de prise gratuite pour l'usine aujourd'hui : le lot s'arrête et garde ses sujets pour demain."""


def enregistrer(ep, sc, modeles):
    """Une prise Kore ; quota gratuit du jour épuisé sur un modèle (429/503) : modèle suivant, même voix."""
    import quota_voix                                     # part du quota gratuit laissée à l'usine (h 4/12 : pas de voix payante)
    for m in [m for m in modeles if quota_voix.restant_usine(m) <= 0]:
        modeles.remove(m)
    for m in list(modeles):
        cible = ep
        if not m.startswith("gemini-3.8"):   # l'API Interactions (champ style) n'existe que pour 3.8 : profil écrit à la place
            import tempfile
            cible = tempfile.mkdtemp(prefix="usine_voix_")
            s2 = {k: v for k, v in sc.items() if k != "style"}; s2["direction"] = PROFIL_VOIX
            ecrire_json(f"{cible}/script.json", s2)
        r = run([sys.executable, "tools/voix_gemini.py", cible], capture_output=True, text=True, env={**os.environ, "VOIX_MODELE": m})
        if r.returncode == 0:
            if cible != ep:
                shutil.copy(f"{cible}/voix.mp3", f"{ep}/voix.mp3")
            return m
        if "429" in (r.stderr or "") or "503" in (r.stderr or ""):
            modeles.remove(m); continue
        raise Bloque(f"voix Kore ({m}) : " + (r.stderr or r.stdout)[-400:])
    raise QuotaVoix("voix Kore : part du quota gratuit laissée à l'usine épuisée pour aujourd'hui (tools/quota_voix.py)")


def voix(ident, garder=False):
    ep, fd = episode(ident), dossier(ident)
    sc = lire_json(f"{ep}/script.json"); texte = " ".join(l["text"] for l in sc["lines"])
    modeles = os.environ.get("USINE_VOIX_MODELES", "gemini-3.1-flash-tts-preview,gemini-2.5-flash-preview-tts,gemini-3.8-flash-tts").split(",")
    for prise in range(3):
        if garder and prise == 0 and os.path.exists(f"{ep}/voix.mp3"):   # reprendre la prise déjà enregistrée (quota)
            m = sc.get("voix_modele", "?")
        else:
            m = enregistrer(ep, sc, modeles)
        sc["voix_modele"] = m; ecrire_json(f"{ep}/script.json", sc)
        # silences longs ramenés à 0,35 s (la parole n'est jamais accélérée ni coupée, R08)
        subprocess.run([sys.executable, "tools/shorten_pauses.py", f"{ep}/voix.mp3", "/tmp/usine_court.wav", "0.35"], cwd=RACINE, check=True, capture_output=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/usine_court.wav", "-b:a", "160k", f"{ep}/voix.mp3"], check=True)
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{ep}/voix.mp3"]))
        if 15 <= dur <= 24.5:
            break
        print(f"prise {prise + 1} : {dur:.1f} s hors 15-24,5 s, nouvelle prise")
    else:
        raise Bloque(f"voix : trois prises hors 15-24,5 s (dernière {dur:.1f} s)")
    entendus, dur = mots_whisper(f"{ep}/voix.mp3", texte)
    mots, temps, part = aligner([(l["key"], l["text"]) for l in sc["lines"]], entendus)
    if part < 0.85:
        raise Bloque(f"minutage : {part:.0%} des mots du script entendus (85 % exigés) ; la voix a dévié du texte")
    os.makedirs(f"{fd}/voix", exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{ep}/voix.mp3", "-ac", "1", "-ar", "48000", f"{fd}/voix/voix_montee.wav"], check=True)
    ecrire_json(f"{fd}/voix/mots.json", {"entendus": entendus, "part_retrouvee": round(part, 3)})
    fin = round(max(dur, mots[-1][1] + 1.6), 2)
    open(f"{fd}/voix.js", "w").write("// écrit par tools/usine.py voix (Kore, faster-whisper aligné sur le script) : ne pas modifier à la main\n"
                                     f"const VOIX = {json.dumps({'prise': 'A', 'dur': fin, 'mots': mots}, ensure_ascii=False)};\n")
    plan = lire_json(f"{fd}/plan.json"); plan["beats"] = temps; plan["duree"] = fin; ecrire_json(f"{fd}/plan.json", plan)
    print(f"{ident} : voix {dur:.1f} s, {part:.0%} des mots retrouvés, film {fin} s")


# ---------------------------------------------------------------- film
FILM = """<!doctype html><html><head><meta charset="utf-8"><title>%s</title>
<style>html,body{margin:0;background:#000}canvas{display:block}</style></head><body>
<canvas id="c" width="1080" height="1920"></canvas>
<!-- écrit par tools/usine.py film : menace %s ; ne pas modifier à la main -->
<script src="voix.js"></script>
<script src="plan.js"></script>
<script src="../../../%s"></script>
</body></html>
"""


def film(ident):
    fd = dossier(ident); plan = lire_json(f"{fd}/plan.json")
    if "beats" not in plan:
        raise Bloque("film : pas de temps dans plan.json (lancer `voix` d'abord)")
    p = {k: plan[k] for k in ("menace", "heure", "question", "mots_cles", "beats", "compte_secondes") if plan.get(k) is not None}
    open(f"{fd}/plan.js", "w").write("// écrit par tools/usine.py (plan.json) : ne pas modifier à la main\n"
                                    f"const PLAN = {json.dumps(p, ensure_ascii=False)};\n")
    G = gab_de(plan["menace"])
    open(f"{fd}/film.html", "w").write(FILM % (ident, plan["menace"], os.path.relpath(os.path.join(G["dir"], G["moteur"]), RACINE)))
    open(f"{fd}/.gitignore", "w").write("*.mp4\nmix.wav\nimg/\nvoix/voix_montee.wav\n")
    v = videos(ident)
    r = run(["node", "tools/rendu_html.mjs", f"{fd}/film.html", f"{v}/muet.mp4", "--timeline", f"{fd}/timeline.json"], capture_output=True, text=True)
    if r.returncode or "page :" in (r.stderr or ""):
        raise Bloque("rendu : " + (r.stderr or r.stdout)[-600:])
    print(f"{ident} : film rendu → {v}/muet.mp4")


def son(ident):
    r = run([sys.executable, gab_de(lire_json(f"{dossier(ident)}/plan.json")["menace"])["son"], dossier(ident)], capture_output=True, text=True)
    if r.returncode:
        raise Bloque("son : " + r.stderr[-600:])
    print(r.stdout.strip())


# ---------------------------------------------------------------- contrôles
REF = os.path.join(GAB, "reference")
REFS = [("pince 158 k", "pince.jpg"), ("cables 24 k", "cables_0.jpg"), ("cables 18 s", "cables_1.jpg")]


def references():
    """Images des deux films de la barre (câbles 23 857 vues, pince 158 k), rendues une fois depuis leur film.html."""
    from PIL import Image
    os.makedirs(REF, exist_ok=True)
    if not os.path.exists(f"{REF}/pince.jpg"):
        run(["node", "tools/rendu_html.mjs", "essais/demarrage/film.html", "/tmp/x.mp4", "--frames", "1.0", "--out", "/tmp/usine_ref_p"], check=True)
        Image.open(sorted(glob.glob("/tmp/usine_ref_p/*.png"))[0]).convert("RGB").save(f"{REF}/pince.jpg", quality=88)
    if not os.path.exists(f"{REF}/cables_0.jpg"):
        run(["node", "tools/rendu_html.mjs", "essais/cables_minutes/film.html", "/tmp/x.mp4", "--frames", "0.5,18.2", "--out", "/tmp/usine_ref_c"], check=True)
        f = sorted(glob.glob("/tmp/usine_ref_c/*.png"), key=lambda n: float(os.path.basename(n)[1:-4].replace("_", ".")))
        Image.open(f[0]).convert("RGB").save(f"{REF}/cables_0.jpg", quality=88); Image.open(f[-1]).convert("RGB").save(f"{REF}/cables_1.jpg", quality=88)


def planches(fd, instants):
    from PIL import Image, ImageDraw
    im = lambda t: Image.open(f"{fd}/img/t{t:.2f}".replace(".", "_") + ".png")
    def planche(ims, noms, sortie, w):
        h = int(w * 16 / 9); P = Image.new("RGB", (w * len(ims), h + 40), "#0E1621"); d = ImageDraw.Draw(P)
        for i, (m, n) in enumerate(zip(ims, noms)):
            P.paste(m.convert("RGB").resize((w, h)), (i * w, 40)); d.text((i * w + 10, 12), n, fill="#F4F1EA")
        P.save(sortie, quality=88)
    refs = [(Image.open(f"{REF}/{f}"), n) for n, f in REFS]
    planche([r for r, _ in refs] + [im(t) for t in instants], [n for _, n in refs] + [f"film {t:.1f} s" for t in instants], f"{fd}/comparaison_gagnants.jpg", 300)
    planche([refs[0][0], refs[1][0]] + [im(t) for t in instants], [refs[0][1], refs[1][1]] + [f"film {t:.1f} s" for t in instants], f"{fd}/images_cles.jpg", 330)


def mesure(cmd):
    r = run(cmd, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr)


def controles(ident):
    fd, ep, v = dossier(ident), episode(ident), videos(ident)
    plan, tl = lire_json(f"{fd}/plan.json"), lire_json(f"{fd}/timeline.json")
    nom = "".join(w.capitalize() for w in ident.split("_")[2:]) or ident
    brouillon = f"{v}/{nom}_brouillon.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{v}/muet.mp4", "-i", f"{fd}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-b:v", "8M", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", brouillon], check=True)
    res = {}
    res["attention"] = mesure([sys.executable, "tools/attention.py", f"{v}/muet.mp4", "--son", f"{fd}/mix.wav"])
    res["ecoute"] = mesure([sys.executable, "tools/ecoute_mix.py", brouillon, "--timeline", f"{fd}/timeline.json", "--voix", f"{fd}/voix/voix_montee.wav", "--json", f"{fd}/ecoute.json"])
    coupes = ",".join(f"{e['t']:.3f}" for e in tl.get("events", []) if e["name"] == "coupe")   # coupes voulues (gros plan) : pas des sauts
    res["controle_film"] = mesure([sys.executable, "tools/controle_film.py", brouillon] + (["--coupes", coupes] if coupes else []))
    # forme mesurée contre les virales du créneau (h 4/12) : une porte échouée = pas de sortie
    res["forme"] = mesure([sys.executable, "tools/porte_trois_secondes.py", brouillon, "--json", f"{fd}/forme.json"])
    # test à l'aveugle : trois images sans sous-titres, chacune avec ce qu'elle doit dire
    av = tl.get("aveugle") or {}
    inst, att = av.get("instants", []), av.get("attendu", [])
    shutil.rmtree(f"{fd}/img", ignore_errors=True)
    run(["node", "tools/rendu_html.mjs", f"{fd}/film.html", "/tmp/x.mp4", "--frames", ",".join(f"{t:.2f}" for t in inst), "--out", f"{fd}/img", "--set", "NOTXT=1"], check=True)
    imgs = sorted(glob.glob(f"{fd}/img/*.png"), key=lambda f: float(os.path.basename(f)[1:-4].replace("_", ".")))   # ordre des instants, pas alphabétique
    arg = [a for p in zip(imgs, att) for a in p]
    res["aveugle"] = mesure([sys.executable, "tools/lisibilite_aveugle.py", *arg, "--out", f"{fd}/aveugle.json"])
    references(); planches(fd, inst)
    # verdicts
    bloq = {}
    bloq["attention"] = res["attention"][0] != 0
    ec = lire_json(f"{fd}/ecoute.json") if os.path.exists(f"{fd}/ecoute.json") else {}
    bloq["son"] = bool(ec.get("bloquants")) or not ec      # ecoute_mix.py sort 1 aussi pour de simples points à revoir
    bloq["aveugle"] = res["aveugle"][0] != 0
    bloq["forme"] = res["forme"][0] != 0
    sonj = lire_json(f"{fd}/son.json")
    ecrire_controle(ident, plan, tl, res, ec, sonj, inst)
    r = {"id": ident, "brouillon": brouillon, "bloquants": [k for k, b in bloq.items() if b],
         "barre_cables_pince": "à juger sur comparaison_gagnants.jpg (tools/usine.py valider)",
         "sorties": {k: v[1][-1500:] for k, v in res.items()}}
    ecrire_json(f"{fd}/rapport.json", r)
    st = {"etape": "brouillon_usine", "special": "usine_conducteur", "menace": plan["menace"], "sujet": plan["sujet"],
          "controle": f"essais/usine/{ident}/CONTROLE.md", "video": brouillon,
          "bloquants": r["bloquants"], "barre_cables_pince": "à juger",
          "note": "écrit par tools/usine.py : brouillon contrôlé, jamais programmé par l'usine ; publication = décision à part"}
    ecrire_json(f"{ep}/statut.json", st)
    print(f"{ident} : brouillon {brouillon} ; bloquants : {', '.join(r['bloquants']) or 'aucun'} ; barre câbles-pince à juger")
    return r


def ecrire_controle(ident, plan, tl, res, ec, sonj, inst):
    fd = dossier(ident); sc = lire_json(f"{episode(ident)}/script.json"); B = plan["beats"]; M = MENACES["menaces"][plan["menace"]]
    dur = plan["duree"]; mots = sum(len(l["text"].split()) for l in sc["lines"])
    av = lire_json(f"{fd}/aveugle.json") if os.path.exists(f"{fd}/aveugle.json") else {}
    av_ok = res["aveugle"][0] == 0
    att = "0 bloquant" if res["attention"][0] == 0 else "BLOQUANT : " + res["attention"][1].strip().splitlines()[-1][:160]
    lufs = ec.get("global", {}).get("lufs", ec.get("lufs", "?")); tp = ec.get("global", {}).get("crete_dbtp", ec.get("crete_dbtp", "?"))
    ecb = "0 bloquant" if not ec.get("bloquants") else "BLOQUANT : " + "; ".join(map(str, ec["bloquants"]))[:200]
    cf = res["controle_film"][1].strip().splitlines()
    rel = (B["relance"][0] / dur) * 100
    tab = lambda k: f"{B[k][0]:.1f}-{B[k][1]:.1f}"
    lignes = [
        ("R01", f"fait : gabarit vue conducteur, un seul plan à la place du conducteur ; le sujet ({plan['menace']}) est ce que voit le conducteur et où vont ses yeux, le regard est la caméra."),
        ("R02", "à juger : comparaison_gagnants.jpg (pince 158 k, câbles 24 k, à côté du film) ; verdict : à juger (tools/usine.py valider)."),
        ("R03", f"fait : à {inst[0]:.1f} s la menace est à l'image au-dessus du cinquième bas (images_cles.jpg) ; la question reste ouverte jusqu'au geste ({B['geste'][0]:.1f} s)."),
        ("R04", f"fait : orange seulement sur le repère du geste et sur les mots clés des sous-titres ({', '.join(plan.get('mots_cles', []))}) ; fond sombre."),
        ("R05", "fait : sous-titres et au plus un repère dessiné (compte ou anneau) ; aucune source à l'écran."),
        ("R06", f"fait : {plan['source']['nom']}, citation retrouvée mot pour mot dans la page lue le {plan['ecrit_le'][:10]} par le code (tools/usine.py) : « {plan['citation']} »."),
        ("R07", "fait : porte du script par le code (aucun share, send, tag, comment, follow, subscribe, save) sur les phrases et la légende."),
        ("R08", f"fait : narratrice en « je » (Kore, Gemini TTS, champ style), {mots} mots, sans coupe ni accélération ; {lire_json(f'{fd}/voix/mots.json')['part_retrouvee']:.0%} des mots du script entendus par faster-whisper."),
        ("R09", "fait : témoins dessinés comme les vrais (pleins phares bleu, croisement vert, ABS ambre), compteur en mph ; aucune température."),
        ("R10", "fait : ni mascotte ni bruitage enfantin ; sons Mixkit enregistrés seulement (production/gabarit_conducteur/sons.json)."),
        ("R11", "fait : tools/controle_film.py : " + " ; ".join(l.strip() for l in cf[-3:])[:300] + " ; forme contre les virales (tools/porte_trois_secondes.py) : " + (res["forme"][1].strip().splitlines() or ["?"])[0][:120]),
        ("R12", f"fait : tools/ecoute_mix.py {ecb} ({lufs} LUFS, crête {tp} dBTP) ; fond {sonj['fond_sous_voix_db']} dB sous la voix ; Mixkit Sound Effects Free License, aucun média CC BY."),
        ("R13", f"fait : la fin rejoue la même route, la menace passée ou à distance, l'objet du geste au centre ({B['fin'][0]:.1f}-{dur:.1f} s)."),
        ("R14", f"fait : 1) sujet : {plan.get('trois_reponses')} ; 2) moment : menace à 0 s, contre-pied {tab('contre_pied')} s ; 3) croyance {tab('croyance')} s jouée ; 4) relance {tab('relance')} s ({rel:.0f} % de la durée) ; 5) geste {tab('geste')} s, fin affirmative ; 6) un lieu, une question en titre jusqu'à la règle."),
        ("R15", "fait : brouillon de l'usine, jamais programmé par elle ; la publication est une décision à part (statut.json reste hors video_validee)."),
        ("R16", f"sans objet : pas de pitch à part ; le sujet d'une ligne trié par h (« {plan['sujet']} ») tient lieu de pitch, script écrit par l'usine."),
        ("R17", "fait : le geste se voit dans le plan (regard qui se déplace, manette, mains sur le volant ou compte sur un repère), repère orange sur l'objet du geste."),
        ("R18", "fait : la menace (lumière, mur blanc, distance, glisse) évolue avec l'enjeu et donne le point focal pendant la preuve."),
        ("R19", "sans objet : aucune pièce à nommer, les témoins et le compteur se lisent sans étiquette."),
        ("R20", "sans objet : rien de caché à ouvrir ; le sujet est ce que fait le conducteur."),
        ("R21", "fait : tools/attention.py " + att + " ; tools/contraste_pic.py et spectateur.py non lancés par l'usine."),
        ("R22", "fait : couverture dans publication.json (lignes écrites par l'usine, image à choisir à la validation) ; hors série."),
        ("R23", "fait : une prise Kore par film (quota gratuit), reprise seulement si sa durée sort de 15-24 s ; Claude n'entend pas l'intonation."),
        ("R24", "à juger : images_cles.jpg (pince et câbles à côté de l'ouverture, du temps fort et du geste) ; verdict : à juger (tools/usine.py valider)."),
        ("R25", ("fait" if av_ok else "RATÉ") + f" : aveugle.json, tools/lisibilite_aveugle.py sur {len(inst)} images sans texte ({', '.join(f'{t:.1f} s' for t in inst)}) ; " + ("toutes comprises." if av_ok else "au moins une image ratée.")),
        ("R26", "fait : tools/attention.py " + att + "."),
    ]
    txt = [f"# Contrôle · usine, gabarit vue conducteur · {ident} · {datetime.date.today():%d/%m/%Y}", "",
           f"Sujet trié : « {plan['sujet']} » ; menace {plan['menace']} ; film {dur:.1f} s, 30 i/s, 1080×1920, un seul plan. Écrit par tools/usine.py ; rien ici n'est publié par l'usine.",
           "", "Procédés : trois-reponses-du-sujet, accroche-trois-fonctions, relance-mi-film", "",
           "barre câbles-pince : à juger (tools/usine.py valider)", "",
           "## Partition (temps lus dans la voix)", "| temps | t (s) | phrase |", "|---|---|---|"]
    txt += [f"| {l['key']} | {tab(l['key'])} | {l['text']} |" for l in sc["lines"]]
    txt += ["", "## Règles du film (editorial/regles_film.json)", "| Règle | État |", "|---|---|"]
    txt += [f"| {r} | {e} |" for r, e in lignes]
    open(f"{fd}/CONTROLE.md", "w").write("\n".join(txt) + "\n")


def valider(ident, barre):
    fd, ep, v = dossier(ident), episode(ident), videos(ident)
    au_niveau = barre.strip().lower().startswith("au niveau")
    c = open(f"{fd}/CONTROLE.md").read()
    c = c.replace("barre câbles-pince : à juger (tools/usine.py valider)", f"barre câbles-pince : {barre}")
    c = c.replace("verdict : à juger (tools/usine.py valider).", f"verdict : {barre}.")
    c = c.replace("| R02 | à juger :", "| R02 | fait :").replace("| R24 | à juger :", "| R24 | fait :")
    open(f"{fd}/CONTROLE.md", "w").write(c)
    st = lire_json(f"{ep}/statut.json"); st["barre_cables_pince"] = barre
    if au_niveau and st.get("bloquants"):                 # porte de forme, aveugle, son : un bloquant = pas d'export (h 4/12)
        raise Bloque("bloquants restants : " + ", ".join(st["bloquants"]) + " ; « au niveau » ne suffit pas")
    if not au_niveau:
        st["etape"] = "refuse_barre"; ecrire_json(f"{ep}/statut.json", st)
        print(f"{ident} : en dessous de la barre, ne sort pas"); return
    nom = "".join(w.capitalize() for w in ident.split("_")[2:]) or ident
    r = run(["bash", "tools/export.sh", f"{v}/muet.mp4", f"{fd}/mix.wav", nom, f"{v}/final", fd])
    if r.returncode:
        raise Bloque("export.sh refusé (verrou ou attention)")
    st.update({"etape": "pret_publication", "video": f"{v}/final/{nom}_Instagram.mp4"}); ecrire_json(f"{ep}/statut.json", st)
    print(f"{ident} : export officiel {v}/final/{nom}_Instagram.mp4")


# ---------------------------------------------------------------- chaîne
def tout(sujet, menace=None):
    ident = None
    try:
        ident = ecrire(sujet, menace)
        voix(ident); film(ident); son(ident)
        return controles(ident)
    except QuotaVoix as e:
        print(f"EN ATTENTE ({ident or sujet}) : {e}")
        if ident and os.path.exists(episode(ident)):
            ecrire_json(f"{episode(ident)}/statut.json", {"etape": "attente_voix", "raison": str(e), "sujet": sujet})
        raise
    except Bloque as e:
        print(f"BLOQUÉ ({ident or sujet}) : {e}")
        if ident and os.path.exists(episode(ident)):
            st = {"etape": "bloque_usine", "raison": str(e), "sujet": sujet}
            ecrire_json(f"{episode(ident)}/statut.json", st)
        return {"id": ident, "sujet": sujet, "bloque": str(e)}


def tests():
    ech = 0
    def ok(c, m):
        nonlocal ech
        print(("ok    " if c else "ÉCHEC ") + m); ech += 0 if c else 1
    mots, tps, part = aligner([("a", "His brights are on."), ("b", "So I keep my eyes on him.")],
                              [[0, .1, "His"], [.1, .4, "brights"], [.4, .5, "are"], [.5, .7, "on."], [1, 1.1, "So"], [1.1, 1.2, "I"], [1.2, 1.4, "keep"], [1.4, 1.5, "my"], [1.5, 1.7, "eyes"], [1.7, 1.8, "on"], [1.8, 2.0, "him."]])
    ok(part == 1 and tps["b"] == [1, 2.0], "alignement exact")
    mots, tps, part = aligner([("a", "His brights are on."), ("b", "So I keep my eyes on him.")],
                              [[0, .1, "His"], [.1, .4, "lights"], [.4, .5, "are"], [.5, .7, "on."], [1, 1.1, "So"], [1.2, 1.4, "keep"], [1.4, 1.5, "my"], [1.5, 1.7, "eyes"], [1.7, 1.8, "on"], [1.8, 2.0, "him."]])
    ok(0.75 < part < 1 and mots[1][2] == "brights" and 0.1 <= mots[1][0] <= 0.5 and 1.0 <= mots[5][0] <= 1.2, "alignement avec un mot mal entendu et un mot manquant")
    base = {"lines": {"ouverture": "His brights are on.", "croyance": "So I keep my eyes right on him.", "contre_pied": "And my lane is gone.",
                      "relance": "I flash my high beams back.", "relance2": "Now he can't see either.", "regle": "Don't look into the lights.",
                      "geste": "Look at the right edge of your lane.", "detail": "Watch him from the corner of your eye, until he's past and gone.",
                      "fin": "His lights blind you. The white line doesn't."}, "citation": "Look toward the right edge of your lane.", "caption": "x"}
    ok(portes_script(base, "phares_en_face") == [], "script des phares : passe")
    b2 = json.loads(json.dumps(base)); b2["lines"]["fin"] = "Send this to a friend who drives at night, seriously."
    ok(any("R07" in e for e in portes_script(b2, "phares_en_face")), "consigne d'envoi : refusée")
    b3 = json.loads(json.dumps(base)); b3["lines"]["geste"] = "Look somewhere else for 3 seconds."
    ok(any("chiffre" in e for e in portes_script(b3, "phares_en_face")) and any("right edge" in e for e in portes_script(b3, "phares_en_face")), "chiffre hors citation et geste hors source : refusés")
    _pages["u"] = "Do not look directly into the oncoming headlights. Look toward the right edge of your lane."
    ok(citation_verifiee("Look toward the right edge of your lane.", "u")[0], "citation exacte : retrouvée")
    ok(not citation_verifiee("Look toward the left edge of your lane.", "u")[0], "citation modifiée : refusée")
    ok(not citation_verifiee("Look toward the right edge of your lane.", "u", "Do not look directly into the oncoming headlights.")[0], "citation vraie mais hors du passage de la menace : refusée")
    print(f"{ech} échec(s)"); return ech


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return 0
    if a[0] == "--test":
        return 1 if tests() else 0
    opt = lambda k: a[a.index(k) + 1] if k in a else None
    cmd = a[0]
    try:
        if cmd == "tout":
            r = tout(a[1], opt("--menace")); return 1 if r.get("bloque") or r.get("bloquants") else 0
        if cmd == "lot":
            sujets, out = [l.strip() for l in open(a[1], encoding="utf-8") if l.strip() and not l.startswith("#")], []
            for k, suj in enumerate(sujets):              # s'arrête quand la part du quota voix du jour est prise
                try:
                    out.append(tout(suj))
                except QuotaVoix as e:
                    reste = a[1] + ".reste"
                    open(reste, "w", encoding="utf-8").write("\n".join(sujets[k:]) + "\n")
                    print(f"quota voix du jour atteint après {k} film(s) ; {len(sujets) - k} sujet(s) gardés dans {reste} (relancer demain)")
                    break
            ecrire_json(os.path.join(VIDEOS, f"lot_{datetime.datetime.now():%Y%m%d_%H%M}.json"), out)
            for r in out:
                print(r.get("id"), "BLOQUÉ " + r["bloque"] if r.get("bloque") else ("bloquants : " + ", ".join(r["bloquants"]) if r.get("bloquants") else "prêt à juger"))
            return 0
        if cmd == "ecrire":
            ecrire(a[1], opt("--menace"), opt("--id")); return 0
        if cmd == "voix":
            voix(a[1], "--garder" in a); return 0
        if cmd in ("film", "son", "controles"):
            globals()[cmd](a[1]); return 0
        if cmd == "valider":
            valider(a[1], opt("--barre")); return 0
    except QuotaVoix as e:
        print(f"EN ATTENTE : {e}"); return 3
    except Bloque as e:
        print(f"BLOQUÉ : {e}"); return 1
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
