#!/usr/bin/env python3
"""Moteur à scripts (h 18/11/2026 01:16-01:18 : « il faut qu'il comprenne en deux secondes ou que ce soit assez
accrocheur pour qu'il suive » ; « il faut un moteur script » ; « il faut aussi l'intonation, l'émotion »).

À partir d'un pitch accepté par h (JSON, gabarit : scripts/moteur/pitchs/*.json), le moteur écrit le script d'un Reel
et la façon de le dire. Il ne choisit pas le sujet (tools/moteur_sujets.py) et ne remplace pas l'oreille de h.

  python3 tools/moteur_scripts.py noter "<phrase>" --pitch P.json     # test des 2 secondes sur une 1re phrase
  python3 tools/moteur_scripts.py noter --script S.json --pitch P.json # contrôles du script entier (+ consignes de voix)
  python3 tools/moteur_scripts.py ouvertures P.json [--n 14]           # Gemini propose, le code trie → scripts/moteur/<id>/
  python3 tools/moteur_scripts.py ecrire P.json [--ouverture "…"]      # script complet + consignes d'intonation par phrase
  python3 tools/moteur_scripts.py aveugle CLAUDE.json DOSSIER_MOTEUR   # feuille A/B mélangée pour h + clé à part
  python3 tools/moteur_scripts.py --test                               # cas connus (doit sortir 0 échec)

Ce que fait chaque étage, et sur quoi il s'appuie :
1. Génération (Gemini texte, gratuit par le proxy ; MOTEUR_MODELE pour changer) : 14 ouvertures puis 4 scripts.
   Gemini ne note rien : les juges IA ne prédisent pas nos vues (lecons_actives A10, corrélation ≈ 0).
2. Portes, par le code (une porte ratée = candidat éliminé) :
   - COMPRIS EN 2 S (règle de h) : dans ce que Kore dit avant 2,0 s (débit mesuré sur 14 prises : 4,6 syllabes/s,
     ~0,3 s par virgule, ~0,7 s par point), on entend l'OBJET du pitch ET le PROBLÈME (mot du pitch ou lexique danger).
     L'autre voie de h (« assez accrocheur ») ne se code pas : `--accroche` laisse passer, et h tranche.
     MOT COURANT (h 20/11 10:52Z « Tout le monde sait ce que c'est un dipstick ?? ») : si le seul mot de l'objet
     entendu avant 2,0 s est un terme d'atelier (liste JARGON, ouverte : un mot que h signale s'y ajoute), la porte
     échoue ; il faut aussi le mot que tout conducteur emploie (« oil »), à mettre dans `objet` du pitch.
   - RÉPONSE CACHÉE (R1) : aucun mot de la réponse dans l'ouverture, ni avant ~10 s.
   - INTERDITS de la recette : question débat (Should/Do/Could you…), quiz, faute prêtée (« your hand goes for »),
     ordre en tête (Don't/Never/Stop), « Be honest », toute consigne d'envoi, phrase sans verbe (formule nominale :
     h 17/11 « pas de formules nominales/slogans »).
   - Script entier : nombre de mots et durée du repère en vigueur (editorial/en_vigueur.json → reperes.film ; la
     consigne donnée au modèle les lit au même endroit depuis le 9/12/2026, elle demandait encore ceux de la recette
     du 17/11). Gabarit de la recette V2 (h 8/12/2026), nombre de phrases du repère (reperes.film.phrases) :
     hook, croyance en « I » (le pari du spectateur), « But » (relance 1 : une information neuve, avec la preuve
     ou suivie d'elle), question de prédiction (relance 2, finit par « ? »), payoff (le geste et son résultat),
     et la fin en boucle : une dernière phrase s'il en reste une, sinon le payoff lui-même s'arrête pour que les
     premiers mots du film le complètent. Les rôles se lisent sur le texte (la question, puis ce qui la suit), pas
     sur le rang de la phrase. ≤ 18 mots par phrase, au
     moins 2 contractions (parlé), aucune phrase sans verbe, aucune formule de la liste noire du verrou
     (tools/verrou_regles.py LISTE_NOIRE : « follow for more », appels à s'abonner, commenter, partager).
     Ce que ce moteur ne fait pas : la promesse de série (« Next: … ») demande un sujet accepté par h, elle
     s'écrit à la main ; les secondes des relances se vérifient sur le film (verrou), pas sur le texte.
3. Classement des ouvertures qui passent : l'instant où objet ET problème sont entendus (plus tôt = mieux), puis la
   longueur. Rien d'autre : sur nos 36 Reels avec balayage 3 s (calage du 18/11, scripts/moteur/CALAGE.md), la forme
   de la 1re phrase (objet, problème, enjeu, question) ne sépare pas le balayage (|rho| < 0,2) ; le moteur ne prétend
   donc pas qu'une tournure « accroche » mieux qu'une autre. Ce qui sépare, c'est la VOIX (étage 4).
4. Voix : chaque phrase reçoit `ton` (émotion, éveil, fin montante/descendante, mot appuyé, pause avant), et le script
   reçoit `direction` (consignes Gemini TTS écrites à partir de `ton`, lues par tools/voix_gemini.py) et `cibles_voix`.
   Calage : étendue de hauteur p10-p90 dans les 2 premières secondes ≥ 10 demi-tons → balayage 3 s médian 26,5 %
   contre 32,5 % (rho −0,37, n = 36, mesure maison grossière) ; d'où « mélodie large, attaque dès la 1re syllabe ».
   Les prises se mesurent avec l'outil du fil « Voir et entendre nos Reels » (tools/spectateur.py, mode prises) ;
   l'oreille de h tranche.
Base de procédés : les prompts reçoivent ce que tools/procedes.py propose pour l'étape (fonctions seulement, 2 au plus,
plus les pièges) ; « types » du pitch = types de sujet de ce vocabulaire (ex. ["geste_quotidien", "enjeu_panne"]).
Sorties : scripts/moteur/<id>/ouvertures.json, scripts/moteur/<id>/script.json (format episodes/<id>/script.json).
"""
import argparse, json, os, random, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# 18/11 : gemini-3.8-flash répond en ~180 s (file d'attente), 3.5-flash rien en 60 s ; 2.5-flash fermé (404). Pour le
# modèle complet : MOTEUR_MODELE=gemini-3.8-flash MOTEUR_DELAI=300 (en tâche de fond).
MODELES = [m for m in [os.environ.get("MOTEUR_MODELE"), "gemini-3.5-flash-lite", "gemini-3.1-flash-lite"] if m]
SYL_S, PAUSE_VIRG, PAUSE_PT, DEBUT = 4.6, 0.3, 0.7, 0.0      # débit Kore mesuré (mots_bruts.json, 14 prises ; 1er mot à 0,0 s)
FENETRE = 2.0
PLAGE_2S_MIN = 10       # demi-tons, calage du 18/11 (CALAGE.md)
_REPERE = json.load(open(os.path.join(ROOT, "editorial", "en_vigueur.json"), encoding="utf-8"))["reperes"]["film"]
(MOTS_MIN, MOTS_MAX), (DUREE_MIN, DUREE_MAX), MOTS_PHRASE_MAX = _REPERE["mots"], _REPERE["duree_s"], 18
PHRASES_MIN, PHRASES_MAX = _REPERE["phrases"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verrou_regles import LISTE_NOIRE  # noqa: E402  (R07 : la liste s'écrit une seule fois, dans le verrou)

DANGER = re.compile(r"\b(fake|dead|died|dies|won't|wont|can't|cant|broke\w*|crack\w*|frozen|froze|stuck|smok\w*|steam\w*|"
                    r"fire|burn\w*|hot|oven|leak\w*|flat|blew|blown|sink\w*|water|stranded|stolen|steal\w*|skim\w*|"
                    r"hurt\w*|kill\w*|crash\w*|neck|blind\w*|late|ruin\w*|wreck\w*|cost\w*|\$\d|hundreds|thousands|"
                    r"wrong|danger\w*|explod\w*|spark\w*|lock(ed)? out|locked|empty|dying|losing|lose)\b", re.I)
# Termes d'atelier qu'un conducteur non bricoleur n'emploie pas (jauge v1, 20/11 : « dipstick » seul ne dit pas « huile »).
JARGON = re.compile(r"\b(dipsticks?|pawls?|calipers?|rotors?|solenoids?|retractors?|pretensioners?|canisters?|gaskets?|"
                    r"manifolds?|crankcase|oil pan|sump|camshaft|crankshaft|tie rods?|cv joints?|struts?|bushings?|"
                    r"tensioners?|evaporator|condenser|heater core|actuators?|relays?|transponder|immobilizer|"
                    r"lock pin|detent|differential|torque converter|master cylinder|booster|tpms|obd|egr|pcv)\b", re.I)
VERBE = re.compile(r"\b(is|are|was|were|be|been|am|do|does|did|has|have|had|can|could|will|would|should|may|might|must|"
                   r"get|gets|got|go|goes|went|make|makes|let|lets|put|puts|keep|keeps|hold|holds|press|pull|push|turn|"
                   r"know|think|see|look|feel|need|want|use|take|takes|try|start|stop|says|said|works|fix|fixes)\b|"
                   r"\w+'(s|re|ve|ll|d|m)\b|\b\w{3,}(ed|ing)\b|\b(i|you|we|they|it|he|she)\s+\w+", re.I)
CONTRACTION = re.compile(r"\b\w+'(s|re|ve|ll|d|m|t)\b|\b\w+n't\b", re.I)
INTERDITS = [
    (re.compile(r"^\s*(should|do|does|could|would|can|did|is|are)\s+(you|your)\b", re.I), "question débat (recette § 3)"),
    (re.compile(r"\b(only one|which one|one of these|guess)\b", re.I), "quiz (R2)"),
    (re.compile(r"\byour (hand|fingers?) (goes|go|reaches|reach)\b|\byou (grab|reach for)\b", re.I), "faute prêtée (R2)"),
    (re.compile(r"^\s*(don't|do not|never|stop|fix|quit)\b", re.I), "ordre en ouverture (R2)"),
    (re.compile(r"\bbe honest\b", re.I), "« Be honest » (recette § 3)"),
    (re.compile(r"\b(send|share|tag|comment|follow|subscribe)\b", re.I), "consigne d'envoi ou d'action (h 17/11 16:30)"),
]


def syllabes(mot):
    w = re.sub(r"[^a-z]", "", mot.lower())
    if not w:
        return 2 if re.search(r"\d", mot) else 0
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(1, n)


def minutage(texte, t0=DEBUT):
    """[(mot, début, fin)] estimés au débit de Kore."""
    out, t = [], t0
    for m in texte.split():
        d = syllabes(m) / SYL_S
        out.append((m, round(t, 2), round(t + d, 2)))
        t += d + (PAUSE_PT if m[-1] in ".?!" else PAUSE_VIRG if m[-1] in ",:;—" else 0)
    return out


def trouve(termes, texte):
    """Premier terme du pitch présent dans texte (mot entier, insensible à la casse), sinon None."""
    for t in sorted(termes, key=len, reverse=True):
        if re.search(r"(?<![a-z])" + re.escape(t.lower()) + r"(?![a-z])", texte.lower()):
            return t
    return None


def instant(termes, texte, regex=None):
    """Fin du premier mot qui porte un terme (ou la regex), en s estimées ; None si absent."""
    acc = ""
    for m, _, fin in minutage(texte):
        acc += " " + m
        if (termes and trouve(termes, acc)) or (regex and regex.search(acc)):
            return fin
    return None


def phrases(texte):
    return [p for p in re.split(r"(?<=[.?!])\s+", texte.strip()) if p]


def sans_verbe(p):
    """Formule nominale : phrase courte (≤ 4 mots) sans verbe repéré (« Cold morning. », « Wipers on. », « Bang. »).
    Une phrase plus longue sans verbe repéré est presque toujours un impératif (« Spray it, wait, and wipe. »)."""
    return len(p.split()) <= 4 and not VERBE.search(p) and not re.search(r"\b\w+ (it|them)\b", p, re.I)


NOMBRE = re.compile(r"\b(\d[\d,.]*|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|twenty|thirty|forty|"
                    r"fifty|sixty|hundred|hundreds|thousand|thousands|half|double|twice|percent)\b", re.I)


CHIFFRES = {"2": "two", "3": "three", "4": "four", "5": "five", "10": "ten", "20": "twenty", "50": "fifty",
            "100": "hundred", "1/3": "third", "2/3": "two-thirds"}


def chiffres_inventes(texte, pitch):
    """Nombres dits qui n'apparaissent nulle part dans le pitch (exactitude, lecons_actives A5)."""
    source = json.dumps(pitch, ensure_ascii=False).lower()
    source += " " + " ".join(w for d, w in CHIFFRES.items() if re.search(r"(?<![0-9])" + d + r"(?![0-9])", source))
    return [m for m in NOMBRE.findall(texte) if not re.search(r"(?<![a-z0-9])" + re.escape(m.lower()) + r"(?![a-z0-9])", source)]


def noter_ouverture(texte, pitch, accroche=False):
    """dict : portes (liste d'échecs), t_compris (s), mots ; une ouverture passe si portes == []."""
    echecs, notes = [], []
    t_obj = instant(pitch["objet"], texte)
    t_pb = instant(pitch.get("probleme", []), texte, DANGER)
    t = max(t_obj or 99, t_pb or 99)
    if t > FENETRE:
        manque = [n for n, x in (("objet", t_obj), ("problème", t_pb)) if not x or x > FENETRE]
        msg = f"pas compris en 2 s : {' + '.join(manque)} entendu{'s' if len(manque) > 1 else ''} trop tard ou jamais"
        (notes if accroche else echecs).append(msg + (" (voie « accroche » : h tranche)" if accroche else ""))
    tot = [o for o in pitch["objet"] if (instant([o], texte) or 99) <= FENETRE]
    if tot and all(JARGON.fullmatch(o.strip()) for o in tot):
        msg = (f"mot de l'objet = terme d'atelier (« {tot[0]} ») : dire aussi avant 2 s le mot que tout conducteur "
               "emploie, et l'ajouter à `objet` du pitch")
        (notes if accroche else echecs).append(msg)
    r = trouve(pitch.get("reponse", []), texte)
    if r:
        echecs.append(f"réponse donnée dans l'ouverture : « {r} » (R1)")
    for c in chiffres_inventes(texte, pitch):
        echecs.append(f"chiffre absent du pitch : « {c} » (A5, exactitude)")
    for rx, nom in INTERDITS:
        if rx.search(texte):
            echecs.append(nom)
    for p in phrases(texte):
        if sans_verbe(p):
            echecs.append(f"phrase sans verbe : « {p} » (formule nominale)")
    n = len(texte.split())
    if n > MOTS_PHRASE_MAX:
        echecs.append(f"{n} mots (> {MOTS_PHRASE_MAX})")
    return {"texte": texte, "portes": echecs, "notes": notes, "t_compris": round(t, 2) if t < 99 else None, "mots": n}


def roles_v2(lignes):
    """Rôles de la recette V2, lus sur le texte : hook, belief, puis « but » (la phrase qui commence par « But ») et
    « preuve » jusqu'à la question de prédiction (la dernière phrase en « ? » qui a encore une phrase derrière elle),
    « payoff » juste après elle, « fin » pour ce qui reste. None si aucune question n'est suivie d'une phrase."""
    q = max((i for i, l in enumerate(lignes[:-1]) if i >= 2 and l.rstrip().endswith("?")), default=None)
    if q is None:
        return None
    milieu = ["but" if l.lstrip().startswith("But") else "preuve" for l in lignes[2:q]]
    return ["hook", "belief"] + milieu + ["prediction", "payoff"] + ["fin"] * (len(lignes) - q - 2)


def noter_script(lignes, pitch):
    """lignes = [texte, …] (recette V2 : hook, croyance, « But » et preuve, question de prédiction, payoff, fin en
    boucle facultative ; nombre de phrases du repère) → (échecs, avertissements)."""
    echecs, avert = [], []
    o = noter_ouverture(lignes[0], pitch)
    echecs += ["ouverture : " + e for e in o["portes"]]
    tout = " ".join(lignes)
    n = len(tout.split())
    if not MOTS_MIN <= n <= MOTS_MAX:
        echecs.append(f"{n} mots (recette : {MOTS_MIN}-{MOTS_MAX})")
    if not PHRASES_MIN <= len(lignes) <= PHRASES_MAX:
        avert.append(f"{len(lignes)} phrases (repère de la recette V2 : {PHRASES_MIN} ou {PHRASES_MAX})")
    if roles_v2(lignes) is None:
        echecs.append("aucune question de prédiction entre la croyance et le payoff (relance 2 de la recette V2 : une phrase "
                      "qui finit par « ? », suivie de la phrase qui y répond)")
    for motif in LISTE_NOIRE:
        m = re.search(motif, tout, re.I)
        if m:
            echecs.append(f"formule de la liste noire : « {m[0]} » (R07, tools/verrou_regles.py)")
    if len(lignes) > 1 and not re.search(r"\b(I|I'm|I'd|I've|my|me)\b", lignes[1]):
        echecs.append("phrase 2 sans « I » : la croyance n'est pas avouée par la narratrice (R3)")
    if not any(l.lstrip().startswith("But") for l in lignes[1:4]):
        echecs.append("aucune phrase ne commence par « But » (T3)")
    for i, l in enumerate(lignes):
        for p in phrases(l):
            if len(p.split()) > MOTS_PHRASE_MAX:
                echecs.append(f"phrase {i + 1} : {len(p.split())} mots (> {MOTS_PHRASE_MAX})")
            if sans_verbe(p):
                echecs.append(f"phrase {i + 1} sans verbe : « {p} »")
        if i:
            for rx, nom in INTERDITS[4:]:
                if rx.search(l):
                    echecs.append(f"phrase {i + 1} : {nom}")
    for c in chiffres_inventes(" ".join(lignes[1:]), pitch):
        echecs.append(f"chiffre absent du pitch : « {c} » (A5, exactitude)")
    if len(CONTRACTION.findall(tout)) < 2:
        echecs.append("moins de 2 contractions : ça s'écrit, ça ne se dit pas (voix de h)")
    # réponse avant ~10 s : on minute le script entier
    t = DEBUT
    for i, l in enumerate(lignes):
        m = minutage(l, t)
        r = trouve(pitch.get("reponse", []), l)
        if r and m[0][1] < 10 and i < 3:
            echecs.append(f"réponse « {r} » dite avant 10 s (phrase {i + 1}, ~{m[0][1]} s)")
        t = m[-1][2] + PAUSE_PT
    if t > DUREE_MAX + 0.5:
        avert.append(f"durée de voix estimée {t:.1f} s (repère : {DUREE_MIN}-{DUREE_MAX} s)")
    return echecs, avert


EMOTION = {"corps": "quietly concerned, close, never dramatic", "argent": "amused disbelief, a little outraged for the listener",
           "panne": "knowing, a friend who has been there", "confort": "playful, sharing a small secret"}


def tons(lignes, pitch):
    """Consigne d'intonation et d'émotion par phrase (règles écrites, pas d'IA)."""
    obj = pitch["objet"]
    sortie = []
    # gabarit V2 lu sur le texte ; un script sans question de prédiction garde les rôles de la recette du 17/11 (scripts déjà écrits)
    ROLES = roles_v2(lignes) or ["hook", "belief", "but", "reveal", "geste"]
    for i, l in enumerate(lignes):
        role = ROLES[min(i, len(ROLES) - 1)]
        mot_pb = DANGER.search(l)
        appui = (trouve(pitch.get("probleme", []), l) or (mot_pb.group(0) if mot_pb else None) or trouve(obj, l)
                 or max(re.findall(r"[A-Za-z']+", l), key=len))
        if role in ("reveal", "payoff"):
            appui = trouve(pitch.get("reponse", []), l) or appui
        if role == "geste":     # le verbe du geste, en tête de phrase
            mots = [m for m in re.findall(r"[A-Za-z']+", l) if m.lower() not in ("then", "and", "now", "just", "so")]
            appui = mots[0] if mots else appui
        fin = "montante" if l.rstrip().endswith("?") else "descendante"
        t = {"hook": {"emotion": EMOTION.get(pitch.get("enjeu_type"), "intrigued, close"), "eveil": "haut", "pause_avant_s": 0},
             "belief": {"emotion": "small honest confession, a self-aware smile", "eveil": "moyen", "pause_avant_s": 0.4},
             "but": {"emotion": "plain and serious, no drama", "eveil": "moyen", "pause_avant_s": 0.45},
             "reveal": {"emotion": "closer and quieter, almost confidential, the discovery", "eveil": "bas", "pause_avant_s": 0.3},
             "geste": {"emotion": "firm and warm, telling a friend exactly what to do", "eveil": "moyen", "pause_avant_s": 0.3},
             "preuve": {"emotion": "plain and curious, showing a friend how it works", "eveil": "moyen", "pause_avant_s": 0.3},
             "prediction": {"emotion": "leaning in, a real question to a friend, then let it hang", "eveil": "moyen", "pause_avant_s": 0.4},
             # la pause de prédiction de la recette V2 (0,5 à 1 s) : le silence tombe avant le payoff
             "payoff": {"emotion": "firm and warm, the discovery told plainly, then exactly what to do", "eveil": "moyen", "pause_avant_s": 0.7},
             "fin": {"emotion": "lighter, trailing off, left unfinished", "eveil": "bas", "pause_avant_s": 0.3}}[role]
        t.update({"fin": fin, "appui": appui.strip(".,?!")})
        sortie.append({"key": role, "text": l, "ton": t})
    return sortie


def direction(lignes_ton, pitch):
    """Consignes Gemini TTS (anglais) écrites à partir des `ton` ; même narratrice que le profil « confidence »."""
    eveil = {"haut": "high energy", "moyen": "medium energy", "bas": "low energy"}
    det = []
    for k, l in enumerate(lignes_ton, 1):
        t = l["ton"]
        debut = " ".join(l["text"].split()[:4])
        s = (f'{k}. "{debut}…": {t["emotion"]}; {eveil[t["eveil"]]}; stress the word "{t["appui"]}"; '
             f'{"rising" if t["fin"] == "montante" else "falling"} ending.')
        if t["pause_avant_s"]:
            s += f" A short breath ({t['pause_avant_s']:.1f} s) before it."
        det.append(s)
    return ("# AUDIO PROFILE\nA young American woman, late twenties, with a bright, clear, light female voice and a lively, "
            "expressive pitch, talking to one close friend. Keep her voice clearly feminine throughout: never deep, never "
            "husky, never a man's voice.\n## THE SCENE\n" + pitch.get("scene_en", pitch.get("scene", "")) + "\n"
            "### DIRECTOR'S NOTES\nStyle: a real person talking, never a presenter, never an ad, never a sales voice. "
            "The first sentence starts on its very first syllable, no slow lead-in, with a wide, lively melody: a clear rise "
            "on the key word, a clear fall at the end. After that, each sentence as follows:\n" + "\n".join(det) +
            "\nPace: natural speaking speed, small breaths between sentences. Read only the transcript, word for word, "
            "nothing added.\n#### TRANSCRIPT\n")


def gemini(prompt, temperature=1.0):
    corps = json.dumps({"contents": [{"parts": [{"text": prompt}]}],
                        "generationConfig": {"temperature": temperature, "responseMimeType": "application/json"}}).encode()
    err = None
    for m in MODELES:
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                                     data=corps, headers={"Content-Type": "application/json",
                                                          "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=int(os.environ.get("MOTEUR_DELAI", "120"))))
            return json.loads(r["candidates"][0]["content"]["parts"][0]["text"]), m
        except Exception as e:      # quota, modèle absent : modèle suivant
            err = e
    sys.exit(f"Gemini indisponible : {err}")


VOIX_H = """Voice rules (the channel owner's, non-negotiable):
- Talk like a real person telling a friend, in plain spoken American English, with contractions. No slogans, no
  verbless fragments ("Cold morning.", "Flat tire."), no ad voice, no metaphors, no "Be honest".
- Never tell the viewer to send, share, tag, comment or follow. Never name who they should send it to.
- An adult must be treated as an adult: no quiz, no lecture, no blaming the viewer ("your hand goes for…"), no order.
- The narrator is a woman speaking as "I" who admits she used to get it wrong."""
OUVERTURE_H = """The opening sentence is the whole game. The viewer must understand in the first 2 seconds (about the first
6-8 words) WHAT object this is about and WHAT is wrong, with the stakes for "you" — but the solution stays hidden until
~20 s. A vague riddle with no object or no problem fails ("Every gas pump has one part that's never supposed to move").
Good: "The card reader on this pump is fake, and you'd never know by looking." / "Your car's in the water. You've got
until it gets up to here." / "Ever jump-started a car? Think about where your last clamp went."
Bad: "Should you wash your car in winter?" (debate) / "Frosted windshield. First move? Wipers on." (fragments) /
"Steam's pouring from your hood, and your hand goes for the radiator cap." (blames the viewer) /
"Three warning lights just lit up your dash. Only one means: stop the car now." (quiz).
What our corpus of car Shorts says (550 scripts, each compared with its own channel): a direct question about the
viewer's own situation works (15 % of winners vs 9 % of flops), a debate question ("Should you...?") does not; busting a
common belief helps (9 % vs 4 %); start talking on the first frame; a breakdown or body stake beats "no stake"."""


CORPUS = os.path.join(ROOT, "recherche", "corpus_shorts")


def exemples(pitch, k=8):
    """Ouvertures (≈ 4 premières secondes dites) de Shorts voiture qui ont fait ≥ 2x la médiane de leur chaîne
    (corpus du 18/11), les plus proches du pitch par mots communs. Servent de modèle de ton au générateur."""
    try:
        import csv
        classes = {r["id"]: r for r in csv.DictReader(open(os.path.join(CORPUS, "corpus_2026-11-18.csv")))}
        subs = json.load(open(os.path.join(CORPUS, "sous_titres_2026-11-18.json")))
        codes = json.load(open(os.path.join(CORPUS, "codes_scripts_2026-11-18.json")))
    except (OSError, ValueError):
        return []
    cles = set(re.findall(r"[a-z]{4,}", " ".join(pitch.get("objet", []) + pitch.get("probleme", [])).lower()))
    cands = []
    for i, v in subs.items():
        if classes.get(i, {}).get("classe") != "haut" or not v.get("segments"):
            continue
        c = codes.get(i, {})   # gestes, pannes, mythes : pas d'avis, de liste ni d'actualité
        if c.get("structure") not in ("problem_solution", "demo_howto", "myth_bust"):
            continue
        o = " ".join(x[2] for x in v["segments"] if x[0] < 4).replace("\n", " ").strip()
        if len(o.split()) < 5:
            continue
        bonus = int(c.get("open_question") in (1, "1")) + int(c.get("open_you") in (1, "1"))
        cands.append((len(cles & set(re.findall(r"[a-z]{4,}", o.lower()))) + bonus, random.Random(i).random(), o))
    return [o for _, _, o in sorted(cands, reverse=True)[:k]]


def bloc_exemples(pitch):
    ex = exemples(pitch)
    if not ex:
        return ""
    return ("\nOpenings of car Shorts that beat their own channel's median at least 2x (auto-captions, no punctuation). "
            "Learn the tone (spoken, direct, starts on the first word, a real question to the viewer is fine), never copy:\n- "
            + "\n- ".join(ex) + "\n")


def bloc_procedes(pitch, etapes):
    """Ce que notre base de procédés dit pour ces étapes (tools/procedes.py, h 22/11 « que le moteur pioche ce dont il a
    besoin ») ; types de sujet lus dans pitch["types"] (vocabulaire : tools/procedes.py SUJETS). Silencieux si absent."""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import procedes
        return procedes.bloc_prompt(etapes, set(pitch.get("types", [])) & set(procedes.SUJETS))
    except Exception:
        return ""


def pitch_texte(p):
    return "\n".join(f"{k}: {v}" for k, v in p.items() if k not in ("id", "cible", "scene_en"))


def cmd_ouvertures(a):
    p = json.load(open(a.pitch))
    prompt = (f"You write the first spoken sentence of a 25-second animated car Reel.\n{VOIX_H}\n{OUVERTURE_H}\n\nPitch "
              f"(facts, partly in French):\n{pitch_texte(p)}\n{bloc_exemples(p)}{bloc_procedes(p, [2])}\nWrite {a.n} different opening sentences (one or two short "
              "spoken sentences, at most 16 words in total), varying the approach: the problem already happening to "
              "you; what it costs you right now; a true detail you'd never notice; what you're about to do wrong "
              "(without blaming); a true number. Never give away the solution or its words. Return JSON: "
              '{"ouvertures": [{"texte": "...", "approche": "..."}]}')
    j, modele = gemini(prompt)
    cands = []
    for c in j.get("ouvertures", []):
        r = noter_ouverture(c["texte"].strip(), p)
        r["approche"] = c.get("approche", "")
        cands.append(r)
    ok = sorted([c for c in cands if not c["portes"]], key=lambda c: (c["t_compris"], c["mots"]))
    ko = [c for c in cands if c["portes"]]
    d = os.path.join(ROOT, "scripts", "moteur", p["id"])
    os.makedirs(d, exist_ok=True)
    json.dump({"pitch": os.path.relpath(a.pitch, ROOT), "modele": modele, "retenues": ok, "eliminees": ko},
              open(os.path.join(d, "ouvertures.json"), "w"), ensure_ascii=False, indent=1)
    print(f"{len(ok)}/{len(cands)} ouvertures passent les portes ({modele}) :")
    for c in ok:
        print(f"  {c['t_compris']:.1f} s  {c['texte']}")
    for c in ko:
        print(f"  ✗ {c['texte']}  ← {'; '.join(c['portes'])}")
    return 0 if ok else 1


def consigne_ecrire(p, ouv, n):
    """La consigne donnée au modèle : gabarit de la recette V2, durée et mots lus dans le repère en vigueur."""
    return (f"You write the full voice-over of a {DUREE_MIN:g}-{DUREE_MAX:g} second animated car Reel ({MOTS_MIN}-{MOTS_MAX} words, {PHRASES_MIN} or {PHRASES_MAX} sentences).\n"
              f"{VOIX_H}\n\nPitch (facts, partly in French):\n{pitch_texte(p)}\n{bloc_exemples(p)}{bloc_procedes(p, [3, 4, 5])}\nStructure, in this order:\n"
              "- hook (sentence 1): use one of the given openings word for word.\n"
              "- belief (sentence 2): the narrator admits in \"I\" what she used to do (the common wrong move), a sentence a real person says. "
              "The viewer would have done the same: it is their bet.\n"
              "- but (sentence 3): starts with \"But\", one new piece of information: why that wrong move fails and what is really going on "
              "inside the object, concrete and true to the pitch. No solution yet. A second sentence may carry the proof if the first cannot.\n"
              "- prediction: one short question to the viewer about what happens next. It ends with \"?\" and the next sentence answers it.\n"
              "- payoff: the real mechanism and the one gesture, said plainly, like a mechanic, ending on the visible result.\n"
              f"- ending: the script ends as a loop. Either a last short sentence that stops halfway so that the first words of the script complete it "
              f"(only if the script still has fewer than {PHRASES_MAX} sentences), or the payoff sentence itself ends that way. "
              "Never ask to follow, like, comment, share, send or subscribe; never \"in conclusion\" or \"thanks for watching\".\n"
              f"Each sentence at most {MOTS_PHRASE_MAX} words. {MOTS_MIN} to {MOTS_MAX} words in total: count them. Spoken contractions (it's, don't, you're). "
              "No source names, no numbers that are not in the pitch.\n"
              f"Openings to use: {json.dumps(ouv)}\nWrite {n} different scripts. Return JSON: "
              '{"scripts": [["s1", "s2", "s3", "s4", "s5"], ...]}')


def cmd_ecrire(a):
    p = json.load(open(a.pitch))
    if a.ouverture:
        ouv = [a.ouverture]
    else:
        f = os.path.join(ROOT, "scripts", "moteur", p["id"], "ouvertures.json")
        if not os.path.exists(f):
            cmd_ouvertures(argparse.Namespace(pitch=a.pitch, n=14))
        ouv = [c["texte"] for c in json.load(open(f))["retenues"][:3]]
        if not ouv:
            sys.exit("aucune ouverture ne passe les portes : relancer `ouvertures` ou en écrire une (--ouverture)")
    prompt = consigne_ecrire(p, ouv, a.n)
    res, ok, retour = [], [], ""
    for tour in range(a.tours):      # générer → contrôler → renvoyer les échecs au générateur (au plus a.tours fois)
        j, modele = gemini(prompt + retour, 0.9)
        nouveaux = []
        for s in j.get("scripts", []):
            s = [x.strip() for x in s if x.strip()]
            e, w = noter_script(s, p)
            nouveaux.append({"lignes": s, "echecs": e, "avertissements": w, "mots": len(" ".join(s).split()), "tour": tour + 1})
        res += nouveaux
        ok = sorted([r for r in res if not r["echecs"]], key=lambda r: (len(r["avertissements"]), abs(r["mots"] - (MOTS_MIN + MOTS_MAX) / 2)))
        if ok:
            break
        retour = ("\n\nYour previous scripts failed these automatic checks; fix every one of them this time "
                  "(count the words: 55 to 72 in total; sentence 3 must start with \"But\"; use contractions like "
                  "it's, don't, you're; no number that is not in the pitch):\n" +
                  "\n".join(f"- {' / '.join(r['lignes'])}\n  FAILED: {'; '.join(r['echecs'])}" for r in nouveaux))
    for r in res:
        print(("✓ " if not r["echecs"] else "✗ ") + f"{r['mots']} mots  " + " / ".join(r["lignes"]))
        for e in r["echecs"] + r["avertissements"]:
            print("     ·", e)
    if not ok:
        sys.exit("aucun script ne passe : relancer (Gemini varie) ou corriger à la main puis `noter --script`")
    lt = tons(ok[0]["lignes"], p)
    sc = {"id": p["id"], "lang": "en", "voice_style": "moteur", "moteur": {"modele": modele, "pitch": os.path.relpath(a.pitch, ROOT)},
          "cibles_voix": {"plage_2s_st_min": PLAGE_2S_MIN, "attaque": "dès la 1re syllabe"},
          "lines": lt, "direction": direction(lt, p), "variantes_ecartees": [r for r in res if r is not ok[0]]}
    d = os.path.join(ROOT, "scripts", "moteur", p["id"])
    os.makedirs(d, exist_ok=True)
    json.dump(sc, open(os.path.join(d, "script.json"), "w"), ensure_ascii=False, indent=1)
    print(f"→ scripts/moteur/{p['id']}/script.json ({ok[0]['mots']} mots, {modele})")


def cmd_noter(a):
    p = json.load(open(a.pitch))
    if a.script:
        s = json.load(open(a.script))
        s = s["lines"] if isinstance(s, dict) else s
        lignes = [l["text"] if isinstance(l, dict) else l for l in s]
        e, w = noter_script(lignes, p)
        print("PASSE" if not e else "ÉCHEC")
        for x in e:
            print("  ✗", x)
        for x in w:
            print("  ·", x)
        for l in tons(lignes, p):
            t = l["ton"]
            print(f"  [{l['key']}] {t['emotion']} · éveil {t['eveil']} · appui « {t['appui']} » · fin {t['fin']}")
        return 1 if e else 0
    r = noter_ouverture(a.phrase, p, a.accroche)
    print(("PASSE" if not r["portes"] else "ÉCHEC") + (f" (compris à ~{r['t_compris']} s)" if r["t_compris"] else ""))
    for x in r["portes"]:
        print("  ✗", x)
    for x in r["notes"]:
        print("  ·", x)
    print("  minutage :", " ".join(f"{m}@{d}" for m, d, _ in minutage(a.phrase)))
    return 1 if r["portes"] else 0


def cmd_aveugle(a):
    claude = json.load(open(a.claude))["scripts"]
    rng = random.Random(a.graine)
    feuille, cle = ["# Test à l'aveugle : moteur à scripts contre Claude", "",
                    "Pour chaque sujet, deux scripts A et B. Lire (à voix haute si possible) et dire lequel on garderait, "
                    "et pourquoi en un mot. La clé est dans `cle.json` : ne pas l'ouvrir avant d'avoir répondu.", ""], {}
    for sujet, lignes_c in claude.items():
        f = os.path.join(a.moteur, sujet, "script.json")
        if not os.path.exists(f):
            print(f"  (pas de script moteur pour {sujet})")
            continue
        lignes_m = [l["text"] for l in json.load(open(f))["lines"]]
        paire = [("claude", lignes_c), ("moteur", lignes_m)]
        rng.shuffle(paire)
        cle[sujet] = {"A": paire[0][0], "B": paire[1][0]}
        feuille += [f"## {sujet.replace('_', ' ')}", ""]
        for lettre, (_, l) in zip("AB", paire):
            feuille += [f"**{lettre}** ({len(' '.join(l).split())} mots)", "", "> " + "  \n> ".join(l), ""]
    os.makedirs(a.sortie, exist_ok=True)
    open(os.path.join(a.sortie, "feuille.md"), "w").write("\n".join(feuille))
    json.dump(cle, open(os.path.join(a.sortie, "cle.json"), "w"), indent=1)
    print(f"→ {a.sortie}/feuille.md (+ cle.json)")


def test():
    lecteur = {"objet": ["card reader", "pump", "reader"], "probleme": ["fake"], "reponse": ["pull", "tug", "wiggle"]}
    eau = {"objet": ["car"], "probleme": ["water"], "reponse": ["window", "switch"]}
    cas = [  # (phrase, pitch, doit passer) : cas tranchés par h ou par la recette
        ("Every gas pump has one part that's never supposed to move.", lecteur, False),       # v1 refusée (h 01:16)
        ("The card reader on this pump is fake, and you'd never know by looking.", lecteur, True),  # v3, écrite sur la règle 2 s (h ne l'a pas encore jugée)
        ("Your car's in the water. You've got until it gets up to here.", eau, True),
        ("Should you wash your car in winter?", eau, False),                                  # débat
        ("Frosted windshield. First move? Wipers on.", {"objet": ["windshield"], "probleme": ["frosted"], "reponse": []}, False),
        ("Steam's pouring from your hood, and your hand goes for the radiator cap.",
         {"objet": ["hood"], "probleme": ["steam"], "reponse": []}, False),                   # faute prêtée
        ("Three warning lights just lit up your dash. Only one means: stop the car now.",
         {"objet": ["dash", "warning lights"], "probleme": ["lit up"], "reponse": []}, False),  # quiz
        ("The card reader on this pump is fake, so give it a pull before you pay.", lecteur, False),  # réponse donnée
        ("My dipstick said low, so I poured in a quart.",                                     # jauge v1 : terme d'atelier seul (h 20/11)
         {"objet": ["dipstick"], "probleme": ["low"], "reponse": ["wait", "five minutes"]}, False),
        ("My oil dipstick said low.",                                                         # jauge v2 publiée : « oil » à 0,24 s
         {"objet": ["oil", "dipstick"], "probleme": ["low"], "reponse": ["wait", "five minutes"]}, True),
    ]
    ko = 0
    for ph, p, attendu in cas:
        r = noter_ouverture(ph, p)
        ok = (not r["portes"]) == attendu
        ko += not ok
        print(("ok  " if ok else "ÉCHEC ") + ph + ("" if ok else f"  {r['portes']}"))
    # ---- gabarit de la recette V2 (9/12/2026) : question de prédiction, liste noire, rôles, consigne lue dans le repère
    zap = {"id": "essai_zap", "objet": ["door", "car door"], "probleme": ["bit", "zap"], "reponse": ["frame", "hold"]}
    v2 = ["My car door bit me again this morning.",
          "I used to blame my cheap seat covers, so I'd swap them out every winter.",
          "But the spark isn't hiding in the seat.",
          "It builds on me every time I slide out, and it's waiting for metal.",
          "So what happens if my hand's already on the metal when I step out?",
          "The charge drains away quietly, because I hold the door frame while I stand up."]
    def verif(nom, cond, detail=""):
        nonlocal ko
        ko += not cond
        print(("ok  " if cond else "ÉCHEC ") + nom + ("" if cond else f"  {detail}"))
    e, w = noter_script(v2, zap)
    verif(f"script au gabarit V2 ({len(' '.join(v2).split())} mots, 6 phrases) : passe sans avertissement", not e and not w, f"{e} {w}")
    e, _ = noter_script(v2[:4] + [v2[4].rstrip("?") + "."] + v2[5:], zap)
    verif("sans question de prédiction : refusé", any("question de prédiction" in x for x in e), e)
    e, _ = noter_script(v2 + ["Thanks for watching."], zap)
    verif("« Thanks for watching » en fin : refusé par la liste noire du verrou", any("liste noire" in x for x in e), e)
    v2_5 = v2[:2] + ["But the spark isn't hiding in the seat, it builds on me every time I slide out."] + v2[4:]
    e, w = noter_script(v2_5, zap)
    verif(f"5 phrases ({len(' '.join(v2_5).split())} mots), le « But » porte la preuve : passe sans avertissement", not e and not w, f"{e} {w}")
    e, w = noter_script(v2 + ["And every single winter, I forget that."], zap)
    verif(f"7 phrases : avertissement (repère {PHRASES_MIN} ou {PHRASES_MAX})", any("repère de la recette V2" in x for x in w), w)
    e, _ = noter_script(v2[:4] + [v2[5], v2[4]], zap)
    verif("la question en dernière phrase, sans payoff derrière : refusé", any("question de prédiction" in x for x in e), e)
    t = tons(v2, zap)
    verif("rôles V2 à 6 phrases : hook, belief, but, preuve, prediction, payoff", [x["key"] for x in t] == ["hook", "belief", "but", "preuve", "prediction", "payoff"], [x["key"] for x in t])
    verif("la pause tombe avant le payoff (0,5 à 1 s), la question finit en montant", 0.5 <= t[5]["ton"]["pause_avant_s"] <= 1.0 and t[4]["ton"]["fin"] == "montante", t[4:])
    t5 = [x["key"] for x in tons(v2_5, zap)]
    verif("rôles V2 à 5 phrases : hook, belief, but, prediction, payoff", t5 == ["hook", "belief", "but", "prediction", "payoff"], t5)
    t6 = [x["key"] for x in tons(v2_5 + ["And that's how"], zap)]
    verif("une phrase après le payoff prend le rôle « fin » (boucle)", t6 == ["hook", "belief", "but", "prediction", "payoff", "fin"], t6)
    c = consigne_ecrire(zap, [v2[0]], 3)
    verif(f"la consigne au modèle demande le repère ({DUREE_MIN:g}-{DUREE_MAX:g} s, {MOTS_MIN}-{MOTS_MAX} mots) et la question de prédiction",
          f"{DUREE_MIN:g}-{DUREE_MAX:g} second" in c and f"{MOTS_MIN}-{MOTS_MAX} words, {PHRASES_MIN} or {PHRASES_MAX} sentences" in c
          and f"{MOTS_MIN} to {MOTS_MAX} words" in c and "prediction" in c, c[:200])
    e, _ = noter_script(json.load(open(os.path.join(ROOT, "scripts/moteur/test_2026-11-18/bras_claude.json")))
                        ["scripts"]["spray_givre"], json.load(open(os.path.join(ROOT, "scripts/moteur/pitchs/spray_givre.json"))))
    print("script spray (bras Claude, gabarit du 17/11, pour mémoire) :", "passe" if not e else e)
    print(f"{ko} échec(s)")
    return 1 if ko else 0


def main():
    if "--test" in sys.argv:
        sys.exit(test())
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    n = sp.add_parser("noter"); n.add_argument("phrase", nargs="?"); n.add_argument("--pitch", required=True)
    n.add_argument("--script"); n.add_argument("--accroche", action="store_true")
    o = sp.add_parser("ouvertures"); o.add_argument("pitch"); o.add_argument("--n", type=int, default=14)
    e = sp.add_parser("ecrire"); e.add_argument("pitch"); e.add_argument("--ouverture"); e.add_argument("--n", type=int, default=4)
    e.add_argument("--tours", type=int, default=3)
    v = sp.add_parser("aveugle"); v.add_argument("claude"); v.add_argument("moteur")
    v.add_argument("--sortie", default=os.path.join(ROOT, "scripts", "moteur", "aveugle")); v.add_argument("--graine", type=int, default=18)
    a = ap.parse_args()
    sys.exit({"noter": cmd_noter, "ouvertures": cmd_ouvertures, "ecrire": cmd_ecrire, "aveugle": cmd_aveugle}[a.cmd](a) or 0)


if __name__ == "__main__":
    main()
