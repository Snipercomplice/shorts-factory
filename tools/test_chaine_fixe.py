#!/usr/bin/env python3
"""Tests de régression de la chaîne fixe : chaque contrôle doit rattraper un défaut déjà vécu.
  python3 tools/test_chaine_fixe.py [--qa]        (--qa : aussi les tests vidéo de qa_video.py, ~2 min, ffmpeg)

Partie lint (sans rendu, ~10 s) : à partir de episodes/en_ep10_abs, on casse volontairement le découpage ou la voix
et on vérifie que make_episode/lint_episode refusent avec la bonne catégorie :
  mot absent · trou de 6 s sans changement · deux courbes orange · paramètre inconnu (faute de frappe) · scène inconnue
  · blanc de 2 s dans la voix (ép. 4) · musique CC BY (crédit interdit) · indicateur absent · carton trop long
  · carton « FOLLOW FOR MORE! » (refonte V2) · « fin » sans texte.
Un cas ne compte que sur une ligne ALERTE de sa catégorie, ou sur un refus de make_episode : l'ép. 10 a deux alertes à
lui depuis que la recette interdit sa consigne d'envoi (17/11) et son carton (V2), elles ne valident plus aucun cas.
Les cas de licence lisent un pack de trois lignes écrit par le test (SOUND_PACK) : ils tournent sans le vrai pack.
Le cas de référence : l'ép. 10, publié avant la V2, rend ces deux alertes et aucune autre ; un découpage sans « fin »
ne porte aucun carton ; make_episode redonne exactement le même rendu (episode.js identique).
Partie qa (--qa) : clips synthétiques tirés de l'export de l'ép. 10 : écran noir de 0,5 s au milieu (écran vide des
shaders, 24/10), image figée 2,5 s, son à −20 LUFS, vidéo plus courte que la voix, mauvais format ; chacun doit être
refusé par qa_video.py, et l'export réel de l'ép. 10 accepté."""
import copy, json, os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")
REF = os.path.join(ROOT, "episodes", "en_ep10_abs")
PY = sys.executable
fails = 0


def pack_essai():
    """Pack de trois lignes pour les cas de licence : credits.json à côté d'un dossier norm vide."""
    d = tempfile.mkdtemp(prefix="pack_")
    os.makedirs(os.path.join(d, "norm"))
    ref = json.load(open(os.path.join(REF, "decoupage.json"), encoding="utf-8"))["son"]["music"]["file"]
    json.dump({"files": {ref + ".wav": {"license": "Mixkit Stock Music Free License", "author": "Mixkit"},
                         "music_mk871_fright_night_19-64s.wav": {"license": "Mixkit Stock Music Free License", "author": "Mixkit"},
                         "music_1_steel_and_seething.wav": {"license": "CC BY 4.0", "author": "Kevin MacLeod"}}},
              open(os.path.join(d, "credits.json"), "w", encoding="utf-8"))
    return os.path.join(d, "norm")


ENV = dict(os.environ, SOUND_PACK=pack_essai())


def run(args, **kw):
    return subprocess.run(args, capture_output=True, text=True, cwd=ROOT, env=ENV, **kw)


def alertes(out):
    """Catégories des lignes ALERTE d'une sortie de lint_episode (« ALERTE    carton : … » → carton)."""
    return [l.split("ALERTE", 1)[1].split(":", 1)[0].strip() for l in out.splitlines() if l.lstrip().startswith("ALERTE")]


def expect(name, ok, detail=""):
    global fails
    print(("  ok      " if ok else "  ÉCHEC   ") + name + (f"  ({detail})" if detail and not ok else ""))
    if not ok:
        fails += 1


