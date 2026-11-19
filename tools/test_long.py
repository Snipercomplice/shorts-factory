#!/usr/bin/env python3
"""Tests de régression des outils de la vidéo longue (chaîne FR) : chaque contrôle doit rattraper le défaut qu'il vise.
  python3 tools/test_long.py            # texte, sources, nombres, SRT, voix (sans appel), qa voix, mixage (~1 min, sans réseau)
  python3 tools/test_long.py --rendu    # + flat2d 16:9 et « Shorts identiques » (build + images, ~1 min)

Le texte de test est synthétique (généré ici, 6 chapitres, ~15 min) : il passe tous les contrôles, puis on le casse
un défaut à la fois (persona « je suis », conseil sans autorité, chiffre en chiffres, « bonjour », tu/vous mélangés,
chapitre trop court, relance absente, pont « ensuite », chiffre sans source, une seule source, image manquante…)
et on vérifie que l'outil refuse avec le bon numéro de checkpoint."""
import copy
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")
sys.path.insert(0, TOOLS)
import long_lib as L  # noqa: E402
import nombres_fr as N  # noqa: E402

PY = sys.executable
fails = 0


def expect(name, ok, detail=""):
    global fails
    print(("  ok      " if ok else "  ÉCHEC   ") + name + (f"  ({detail})" if detail and not ok else ""))
    if not ok:
        fails += 1


SUJETS = ["le radiateur de la chambre", "la vieille chaudière du couloir", "le petit chauffage d'appoint",
          "la fenêtre de la cuisine", "le conduit de la cheminée", "le détecteur au plafond", "la flamme bleue du gaz",
          "le voisin du dessous", "la famille endormie", "le technicien de garde"]
VERBES = ["chauffe doucement", "tourne sans bruit", "reste allumé", "brûle mal", "respire difficilement",
          "attend dans le noir", "travaille pour rien", "fait son travail", "consomme trop d'air", "s'use lentement"]
FINS = ["pendant toute la longue nuit d'hiver", "sans que personne ne le remarque vraiment",
        "derrière la porte fermée de la pièce", "quand la maison dort profondément", "au fond du vieux couloir sombre"]


def phrase(i, key, question=False, pont=False):
    s = f"{SUJETS[i % 10].capitalize()} {VERBES[(i * 3) % 10]} {FINS[(i * 7) % 5]}"
    if pont:
        s = "Mais " + s[0].lower() + s[1:]
    s += " ?" if question else "."
    w = s.split()
    segs = [" ".join(w[k:k + 5]) for k in range(0, len(w), 5)]
    return {"key": key, "text": " | ".join(segs), "images": [f"plan {key} {j}" for j in range(len(segs))]}


def script_valide(n_ch=6, par=3, ph_par=9):
    chapitres, i = [], 0
    for c in range(n_ch):
        cid = f"c{c + 1}"
        paras = []
        for p in range(par):
            phs = []
            for k in range(ph_par):
                last = p == par - 1 and k == ph_par - 1
                phs.append(phrase(i, f"{cid}p{p + 1}s{k + 1}", question=(c > 0 and p == 0 and k == 0), pont=(last and c < n_ch - 1)))
                i += 1
            paras.append({"id": f"{cid}p{p + 1}", "profil": ["recit", "explication", "revelation"][p % 3], "phrases": phs})
        chapitres.append({"id": cid, "titre": f"Question du chapitre {c + 1} ?", "image_mecanisme": "coupe de l'appareil",
                          "decor": f"décor {c + 1}", "revelation": f"{cid}p2s1", "musique": "music_mk168_staring_at_the_night_sky",
                          "paragraphes": paras})
    s = {"id": "test_long", "lang": "fr", "format": "long", "adresse": "tu",
         "ouverture": {"consequence": "c1p1s1", "promesse": "c1p1s2"},
         "boucle": {"question": "Pourquoi le détecteur sonne-t-il avant tout le monde ?", "ouverte": "c1p1s3"},
         "ligne_cle": f"c{n_ch}p{par}s{ph_par - 1}", "originalite": ["a", "b", "c"], "chapitres": chapitres}
    s["chapitres"][-1]["paragraphes"][-1]["phrases"][-1]["text"] = "La flamme bleue | ne prévient jamais personne."
    s["chapitres"][-1]["paragraphes"][-1]["phrases"][-1]["images"] = ["flamme", "maison"]
    for c in (1, 3, 5):   # 2.15 : trois moments où le spectateur agit
        ph = s["chapitres"][c - 1]["paragraphes"][1]["phrases"][4]
        ph["text"] = "Regarde, " + ph["text"][0].lower() + ph["text"][1:]
    tm = L.estimate(s)
    total = max(e for _, e in tm.values())
    keys = [p["key"] for p in L.phrases(s)]
    s["relances"] = sorted({min(keys, key=lambda k: abs(tm[k][0] - t)) for t in (180, 360, 520, 680, 820)})
    s["boucle"]["rappel"] = min(keys, key=lambda k: abs(tm[k][0] - total / 2))
    s["boucle"]["fermee"] = f"c{n_ch}p{par}s2"
    return s


