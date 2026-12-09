#!/usr/bin/env python3
"""Relecteur séparé d'un film : un fil Claude neuf relit chaque film avant la demande de feu vert (h 23/11 11:51 « ok top »,
puis 12:58 « je préfère que ce soit Claude qui relise dans un nouveau fil, le but est de sortir des reels de qualité qui
percent »).

Pourquoi : le fil qui fabrique un film est aussi celui qui dit qu'il est bon, et il ne voit pas ses propres trous (airbag v2
« au niveau » mais incompréhensible, moteur qui monte en régime au point mort, « check your manual » à l'écran : trois
défauts attrapés par h après coup). Le relecteur est un fil Claude qui n'a pas fabriqué le film : il ne voit ni le pitch,
ni CONTROLE.md, ni l'auto-évaluation, seulement le film (planches horodatées, son mesuré, le MP4 lui-même), la légende et
les sources si on les donne. Une seule question : qu'est-ce qui sonne faux, se lit mal ou est inexact ? Aucune règle de
fabrication en plus. Test à rebours : recherche/2026-11-23_relecteur_separe.md.

Usage (appelé par tools/export.sh après l'encodage, sur Nom_Instagram.mp4) :
  python3 tools/relecteur.py film.mp4 essais/<nom> [--sources fichier.txt] [--legende fichier.txt]
  → /mnt/project-files/relectures/<nom>/ : film.mp4, planche_N.jpg (2 i/s horodatées), son.txt (niveau, brillance,
    graves par demi-seconde), BRIEF.md. Dossier partagé : le fil de relecture y lit et y écrit RELECTURE.md.
  Puis le fil fabricant demande au coordinateur un fil « Relire <nom> » (message_coordinator, le chemin de BRIEF.md
  et l'id du fil fabricant). Le film part chez h seulement avec ce RELECTURE.md, et ce qui a été corrigé ou la réponse
  du fabricant. Jamais relire son propre film.
  --dossier-partage DOSSIER : autre emplacement que /mnt/project-files/relectures/<nom>/ (hors projet).
  RELECTURES=DOSSIER : autre racine que /mnt/project-files/relectures (export.sh n'a pas d'option à passer : c'est
  ce que lit l'essai de l'export de la chaîne fixe, tools/essai_verrou.py, pour ne rien écrire dans le dossier partagé).
  Chaîne fixe (export.sh CHAINE_FIXE=1) : le dossier donné est episodes/<id> ; son timeline.json (minutage des mots)
  ne déclare aucun événement de la V2, le brief n'en liste donc pas. Le verdict rempli se recopie dans episodes/<id>/.
Refonte V2 (8/12/2026) : le même fil séparé rend aussi le verdict du film que le verrou de sortie exige (R02 dessin,
R29 barre à trois gagnants : tools/verrou_regles.py). Le dossier reçoit verdict_film_gabarit.json, avec l'empreinte
SHA-256 du film déjà remplie ; le relecteur y écrit son nom de fil, la date et ses verdicts, et l'enregistre sous
verdict_film.json. Le fil fabricant le recopie tel quel dans essais/<nom>/ : un verdict qu'il aurait écrit lui-même
(même nom que la ligne « Fil fabricant » de CONTROLE.md) est refusé. Le brief liste aussi les secondes que le film
déclare dans timeline.json (hook, relances, pauses, payoff, ouverture), pour que le relecteur les confronte à l'image.
Aide hors chaîne : --gemini fait relire le film par Gemini via le proxy (son entendu, coût Claude ≈ 0) ; au test du 23/11
les modèles lite n'ont rien vu (0/3) et les bons modèles étaient hors quota dès 11 h. Code 0 = aucun grave, 1 = grave,
3 = pas relu. Clé : en-tête x-goog-api-key injecté par le proxy (GEMINI_API_KEY ailleurs). Modèles : JUGE_MODELES.
"""
import argparse, base64, hashlib, shutil, json, os, re, subprocess, sys, tempfile, time, urllib.error, urllib.request

