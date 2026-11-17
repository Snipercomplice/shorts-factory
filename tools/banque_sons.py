#!/usr/bin/env python3
"""Banque de sons Mixkit déjà téléchargés et MESURÉS, pour que chaque film les réutilise sans retélécharger ni re-mesurer.
Parcourt /mnt/project-files/son/<épisode>/*.wav (provenance : episodes/<épisode>/sons.json) et écrit
production/banque_sons_mixkit.json : chemin, durée, pic (instant, dB), début utile, attaques (montée > 12 dB en 15 ms),
part d'énergie > 2 kHz (audible au téléphone si ≥ 30 %), et l'usage qu'en a fait un film (champ « usage », gardé d'un passage à l'autre).
Règle : caler un son sur son ATTAQUE mesurée (poser(piste, x, t_image - attaque, …)), pas sur le début du fichier.
Usage : python3 tools/banque_sons.py            # met à jour la banque
        python3 tools/banque_sons.py cherche splash  # liste les sons dont le nom ou l'usage contient le mot"""
import glob, json, os, subprocess, sys
import numpy as np
RACINE = "/mnt/project-files/son"; SORTIE = os.path.join(os.path.dirname(__file__), "..", "production", "banque_sons_mixkit.json")


def profil(f):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "48000", "-t", "20", "-f", "s16le", "-"], capture_output=True).stdout, dtype=np.int16).astype(float) / 32768
    if len(x) < 2400: return None
    h = 240; n = len(x) // h; d = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9); pk = d.max()
    X = np.abs(np.fft.rfft(x)) ** 2; fr = np.fft.rfftfreq(len(x), 1 / 48000)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
    att = sorted({round(i * h / 48000, 2) for i in range(3, n) if d[i] - d[i - 3] > 12 and d[i] > pk - 25})[:6]
    return {"duree_s": round(dur, 2), "pic_s": round(int(d.argmax()) * h / 48000, 2), "pic_db": round(float(pk), 1),
            "debut_s": round(int(np.argmax(d > pk - 20)) * h / 48000, 2), "attaques_s": att, "aigus_2k_pct": round(100 * float(X[fr > 2000].sum() / X.sum()))}


def main():
    banque = json.load(open(SORTIE)) if os.path.exists(SORTIE) else {}
    if len(sys.argv) > 2 and sys.argv[1] == "cherche":
        for k, v in banque.items():
            if sys.argv[2].lower() in (k + " " + v.get("usage", "")).lower(): print(f'{k:40s} {v["aigus_2k_pct"]:3d}% >2k  attaques {v["attaques_s"]}  {v.get("usage", "")}')
        return
    for f in sorted(glob.glob(f"{RACINE}/*/*.wav")):
        nom = os.path.basename(f)[:-4]
        if any(v.get("fichier") == f for v in banque.values()): continue
        if nom in banque and banque[nom].get("fichier") != f: continue          # même son déjà pris ailleurs : garder le premier
        p = profil(f)
        if not p: continue
        ep = f.split("/")[-2]; src = {}
        sj = f"episodes/{ep}/sons.json"
        if os.path.exists(sj): src = json.load(open(sj)).get("sons", {}).get(nom, {})
        banque[nom] = {"fichier": f, "mixkit_id": src.get("id"), "licence": "Mixkit Sound Effects Free License (sans crédit)", **p, "usage": banque.get(nom, {}).get("usage", "")}
    json.dump(banque, open(SORTIE, "w"), indent=1, ensure_ascii=False)
    print(f"{len(banque)} sons dans {os.path.normpath(SORTIE)}")


if __name__ == "__main__":
    main()
