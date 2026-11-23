#!/usr/bin/env python3
"""Codage à l'aveugle des traits visuels et narratifs de TOUS les Reels Instagram publiés, puis croisement avec les stats.

Pourquoi : les traits des gagnants (coupe de l'objet, nuit éclairée par l'objet, un seul lieu, main à 0 s…) n'étaient
« prouvés » que sur les gagnants choisis après coup (biais du survivant). Ici chaque Reel publié est codé par des juges
qui ne voient NI titre, NI chiffre, NI identifiant (code anonyme R01…), et qui ne connaissent pas nos stats : Claude,
qui connaît les gagnants, ne code rien. Trois modèles Gemini différents codent chacun tous les Reels ; le code retenu
est le vote à la majorité, et l'accord entre juges (kappa) est publié trait par trait. Les stats ne sont lues qu'à
l'étape « croiser », une fois les codes écrits.

Usage :
  python3 tools/codage_aveugle.py preparer [--seul en_ep44_jumpstart,...]   # vidéo publiée -> planche 12 images + mp4 réduit
  python3 tools/codage_aveugle.py coder [--modeles m1,m2,m3]                # 3 juges, réponses brutes dans le dossier de travail
  python3 tools/codage_aveugle.py croiser                                     # vote, kappa, puis croisement avec les stats
Dossier de travail : $CODAGE_DIR (défaut /tmp/codage_aveugle) ; planches publiées par --planches DIR à l'étape preparer.
Sorties versionnées : mesures/codage_aveugle/codes.csv (un Reel par ligne, codes votés), accord.csv, croisement.md.
Vidéo source : le fichier publié (branche tmp/export-<id>, exports/<id>/*Instagram*.mp4), sinon statut.json "video",
sinon /mnt/project-files/videos/<id>/*Instagram*.mp4. Un Reel sans vidéo retrouvée est listé « exclu ».
Clé Gemini : injectée par le proxy dans le cloud (GEMINI_API_KEY ailleurs). Coût Claude ≈ 0 : il lit le tableau final.
Pour un nouveau Reel : relancer les trois étapes ; les Reels déjà codés sont gardés (rien n'est recodé).
"""
import argparse, base64, csv, glob, hashlib, json, math, os, random, re, statistics, subprocess, sys, time
import urllib.request, urllib.error

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRAVAIL = os.environ.get("CODAGE_DIR", "/tmp/codage_aveugle")
SORTIE = os.path.join(RACINE, "mesures", "codage_aveugle")
STATS = os.path.join(RACINE, "mesures", "stats_reels.csv")
MODELES = ["gemini-3.6-flash", "gemini-3.5-flash", "gemini-3.8-flash"]
TEMPS_PLANCHE = [0.0, 0.3, 0.6, 1.0, 1.5, 2.0, 3.0]  # + 5 images réparties jusqu'à la fin

