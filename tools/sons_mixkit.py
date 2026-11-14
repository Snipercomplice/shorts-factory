#!/usr/bin/env python3
"""Ambiances et bruitages Mixkit pour une vidéo longue (chaîne FR, checkpoints 6.x) : chercher, puis prendre en WAV.
  python3 tools/sons_mixkit.py chercher wind                 # liste « id  titre » d'une catégorie ou d'un mot (page Mixkit)
  python3 tools/sons_mixkit.py prendre episodes_fr/<id> 2505:vent_interieur 1275:rue_jour
      → /mnt/project-files/son/<id>/<nom>.wav (hors git) + episodes_fr/<id>/sons.json (id, titre, url, licence, date)
  python3 tools/sons_mixkit.py musiques mysterious           # musiques d'une humeur (mood) : « id  titre  durée »
  python3 tools/sons_mixkit.py prendre episodes_fr/<id> m168:music_nuit   # « m » = musique (MP3 d'origine, seul format)

Licence : Mixkit Sound Effects Free License (usage commercial dans une vidéo en ligne, sans crédit, pas de revente du
fichier seul), déjà retenue au README pour les Shorts. On télécharge le WAV d'origine (assets.mixkit.co/…/<id>.wav),
jamais l'aperçu MP3. Les fichiers restent hors du dépôt ; `sons.json` garde la preuve de provenance."""
import datetime
import html
import json
import os
import re
import sys
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (shorts-factory)"}
LICENCE = "Mixkit Sound Effects Free License — https://mixkit.co/license/#sfxFree"
LICENCE_M = "Mixkit Stock Music Free License — https://mixkit.co/license/#musicFree"


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()


def chercher(mot):
    for url in (f"https://mixkit.co/free-sound-effects/{mot}/", f"https://mixkit.co/free-sound-effects/discover/{mot}/"):
        try:
            t = get(url).decode("utf-8", "ignore")
        except Exception:
            continue
        # chaque carte : l'aperçu (…/sfx/<id>/<id>-preview.mp3) vient AVANT son titre
        found = []
        for bloc in t.split("data-audio-player-preview-url-value=")[1:]:
            i = re.match(r'"[^"]*/sfx/(\d+)/', bloc)
            n = re.search(r'item-grid-card__title">\s*([^<]+)<', bloc)
            if i and n:
                found.append((int(i.group(1)), html.unescape(n.group(1).strip())))
        if found:
            return found
    return []


def musiques(mood):
    t = get(f"https://mixkit.co/free-stock-music/mood/{mood}/").decode("utf-8", "ignore")
    out = []
    for bloc in t.split("data-audio-player-preview-url-value=")[1:]:
        i = re.match(r'"[^"]*/music/(\d+)/', bloc)
        n = re.search(r'item-grid-card__title">\s*([^<]+?)\s*<', bloc, re.S)
        d = re.search(r'(\d+:\d\d)', bloc)
        if i and n:
            out.append((int(i.group(1)), html.unescape(n.group(1)), d.group(1) if d else "?"))
    return out


def main(argv):
    if len(argv) < 2 or argv[0] not in ("chercher", "prendre", "musiques"):
        raise SystemExit(__doc__)
    if argv[0] == "musiques":
        for i, n, d in musiques(argv[1]):
            print(f"{i:6d}  {n}  {d}")
        return 0
    if argv[0] == "chercher":
        for i, n in chercher(argv[1]):
            print(f"{i:6d}  {n}")
        return 0
    ep = argv[1].rstrip("/")
    eid = os.path.basename(ep)
    dest = os.path.join("/mnt/project-files/son" if os.path.isdir("/mnt/project-files") else "build/son", eid)
    os.makedirs(dest, exist_ok=True)
    mp = os.path.join(ep, "sons.json")
    man = json.load(open(mp, encoding="utf-8")) if os.path.exists(mp) else {"licence": LICENCE, "sons": {}}
    for a in argv[2:]:
        i, nom = a.split(":", 1)
        mus = i.startswith("m")
        i = int(i.lstrip("m"))
        url = f"https://assets.mixkit.co/music/{i}/{i}.mp3" if mus else f"https://assets.mixkit.co/active_storage/sfx/{i}/{i}.wav"
        out = os.path.join(dest, f"{nom}.{'mp3' if mus else 'wav'}")
        if not os.path.exists(out):
            open(out, "wb").write(get(url))
        man["sons"][nom] = {"id": i, "type": "musique" if mus else "bruitage", "url": url,
                            "page": f"https://mixkit.co/free-stock-music/?id={i}" if mus else f"https://mixkit.co/free-sound-effects/?id={i}",
                            "licence": LICENCE_M if mus else LICENCE, "pris_le": datetime.date.today().isoformat(), "fichier": out}
        print(f"{nom} ← {url} ({os.path.getsize(out) // 1024} Ko)")
    json.dump(man, open(mp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
