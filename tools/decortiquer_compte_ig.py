#!/usr/bin/env python3
"""Décortiquer un compte Instagram entier : vidéos, voix, lecture plan par plan, planches.

Usage :
  python3 tools/decortiquer_compte_ig.py grille.json DOSSIER [--etapes telecharger,transcrire,lire,planches]

  grille.json : {"<shortcode>": "<lectures affichées dans la grille>", ...}, relevé dans Chrome
  (instagram.com/<compte>/reels/, défilement + querySelectorAll('a[href*="/reel/"]'), voir mémoire
  « regarder-reel-instagram »).
  DOSSIER reçoit : dl/ (mp4 + json de l'embed, à NE PAS garder dans le projet), small/ (432 px),
  tr/<code>.txt (faster-whisper small), fiches/<code>.md (Gemini, modèle noté en tête),
  planches/<code>.jpg (1 image / 2 s), table.json (date tirée du shortcode, lectures, vues embed,
  likes, commentaires, durée, légende).

Réseau : embed public d'Instagram (UA iPhone), repli yt-dlp ; Gemini par le proxy du cloud
(en-tête x-goog-api-key factice), chaîne de modèles de repli si quota (429) ou surcharge (503).
Dépendances : ffmpeg, faster-whisper, yt-dlp (pip). Écrit le 22/11/2026 (compte @robertmckeaveney).
"""
import argparse, base64, datetime, json, os, re, subprocess, sys, time

UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
MODELES = ["gemini-3.8-flash", "gemini-3.5-flash", "gemini-3-flash-preview", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]
CONSIGNE = """Tu analyses un Reel Instagram. Réponds en français, factuel, sans flatterie, temps en secondes. Sections :
## Chronologie image par image (une ligne par plan : cadrage, décor, geste, ce qui est montré, texte écrit verbatim, effet de montage)
## Voix et son
## Structure (accroche 0-3 s vu/entendu/écrit, question ouverte, relances avec temps, récompense, fin et appel)
## Preuves et crédibilité
## Ce qu'il dit / ce qu'il veut dire (message explicite ; intention sous-jacente, à qui il parle, ce qu'il vend sans le dire)
## Mécanismes de rétention et de partage (procédé, temps, fonction chez le spectateur)
## Faiblesses"""
A64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"


def date_code(sc):
    n = 0
    for c in sc[:11]:
        n = n * 64 + A64.index(c)
    return datetime.datetime.fromtimestamp(((n >> 23) + 1314220021721) / 1000, datetime.timezone.utc)


def lectures(s):
    """« 2,7 M », « 30,6 k », « 191k », « 6 988 » ou vide (0) -> nombre."""
    m = re.match(r"\s*([\d\s.,]+?)\s*([kM]?)\s*$", str(s or "0"))
    if not m:
        return 0.0
    n = float(re.sub(r"\s", "", m.group(1)).replace(",", ".") or 0)
    return n * {"k": 1e3, "M": 1e6}.get(m.group(2), 1)


def telecharger(codes, d):
    os.makedirs(f"{d}/dl", exist_ok=True)
    for sc in codes:
        jf = f"{d}/dl/{sc}.json"
        if not os.path.exists(jf):
            h = subprocess.run(["curl", "-s", "-A", UA, f"https://www.instagram.com/reel/{sc}/embed/captioned/"],
                               capture_output=True, text=True).stdout
            m = re.search(r'"contextJSON":"((?:[^"\\]|\\.)*)"', h)
            if not m:
                print(sc, "embed vide (réessayer plus tard)"); continue
            sm = (json.loads(json.loads('"' + m.group(1) + '"')).get("gql_data") or {}).get("shortcode_media") or {}
            json.dump({"video_url": sm.get("video_url"), "views": sm.get("video_view_count"),
                       "likes": (sm.get("edge_liked_by") or {}).get("count"),
                       "comments": (sm.get("edge_media_to_comment") or {}).get("count"),
                       "dur": sm.get("video_duration"),
                       "caption": " ".join(e["node"]["text"] for e in (sm.get("edge_media_to_caption") or {}).get("edges", []))},
                      open(jf, "w"))
            time.sleep(2)
        mp4 = f"{d}/dl/{sc}.mp4"
        if not os.path.exists(mp4):
            url = json.load(open(jf)).get("video_url")
            if url:
                subprocess.run(["curl", "-s", "-o", mp4, url])
            else:
                subprocess.run(["yt-dlp", "-q", "-f", "b[ext=mp4]", "-o", mp4, f"https://www.instagram.com/reel/{sc}/"])
        print(sc, "ok" if os.path.exists(mp4) else "SANS VIDÉO", flush=True)