def write_ep(s, sources=None):
    d = tempfile.mkdtemp(prefix="long_")
    json.dump(s, open(os.path.join(d, "script.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if sources is not None:
        open(os.path.join(d, "sources.md"), "w", encoding="utf-8").write(sources)
    return d


def run_tool(tool, d, *extra):
    r = subprocess.run([PY, os.path.join(TOOLS, tool), *extra, d], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def case(name, tool, s, num, want=True, sources=None, extra=()):
    d = write_ep(s, sources)
    code, out = run_tool(tool, d, *extra)
    hit = any("ALERTE" in l and f" {num} " in l for l in out.splitlines())
    expect(name, hit == want and (code == 1) == want, out.strip().splitlines()[-1] if out.strip() else "")
    shutil.rmtree(d, ignore_errors=True)
    return out


def mut(s, fn):
    s = copy.deepcopy(s)
    fn(s)
    return s


def ph_(s, key):
    return next(p for c in s["chapitres"] for pa in c["paragraphes"] for p in pa["phrases"] if p["key"] == key)


def test_nombres():
    print("nombres_fr")
    bad = [n for n in range(0, 3000) if [x["valeur"] for x in N.trouver(N.en_lettres(n))] != ([n] if n != 1 else [])]
    expect("aller-retour lettres ⇄ valeur de 0 à 2 999", not bad, str(bad[:5]))
    t = "près de quatre mille intoxications, une centaine de morts, une pièce sur deux, soixante-quinze pour cent"
    got = [(x["valeur"], x["approx"], x["pourcent"]) for x in N.trouver(t)]
    expect("lecture d'un texte (ordre de grandeur, article « une », pour cent)",
           got == [(4000, False, False), (100, True, False), (2, False, False), (75, False, True)], str(got))
    expect("en chiffres pour le SRT", N.en_chiffres("quatre-vingt-dix kilomètres à l'heure") == "90 kilomètres à l'heure")
    fr = [(x["valeur"], x["pourcent"]) for x in N.trouver("plus des trois quarts des cas, un quart des gens")]
    expect("fractions dites en pourcentage (« trois quarts » = 75 %)", fr == [(75, True), (25, True)], str(fr))
    expect("fractions laissées en lettres dans le SRT", N.en_chiffres("les trois quarts") == "les trois quarts")


def test_texte():
    print("check_script.py --long")
    s = script_valide()
    out = case("texte sain : 0 alerte", "check_script.py", s, "", want=False, extra=("--long",))
    if "0 ALERTE" not in out:
        print(out)
    c = "check_script.py"
    e = ("--long",)
    case("2.6 question par inversion (« s'use-t-il », h 2/11)", c, mut(s, lambda x: ph_(x, "c2p2s3").__setitem__("text", "Alors cette vieille chaudière s'use-t-il vraiment plus vite la nuit ?")), "2.6", extra=e)
    case("2.14 « je suis » (persona)", c, mut(s, lambda x: ph_(x, "c2p2s3").__setitem__("text", "Je suis technicien et cette chaudière brûle mal la nuit.")), "2.14", extra=e)
    case("2.14 « mon » hors citation", c, mut(s, lambda x: ph_(x, "c2p2s3").__setitem__("text", "Dans mon salon la vieille chaudière brûle mal la nuit.")), "2.14", extra=e)
    case("2.14 citation « je » admise", c, mut(s, lambda x: ph_(x, "c2p2s3").update(text="Beaucoup pensent « je le sentirais bien » | devant la chaudière.", images=["a", "b"])), "2.14", want=False, extra=e)
    case("2.14 conseil sans autorité", c, mut(s, lambda x: ph_(x, "c3p2s3").__setitem__("text", "Il faut | faire vérifier la chaudière | chaque année avant l'hiver.") or ph_(x, "c3p2s3").__setitem__("images", ["a", "b", "c"])), "2.14", extra=e)
    case("2.14 conseil attribué à l'ARS", c, mut(s, lambda x: ph_(x, "c3p2s3").update(text="L'ARS conseille | de faire vérifier la chaudière | avant l'hiver.", images=["a", "b", "c"])), "2.14", want=False, extra=e)
    case("2.6 chiffre écrit en chiffres", c, mut(s, lambda x: ph_(x, "c2p1s4").__setitem__("text", "La vieille chaudière brûle mal depuis 12 longues années déjà.")), "2.6", extra=e)
    case("2.6 « vous » dans un texte en « tu »", c, mut(s, lambda x: ph_(x, "c2p1s4").__setitem__("text", "Votre vieille chaudière brûle mal pendant la longue nuit.")), "2.6", extra=e)
    case("2.6 fragment de 3 mots", c, mut(s, lambda x: ph_(x, "c2p1s4").__setitem__("text", "Elle brûle mal.")), "2.6", extra=e)
    case("2.1 « bonjour » à l'ouverture", c, mut(s, lambda x: ph_(x, "c1p1s2").__setitem__("text", "Bonjour à toi | ce soir la chaudière | brûle mal.")), "2.1", extra=e)
    case("2.1 conséquence après 15 s", c, mut(s, lambda x: x["ouverture"].__setitem__("consequence", "c1p1s8")), "2.1", extra=e)
    case("2.3 chapitre trop court", c, mut(s, lambda x: x["chapitres"][2].__setitem__("paragraphes", x["chapitres"][2]["paragraphes"][:1])), "2.3", extra=e)
    case("2.3 pont interdit « ensuite »", c, mut(s, lambda x: ph_(x, "c4p1s5").__setitem__("text", "Ensuite la vieille chaudière | brûle mal toute la nuit.")), "2.3", extra=e)
    case("2.3 fin de chapitre sans pont", c, mut(s, lambda x: ph_(x, "c2p3s9").__setitem__("text", "La vieille chaudière brûle | mal toute la nuit.")), "2.3", extra=e)
    case("2.3 cinq chapitres", c, mut(s, lambda x: x["chapitres"].pop(3)), "2.3", extra=e)
    case("2.4 trois nombres dans un chapitre", c, mut(s, lambda x: [ph_(x, k).update(text=f"On compte {w} | appareils dans la maison.", images=["a", "b"]) for k, w in (("c2p2s4", "quatre"), ("c2p2s5", "sept"), ("c2p2s6", "onze"))]), "2.4", extra=e)
    case("2.5 relance de 3 min absente", c, mut(s, lambda x: x.__setitem__("relances", [k for k in x["relances"] if abs(L.estimate(x)[k][0] - 180) > 30])), "2.5", extra=e)
    case("2.7 « abonne-toi » à la fin", c, mut(s, lambda x: ph_(x, "c6p3s8").__setitem__("text", "Et surtout abonne-toi | pour la suite | de la chaîne.")), "2.7", extra=e)
    case("2.7 outro {outro} admis à la fin", c, mut(s, lambda x: x["chapitres"][-1]["paragraphes"].append({"id": "outro", "profil": "outro", "phrases": [{"key": "outro1", "text": "N'hésitez pas à vous abonner | pour la suite.", "images": ["a", "b"], "rituel": "outro", "conseil": False}]})), "2.7", want=False, extra=e)
    case("2.7 outro au milieu", c, mut(s, lambda x: ph_(x, "c3p2s3").update(text="N'hésitez pas à vous abonner | pour la suite.", images=["a", "b"], rituel="outro", conseil=False)), "2.7", extra=e)
    case("2.1 accueil avant la promesse", c, mut(s, lambda x: ph_(x, "c1p1s1").update(rituel="accueil")), "2.1", extra=e)
    case("2.9 originalité insuffisante", c, mut(s, lambda x: x.__setitem__("originalite", ["un seul"])), "2.9", extra=e)
    case("2.10 durée trop longue", c, mut(s, lambda x: x.__setitem__("duree_cible", [600, 700])), "2.10", extra=e)
    case("2.13 image manquante", c, mut(s, lambda x: ph_(x, "c3p1s3").__setitem__("images", ["une seule"])), "2.13", extra=e)
    case("2.13 trop de mots sur une image", c, mut(s, lambda x: ph_(x, "c3p3s3").update(text="La vieille chaudière brûle mal pendant toute la longue nuit d'hiver sans personne autour.", images=["a"])), "2.13", extra=e)
    case("2.15 aucun moment où le spectateur agit", c, mut(s, lambda x: [ph_(x, f"c{k}p2s5").__setitem__("text", ph_(x, f"c{k}p2s5")["text"][len("Regarde, "):]) for k in (1, 3, 5)]), "2.15", extra=e)
    case("2.16 liste : 1er élément trop tard", c, mut(s, lambda x: x.update(structure="liste") or x["ouverture"].__setitem__("premier_element", "c2p1s1")), "2.16", extra=e)
    case("2.16 liste : 1er élément à l'ouverture", c, mut(s, lambda x: x.update(structure="liste") or x["ouverture"].__setitem__("premier_element", "c1p1s3")), "2.16", want=False, extra=e)
    case("5.3 même décor deux fois", c, mut(s, lambda x: x["chapitres"][3].__setitem__("decor", "décor 1")), "5.3", extra=e)


SOURCES_OK = """| id | chapitre | chiffre | type | nature | source | lien | consulté | citation exacte |
|---|---|---|---|---|---|---|---|---|
""" + "\n".join(f"| S{i} | c{i} | - | exact | officiel | Santé publique France | https://www.santepubliquefrance.fr/x{i} | 2026-11-01 | « une citation assez longue » |" for i in range(1, 7)) + "\n"


def test_sources():
    print("lint_sources.py")
    s = script_valide()
    case("aucun nombre, une source par chapitre : 0 alerte", "lint_sources.py", s, "", want=False, sources=SOURCES_OK)
    s4 = mut(s, lambda x: ph_(x, "c2p2s4").update(text="On compte quatre mille | intoxications chaque année.", images=["a", "b"]))
    case("1.3 chiffre absent de sources.md", "lint_sources.py", s4, "1.3", sources=SOURCES_OK)
    one = SOURCES_OK + "| S9 | c2 | 4000 | exact | officiel | SpF | https://www.santepubliquefrance.fr/a | 2026-11-01 | « environ 4 000 intoxications » |\n"
    case("1.3 une seule source exacte", "lint_sources.py", s4, "1.3", sources=one)
    two = one + "| S10 | c2 | 4 000 | exact | officiel | info.gouv | https://www.info.gouv.fr/b | 2026-11-01 | « 4 000 intoxications par an » |\n"
    case("1.3 deux sources concordantes sur deux sites", "lint_sources.py", s4, "1.3", want=False, sources=two)
    ordre = SOURCES_OK + "| S9 | c2 | 4000 | ordre | officiel | SpF | https://www.santepubliquefrance.fr/a | 2026-11-01 | « environ 4 000 intoxications » |\n"
    s5 = mut(s, lambda x: ph_(x, "c2p2s4").update(text="On compte près de quatre mille | intoxications chaque année.", images=["a", "b"]))
    case("1.3 ordre de grandeur dit en approximation", "lint_sources.py", s5, "1.3", want=False, sources=ordre)
    case("1.3 ordre de grandeur dit comme exact", "lint_sources.py", s4, "1.3", sources=ordre)
    case("1.2 chapitre sans source", "lint_sources.py", s, "1.2", sources="\n".join(SOURCES_OK.splitlines()[:-1]) + "\n")
    case("1.2 blog au lieu d'une source primaire", "lint_sources.py", s, "1.2", sources=SOURCES_OK.replace("| officiel |", "| blog |", 1))
    case("1.2 sources.md absent", "lint_sources.py", s, "1.2", sources=None)


def empreinte(path):
    """Couleur moyenne de 9 × 16 blocs (16 × 9 en paysage) : insensible au bruit d'anticrénelage, sensible à tout
    décalage de mise en page."""
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(path).convert("RGB")).astype(float)
    h, w, _ = a.shape
    ny, nx = (16, 9) if h > w else (9, 16)
    bh, bw = h // ny, w // nx
    return np.round(a[:bh * ny, :bw * nx].reshape(ny, bh, nx, bw, 3).mean((1, 3)), 1).tolist()


def golden(eps=("en_ep10_abs", "en_ep17_brakefade", "en_ep23_puffycoat")):
    """« Shorts identiques » (h, 1/11 : un seul dépôt, le long passe par des options) : pour 3 Shorts flat2d, les
    fichiers construits par build.mjs (episode.js, index.html, sound.json) et 5 images rendues (pixels) sont
    exactement ceux d'avant le moteur 16:9 (empreintes dans tools/test_long_golden.json)."""
    import numpy as np
    from PIL import Image
    print("Shorts identiques (build.mjs + images)")
    ref = json.load(open(os.path.join(ROOT, "tools", "test_long_golden.json")))
    for e in eps:
        d = tempfile.mkdtemp(prefix="gold_")
        subprocess.run(["node", os.path.join(ROOT, "studio", "build.mjs"), os.path.join(ROOT, "episodes", e), d], capture_output=True, check=True)
        got = {f: hashlib.sha256(open(os.path.join(d, f), "rb").read()).hexdigest() for f in ("episode.js", "index.html", "sound.json")}
        want = {k: v for k, v in ref[e].items() if k != "frames"}
        expect(f"{e} : episode.js, index.html, sound.json identiques", got == want, json.dumps({k: v[:8] for k, v in got.items()}))
        times = list(ref[e]["frames"])
        subprocess.run(["node", os.path.join(ROOT, "studio", "holo3d", "shoot.mjs"), d, os.path.join(d, "fr"),
                        ",".join(t[1:].replace("_", ".") for t in times), "--scale", "0.5"], capture_output=True)
        diff = []
        for t in times:
            p = os.path.join(d, "fr", t + ".png")
            ecart = float(np.abs(np.array(empreinte(p)) - np.array(ref[e]["frames"][t])).max()) if os.path.exists(p) else 999
            if ecart > 2:   # anticrénelage de Chromium : < 0,5 niveau par bloc ; un plan qui bouge : > 10
                diff.append(f"{t} écart {ecart:.1f}")
        expect(f"{e} : 5 images identiques (empreinte 9×16 blocs, écart ≤ 2 niveaux)", not diff, ", ".join(diff))
        shutil.rmtree(d, ignore_errors=True)



SRT_OK = """1
00:00:00,800 --> 00:00:03,500
Le radiateur de la chambre
chauffe doucement.

2
00:00:03,700 --> 00:00:06,000
Il reste allumé toute la nuit.
"""


def srt_case(name, text, want, ep=None):
    d = tempfile.mkdtemp(prefix="srt_")
    p = os.path.join(d, "s.srt")
    open(p, "w", encoding="utf-8").write(text)
    r = subprocess.run([PY, os.path.join(TOOLS, "srt_long.py"), "--lint", p] + ([ep] if ep else []), capture_output=True, text=True)
    expect(name, (r.returncode == 1) == want, r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-200:])
    shutil.rmtree(d, ignore_errors=True)


def test_srt():
    print("srt_long.py")
    srt_case("SRT conforme : 0 alerte", SRT_OK, False)
    srt_case("ligne de plus de 40 caractères", SRT_OK.replace("Le radiateur de la chambre", "Le radiateur de la chambre du fond du couloir"), True)
    srt_case("trois lignes", SRT_OK.replace("chauffe doucement.", "chauffe\ndoucement\nla nuit."), True)
    srt_case("plus de 17 caractères/s", SRT_OK.replace("00:00:03,500", "00:00:02,200"), True)
    srt_case("moins de 4 images entre deux", SRT_OK.replace("00:00:03,700", "00:00:03,550"), True)
    srt_case("ligne finie sur un article", SRT_OK.replace("Le radiateur de la chambre\nchauffe doucement.", "Le radiateur de la\nchambre chauffe doucement."), True)
    s = script_valide()
    d = write_ep(s)
    subprocess.run([PY, os.path.join(TOOLS, "chapitres_long.py"), d, "estimer"], capture_output=True)
    r = subprocess.run([PY, os.path.join(TOOLS, "srt_long.py"), d], capture_output=True, text=True)
    out = r.stdout
    expect("SRT d'un texte de 15 min : texte identique au texte validé", "ne dit pas exactement" not in out, out[-300:])
    n_al = sum(1 for l in out.splitlines() if "ALERTE" in l and "n°" in l)
    expect("SRT d'un texte de 15 min : au plus 1 % de sous-titres trop denses", n_al <= 3, f"{n_al} alertes")
    srt = open(os.path.join(d, "sous_titres.srt"), encoding="utf-8").read().replace("chambre", "salle", 1)
    srt_case("SRT qui ne dit pas le texte validé", srt, True, ep=d)
    shutil.rmtree(d, ignore_errors=True)


def test_voix_sec():
    print("voix_gemini.py --long (sans appel)")
    s = script_valide()
    ph_(s, "c1p1s1")["text"] = "Le CO tue | sans odeur | à quatre-vingt-dix pour cent."
    d = write_ep(s)
    r = subprocess.run([PY, os.path.join(TOOLS, "voix_gemini.py"), "--long", d, "--sec"], capture_output=True, text=True)
    expect("prononciation commune appliquée (« CO » → « cé-o »)", "Le cé-o tue" in r.stdout, r.stdout[-300:] + r.stderr[-300:])
    expect("rien n'est envoyé avec --sec", "rien n'a été envoyé" in r.stdout)
    expect("gabarit AUDIO PROFILE / TRANSCRIPT", "# AUDIO PROFILE" in r.stdout and "#### TRANSCRIPT" in r.stdout)
    s2 = mut(s, lambda x: x["chapitres"][0]["paragraphes"][0]["phrases"].extend(copy.deepcopy(x["chapitres"][0]["paragraphes"][1]["phrases"]) * 2))
    d2 = write_ep(s2)
    for ph in s2["chapitres"][0]["paragraphes"][0]["phrases"]:
        pass
    r = subprocess.run([PY, os.path.join(TOOLS, "voix_gemini.py"), "--long", d2, "--sec"], capture_output=True, text=True)
    expect("3.1 paragraphe estimé à plus de 70 s refusé avant de payer", "ALERTE 3.1" in (r.stdout + r.stderr), (r.stdout + r.stderr)[-200:])
    shutil.rmtree(d, ignore_errors=True)
    shutil.rmtree(d2, ignore_errors=True)


def test_qa_voix():
    print("qa_voice.py --long (transcription fournie, voix FR réelle de l'ép. fr_ep01)")
    src = os.path.join(ROOT, "episodes", "fr_ep01_moteur")
    tl = json.load(open(os.path.join(src, "timeline.json"), encoding="utf-8"))
    ls = tl["lines"]
    ch = [{"id": "c1", "titre": "a", "paragraphes": [{"id": "c1p1", "profil": "recit", "phrases": [{"key": l["key"], "text": l["text"], "images": ["x"]} for l in ls[:5]]}]},
          {"id": "c2", "titre": "b", "paragraphes": [{"id": "c2p1", "profil": "explication", "phrases": [{"key": l["key"], "text": l["text"], "images": ["x"]} for l in ls[5:]]}]}]
    d = write_ep({"id": "_test_voix", "lang": "fr", "format": "long", "adresse": "tu", "chapitres": ch})
    shutil.copy(os.path.join(src, "voix.mp3"), d)
    words = json.load(open(os.path.join(src, "words.json"), encoding="utf-8"))
    ok = [{"w": w["w"], "start": w["start"], "end": w["end"]} for w in words]
    bad = copy.deepcopy(ok)
    next(w for w in bad if w["w"].lower().startswith("cent"))["w"] = "sang"
    for name, tr, want in (("transcription fidèle : 0 alerte", ok, False), ("nombre mal lu (« cent » → « sang ») : ALERTE", bad, True)):
        p = os.path.join(d, "tr.json")
        json.dump(tr, open(p, "w", encoding="utf-8"), ensure_ascii=False)
        r = subprocess.run([PY, os.path.join(TOOLS, "qa_voice.py"), "--long", d], capture_output=True, text=True, env={**os.environ, "QA_TRANSCRIPTION": p})
        expect(name, (r.returncode == 1) == want and (" 3.4 " in r.stdout) == True, r.stdout[-300:] + r.stderr[-300:])
    shutil.rmtree(d, ignore_errors=True)


def test_mix():
    print("mix.py --long (voix réelle de l'ép. 10, musiques synthétiques)")
    import numpy as np
    import soundfile as sf
    import audio_lib as A
    d = write_ep({"id": "_test_mix", "format": "long", "chapitres": [
        {"id": "c1", "titre": "a", "musique": "m1", "paragraphes": [{"id": "c1p1", "phrases": [{"key": "a", "text": "un mot", "images": ["x"]}]}]},
        {"id": "c2", "titre": "b", "musique": "m2", "paragraphes": [{"id": "c2p1", "phrases": [{"key": "b", "text": "un mot", "images": ["x"]}]}]}]})
    v = A.trim(A.read(os.path.join(ROOT, "episodes", "en_ep10_abs", "voix.mp3"), 24000), 24000)
    gap = np.zeros(int(1.8 * 24000), np.float32)
    voix = np.concatenate([np.zeros(2400, np.float32), v[:24000 * 14], gap, v[24000 * 5:24000 * 20], np.zeros(21600, np.float32)])
    sf.write(os.path.join(d, "v.wav"), voix, 24000)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(d, "v.wav"), os.path.join(d, "voix.mp3")], check=True)
    e1, s2 = 14.1, 15.9
    json.dump({"morceaux": [{"paragraphe": "c1p1", "chapitre": "c1", "profil": "recit", "debut": 0.1, "fin": e1, "f0": 120},
                            {"paragraphe": "c2p1", "chapitre": "c2", "profil": "recit", "debut": s2, "fin": s2 + 15, "f0": 120}]},
              open(os.path.join(d, "voix_morceaux.json"), "w"))
    json.dump({"chapitres": [{"id": "c1", "titre": "a", "debut": 0, "fin": e1 + 0.05, "carton": 0},
                             {"id": "c2", "titre": "b", "debut": e1 + 0.05, "fin": s2 + 16.5, "carton": 1.75}]}, open(os.path.join(d, "chapitres.json"), "w"))
    os.makedirs(os.path.join(d, "mus"))
    t = np.arange(48000 * 20) / 48000
    for name, f in (("m1", 220), ("m2", 330)):
        sf.write(os.path.join(d, "mus", name + ".wav"), (0.1 * np.sin(2 * np.pi * f * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.2 * t))).astype(np.float32), 48000)
    r = subprocess.run([PY, os.path.join(TOOLS, "mix.py"), "--long", d, "--musiques", os.path.join(d, "mus"), "--sortie", os.path.join(d, "mix.wav")], capture_output=True, text=True)
    rap = json.load(open(os.path.join(d, "mix_rapport.json")))
    expect("−14 LUFS ± 0,5 et crête ≤ −1 dBTP", abs(rap["lufs"] + 14) <= 0.5 and rap["crete_dbtp"] <= -1, r.stdout[-200:])
    expect("musique à −32 ± 2 dB sous la voix sur toutes les fenêtres", all(abs(x["ecart_db"] + 32) <= 2 for x in rap["rapport_musique_voix"]), str(rap["rapport_musique_voix"])[:200])
    expect("une montée par blanc assez long (chapitre, queue ; pas en tête : voix à 0,1 s)", rap["montees"] == 2, str(rap["montees"]))
    shutil.rmtree(d, ignore_errors=True)

