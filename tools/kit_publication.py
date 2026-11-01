#!/usr/bin/env python3
"""Kit de mise en ligne d'une vidéo longue (chaîne FR) que h envoie lui-même sur YouTube (checkpoints 6.4, 8.1, 8.4, 9.1).
Claude ne publie jamais et ne crée aucun compte : ce kit rassemble ce qu'il faut à h, contrôlé.
  python3 tools/kit_publication.py episodes_fr/<id>            # contrôle + kit ; code 1 s'il y a une ALERTE
  python3 tools/kit_publication.py episodes_fr/<id> --lint     # contrôle seul

Entrées dans l'épisode : `publication.json` (gabarit : episodes_fr/_gabarit/publication.json), `chapitres.txt`,
`sources.md`, `sous_titres.srt`, `miniatures/` (3 fichiers 1280 × 720, < 2 Mo), la vidéo exports/<id>/<id>_16x9.mp4.
Sortie : /mnt/project-files/videos/<id>/kit/ (hors dépôt) avec video.mp4, sous_titres.srt, miniatures/, description.txt
(titre retenu, les 3 titres proposés, description, tags), sources.md, musiques.md.
Contrôles :
  8.1 3 titres proposés, chacun de 30 à 60 caractères, sans MAJUSCULES criardes (mot de 4 lettres ou plus tout en capitales) ;
  8.4 description : les 2 premières lignes = l'enjeu puis la promesse ; chapitres horodatés (00:00 d'abord, ≥ 3) ;
      les sources (une ligne par source de sources.md, avec lien) ; la mention « Voix de synthèse (Gemini), images
      dessinées par nous » ; « Bon à savoir » (la limite connue du sujet) ; une question oui/non ; aucun crédit musique ;
  6.4 une musique par chapitre dans `musiques[]` : titre, fichier, URL de la page, licence relue (« Free License »,
      jamais « Restricted »), date de vérification ;
  9.1 6 éléments présents : vidéo, SRT, 3 miniatures, description, sources, musiques."""
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import long_lib as L
from decoupage_lib import ROOT

MENTION = "Voix de synthèse (Gemini), images dessinées par nous."


def description(pub, chapitres, sources):
    lines = [pub["enjeu"].strip(), pub["promesse"].strip(), ""]
    lines += ["Chapitres :", *chapitres, ""]
    lines += [f"Bon à savoir : {pub['bon_a_savoir'].strip()}", ""]
    lines += [pub["question"].strip(), ""]
    lines += ["Sources :", *[f"- {r['source']} : {r['lien']} (consulté le {r['consulté']})" for r in sources], ""]
    lines += [MENTION]
    return "\n".join(lines) + "\n"