# Grille de codage : définitions opérationnelles (ce qui se voit ou s'entend), écrites AVANT de lire les stats.
# v1 (22/11) : premier passage. v2 (22/11 soir) : main (gantée ou dessinée), un seul lieu, schéma, gros plan,
# personnage précisés après la v1, parce que deux juges ratent ensemble la main gantée de l'ép. 44 (accord ≠ justesse)
# et que lieu / schéma / gros plan / personnage avaient un κ < 0,25. Chaque version a son dossier brut_<version>.
VERSION = os.environ.get("GRILLE_VERSION", "v2")
GRILLE = {
 "coupe_objet": "At some point, a cutaway, cross-section, x-ray or transparent view shows the INSIDE of an object (internal parts, mechanism, fluid inside).",
 "schema": "At some point, an explanatory diagram (drawn arrows, labels, icons or charts) is shown on a plain or empty background, with no scene behind it.",
 "nuit_dominante": "Most of the frames take place at night or in darkness (dark scene), not just a dark plain background.",
 "lumiere_objet": "In a dark scene, the main light comes from an object of the story (headlights, dashboard, warning light, screen, flame, garage light). false if not a dark scene.",
 "un_seul_lieu": "Every frame happens in the same physical setting (e.g. inside the same car, the same garage). Close-ups of things inside that setting are fine. Any insert of a manual page, a diagram, a part shown alone on its own background, or another place = false.",
 "main_0s": "A human hand (bare, gloved or drawn in cartoon style, even partly at the frame edge) holds, touches or operates an object in the frames 0.0s to 0.6s.",
 "main_partout": "A human hand (bare, gloved or drawn in cartoon style) holds, touches or operates an object at some point.",
 "visage_0_3s": "A human face (realistic or cartoon human, eyes or mouth readable) is visible in the first 3 s.",
 "visage": "A human face is visible at some point.",
 "mascotte_0_3s": "A non-human character (animal, creature, talking object, mascot) appears in the first 3 s.",
 "jour_0_3s": "The first 3 s show a daylight scene (daylight sky or sunlit place).",
 "gros_plan_0s": "At 0.0 s, one single object or car part takes at least a third of the frame (close-up).",
 "texte_titre_0s": "At 0.0 s, a headline or question is written on screen (not just word-by-word subtitles of the voice).",
 "titre_fixe": "A static headline text stays on screen across most of the video.",
 "danger_0s": "The very first frames already show the danger or the consequence (fire, crash, skid, smoke, injury, breakdown).",
 "transformation": "A visible object progressively changes state in front of us (ice melting, fog clearing, gauge filling, part wearing out).",
 "fausse_solution_jouee": "The video SHOWS someone doing the common wrong action (the mistake most people make) on screen, before or instead of the right one.",
 "question_0_3s": "In the first 3 s, the voice or the text asks the viewer a question.",
 "personnage_humain": "A person is shown with at least a face or a whole body (realistic or drawn) at some point; a hand alone does not count.",
 "orange_cle": "Orange is used as an accent on ONE key object or word, against an otherwise dark or neutral palette.",
}
STYLES = ["rendu_3d", "illustration_2d", "images_reelles", "mixte"]


def sh(*a, **k):
    return subprocess.run(a, check=True, capture_output=True, **k)


# ---------- inventaire ----------
def lire_stats():
    """{episode: {"v24": vues au 1er relevé ≥ 24 h, "vues": max des vues, "pm": partages ‰ des vues au dernier relevé}}"""
    par = {}
    for r in csv.DictReader(open(STATS)):
        if r["plateforme"] != "instagram" or not r["vues"]:
            continue
        par.setdefault(r["episode"], []).append((float(r["heures"]), int(r["vues"]), int(r["partages"] or 0), r["releve"]))
    out = {}
    for e, l in par.items():
        l.sort(key=lambda x: x[3])
        h24 = sorted([x for x in l if x[0] >= 24], key=lambda x: x[0])
        der = max(l, key=lambda x: x[3])
        out[e] = {"v24": h24[0][1] if h24 else None, "vues": max(x[1] for x in l),
                  "pm": round(1000 * der[2] / der[1], 2) if der[1] else None, "premier": min(x[3] for x in l)}
    return out


def ordre_publication(st):
    return sorted(st, key=lambda e: st[e]["premier"])


