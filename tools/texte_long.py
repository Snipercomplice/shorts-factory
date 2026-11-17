#!/usr/bin/env python3
"""Texte lisible d'une vidéo longue → `script.json` (chaîne FR, checkpoint 2.13 : deux colonnes voix / image).
  python3 tools/texte_long.py episodes_fr/<id>              # lit texte.txt, écrit script.json (garde les métadonnées)
  python3 tools/texte_long.py episodes_fr/<id> --lire       # texte dit seul, chapitre par chapitre (relecture de h)

Pourquoi : écrire et relire 2 400 mots dans un JSON est pénible et source d'erreurs ; `texte.txt` se lit comme un
script, une phrase par ligne. Format de `texte.txt` :
  # commentaire
  = c1 | Titre-question du chapitre ? | image du mécanisme | décor
  - recit                      (profil du paragraphe : recit, explication, revelation)
  Segment de voix | segment suivant :: image 1 ; image 2 {etiquette} {etiquette}
Une phrase par ligne ; `|` coupe l'image ; après `::`, une image par segment (`=` garde l'image d'avant).
Étiquettes : {consequence} {promesse} (ouverture), {boucle} {rappel} {fermee} (grande boucle), {relance},
{revelation} (la mini-révélation du chapitre), {cle} (phrase à retenir), {conseil} / {pas_conseil} (force 2.14),
{accueil} (« bonjour à tous », juste après la promesse) et {outro} (appel à s'abonner, après la ligne clé) : décision
de h du 2/11/2026, ces phrases échappent aux interdits d'ouverture et de fin (2.1, 2.7), à l'adresse (2.6) et à 2.14.
Les champs hors texte de `script.json` (originalite, nombres_libres, autorites, duree_cible, musique par chapitre…)
sont conservés : seuls les chapitres, l'ouverture, la boucle, les relances et la ligne clé sont réécrits."""
import json
import os
import re
import sys

ETIQ_RE = re.compile(r"\{(\w+)\}")


def lire_texte(path):
    chapitres, tags = [], {}
    for n, raw in enumerate(open(path, encoding="utf-8"), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("="):
            parts = [p.strip() for p in line[1:].split("|")]
            if len(parts) != 4:
                raise SystemExit(f"{path}:{n} : chapitre = « = id | titre | image_mecanisme | decor »")
            chapitres.append({"id": parts[0], "titre": parts[1], "image_mecanisme": parts[2], "decor": parts[3],
                              "paragraphes": []})
            continue
        if not chapitres:
            raise SystemExit(f"{path}:{n} : phrase avant le premier chapitre")
        ch = chapitres[-1]
        if line.startswith("-"):
            ch["paragraphes"].append({"id": f"{ch['id']}p{len(ch['paragraphes']) + 1}", "profil": line[1:].strip(),
                                      "phrases": []})
            continue
        if not ch["paragraphes"]:
            raise SystemExit(f"{path}:{n} : phrase avant le premier paragraphe (« - profil »)")
        par = ch["paragraphes"][-1]
        etiq = ETIQ_RE.findall(line)
        line = ETIQ_RE.sub("", line).strip()
        if "::" not in line:
            raise SystemExit(f"{path}:{n} : il manque « :: images »")
        voix, imgs = [x.strip() for x in line.split("::", 1)]
        images = [i.strip() for i in imgs.split(";")]
        nseg = len(voix.split("|"))
        if len(images) != nseg:
            raise SystemExit(f"{path}:{n} : {nseg} segments de voix pour {len(images)} images")
        key = f"{par['id']}s{len(par['phrases']) + 1}"
        ph = {"key": key, "text": voix, "images": images}
        if "conseil" in etiq:
            ph["conseil"] = True
        if "pas_conseil" in etiq:
            ph["conseil"] = False
        for r in ("accueil", "outro"):
            if r in etiq:
                ph["rituel"] = r
                ph["conseil"] = False
        par["phrases"].append(ph)
        for e in etiq:
            tags.setdefault(e, []).append(key)
    return chapitres, tags


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    ep = sys.argv[1]
    chapitres, tags = lire_texte(os.path.join(ep, "texte.txt"))
    if "--lire" in sys.argv:
        for c in chapitres:
            print(f"\n## {c['titre']}\n")
            for p in c["paragraphes"]:
                print(" ".join(re.sub(r"\s+", " ", ph["text"].replace("|", " ")).strip() for ph in p["phrases"]) + "\n")
        return
    sp = os.path.join(ep, "script.json")
    s = json.load(open(sp, encoding="utf-8")) if os.path.exists(sp) else {"id": os.path.basename(ep.rstrip("/")),
                                                                         "lang": "fr", "format": "long"}
    anciens = {c["id"]: c for c in s.get("chapitres", [])}
    un = lambda t: (tags.get(t) or [None])[0]
    for c in chapitres:
        old = anciens.get(c["id"], {})
        c["revelation"] = next((k for k in tags.get("revelation", []) if k.startswith(c["id"] + "p")), None)
        c["musique"] = old.get("musique", "music_mk168_staring_at_the_night_sky")
    s["ouverture"] = {"consequence": un("consequence"), "promesse": un("promesse")}
    s["boucle"] = {**s.get("boucle", {}), "ouverte": un("boucle"), "rappel": un("rappel"), "fermee": un("fermee")}
    s["relances"] = tags.get("relance", [])
    s["ligne_cle"] = un("cle")
    s["chapitres"] = chapitres
    s.setdefault("debit_cible", 3.0)  # h, 17/11 : débit « B » (3,0 mots/s) pour tous les nouveaux épisodes
    json.dump(s, open(sp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    n = sum(len(p["phrases"]) for c in chapitres for p in c["paragraphes"])
    print(f"{sp} : {len(chapitres)} chapitres, {n} phrases")


if __name__ == "__main__":
    main()