# Pas de modèle « lite » : au test à rebours du 23/11, ils n'ont vu aucun des défauts (0/3) ; mieux vaut « PAS RELU ».
MODELS = os.environ.get("JUGE_MODELES", "gemini-4-hydrogen,gemini-3.8-flash,gemini-3.7-flash,gemini-3.6-flash,"
                        "gemini-3.5-flash,gemini-3-flash-preview").split(",")

CONSIGNE = """You are a skeptical adult scrolling Instagram Reels on a phone, sound on. You did NOT make this video and you owe its
maker nothing. Watch and listen to the whole video carefully, second by second. One question only:
WHAT SOUNDS FALSE, READS BADLY, OR IS INACCURATE?

Look at:
- Images: can each key image be understood at phone size in about one second (who, what, where, what is the problem)?
  If you cannot tell what you are looking at or what is happening, that is a defect: say what you thought it was.
- Sound: does every sound match what is physically shown at that moment (the state of an engine, a mechanism, an
  action)? Is the voice clear over the music and effects? Anything that sounds wrong, childish, cheap or out of sync.
- On-screen text: readable, useful, credible? Does any text weaken the channel's authority or contradict the images?
  Is anything hidden in the bottom fifth of the screen (covered by the Instagram interface)?
- Facts: anything implausible, overstated, or not supported by the sources below (if sources are given). A rare case
  presented as the normal outcome is inaccurate.
- Technical: frozen or blank frames, jarring cuts, clipping, abrupt audio, truncated words.

Intended by the channel (not a defect in itself): the orange "UH" logo with "#N" in a top corner is the series mark.

Rules for your answer:
- Report only defects you actually saw or heard, with the time. No praise, no suggestions of style, no wish list.
- "grave" = a typical viewer would be confused, would doubt or mock the channel, or would be misinformed; or a
  measurable technical fault. Everything else is "minor".
- If nothing is wrong, return an empty list. Do not invent defects to look useful.

Work in two steps. FIRST write a log of every shot (a new shot at each cut or major change): what is on screen, ALL
on-screen text copied word for word, and what you hear (voice words, each sound effect and HOW IT CHANGES over the shot,
e.g. an engine steady, rising or falling). THEN check each shot of your log against the points above.

Return JSON only:
{"shots": [{"t": "m:ss", "image": "...", "text_on_screen": "verbatim, or empty", "sound": "..."}],
 "understood": "one sentence: what the video told you",
 "swipe_at": "m:ss where you would have swiped away, or null",
 "defects": [{"t": "m:ss", "kind": "image|sound|text|fact|technical", "what": "what is wrong, concretely",
              "viewer": "what a viewer thinks or feels because of it", "severity": "grave|minor"}]}
"""


MUET = """You are watching an Instagram Reel on a phone with the SOUND OFF (as most people first see it). You did NOT make it.
For each shot (a new shot at each cut or major change), say in one short sentence what you understand from the image
and on-screen text alone, or "?" if you cannot tell what you are looking at or what is happening. Then list as defects
the shots a viewer cannot understand without sound (who, what, where, what is the problem), saying what you thought it
was. Report only what you saw. If every shot is clear, return an empty list.

Return JSON only:
{"shots": [{"t": "m:ss", "understood": "... or ?"}],
 "understood": "one sentence: what the whole video told you without sound",
 "swipe_at": "m:ss where you would have swiped away, or null",
 "defects": [{"t": "m:ss", "kind": "image", "what": "what you could not understand and what you thought it was",
              "viewer": "what a viewer thinks or feels because of it", "severity": "grave|minor"}]}
"""


def _json(txt):
    txt = re.sub(r"^```(?:json)?|```$", "", txt.strip(), flags=re.M).strip()
    return json.loads(txt[txt.find("{"):txt.rfind("}") + 1])