def lint_case(name, mutate, category, want_alert=True):
    """Copie l'ép. 10 dans un dossier temporaire, applique mutate(dossier), lance make + lint, cherche la catégorie."""
    d = tempfile.mkdtemp(prefix="lint_")
    ep = os.path.join(d, "en_ep10_abs")
    shutil.copytree(REF, ep, ignore=shutil.ignore_patterns("*.mp3"))
    mutate(ep)
    r = run([PY, os.path.join(TOOLS, "make_episode.py"), ep])
    out = r.stdout + r.stderr
    refus_make = r.returncode != 0
    if not refus_make:
        r = run([PY, os.path.join(TOOLS, "lint_episode.py"), ep, "--no-script"])
        out += r.stdout + r.stderr
    hit = category in alertes(out) or (refus_make and category in out)
    vues = [l.strip() for l in out.splitlines() if category in l]
    expect(name, hit == want_alert, (vues or out.strip().splitlines() or ["pas de sortie"])[-1][:200])
    shutil.rmtree(d, ignore_errors=True)


def edit_dec(fn):
    def m(ep):
        p = os.path.join(ep, "decoupage.json"); d = json.load(open(p, encoding="utf-8")); fn(d)
        json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return m


def test_lint():
    print("lint_episode : cas cassés")
    lint_case("mot absent (« hook:slammm »)", edit_dec(lambda d: d["plans"][1].__setitem__("at", "hook:slammm")), "mot")

    def hole(d):   # plans 3 à 7 (5,8 → 12,7 s) remplacés par une vue de dessus sans aucun geste : 6,9 s sans changement
        d["plans"] = d["plans"][:3] + [{"at": "bloque:and-0.1", "scene": "top", "phrase": "bloque", "lanes": [{"x": 540, "mode": "abs"}],
                                        "cam": [{"at": 0, "x": 540, "y": 1000, "s": 1.0}]}] + d["plans"][8:]
    lint_case("trou de 6 s sans changement visuel", edit_dec(hole), "écran")

    def two_orange(d):
        g = next(p for p in d["plans"] if p["scene"] == "graph")
        g["curves"][0]["color"] = "orange"; g["curves"][1]["color"] = "orange"
    lint_case("deux courbes orange dans le graphe", edit_dec(two_orange), "orange")

    def mute_dash(d):   # 2/11, ép. 22 : courbe de la croyance tracée sans son étiquette
        g = next(p for p in d["plans"] if p["scene"] == "graph")
        c = next(c for c in g["curves"] if c.get("dash")); c.pop("label_end", None); c["label_at"] = "chiffre:times"
    lint_case("courbe pointillée tracée sans son étiquette", edit_dec(mute_dash), "visuel")
    lint_case("paramètre inconnu (« brake_a »)", edit_dec(lambda d: d["plans"][0].__setitem__("brake_a", "hook:slam")), "schéma")
    lint_case("scène inconnue (« rue »)", edit_dec(lambda d: d["plans"][0].__setitem__("scene", "rue")), "inconnue")

    def blank(ep):   # blanc de 2 s au milieu de « bloque » (ép. 4)
        p = os.path.join(ep, "words.json"); w = json.load(open(p))
        i = next(k for k, x in enumerate(w) if x["w"].startswith("lock"))
        for x in w[i + 1:]:
            x["start"] = round(x["start"] + 2.0, 3); x["end"] = round(x["end"] + 2.0, 3)
        json.dump(w, open(p, "w"))
        t = os.path.join(ep, "timeline.json"); tl = json.load(open(t))
        for l in tl["lines"]:
            if l["key"] != "hook":
                l["start"] += 2.0; l["end"] += 2.0
        tl["total"] += 2.0; json.dump(tl, open(t, "w"))
    lint_case("blanc de 2 s dans la voix", blank, "silence")
    lint_case("musique CC BY (Kevin MacLeod)", edit_dec(lambda d: d["son"]["music"].__setitem__("file", "music_1_steel_and_seething")), "musique")
    lint_case("indicateur absent", edit_dec(lambda d: d.pop("indicateur")), "indicateur")
    suite = {"text": "NEXT: THE PEDAL THAT KICKS BACK.", "after": 0.3, "dur": 1.6}   # carton permis : l'annonce de la suite
    lint_case("carton final de 3 s", edit_dec(lambda d: d.__setitem__("fin", dict(suite, dur=3.0))), "carton")
    lint_case("carton « FOLLOW FOR MORE! » (refonte V2)", lambda ep: None, "carton")
    lint_case("carton qui annonce la suite, 1,6 s : accepté", edit_dec(lambda d: d.__setitem__("fin", dict(suite))), "carton", want_alert=False)
    lint_case("« fin » sans texte : make_episode refuse", edit_dec(lambda d: d.__setitem__("fin", {"after": 0.3, "dur": 1.6})), "« text » manquant")

    def sans_fin():
        d = tempfile.mkdtemp(prefix="fin_"); ep = os.path.join(d, "en_ep10_abs")
        shutil.copytree(REF, ep, ignore=shutil.ignore_patterns("*.mp3"))
        edit_dec(lambda x: x.pop("fin"))(ep)
        r = run([PY, os.path.join(TOOLS, "make_episode.py"), ep])
        e = json.load(open(os.path.join(ep, "episode.json"), encoding="utf-8")) if r.returncode == 0 else {}
        cartons = [x for x in (e.get("background") or {}).get("shots", []) if x.get("kind") == "endcard"]
        tl = json.load(open(os.path.join(ep, "timeline.json"), encoding="utf-8"))
        expect("sans « fin » : aucun carton, le film finit avec la voix",
               r.returncode == 0 and not cartons and "total" not in e, (r.stderr.strip() or json.dumps({"cartons": len(cartons), "total": e.get("total")}))[-200:])
        r = run([PY, os.path.join(TOOLS, "lint_episode.py"), ep, "--no-script"])
        expect("sans « fin » : lint_episode ne réclame plus de carton", "carton" not in alertes(r.stdout) and "ATTENTION carton" not in r.stdout,
               next((l.strip() for l in r.stdout.splitlines() if "carton" in l), "aucune ligne carton"))
        shutil.rmtree(d, ignore_errors=True)
    sans_fin()
    lint_case("heure illisible (« hook slam »)", edit_dec(lambda d: d["plans"][1].__setitem__("at", "hook slam")), "heure")

    # 30/10 : une musique Mixkit ajoutée le 30/10 passe ; silence_before_pic donne duck_at dans episode.json
    # (31/10 : Vertigo est prise par l'ép. 17, dernier publié → Fright Night, aussi ajoutée le 30/10)
    lint_case("musique Mixkit du 30/10 (Fright Night)", edit_dec(lambda d: d["son"]["music"].update({"file": "music_mk871_fright_night_19-64s", "peak_in_file": 30})), "musique", want_alert=False)
    # 31/10 : leviers de variété mal employés (miroir sur un graphe, plan trop penché)
    lint_case("flip sur un graphe", edit_dec(lambda d: next(p for p in d["plans"] if p["scene"] == "graph").__setitem__("flip", True)), "variété")
    lint_case("roulis caméra 12°", edit_dec(lambda d: d["plans"][0]["cam"][0].__setitem__("r", 12)), "variété")

    def duck_case():
        d = tempfile.mkdtemp(prefix="duck_"); ep = os.path.join(d, "en_ep10_abs")
        shutil.copytree(REF, ep, ignore=shutil.ignore_patterns("*.mp3"))
        edit_dec(lambda x: x["son"].__setitem__("silence_before_pic", True))(ep)
        r = run([PY, os.path.join(TOOLS, "make_episode.py"), ep])
        m = json.load(open(os.path.join(ep, "episode.json"), encoding="utf-8"))["sound"]["music"] if r.returncode == 0 else {}
        expect("silence_before_pic → music.duck_at 0,45 s avant le pic", m.get("duck_at", {}).get("offset") == -0.45 and m.get("duck_dur") == 0.4, r.stderr.strip()[-200:])
        shutil.rmtree(d, ignore_errors=True)
    duck_case()

    print("lint_episode : cas de référence")
    r = run([PY, os.path.join(TOOLS, "lint_episode.py"), REF, "--no-script"])
    # l'ép. 10 a été publié le 30/10 avec ce que la recette interdit depuis : sa consigne d'envoi (17/11) et son carton (V2)
    expect("ép. 10 (publié avant la V2) : deux alertes, son carton et sa consigne d'envoi, aucune autre",
           sorted(alertes(r.stdout)) == ["carton", "texte"], ", ".join(alertes(r.stdout)) or r.stderr.strip()[-200:])
    # make_episode redonne le même rendu : on compare le build (episode.js) avant/après
    d = tempfile.mkdtemp(prefix="same_")
    ep = os.path.join(d, "en_ep10_abs"); shutil.copytree(REF, ep, ignore=shutil.ignore_patterns("*.mp3"))
    b1, b2 = os.path.join(d, "b1"), os.path.join(d, "b2")
    run(["node", os.path.join(ROOT, "studio", "build.mjs"), ep, b1])
    run([PY, os.path.join(TOOLS, "make_episode.py"), ep])
    run(["node", os.path.join(ROOT, "studio", "build.mjs"), ep, b2])
    same = os.path.exists(os.path.join(b1, "episode.js")) and open(os.path.join(b1, "episode.js")).read() == open(os.path.join(b2, "episode.js")).read()
    expect("ép. 10 : make_episode → episode.js identique au build de référence", same)
    shutil.rmtree(d, ignore_errors=True)