def reduire(sc, d):
    os.makedirs(f"{d}/small", exist_ok=True)
    o = f"{d}/small/{sc}.mp4"
    if not os.path.exists(o) and os.path.exists(f"{d}/dl/{sc}.mp4"):
        subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", f"{d}/dl/{sc}.mp4", "-vf", "scale=432:-2", "-c:v", "libx264",
                        "-preset", "veryfast", "-crf", "30", "-c:a", "aac", "-b:a", "64k", o])
    return o


def transcrire(codes, d):
    import numpy as np
    from faster_whisper import WhisperModel
    m = WhisperModel("Systran/faster-whisper-small", device="cpu", compute_type="int8")
    os.makedirs(f"{d}/tr", exist_ok=True)
    for sc in codes:
        f, o = f"{d}/dl/{sc}.mp4", f"{d}/tr/{sc}.txt"
        if os.path.exists(o) or not os.path.exists(f):
            continue
        raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", f, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
        segs, _ = m.transcribe(np.frombuffer(raw, np.int16).astype(np.float32) / 32768, language="en")
        with open(o, "w") as w:
            for s in segs:
                w.write(f"[{s.start:5.1f}-{s.end:5.1f}] {s.text.strip()}\n")
        print(sc, "transcrit", flush=True)


def lire(codes, d):
    os.makedirs(f"{d}/fiches", exist_ok=True)
    for sc in codes:
        o = f"{d}/fiches/{sc}.md"
        if os.path.exists(o) or not os.path.exists(f"{d}/dl/{sc}.mp4"):
            continue
        meta = json.load(open(f"{d}/dl/{sc}.json"))
        corps = f"{d}/fiches/.{sc}.json"
        json.dump({"contents": [{"parts": [
            {"inline_data": {"mime_type": "video/mp4", "data": base64.b64encode(open(reduire(sc, d), "rb").read()).decode()}},
            {"text": CONSIGNE + "\n\nLégende du post : " + (meta.get("caption") or "")}]}],
            "generationConfig": {"temperature": 0.2}}, open(corps, "w"))
        for mod in MODELES:
            r = subprocess.run(["curl", "-s", "-H", "x-goog-api-key: dummy", "-H", "Content-Type: application/json",
                                "-d", "@" + corps, f"https://generativelanguage.googleapis.com/v1beta/models/{mod}:generateContent"],
                               capture_output=True, text=True).stdout
            try:
                t = "".join(p.get("text", "") for p in json.loads(r)["candidates"][0]["content"]["parts"])
                open(o, "w").write(f"<!-- modèle {mod} -->\n" + t); print(sc, "lu par", mod, flush=True); break
            except Exception:
                print(sc, mod, r[:100].replace("\n", " "), flush=True); time.sleep(5)
        os.remove(corps)


def planches(codes, d):
    os.makedirs(f"{d}/planches", exist_ok=True)
    for sc in codes:
        o = f"{d}/planches/{sc}.jpg"
        if not os.path.exists(o) and os.path.exists(f"{d}/dl/{sc}.mp4"):
            subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", reduire(sc, d), "-vf",
                            "fps=1/2,scale=160:-2,drawtext=text='%{pts\\:hms}':x=3:y=3:fontsize=14:fontcolor=yellow:box=1:boxcolor=black,tile=10x5",
                            "-frames:v", "1", o])


def table(grille, d):
    rows = []
    for sc, v in grille.items():
        m = json.load(open(f"{d}/dl/{sc}.json")) if os.path.exists(f"{d}/dl/{sc}.json") else {}
        rows.append([date_code(sc).isoformat(), sc, lectures(v), m.get("views"), m.get("likes"), m.get("comments"), m.get("dur"), m.get("caption")])
    rows.sort()
    json.dump(rows, open(f"{d}/table.json", "w"), ensure_ascii=False)
    print(len(rows), "Reels dans", f"{d}/table.json")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("grille"); ap.add_argument("dossier")
    ap.add_argument("--etapes", default="telecharger,transcrire,lire,planches")
    a = ap.parse_args()
    g = json.load(open(a.grille)); codes = list(g)
    for e in a.etapes.split(","):
        {"telecharger": telecharger, "transcrire": transcrire, "lire": lire, "planches": planches}[e](codes, a.dossier)
    table(g, a.dossier)