def test_wav_gemini():
    print("audio_lib : réponse Gemini en WAV + bloc C2PA (2/11/2026), détection de bruit")
    import struct
    import numpy as np
    sys.path.insert(0, TOOLS)
    import audio_lib as A
    pcm = (np.sin(np.arange(24000) / 10) * 8000).astype("<i2").tobytes()
    fmt = b"fmt " + struct.pack("<IHHIIHH", 16, 1, 1, 24000, 48000, 2, 16)
    body = b"WAVE" + fmt + b"data" + struct.pack("<I", len(pcm)) + pcm + b"C2PA" + struct.pack("<I", 6064) + bytes(range(256)) * 23 + bytes(176)
    wav = b"RIFF" + struct.pack("<I", len(body)) + body
    expect("WAV + C2PA : seul le bloc data est gardé", len(A.pcm_gemini(wav)) == 24000)
    expect("PCM brut (anciens modèles) : inchangé", len(A.pcm_gemini(pcm)) == 24000)
    v = A.read(os.path.join(ROOT, "episodes", "fr_ep01_moteur", "voix.mp3"), 24000)
    expect("voix propre (fr_ep01) : aucun bruit", A.bruits(v, 24000) == [], str(A.bruits(v, 24000)))
    sale = v.copy()
    i = len(v) // 2
    sale[i:i + 3000] = np.random.default_rng(0).uniform(-0.9, 0.9, 3000)
    expect("0,13 s de bruit blanc injecté : trouvé", len(A.bruits(sale, 24000)) == 1, str(A.bruits(sale, 24000)))