def main(argv):
    ep_dir = next(a for a in argv if not a.startswith("--"))
    only_lint = "--lint" in argv
    s = L.load(ep_dir)
    alerts = []

    def say(num, msg):
        alerts.append(msg)
        print(f"  ALERTE    {num:<4} {msg}")

    pp = os.path.join(ep_dir, "publication.json")
    if not os.path.exists(pp):
        say("9.1", "publication.json absent (gabarit : episodes_fr/_gabarit/publication.json)")
        print(f"{len(alerts)} ALERTE")
        return 1
    pub = json.load(open(pp, encoding="utf-8"))
    # ---- 8.1 titres
    titres = pub.get("titres", [])
    if len(titres) < 3:
        say("8.1", f"{len(titres)} titre(s) proposé(s) (3 pour le choix de h)")
    for t in titres:
        if not 30 <= len(t) <= 60:
            say("8.1", f"titre de {len(t)} caractères (30 à 60) : « {t} »")
        if re.search(r"\b[A-ZÀ-Ý]{4,}\b", t):
            say("8.1", f"majuscules criardes : « {t} »")
    if pub.get("titre_retenu") and pub["titre_retenu"] not in titres:
        say("8.1", "titre_retenu absent de la liste des titres proposés")
    # ---- 8.4 description
    for k in ("enjeu", "promesse", "bon_a_savoir", "question"):
        if not str(pub.get(k, "")).strip():
            say("8.4", f"« {k} » vide")
    if pub.get("question") and not pub["question"].strip().endswith("?"):
        say("8.4", "la question oui/non doit finir par « ? »")
    ctp = os.path.join(ep_dir, "chapitres.txt")
    chapitres = [l for l in open(ctp, encoding="utf-8").read().splitlines() if l.strip()] if os.path.exists(ctp) else []
    if len(chapitres) < 3 or not chapitres[0].startswith("00:00"):
        say("8.4", "chapitres.txt : au moins 3 chapitres, le premier à 00:00 (chapitres_long.py preparer)")
    import lint_sources
    sp = os.path.join(ep_dir, "sources.md")
    rows = lint_sources.parse_sources(sp) if os.path.exists(sp) else []
    if not rows:
        say("8.4", "sources.md vide ou absent : aucune source à lister en description")
    seen, sources = set(), []
    for r in rows:
        if r.get("lien") and r["lien"] not in seen:
            seen.add(r["lien"])
            sources.append(r)
    if re.search(r"\bcr[ée]dit|\bmusique ?:", " ".join(str(pub.get(k, "")) for k in ("enjeu", "promesse", "bon_a_savoir", "question")), re.I):
        say("8.4", "un crédit apparaît dans la description : aucun crédit (règle de h)")
    # ---- 6.4 musiques
    mus = pub.get("musiques", [])
    want = {c.get("musique") for c in s["chapitres"] if c.get("musique")}
    got = {m.get("fichier") for m in mus}
    for w in sorted(want - got):
        say("6.4", f"musique « {w} » utilisée sans fiche de licence dans musiques[]")
    for m in mus:
        if not str(m.get("url", "")).startswith("https://"):
            say("6.4", f"{m.get('fichier')} : URL de la page de la musique absente")
        lic = str(m.get("licence", ""))
        if "restricted" in lic.lower() or not re.search(r"free license|cc0", lic, re.I):
            say("6.4", f"{m.get('fichier')} : licence « {lic} » (Mixkit Free License ou CC0 seulement ; jamais Restricted)")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(m.get("verifie_le", ""))):
            say("6.4", f"{m.get('fichier')} : date de vérification de la licence absente (AAAA-MM-JJ)")
    # ---- 9.1 fichiers
    video = os.path.join(ROOT, "exports", s["id"], f"{s['id']}_16x9.mp4")
    srt = os.path.join(ep_dir, "sous_titres.srt")
    mins = sorted(f for f in os.listdir(os.path.join(ep_dir, "miniatures")) if f.lower().endswith((".png", ".jpg", ".jpeg"))) if os.path.isdir(os.path.join(ep_dir, "miniatures")) else []
    if not os.path.exists(video):
        say("9.1", f"vidéo absente : {video}")
    if not os.path.exists(srt):
        say("9.1", "sous_titres.srt absent (srt_long.py)")
    if len(mins) < 3:
        say("9.1", f"{len(mins)} miniature(s) dans miniatures/ (3 pour le test A/B)")
    from PIL import Image
    for f in mins:
        p = os.path.join(ep_dir, "miniatures", f)
        if Image.open(p).size not in ((1280, 720), (3840, 2160)) or os.path.getsize(p) >= 2_000_000:
            say("8.2", f"miniature {f} : {Image.open(p).size}, {os.path.getsize(p) / 1e6:.1f} Mo (1280 × 720, < 2 Mo)")
    desc = description(pub, chapitres, sources) if pub.get("enjeu") else ""
    n = len(alerts)
    if only_lint or n:
        print(f"{n} ALERTE" + (" : kit prêt à être fait" if not n else ""))
        return 1 if n else 0
    base = f"/mnt/project-files/videos/{s['id']}" if os.path.isdir("/mnt/project-files") and not s["id"].startswith("_") else os.path.join(ROOT, "build", f"{s['id']}_long")
    kit = os.path.join(base, "kit")
    shutil.rmtree(kit, ignore_errors=True)
    os.makedirs(os.path.join(kit, "miniatures"))
    shutil.copy(video, os.path.join(kit, "video.mp4"))
    shutil.copy(srt, os.path.join(kit, "sous_titres.srt"))
    for f in mins:
        shutil.copy(os.path.join(ep_dir, "miniatures", f), os.path.join(kit, "miniatures", f))
    shutil.copy(sp, os.path.join(kit, "sources.md"))
    titre = pub.get("titre_retenu") or titres[0]
    open(os.path.join(kit, "description.txt"), "w", encoding="utf-8").write(
        f"TITRE RETENU\n{titre}\n\nAUTRES TITRES (test A/B ou secours)\n" + "\n".join(t for t in titres if t != titre)
        + f"\n\nDESCRIPTION (à coller telle quelle)\n{desc}\nTAGS\n{', '.join(pub.get('tags', []))}\n")
    open(os.path.join(kit, "musiques.md"), "w", encoding="utf-8").write(
        "# Musiques (aucun crédit requis ni mis en description)\n\n| Fichier | Titre | Page | Licence | Vérifiée le |\n|---|---|---|---|---|\n"
        + "\n".join(f"| {m['fichier']} | {m.get('titre', '')} | {m['url']} | {m['licence']} | {m['verifie_le']} |" for m in mus) + "\n")
    print(f"kit prêt : {kit} (vidéo, SRT, {len(mins)} miniatures, description, sources, musiques)")
    print("À faire par h dans YouTube Studio : envoi en NON RÉPERTORIÉ, vérifications droits d'auteur, chapitres, SRT, "
          "miniature sur mobile, test A/B des 3 miniatures, champ « IA » (§8.5), puis public ; épingler la question.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
