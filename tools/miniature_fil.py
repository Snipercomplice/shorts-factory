#!/usr/bin/env python3
"""Miniatures et titres d'une vidéo longue FR : contrôles + fil d'accueil YouTube simulé (h, 17/11 : « on est à des
années-lumière de miniatures qui fonctionnent, le titre aussi »).

Usage :
  python3 tools/miniature_fil.py episodes_fr/<id>            # contrôles, puis /mnt/project-files/videos/<id>/fil_miniatures.png
  python3 tools/miniature_fil.py episodes_fr/<id> --sortie x.png

Entrées : `episodes_fr/<id>/miniatures/` (1 à 3 fichiers, triés : la 1re est la retenue) et `publication.json`
(`titres`, dans le même ordre que les miniatures). Références : `docs/chaine_fr/references_miniatures.json`
(miniatures du créneau à plus de 100 k vues), téléchargées une fois depuis i.ytimg.com dans
/mnt/project-files/references/miniatures/ (ou build/references_miniatures/).

Contrôles (ALERTE = ne pas montrer à h) :
  - 1280 × 720, < 2 Mo ;
  - richesse d'image : au moins 1 000 couleurs distinctes (320 × 180, 5 bits par canal). Les références du créneau en ont
    1 600 à 4 800 ; nos premières miniatures en aplats SVG en avaient 250 à 350 (refusées par h le 17/11) ;
  - titre de 20 à 60 caractères, un titre par miniature, aucun titre-gabarit (« Titre 1 de … »).
ATTENTION (recherche du 19/11, 684 vidéos longues de 8 chaînes du créneau, docs/chaine_fr/percer_longue_fr_2026-11-19.md §2) :
  - titre qui commence par « Pourquoi » ou « Comment » : 0,86 × la médiane de sa chaîne, 6 % de coups ≥ 3x (n = 47),
    contre 1,7 × et 35-37 % pour « Chaque / Tous les … (expliqué en N minutes) » (n = 62) ;
  - titre sans majuscule à chaque mot important (les titres qui percent dans le créneau l'ont presque tous).
Le fil met chaque miniature avec son titre au milieu de 9 références, à la taille réelle de l'accueil (360 × 202) :
c'est ce fil qu'on regarde (et que h regarde) avant de retenir une miniature, jamais la miniature seule en grand.
"""
import json
import os
import re
import sys
import urllib.request

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FM = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
MIN_COULEURS = 1000


def couleurs(path):
    im = Image.open(path).convert("RGB").resize((320, 180))
    return len({(r >> 3, g >> 3, b >> 3) for r, g, b in im.get_flattened_data()} if hasattr(im, "get_flattened_data")
               else {(r >> 3, g >> 3, b >> 3) for r, g, b in im.getdata()})


def cache_refs():
    d = "/mnt/project-files/references/miniatures" if os.path.isdir("/mnt/project-files") else os.path.join(ROOT, "build", "references_miniatures")
    os.makedirs(d, exist_ok=True)
    refs = json.load(open(os.path.join(ROOT, "docs", "chaine_fr", "references_miniatures.json"), encoding="utf-8"))["references"]
    for r in refs:
        p = os.path.join(d, r["id"] + ".jpg")
        if not os.path.exists(p):
            for q in ("hq720", "mqdefault"):
                try:
                    urllib.request.urlretrieve(f"https://i.ytimg.com/vi/{r['id']}/{q}.jpg", p)
                    break
                except Exception:
                    continue
        r["fichier"] = p
    return [r for r in refs if os.path.exists(r["fichier"])]