def test_qa():
    print("qa_video : clips synthétiques (ffmpeg)")
    src = os.path.join("/mnt/project-files/videos/en_ep10_abs", "en_ep10_abs_YouTube_60fps.mp4")
    if not os.path.exists(src):
        print("  (export de l'ép. 10 introuvable : tests qa sautés)"); return
    d = tempfile.mkdtemp(prefix="qa_")
    qa = os.path.join(TOOLS, "qa_video.py")

    def ff(*args):
        return subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *args], capture_output=True, text=True)

    def case(name, path, category, want=True, extra=()):
        r = run([PY, qa, REF, path, "--no-safezone", *extra])
        out = r.stdout + r.stderr
        hit = any(("ALERTE" in l and category in l) for l in out.splitlines())
        expect(name, hit == want, out.strip().splitlines()[-1] if out.strip() else "pas de sortie")

    # 1. écran noir de 0,5 s à 10 s (écran vide des transitions shader, leçon du 24/10)
    p = os.path.join(d, "noir.mp4")
    ff("-i", src, "-vf", "drawbox=enable='between(t,10,10.5)':x=0:y=0:w=iw:h=ih:color=black:t=fill", "-c:a", "copy", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", p)
    case("écran noir de 0,5 s au milieu", p, "noir")
    # 2. image figée 2,5 s à 8 s
    p = os.path.join(d, "fige.mp4")
    ff("-i", src, "-vf", "loop=loop=150:size=1:start=480", "-c:a", "copy", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", p)
    case("image figée de 2,5 s", p, "figée")
    # 3. son à −20 LUFS
    p = os.path.join(d, "faible.mp4")
    ff("-i", src, "-c:v", "copy", "-af", "volume=-6dB", p)
    case("son à −20 LUFS", p, "son")
    # 4. vidéo coupée à 20 s (plus courte que la voix : bug Trilogy « narration plus longue que la timeline »)
    p = os.path.join(d, "court.mp4")
    ff("-i", src, "-t", "20", "-c", "copy", p)
    case("vidéo plus courte que la voix", p, "durée")
    # 5. mauvais format (720p, 30 i/s)
    p = os.path.join(d, "petit.mp4")
    ff("-i", src, "-t", "5", "-vf", "scale=720:1280,fps=30", "-c:a", "copy", p)
    case("mauvais format (720×1280)", p, "format")
    # 6. l'export réel passe
    case("export réel de l'ép. 10 accepté", src, "ALERTE", want=False)
    shutil.rmtree(d, ignore_errors=True)


if __name__ == "__main__":
    test_lint()
    if "--qa" in sys.argv:
        test_qa()
    print(f"{fails} échec(s)" if fails else "tous les tests passent")
    sys.exit(1 if fails else 0)