def trouver_video(e, dest):
    """Copie dans dest le fichier publié. Renvoie (chemin, source) ou (None, raison)."""
    try:
        sh("git", "-C", RACINE, "fetch", "-q", "--depth", "1", "origin", f"tmp/export-{e}")
        l = sh("git", "-C", RACINE, "ls-tree", "-r", "--name-only", "FETCH_HEAD", f"exports/{e}/").stdout.decode().split()
        l = [x for x in l if x.endswith(".mp4")]
        l.sort(key=lambda x: ("instagram" not in x.lower(), x))
        if l:
            with open(dest, "wb") as f:
                f.write(sh("git", "-C", RACINE, "show", f"FETCH_HEAD:{l[0]}").stdout)
            return dest, f"branche tmp/export-{e}:{l[0]}"
    except subprocess.CalledProcessError:
        pass
    cands = []
    p = os.path.join(RACINE, "episodes", e, "statut.json")
    if os.path.exists(p):
        v = (json.load(open(p)).get("video") or "").split(" (")[0].strip()
        if v.endswith(".mp4"):
            cands.append(v)
        elif v and os.path.isdir(v):
            cands += sorted(glob.glob(os.path.join(v, "**", "*.mp4"), recursive=True), key=lambda x: ("Instagram" not in x, x))
    cands += sorted(glob.glob(f"/mnt/project-files/videos/{e}/**/*.mp4", recursive=True),
                    key=lambda x: ("Instagram" not in x, "avec_bruit" in x, x))
    for c in cands:
        if os.path.exists(c):
            sh("cp", c, dest)
            return dest, c
    return None, "aucune vidéo retrouvée"


def duree(v):
    return float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v).stdout)


def planche(v, out):
    d = duree(v)
    ts = TEMPS_PLANCHE + [3 + (d - 3.3) * i / 5 for i in range(1, 6)]
    tmp = out + "_f"
    os.makedirs(tmp, exist_ok=True)
    for i, t in enumerate(ts):
        sh("ffmpeg", "-y", "-v", "error", "-ss", f"{min(t, d - 0.05):.2f}", "-i", v, "-frames:v", "1",
           "-vf", f"scale=270:480:force_original_aspect_ratio=decrease,pad=270:480:(ow-iw)/2:(oh-ih)/2,"
                  f"drawtext=text='{t:.1f}s':x=6:y=6:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.7",
           os.path.join(tmp, f"{i:02d}.jpg"))
    sh("ffmpeg", "-y", "-v", "error", "-i", os.path.join(tmp, "%02d.jpg"), "-vf", "tile=6x2", "-q:v", "4", out)
    sh("rm", "-rf", tmp)
    return d


def cmd_preparer(a):
    st = lire_stats()
    os.makedirs(TRAVAIL, exist_ok=True)
    cle_p = os.path.join(TRAVAIL, "cle.json")  # correspondance code anonyme -> épisode : jamais montrée aux juges
    cle = json.load(open(cle_p)) if os.path.exists(cle_p) else {}
    eps = ordre_publication(st)
    if a.seul:
        eps = [e for e in eps if e in a.seul.split(",")]
    # codes anonymes dans un ordre mélangé (graine fixe) : le rang ne trahit pas l'époque
    melange = eps[:]
    random.Random(2211).shuffle(melange)
    for e in melange:
        if e in cle.values():
            continue
        code = f"R{len(cle) + 1:02d}"
        cle[code] = e
    inv = {e: c for c, e in cle.items()}
    sources = json.load(open(os.path.join(TRAVAIL, "sources.json"))) if os.path.exists(os.path.join(TRAVAIL, "sources.json")) else {}
    for e in eps:
        c = inv[e]
        pl, mp = os.path.join(TRAVAIL, f"{c}.jpg"), os.path.join(TRAVAIL, f"{c}.mp4")
        if os.path.exists(pl) and os.path.exists(mp):
            continue
        src = os.path.join(TRAVAIL, "src.mp4")
        v, s = trouver_video(e, src)
        if not v:
            sources[e] = {"code": c, "exclu": s}
            print(e, "EXCLU :", s)
            continue
        d = planche(v, pl)
        sh("ffmpeg", "-y", "-v", "error", "-i", v, "-vf", "scale=-2:640,fps=12", "-c:v", "libx264", "-crf", "32",
           "-preset", "veryfast", "-c:a", "aac", "-ac", "1", "-b:a", "48k", "-map_metadata", "-1", mp)
        os.remove(v)
        sources[e] = {"code": c, "source": s, "duree_s": round(d, 1)}
        print(e, c, round(d, 1), "s", s)
        if a.planches:
            os.makedirs(a.planches, exist_ok=True)
            sh("cp", pl, os.path.join(a.planches, f"{c}.jpg"))
    json.dump(cle, open(cle_p, "w"), indent=1)
    json.dump(sources, open(os.path.join(TRAVAIL, "sources.json"), "w"), indent=1, ensure_ascii=False)