def fil(nos, refs, sortie):
    TW, TH, GAP, cols = 360, 202, 24, 4
    items, ri = [], iter(refs)
    # nos miniatures en colonne 2, 3, 4 des rangées 1, 2, 3 (jamais toutes au même endroit)
    places = {1: 0, 6: 1, 10: 2}
    for i in range(12):
        if i in places and places[i] < len(nos):
            items.append(nos[places[i]])
        else:
            r = next(ri, None)
            if r:
                items.append((r["fichier"], r["titre"], f"{r['chaine']} · {r['vues']} vues", False))
    rows = (len(items) + cols - 1) // cols
    im = Image.new("RGB", (cols * (TW + GAP) + GAP, rows * (TH + 92) + GAP), (15, 15, 15))
    d = ImageDraw.Draw(im)
    fb, fm = ImageFont.truetype(FB, 17), ImageFont.truetype(FM, 14)

    def wrap(s):
        out, line = [], ""
        for w in s.split():
            if d.textlength((line + " " + w).strip(), font=fb) <= TW:
                line = (line + " " + w).strip()
            else:
                out.append(line)
                line = w
        return (out + [line])[:2]
    for i, (f, titre, sous, notre) in enumerate(items):
        x, y = GAP + (i % cols) * (TW + GAP), GAP + (i // cols) * (TH + 92)
        th = Image.open(f).convert("RGB").resize((TW, TH), Image.LANCZOS)
        m = Image.new("L", (TW, TH), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, TW - 1, TH - 1), 12, fill=255)
        im.paste(th, (x, y), m)
        d.rounded_rectangle((x + TW - 52, y + TH - 28, x + TW - 6, y + TH - 6), 4, fill=(0, 0, 0))
        d.text((x + TW - 29, y + TH - 17), "15:00", font=fm, fill="white", anchor="mm")
        for k, line in enumerate(wrap(titre)):
            d.text((x, y + TH + 10 + k * 22), line, font=fb, fill=(241, 241, 241))
        d.text((x, y + TH + 58), sous, font=fm, fill=(170, 170, 170))
    im.save(sortie)


def main(argv):
    ep = next(a for a in argv if not a.startswith("--"))
    sortie = argv[argv.index("--sortie") + 1] if "--sortie" in argv else None
    eid = os.path.basename(os.path.abspath(ep))
    mdir = os.path.join(ep, "miniatures")
    mins = sorted(f for f in os.listdir(mdir) if f.lower().endswith((".png", ".jpg", ".jpeg"))) if os.path.isdir(mdir) else []
    pub = json.load(open(os.path.join(ep, "publication.json"), encoding="utf-8"))
    titres = pub.get("titres", [])
    alertes = 0

    def alerte(msg):
        nonlocal alertes
        alertes += 1
        print(f"  ALERTE    {msg}")
    if not mins:
        alerte("aucune miniature dans miniatures/")
    if len(titres) < len(mins):
        alerte(f"{len(mins)} miniatures pour {len(titres)} titres : un titre par miniature, dans le même ordre")
    nos = []
    for i, f in enumerate(mins):
        p = os.path.join(mdir, f)
        avant = alertes
        im = Image.open(p)
        c = couleurs(p)
        if im.size != (1280, 720):
            alerte(f"{f} : {im.size[0]} × {im.size[1]} (1280 × 720 attendu)")
        if os.path.getsize(p) > 2e6:
            alerte(f"{f} : {os.path.getsize(p) / 1e6:.1f} Mo (> 2 Mo)")
        if c < MIN_COULEURS:
            alerte(f"{f} : {c} couleurs (< {MIN_COULEURS}) : image en aplats, au niveau pictogramme (refusé par h le 17/11)")
        t = titres[i] if i < len(titres) else "(sans titre)"
        if not 20 <= len(t) <= 60 or t.startswith("Titre "):
            alerte(f"titre {i + 1} « {t} » : {len(t)} caractères (20-60, pas de gabarit)")
        if re.match(r"(?i)\s*(pourquoi|comment)\b", t):
            print(f"  ATTENTION titre {i + 1} « {t} » commence par « {t.split()[0]} » : 0,86 × la médiane, 6 % de coups (préférer « Chaque… », « Tous les… », « Ton/Ta… »)")
        mots_t = [w for w in re.findall(r"[A-Za-zÀ-ÿ'’]+", t) if len(w) > 3]
        if mots_t and sum(w[0].isupper() for w in mots_t) / len(mots_t) < 0.6:
            print(f"  ATTENTION titre {i + 1} « {t} » : majuscule à chaque mot important (« Chaque Appareil de Ta Maison… »)")
        if alertes == avant:
            print(f"  ok        {f} : {c} couleurs · « {t} » ({len(t)} car.)")
        nos.append((p, t, "Ta chaîne · nouvelle vidéo", True))
    refs = cache_refs()
    if not sortie:
        d = f"/mnt/project-files/videos/{eid}" if os.path.isdir("/mnt/project-files/videos") else os.path.join(ROOT, "build", eid)
        os.makedirs(d, exist_ok=True)
        sortie = os.path.join(d, "fil_miniatures.png")
    if nos:
        fil(nos, refs, sortie)
        print(f"fil d'accueil simulé : {sortie} ({len(nos)} des nôtres parmi {len(refs)} références)")
    print(f"{alertes} ALERTE")
    return 1 if alertes else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
