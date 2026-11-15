#!/usr/bin/env python3
"""Bibliothèque commune des outils « vidéo longue » (chaîne FR, 16:9, 15-20 min). Pas d'usage en ligne de commande
sauf l'aperçu : python3 tools/long_lib.py episodes_fr/<id>   (chapitres, paragraphes, mots, minutage estimé)
et le script à plat pour le calage : python3 tools/long_lib.py episodes_fr/<id> --plat build/<id>_long/script_plat.json
  puis WHISPER_MODEL=small python3 tools/align_voice.py build/<id>_long/script_plat.json episodes_fr/<id>/voix.mp3 episodes_fr/<id>

Format du texte long (`episodes_fr/<id>/script.json`, gabarit : `episodes_fr/_gabarit/script.json`) :
  {
    "id": "fr_long_01_co", "lang": "fr", "format": "long", "adresse": "tu",
    "ouverture": {"consequence": "<clé de phrase>", "promesse": "<clé>"},
    "boucle": {"question": "…", "ouverte": "<clé>", "rappel": "<clé>", "fermee": "<clé>"},
    "relances": ["<clé>", …],                 # moments forts / rehooks (2.5)
    "ligne_cle": "<clé>",                     # la phrase « à retenir » (fin)
    "originalite": ["…", "…", "…"],           # ≥ 3 éléments qu'aucun générateur ne sortirait (2.9)
    "nombres_libres": {"deux": "deux gestes : pas une statistique"},   # nombres non sourcés, justifiés
    "autorites": ["l'ARS", "Santé publique France", …],                # en plus de la liste par défaut (2.14)
    "chapitres": [
      {"id": "c1", "titre": "Pourquoi tu ne le sens pas ?", "image_mecanisme": "…", "decor": "cuisine, nuit d'hiver",
       "revelation": "<clé>", "musique": "music_mk168_staring_at_the_night_sky",
       "paragraphes": [
         {"id": "c1p1", "profil": "recit|explication|revelation",
          "phrases": [{"key": "c1p1s1", "text": "Un soir de janvier | la famille s'endort", "images": ["…", "…"],
                       "conseil": false}]}]}]
  }
`|` dans une phrase = coupe d'image (deux colonnes voix / image, checkpoint 2.13) : autant de segments que d'`images`.
La voix et le SRT ne voient jamais les `|`.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEBIT = 2.6            # mots/s d'Algieba « posé » (mesuré : 2,57, guide §4)
PAUSE_PHRASE = 0.4     # silences du montage de la voix (checkpoint 3.6)
PAUSE_PARAGRAPHE = 1.0
PAUSE_CHAPITRE = 1.8


def clean(text):
    """Texte dit (sans les coupes d'image `|` ni les espaces doubles)."""
    return re.sub(r"\s+", " ", text.replace("|", " ")).strip()


def words(text):
    return [w for w in clean(text).split() if re.search(r"\w", w)]


def load(ep_dir):
    p = os.path.join(ep_dir, "script.json")
    s = json.load(open(p, encoding="utf-8"))
    if "chapitres" not in s:
        raise SystemExit(f"{p} : pas de « chapitres » (texte de Short ? utiliser check_script.py sans --long)")
    return s


def phrases(script):
    """Liste à plat : dicts {key, text, dit, chapitre, ci, paragraphe, pi, profil, images, segments, conseil, …}."""
    out = []
    for ci, c in enumerate(script["chapitres"]):
        for pi, p in enumerate(c.get("paragraphes", [])):
            for si, ph in enumerate(p.get("phrases", [])):
                segs = [x.strip() for x in ph["text"].split("|")]
                out.append({**ph, "dit": clean(ph["text"]), "segments": segs, "chapitre": c["id"], "ci": ci,
                            "paragraphe": p["id"], "pi": pi, "si": si, "profil": p.get("profil", "explication"),
                            "premiere_du_chapitre": pi == 0 and si == 0,
                            "derniere_du_chapitre": pi == len(c["paragraphes"]) - 1 and si == len(p["phrases"]) - 1})
    return out


def lines(script):
    """Format « lines » des outils existants (align_voice.py, build.mjs) : [{key, text}] avec le texte dit."""
    return [{"key": p["key"], "text": p["dit"]} for p in phrases(script)]


def estimate(script, debit=None):
    """Minutage estimé (sans voix) : {key: (début, fin)}, avec les pauses du montage de la voix.
    Débit : `debit_cible` du script s'il existe (ép. 2 : 3,0 mots/s, référence « Cheat codes » du 15/11), sinon DEBIT."""
    debit = debit or script.get("debit_cible", DEBIT)
    t, out, prev = 0.0, {}, None
    for p in phrases(script):
        if prev is not None:
            t += PAUSE_CHAPITRE if p["ci"] != prev["ci"] else PAUSE_PARAGRAPHE if p["pi"] != prev["pi"] else PAUSE_PHRASE
        d = len(words(p["dit"])) / debit
        out[p["key"]] = (round(t, 2), round(t + d, 2))
        t += d
        prev = p
    return out


def timing(ep_dir, script):
    """Minutage réel (timeline.json après la voix) s'il existe et couvre toutes les phrases, sinon estimé."""
    p = os.path.join(ep_dir, "timeline.json")
    if os.path.exists(p):
        tl = json.load(open(p, encoding="utf-8"))
        real = {l["key"]: (l["start"], l["end"]) for l in tl.get("lines", [])}
        if all(ph["key"] in real for ph in phrases(script)) and not tl.get("estimated"):
            return real, False
    return estimate(script), True


def chapter_bounds(script, tm):
    """Bornes des chapitres dans la voix : [(id, début de la 1re phrase, fin de la dernière)]."""
    ph = phrases(script)
    out = []
    for c in script["chapitres"]:
        ks = [p["key"] for p in ph if p["chapitre"] == c["id"]]
        out.append((c["id"], tm[ks[0]][0], tm[ks[-1]][1]))
    return out


def mmss(t):
    t = int(round(t))
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60:02d}:{t % 60:02d}"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    s = load(sys.argv[1])
    if "--plat" in sys.argv:  # script « lines » pour align_voice.py (calage de la voix entière)
        out = sys.argv[sys.argv.index("--plat") + 1]
        json.dump({"id": s["id"], "lang": "fr", "lines": lines(s)}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        sys.exit(print(f"{out} : {len(lines(s))} phrases"))
    tm, est = timing(sys.argv[1], s)
    ph = phrases(s)
    for cid, a, b in chapter_bounds(s, tm):
        n = sum(len(words(p["dit"])) for p in ph if p["chapitre"] == cid)
        print(f"{mmss(a)}  {cid}  {n} mots  {b - a:.0f} s")
    print(f"total {sum(len(words(p['dit'])) for p in ph)} mots, {max(e for _, e in tm.values()):.0f} s{' (estimé)' if est else ''}")
