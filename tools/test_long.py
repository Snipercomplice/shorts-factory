#!/usr/bin/env python3
"""Tests de régression des outils de la vidéo longue (chaîne FR) : chaque contrôle doit rattraper le défaut qu'il vise.
  python3 tools/test_long.py            # texte, sources, nombres, SRT, lint long (~5 s, sans réseau ni rendu)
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


def test_texte():
    print("check_script.py --long")
    s = script_valide()
    out = case("texte sain : 0 alerte", "check_script.py", s, "", want=False, extra=("--long",))
    if "0 ALERTE" not in out:
        print(out)
    c = "check_script.py"
    e = ("--long",)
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
    case("2.9 originalité insuffisante", c, mut(s, lambda x: x.__setitem__("originalite", ["un seul"])), "2.9", extra=e)
    case("2.10 durée trop longue", c, mut(s, lambda x: x.__setitem__("duree_cible", [600, 700])), "2.10", extra=e)
    case("2.13 image manquante", c, mut(s, lambda x: ph_(x, "c3p1s3").__setitem__("images", ["une seule"])), "2.13", extra=e)
    case("2.13 trop de mots sur une image", c, mut(s, lambda x: ph_(x, "c3p3s3").update(text="La vieille chaudière brûle mal pendant toute la longue nuit d'hiver sans personne autour.", images=["a"])), "2.13", extra=e)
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


if __name__ == "__main__":
    test_nombres()
    test_texte()
    test_sources()
    if "--rendu" in sys.argv:
        golden()
    print(f"\n{fails} échec(s)" if fails else "\ntous les tests passent")
    sys.exit(1 if fails else 0)
