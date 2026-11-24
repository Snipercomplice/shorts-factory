#!/usr/bin/env python3
"""Bibliothèque d'éléments au niveau final (h 24/11 « pixel perfect tout le temps », plan validé par h) : chaque élément
(main, volant, habitacle, combiné, voiture, airbag…) est dessiné UNE fois dans elements/<id>.js, montré à h à côté de
2 gagnants, puis FIGÉ (empreinte du fichier) et réutilisé par tous les films. Un film ne prend comme héros (ce qui est
montré en gros plan et porte le sujet) qu'un élément validé : c'est le filtre sujet, branché sur tools/export.sh.

Usage :
  python3 tools/elements.py liste                         # statut de chaque élément
  python3 tools/elements.py planche <id> [<id> …]         # rend la vitrine (elements/vitrine.html) à 3 instants et la colle à
                                                          # côté des 2 images de gagnants qui montrent le même genre d'objet
                                                          # (registre : references, role, sous_titre) → /mnt/project-files/elements/<id>.jpg
  python3 tools/elements.py figer <id> --citation "h 24/11 16:40 « oui »"     # validé par h : statut valide + empreinte
  python3 tools/elements.py refuser <id> --citation "h … « non, la manche »"  # refusé : à redessiner
  python3 tools/elements.py verifier essais/<film>        # 0 = héros tous validés et inchangés ; 1 sinon (appelé par export.sh)
  python3 tools/elements.py pitch <PITCH.md>              # même filtre au pitch, avant toute production
Le film (CONTROLE.md) ou le pitch déclare ses héros sur une ligne « Héros : volant, main » (ids de elements/registre.json),
ou « Héros : aucun (<raison>) » quand le sujet n'a pas de héros dessiné (texte, schéma, carte). Un fichier d'élément modifié
après validation repasse « à revalider » : son empreinte ne correspond plus et verifier refuse le film.
"""
import argparse, datetime, hashlib, json, os, re, subprocess, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(RACINE, "elements", "registre.json")
SORTIE = "/mnt/project-files/elements"
VIDEOS = "/mnt/project-files/videos"
GAGNANTS = [("garage 103 k", f"{VIDEOS}/garage/Garage_Instagram.mp4", 1.0),
            ("volant v2 79 k", f"{VIDEOS}/volant_v2/VolantV2_Instagram.mp4", 6.0),
            ("pince 155 k", f"{VIDEOS}/demarrage/Demarrage_voix_v1.mp4", 1.0)]


def lire():
    return json.load(open(REG))


def ecrire(r):
    json.dump(r, open(REG, "w"), ensure_ascii=False, indent=1)
    open(REG, "a").write("\n")


def empreinte(fichier):
    return hashlib.sha256(open(os.path.join(RACINE, fichier), "rb").read()).hexdigest()[:16]


def etat(e):
    if e["statut"] == "valide" and e.get("empreinte") != empreinte(e["fichier"]):
        return "à revalider (fichier modifié après validation)"
    return {"valide": "validé par h", "a_valider": "à valider par h", "refuse": "refusé par h"}.get(e["statut"], e["statut"])


def heros_de(texte):
    m = re.search(r"^\W*h[ée]ros\s*:\s*(.+)$", texte, re.I | re.M)
    if not m:
        return None
    v = m.group(1).strip().strip("|").strip()
    if re.match(r"aucun\b", v, re.I):
        return [] if len(v) > 12 else None    # « aucun » exige une raison
    return [x.strip().strip("`").lower() for x in re.split(r"[,;]", v.split("|")[0]) if x.strip()]


def filtre(texte, source):
    r = {e["id"]: e for e in lire()["elements"]}
    h = heros_de(texte)
    if h is None:
        print(f"FILTRE SUJET : {source} ne déclare pas ses héros. Ajouter une ligne « Héros : volant, main » (ids de "
              f"elements/registre.json) ou « Héros : aucun (raison) ».")
        return 1
    bad = []
    for x in h:
        if x not in r:
            bad.append(f"{x} : absent de la bibliothèque. Le dessiner dans elements/{x}.js, le montrer à h "
                       f"(tools/elements.py planche {x}), le figer, puis produire. Sinon changer de sujet ou de héros.")
        elif etat(r[x]) != "validé par h":
            bad.append(f"{x} : {etat(r[x])}")
    for b in bad:
        print("  REFUSÉ", b)
    print("FILTRE SUJET : " + ("héros validés : " + (", ".join(h) or "aucun héros dessiné") if not bad else "BLOQUÉ"))
    return 1 if bad else 0