# ---------- codage ----------
def consigne():
    traits = "\n".join(f'- "{k}": {v}' for k, v in GRILLE.items())
    return ("You are a careful content coder. You get one short vertical video (with its sound) and a contact sheet of 12 "
            "frames from it, each labelled with its time in seconds. Code ONLY what is visible or audible. You know "
            "nothing about how the video performed, and you must not guess it. For each yes/no trait answer true or false "
            "following the definition literally.\n\nTRAITS:\n" + traits +
            f'\n\nAlso: "style": one of {STYLES}; "lieux_n": number of distinct locations (integer; a plain-background '
            'diagram counts as one location); "sujet": what the video is about, in 8 words max.\n'
            "Return ONE JSON object with all trait keys plus style, lieux_n, sujet.")


def appel(model, parts):
    body = json.dumps({"contents": [{"parts": parts}],
                       "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}).encode()
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                 data=body, headers={"Content-Type": "application/json",
                                                     "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
    r = json.load(urllib.request.urlopen(req, timeout=300))
    txt = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"] if not p.get("thought"))
    txt = re.sub(r"^```(?:json)?|```$", "", txt.strip(), flags=re.M).strip()
    return json.loads(txt[txt.find("{"):txt.rfind("}") + 1])


def cmd_coder(a):
    """Plusieurs Reels par requête (--lot, défaut 4) : le quota gratuit compte les requêtes (≈ 20/jour/modèle)."""
    modeles = a.modeles.split(",") if a.modeles else MODELES
    cle = json.load(open(os.path.join(TRAVAIL, "cle.json")))
    brut = os.path.join(TRAVAIL, f"brut_{VERSION}")
    os.makedirs(brut, exist_ok=True)
    prets = [c for c in sorted(cle) if os.path.exists(os.path.join(TRAVAIL, f"{c}.jpg"))]
    for m in modeles:
        reste = [c for c in prets if not os.path.exists(os.path.join(brut, f"{c}__{m}.json"))]
        for i in range(0, len(reste), a.lot):
            lot = reste[i:i + a.lot]
            parts = [{"text": consigne() + (
                f"\n\nYou get {len(lot)} independent videos, each announced by its code. Code each one on its own. "
                "Return ONE JSON object whose keys are the codes and whose values are the trait objects.")}]
            for c in lot:
                parts += [{"text": f"=== VIDEO {c} ==="},
                          {"inline_data": {"mime_type": "video/mp4", "data": base64.b64encode(
                              open(os.path.join(TRAVAIL, f"{c}.mp4"), "rb").read()).decode()}},
                          {"text": f"Contact sheet of {c}:"},
                          {"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(
                              open(os.path.join(TRAVAIL, f"{c}.jpg"), "rb").read()).decode()}}]
            epuise = False
            for essai in range(3):
                try:
                    j = appel(m, parts)
                    for c in lot:
                        if isinstance(j.get(c), dict):
                            json.dump(j[c], open(os.path.join(brut, f"{c}__{m}.json"), "w"), indent=1, ensure_ascii=False)
                    print(m, lot, "ok", sum(isinstance(j.get(c), dict) for c in lot), flush=True)
                    break
                except (urllib.error.HTTPError, urllib.error.URLError, ValueError, KeyError, TimeoutError) as e:
                    code = getattr(e, "code", "")
                    print(m, lot, "erreur", code, str(e)[:80], flush=True)
                    if code == 429 and "free_tier_requests" in (e.read().decode(errors="ignore") if hasattr(e, "read") else ""):
                        print(m, "quota du jour épuisé : on passe", flush=True)
                        epuise = True
                        break
                    time.sleep(30 * (essai + 1))
            if epuise:
                break


# ---------- croisement ----------
def vrai(x):
    return x is True or (isinstance(x, str) and x.strip().lower() in ("true", "yes", "oui"))


def kappa(a, b):
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return None if pe == 1 else (po - pe) / (1 - pe)


def fisher(a, b, c, d):
    """p bilatéral exact pour le tableau [[a,b],[c,d]]."""
    n, r1, c1 = a + b + c + d, a + b, a + c
    def p(x):
        return math.comb(c1, x) * math.comb(n - c1, r1 - x) / math.comb(n, r1)
    p0 = p(a)
    return min(1.0, sum(p(x) for x in range(max(0, r1 + c1 - n), min(r1, c1) + 1) if p(x) <= p0 * (1 + 1e-9)))


def wilson(k, n, z=1.96):
    if not n:
        return (0, 0)
    ph = k / n
    den = 1 + z * z / n
    centre = (ph + z * z / (2 * n)) / den
    marge = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / den
    return (max(0, centre - marge), min(1, centre + marge))


def kf(x):
    return "—" if x is None else (f"{x / 1000:.1f} k" if x >= 1000 else str(int(x)))


def cmd_croiser(a):
    cle = json.load(open(os.path.join(TRAVAIL, "cle.json")))
    sources = json.load(open(os.path.join(TRAVAIL, "sources.json")))
    brut = os.path.join(TRAVAIL, f"brut_{VERSION}")
    modeles = sorted({os.path.basename(f).split("__")[1][:-5] for f in glob.glob(os.path.join(brut, "*.json"))})
    traits = list(GRILLE)
    codes, par_juge = {}, {m: {} for m in modeles}
    for c, e in cle.items():
        js = {}
        for m in modeles:
            f = os.path.join(brut, f"{c}__{m}.json")
            if os.path.exists(f):
                js[m] = json.load(open(f))
                par_juge[m][e] = js[m]
        if (a.principal and a.principal not in js) or (not a.principal and len(js) < 2):
            continue
        ligne = {"episode": e, "code": c, "juges": len(js)}
        for t in traits:
            v = [vrai(j.get(t)) for j in js.values()]
            ligne[t] = int(vrai(js[a.principal].get(t))) if a.principal else int(sum(v) * 2 > len(v))
            ligne[t + "_unanime"] = int(len(set(v)) == 1)
        st = [j.get("style") for j in js.values()]
        ligne["style"] = max(set(st), key=st.count)
        ln = [int(j.get("lieux_n") or 0) for j in js.values()]
        ligne["lieux_n"] = int(statistics.median(ln))
        ligne["sujet"] = list(js.values())[0].get("sujet", "")
        codes[e] = ligne
    os.makedirs(SORTIE, exist_ok=True)
    st = lire_stats()
    ordre = ordre_publication(st)
    champs = ["episode", "code", "juges"] + traits + ["style", "lieux_n", "sujet"]
    with open(os.path.join(SORTIE, "codes.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=champs, extrasaction="ignore")
        w.writeheader()
        for e in ordre:
            if e in codes:
                w.writerow(codes[e])
    # accord entre juges (kappa par paire, moyenne) et part de codes unanimes
    accord = {}
    paires = [(modeles[i], modeles[j]) for i in range(len(modeles)) for j in range(i + 1, len(modeles))]
    for t in traits:
        ks = []
        for m1, m2 in paires:
            com = [e for e in par_juge[m1] if e in par_juge[m2]]
            k = kappa([vrai(par_juge[m1][e].get(t)) for e in com], [vrai(par_juge[m2][e].get(t)) for e in com])
            if k is not None:
                ks.append(k)
        accord[t] = {"kappa": round(statistics.mean(ks), 2) if ks else None,
                     "unanime": round(sum(codes[e][t + "_unanime"] for e in codes) / len(codes), 2)}
    with open(os.path.join(SORTIE, "accord.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["trait", "kappa_moyen", "part_unanime"])
        for t in traits:
            w.writerow([t, accord[t]["kappa"], accord[t]["unanime"]])

    seuil = 10000
    def tableau(eps, titre):
        haut = [e for e in eps if st[e]["vues"] > seuil]
        lignes = [f"### {titre} : {len(eps)} Reels, {len(haut)} au-dessus de 10 k (vues max)\n",
                  "| trait | κ juges | avec : n, > 10 k | sans : n, > 10 k | écart (pts) | p Fisher | médiane vues avec / sans |",
                  "|---|---|---|---|---|---|---|"]
        res = []
        for t in traits:
            av = [e for e in eps if codes[e][t]]
            sa = [e for e in eps if not codes[e][t]]
            a1, b1 = sum(st[e]["vues"] > seuil for e in av), sum(st[e]["vues"] > seuil for e in sa)
            pa = a1 / len(av) if av else 0
            pb = b1 / len(sa) if sa else 0
            p = fisher(a1, len(av) - a1, b1, len(sa) - b1) if av and sa else 1
            ma = statistics.median([st[e]["vues"] for e in av]) if av else None
            mb = statistics.median([st[e]["vues"] for e in sa]) if sa else None
            lo, hi = wilson(a1, len(av))
            res.append((t, len(av), a1, len(sa), b1, pa - pb, p))
            lignes.append(f"| {t} | {accord[t]['kappa']} | {len(av)}, {a1} ({100 * pa:.0f} %, IC {100 * lo:.0f}-{100 * hi:.0f}) "
                          f"| {len(sa)}, {b1} ({100 * pb:.0f} %) | {100 * (pa - pb):+.0f} | {p:.3f} | {kf(ma)} / {kf(mb)} |")
        return "\n".join(lignes), res
    tous = [e for e in ordre if e in codes]
    i41 = ordre.index("en_ep41_deadfob") if "en_ep41_deadfob" in ordre else 0
    recents = [e for e in ordre[i41:] if e in codes]
    t1, r1 = tableau(tous, "Tous les Reels codés")
    t2, r2 = tableau(recents, "Depuis le premier Reel > 10 k (clé morte, ép. 41) : même époque, même compte")
    exclus = [e for e, s in sources.items() if "exclu" in s] + [e for e in st if e not in sources]
    md = ["# Codage à l'aveugle des Reels publiés, croisé avec les stats\n",
          f"Grille {VERSION}. Juges : {', '.join(modeles)} " + (f"(codes de {a.principal}, les autres mesurent l'accord sur les Reels qu'ils ont codés)." if a.principal else "(vote à la majorité)."),
          f" Seuil : vues Instagram max > 10 000. "
          f"Exclus (pas de vidéo) : {', '.join(sorted(set(exclus))) or 'aucun'}.\n",
          "Lecture : avec ~{} traits testés, on attend environ un p < 0,05 par hasard. κ < 0,4 = trait mal défini ou mal vu, "
          "ne pas conclure.\n".format(len(traits)), t1, "", t2, ""]
    open(os.path.join(SORTIE, "croisement.md"), "w").write("\n".join(md))
    json.dump({"tous": r1, "recents": r2, "accord": accord}, open(os.path.join(TRAVAIL, "resultats.json"), "w"), indent=1)
    print("\n".join(md))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("preparer"); x.add_argument("--seul"); x.add_argument("--planches")
    x = s.add_parser("coder"); x.add_argument("--modeles"); x.add_argument("--lot", type=int, default=4)
    x = s.add_parser("croiser")
    x.add_argument("--principal", help="un juge complet fait foi ; les autres ne servent qu'à mesurer l'accord (κ)")
    a = p.parse_args()
    a.principal = getattr(a, "principal", None)
    {"preparer": cmd_preparer, "coder": cmd_coder, "croiser": cmd_croiser}[a.cmd](a)


if __name__ == "__main__":
    main()