def _reduire(film, muet=False):
    """Vidéo réduite à 480 px de large (lisible comme sur un téléphone, < 20 Mo en ligne), son gardé sauf muet."""
    out = tempfile.NamedTemporaryFile(suffix=".mp4", delete=False).name
    son = ["-an"] if muet else ["-c:a", "aac", "-b:a", "96k"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", film, "-vf", "scale=480:-2", "-c:v", "libx264", "-crf", "28",
                    "-preset", "veryfast", *son, out], check=True)
    with open(out, "rb") as f:
        data = base64.b64encode(f.read()).decode()
    os.unlink(out)
    return data


def _appel(video_b64, texte, temperature, eviter=()):
    err = ""
    for model in [m for m in MODELS if m not in eviter] + [m for m in MODELS if m in eviter]:
        for essai in range(4):
            body = json.dumps({"contents": [{"parts": [
                {"inline_data": {"mime_type": "video/mp4", "data": video_b64}, "video_metadata": {"fps": 4}},
                {"text": texte}]}],
                "generationConfig": {"temperature": temperature, "responseMimeType": "application/json"}}).encode()
            req = urllib.request.Request(
                f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=body,
                headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
            try:
                r = json.load(urllib.request.urlopen(req, timeout=300))
                txt = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"] if not p.get("thought"))
                return model, _json(txt)
            except urllib.error.HTTPError as e:
                err = f"{model}: {e.code}"
                if e.code in (500, 503) and essai < 3:  # surcharge passagère : on attend
                    time.sleep(15 * 2 ** essai); continue
                break
            except Exception as e:  # réponse illisible ou coupée : modèle suivant
                err = f"{model}: {e}"[:160]; break
    raise RuntimeError("aucun modèle n'a répondu (" + err + ")")


def _sec(t):
    try:
        m, s = str(t).split(":")
        return int(m) * 60 + float(s)
    except Exception:
        return -1


def relire(film, sources="", legende="", passages=2):
    texte = CONSIGNE
    if legende:
        texte += "\nCAPTION posted with the video:\n" + legende.strip() + "\n"
    if sources:
        texte += "\nSOURCES the maker relies on (check the facts against them):\n" + sources.strip() + "\n"
    video, video_muette = _reduire(film), _reduire(film, muet=True)
    lectures, modeles = [], []
    for i in range(passages):  # passage 1 : avec son ; passage 2 : muet ; au-delà : avec son, autre modèle si possible
        muet = i == 1
        m, r = _appel(video_muette if muet else video, MUET if muet else texte, 0.4 + 0.2 * i, eviter=modeles[:1])
        r["mode"] = "muet" if muet else "son"
        modeles.append(m)
        lectures.append(r)
    # rapprochement : un défaut du passage 1 « revu » si un défaut du même genre tombe à ±2 s dans un autre passage
    defauts = []
    for i, r in enumerate(lectures):
        for d in r.get("defects") or []:
            d = dict(d, passage=i + 1)
            defauts.append(d)
    for d in defauts:
        d["mode"] = lectures[d["passage"] - 1]["mode"]
    for d in defauts:
        d["vu"] = 1 + len({e["passage"] for e in defauts if e["passage"] != d["passage"] and e.get("kind") == d.get("kind")
                           and abs(_sec(e.get("t")) - _sec(d.get("t"))) <= 2})
    defauts.sort(key=lambda d: (d.get("severity") != "grave", _sec(d.get("t"))))
    graves = [d for d in defauts if d.get("severity") == "grave"]
    return {"film": film, "modeles": modeles, "lectures": lectures, "defauts": defauts, "graves": len(graves),
            "ok": not graves}


def markdown(res):
    l = [f"# Relecture séparée — {os.path.basename(res['film'])}", "",
         f"Relecteur : {', '.join(res['modeles'])} ({len(res['lectures'])} passages indépendants), n'a vu ni le pitch ni CONTROLE.md.",
         f"Verdict : **{'aucun défaut grave' if res['ok'] else str(res['graves']) + ' défaut(s) grave(s) : ne pas demander de feu vert tel quel'}**.",
         "", "## Ce que le relecteur a compris"]
    for i, r in enumerate(res["lectures"]):
        l.append(f"- Passage {i + 1} ({r['mode']}) : {r.get('understood', '?')} (décroche à : {r.get('swipe_at') or 'jamais'})")
    l += ["", "## Défauts (graves d'abord ; « n/N » = vu à n passages sur N)", ""]
    if not res["defauts"]:
        l.append("Aucun.")
    for d in res["defauts"]:
        l.append(f"- **{d.get('severity', '?')}** · {d.get('t', '?')} · {d.get('kind', '?')} ({d['mode']}) · {d['vu']}/{len(res['lectures'])} : "
                 f"{d.get('what', '')} — spectateur : {d.get('viewer', '')}")
    for i, r in enumerate(res["lectures"]):
        if r.get("shots"):
            l += ["", f"## Relevé plan par plan, passage {i + 1} ({r['mode']})", ""]
            for p in r["shots"]:
                l.append("- " + " · ".join(str(p.get(k)) for k in ("t", "image", "understood", "text_on_screen", "sound") if p.get(k)))
    l += ["", "Le fabricant corrige, ou écrit « Relecture : réponse : … » dans CONTROLE.md. Ce fichier part avec le film chez h."]
    return "\n".join(l) + "\n"


BRIEF = """# Relecture séparée (fil Claude neuf)

Tu n'as pas fabriqué ce film et tu ne dois rien à son auteur. Tu ne vois ni le pitch ni son auto-évaluation.
Matière : les planches `planche_*.jpg` de ce dossier (2 images par seconde, l'heure est écrite sur chaque image, lis-les
TOUTES dans l'ordre avec Read) et `son.txt` (ce qui s'entend, mesuré par demi-seconde : niveau, brillance = centroïde
spectral ; une brillance qui monte sur un son continu = un moteur ou un sifflement qui monte en régime).
Voulu par la chaîne (pas un défaut en soi) : le logo orange « UH » suivi de « #N » dans un coin du haut = repère de série.
Tu es un adulte sceptique qui fait défiler des Reels sur son téléphone. Une seule question :
QU'EST-CE QUI SONNE FAUX, SE LIT MAL OU EST INEXACT ?
%s
Écris d'abord un relevé plan par plan (temps, ce qu'on voit, tout le texte à l'écran mot pour mot, ce qu'on entend
d'après son.txt), puis confronte chaque plan à ces points. Ne signale que ce que tu as vu ou mesuré, avec le temps ; pas
d'éloge, pas de souhait de style. « grave » = un spectateur ordinaire serait perdu, douterait de la chaîne ou s'en
moquerait, ou serait mal informé ; ou un défaut technique mesurable. Sinon « mineur ». Rien à signaler = liste vide.
Tu peux aussi tirer des images plus serrées de `film.mp4` (ffmpeg) pour vérifier un détail ; pour le son, `son.txt` et
`python3 tools/ecoute_mix.py film.mp4 --carte carte.png` (dépôt shorts-factory) sont tes oreilles.
Écris `RELECTURE.md` dans ce dossier : verdict (nombre de défauts graves), ce que tu as compris en une phrase, ce que
tu as compris SANS le son (images et texte seuls), la liste des défauts (gravité · temps · genre · quoi · ce que pense
le spectateur), puis le relevé. Envoie ensuite le verdict et le chemin de RELECTURE.md au fil qui a fabriqué le film.
"""

POINTS = """
- Images : chaque image clé se comprend-elle en une seconde au format téléphone (qui, quoi, où, quel problème) ?
- Son : chaque son colle-t-il à ce qui est montré à cet instant (état d'un moteur, d'un mécanisme, d'une action) ?
- Texte à l'écran : lisible, utile, crédible ? Un texte affaiblit-il l'autorité de la chaîne ou contredit-il l'image ?
  Quelque chose est-il dans le cinquième bas (couvert par l'interface Instagram) ?
- Faits : invraisemblable, exagéré, non soutenu par les sources (si données) ; un cas rare présenté comme la norme.
- Technique : image figée ou vide, coupe brutale, son coupé ou saturé.
"""


VERDICT = """
## Verdict du film (verrou de sortie, règles R02 et R29)
Après RELECTURE.md, rends le verdict que le verrou de sortie exige. Demande au fil fabricant les chemins de trois
Reels gagnants de formes différentes, choisis parce qu'ils ressemblent à CE Reel, parmi : pince, garage, volant,
cle_morte, buee. Regarde-les côte à côte avec ce film (mêmes planches à 2 images par seconde, même relevé du son).
- R02, le dessin : « au niveau » ou « en dessous » des trois gagnants.
- R29, la barre : pour l'image, pour le son et pour le rythme, « au niveau » ou « en dessous ». Un seul volet en
  dessous retient la sortie : dis lequel et pourquoi dans RELECTURE.md.
Ouvre `verdict_film_gabarit.json`, écris ton nom de fil dans « fil », la date et l'heure dans « date », tes verdicts,
les trois gagnants dans « gagnants », et enregistre-le sous `verdict_film.json` dans ce dossier. Ne change pas
« fichiers » : c'est l'empreinte du film que tu as vu, le verrou refuse un verdict rendu sur un autre fichier.
Tu juges ; tu ne corriges pas le film et tu ne ménages pas son auteur.
"""


def declare(film_dossier):
    """Ce que le film déclare dans son timeline.json (événements du verrou V2), pour le brief du relecteur."""
    try:
        tl = json.load(open(os.path.join(film_dossier, "timeline.json"), encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        return ""
    noms = ("texte_hook", "texte", "serie", "relance1", "relance2", "pause_prediction", "raton_regard", "payoff", "sting",
            "pause_payoff", "ouverture")
    ev = sorted((e for e in (tl.get("events") if isinstance(tl, dict) else tl) or []
                 if isinstance(e, dict) and e.get("name") in noms and isinstance(e.get("t"), (int, float))), key=lambda e: e["t"])
    if not ev:
        return ""
    l = ["", "Ce que le film déclare (son timeline.json) : vérifie sur les planches que chaque chose arrive à la seconde dite,",
         "et signale comme défaut « technical » tout écart de plus d'une demi-seconde.", ""]
    for e in ev:
        l.append(f"- {e['name']} : {e['t']:.1f} s" + (f" à {e['fin']:.1f} s" if isinstance(e.get("fin"), (int, float)) else "")
                 + (f" (zone {e['zone']})" if e.get("zone") else "") + (f" « {e['texte']} »" if e.get("texte") else ""))
    return "\n".join(l) + "\n"


def pour_claude(film, dossier, sources="", legende="", film_dossier=None, nom_film=None):
    """Prépare la matière d'un agent Claude neuf : planches horodatées à 2 i/s, relevé du son par demi-seconde, brief,
    gabarit du verdict du film (empreinte de l'export : « nom_film » est le nom du fichier tel qu'il sort)."""
    import numpy as np
    os.makedirs(dossier, exist_ok=True)
    tmp = tempfile.mkdtemp()
    subprocess.run(["ffmpeg", "-v", "error", "-i", film, "-vf",
                    "fps=2,scale=270:-2,drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=18:fontcolor=yellow:box=1:boxcolor=black",
                    f"{tmp}/f_%04d.png"], check=True)
    n = len([f for f in os.listdir(tmp) if f.startswith("f_")])
    for k, i in enumerate(range(1, n + 1, 12)):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-start_number", str(i), "-i", f"{tmp}/f_%04d.png", "-frames:v", "1",
                        "-vf", "tile=4x3:padding=4", "-q:v", "3", os.path.join(dossier, f"planche_{k + 1}.jpg")], check=True)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", film, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32)
    lignes = ["# Son mesuré par demi-seconde (dBFS ; brillance = centroïde spectral en Hz ; graves = part sous 300 Hz)", ""]
    for j in range(0, len(a), 8000):
        x = a[j:j + 8000]
        if len(x) < 800:
            break
        spec = np.abs(np.fft.rfft(x * np.hanning(len(x))))
        fr = np.fft.rfftfreq(len(x), 1 / 16000)
        e = spec ** 2
        db = 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
        cen = float((fr * e).sum() / (e.sum() + 1e-12))
        bas = float(e[fr < 300].sum() / (e.sum() + 1e-12))
        lignes.append(f"{j / 16000:5.1f} s  {db:6.1f} dBFS  brillance {cen:5.0f} Hz  graves {bas * 100:3.0f} %")
    open(os.path.join(dossier, "son.txt"), "w").write("\n".join(lignes) + "\n")
    extra = POINTS
    if legende:
        extra += "\nLégende publiée avec la vidéo :\n" + legende.strip() + "\n"
    if sources:
        extra += "\nSources de l'auteur (vérifier les faits contre elles) :\n" + sources.strip() + "\n"
    if film_dossier:
        extra += declare(film_dossier)
    open(os.path.join(dossier, "BRIEF.md"), "w").write(BRIEF % extra + VERDICT)
    h = hashlib.sha256(open(film, "rb").read()).hexdigest()
    json.dump({"fil": "", "date": "", "fichiers": {nom_film or os.path.basename(film): h},
               "verdicts": {"R02": "", "R29": {"gagnants": [], "image": "", "son": "", "rythme": ""}}},
              open(os.path.join(dossier, "verdict_film_gabarit.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return dossier


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("film"); ap.add_argument("dossier", nargs="?")
    ap.add_argument("--sources"); ap.add_argument("--legende")
    ap.add_argument("--dossier-partage"); ap.add_argument("--pour-claude", metavar="DOSSIER", help="ancien nom de --dossier-partage")
    ap.add_argument("--gemini", action="store_true"); ap.add_argument("--passages", type=int, default=2)
    ap.add_argument("--sortie")
    a = ap.parse_args()
    lire = lambda p: open(p).read() if p and os.path.exists(p) else ""
    if not a.gemini:
        nom = os.path.basename(os.path.abspath(a.dossier)) if a.dossier else os.path.splitext(os.path.basename(a.film))[0]
        d = a.dossier_partage or a.pour_claude or os.path.join(os.environ.get("RELECTURES") or "/mnt/project-files/relectures", nom)
        os.makedirs(d, exist_ok=True)
        for f in os.listdir(d):  # matière d'une version précédente
            if f.startswith("planche_") or f in ("son.txt", "film.mp4", "verdict_film.json", "verdict_film_gabarit.json"):
                os.unlink(os.path.join(d, f))
        if os.path.exists(os.path.join(d, "RELECTURE.md")):
            os.replace(os.path.join(d, "RELECTURE.md"), os.path.join(d, "RELECTURE_precedente.md"))
        shutil.copy(a.film, os.path.join(d, "film.mp4"))
        pour_claude(a.film, d, lire(a.sources), lire(a.legende), film_dossier=a.dossier, nom_film=os.path.basename(a.film))
        print(f"relecture prête : {d}/BRIEF.md\nÉTAPE SUIVANTE : demander au coordinateur un fil « Relire {nom} » (message_coordinator "
              f"avec ce chemin et l'id de ce fil). Pas de feu vert demandé à h sans {d}/RELECTURE.md.")
        return 0
    sortie = a.sortie or a.dossier or os.path.dirname(os.path.abspath(a.film))
    os.makedirs(sortie, exist_ok=True)
    try:
        res = relire(a.film, lire(a.sources), lire(a.legende), a.passages)
    except RuntimeError as e:
        open(os.path.join(sortie, "RELECTURE.md"), "w").write(
            f"# Relecture Gemini — {os.path.basename(a.film)}\n\n**PAS RELU** : {e}.\n")
        print(f"relecteur : PAS RELU ({e})", file=sys.stderr)
        return 3
    json.dump(res, open(os.path.join(sortie, "relecture.json"), "w"), ensure_ascii=False, indent=1)
    md = markdown(res)
    open(os.path.join(sortie, "RELECTURE.md"), "w").write(md)
    print(md)
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