def test_vivant():
    print("qa_video_long B4 : image vivante et débit entendu (recherche du 19/11)")
    import tempfile
    import qa_video_long as Q
    d = tempfile.mkdtemp(prefix="vivant_")
    plat, riche = os.path.join(d, "plat.mp4"), os.path.join(d, "riche.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0xE8DDC8:s=320x180:d=20", "-vf",
                    "drawbox=x=140:y=70:w=40:h=40:color=0x2B3A4A:t=fill", plat], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "mandelbrot=s=320x180:r=30", "-t", "20", riche], check=True)
    srt = os.path.join(d, "s.srt")
    with open(srt, "w") as f:   # 8 mots toutes les 2 s = 4 mots/s
        for i in range(8):
            f.write(f"{i + 1}\n00:00:{2 * i + 1:02d},000 --> 00:00:{2 * i + 3:02d},000\nun deux trois quatre cinq six sept huit\n\n")
    for video, attendu in ((plat, 2), (riche, 1)):
        R = Q.Report()
        Q.controle_vivant(video, srt, R)
        n = sum(1 for it in R.items if it[0] == "ALERTE" and it[1] == "image vivante")
        expect(f"{os.path.basename(video)} : {'alerte' if attendu == 2 else 'pas d alerte'} image vivante", n == (1 if attendu == 2 else 0), str(R.items))
        expect(f"{os.path.basename(video)} : débit 3,2 accepté", not any(it[1] == "débit entendu" and it[0] != "ok" for it in R.items), str(R.items))


if __name__ == "__main__":
    test_vivant()
    test_nombres()
    test_wav_gemini()
    test_texte()
    test_sources()
    test_srt()
    test_voix_sec()
    test_qa_voix()
    test_mix()
    if "--rendu" in sys.argv:
        golden()
    print(f"\n{fails} échec(s)" if fails else "\ntous les tests passent")
    sys.exit(1 if fails else 0)