def planche(ids):
    from PIL import Image, ImageDraw
    os.makedirs(SORTIE, exist_ok=True)
    reg = {e["id"]: e for e in lire()["elements"]}
    build = os.path.join(RACINE, "build", "elements")
    for i in ids:
        e = reg[i]; inst = e.get("instants", [0.5, 1.5, 2.9]); d = os.path.join(build, i)
        sets = ["--set", f"ID={i}"] + (["--set", "ROLE=1"] if e.get("role") else []) + \
               (["--set", f"ST={e['sous_titre']}"] if e.get("sous_titre") else [])
        subprocess.run(["node", os.path.join(RACINE, "tools/rendu_html.mjs"), os.path.join(RACINE, "elements/vitrine.html"),
                        os.path.join(build, "x.mp4"), *sets, "--frames", ",".join(map(str, inst)), "--out", d], check=True)
        ims = [Image.open(os.path.join(d, f"t{t:.2f}".replace(".", "_") + ".png")) for t in inst]
        gag = []
        # calage du 24/11 : on compare l'élément à l'image du gagnant qui montre le MÊME genre d'objet dans le même rôle
        # (registre : references), sous-titre posé pareil ; à défaut, garage et volant v2.
        refs = [(n, os.path.join(VIDEOS, m), t) for n, m, t in e.get("references", [])] or GAGNANTS[:2]
        for nom, mp4, t in refs[:2]:
            out = os.path.join(build, f"_g_{os.path.basename(mp4)}_{t}.png")
            if not os.path.exists(out):
                subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-ss", str(t), "-i", mp4, "-frames:v", "1", out], check=True)
            gag.append((Image.open(out), nom))
        w, hh = 330, int(330 * 16 / 9)
        P = Image.new("RGB", (w * 5, hh + 46), "#0E1621"); dr = ImageDraw.Draw(P)
        for k, (im, nom) in enumerate(gag + [(m, f"{i} {t} s") for m, t in zip(ims, inst)]):
            P.paste(im.convert("RGB").resize((w, hh)), (k * w, 46)); dr.text((k * w + 10, 16), nom, fill="#FF6B1A" if k >= 2 else "#F4F1EA")
        p = os.path.join(SORTIE, f"{i}.jpg"); P.save(p, quality=88); print(p)
        e["planche"] = p
    r = lire(); r["elements"] = [reg.get(e["id"], e) for e in r["elements"]]; ecrire(r)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("action", choices=["liste", "planche", "figer", "refuser", "verifier", "pitch"])
    ap.add_argument("cible", nargs="*"); ap.add_argument("--citation", default="")
    a = ap.parse_args()
    if a.action == "liste":
        for e in lire()["elements"]:
            print(f"  {e['id']:<16} {etat(e):<46} {e['titre']}")
        return 0
    if a.action == "planche":
        planche(a.cible); return 0
    if a.action in ("figer", "refuser"):
        if not a.citation:
            print("--citation obligatoire : la phrase de h qui valide ou refuse (lecons A1 : seul h décide)"); return 2
        r = lire()
        for e in r["elements"]:
            if e["id"] in a.cible:
                e["statut"] = "valide" if a.action == "figer" else "refuse"
                e["decision_h"] = a.citation; e["date"] = datetime.date.today().isoformat()
                e["empreinte"] = empreinte(e["fichier"]) if a.action == "figer" else None
                print(f"  {e['id']} : {etat(e)}")
        ecrire(r); return 0
    if a.action == "verifier":
        film = a.cible[0]; ctl = os.path.join(film, "CONTROLE.md")
        return filtre(open(ctl).read() if os.path.exists(ctl) else "", ctl)
    if a.action == "pitch":
        return filtre(open(a.cible[0]).read(), a.cible[0])


if __name__ == "__main__":
    sys.exit(main())
