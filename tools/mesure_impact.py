#!/usr/bin/env python3
"""Mesure un moment d'impact dans une vidéo exportée (ou un WAV) : l'impact est-il plus fort que la voix, précédé d'un silence,
suivi d'une retombée sans mot, porté par du grave et par du mouvement à l'image ? CONSULTATIF, SEUILS NON VALIDÉS (16/11) : les trois chocs de la pince
(150 k vues, aimée de h) ratent « impact ≥ voix + 3 dB » et le creux avant ; ce sont des repères à confronter au prochain cas, pas
une porte. L'oreille et l'œil de h tranchent.

Usage :
  python3 tools/mesure_impact.py film.mp4 12.3            # instant approximatif du contact (s)
  python3 tools/mesure_impact.py film.mp4 12.3 --mot 13.1 # instant du mot suivant (reperes.json), sinon estimé au son
Sortie : une ligne par critère, OK / À REVOIR, avec les cibles de film-canvas (techniques_canvas.md § Impact) :
  impact (RMS 100 ms, pic dans [t-0,1 ; t+0,5]) ≥ voix + 3 dB  (voix = 75e centile des tranches non silencieuses)
  creux avant : les 0,4 s qui précèdent le pic ≥ 15 dB sous l'impact (silence, ou anticipation discrète)
  au téléphone : ≥ 60 % de l'énergie du choc au-dessus de 300 Hz (pince 80-96 %, chute sur l'autoroute 74 %, whump neige jugé
  plat 18 % ; attaque affichée pour information) (un haut-parleur de téléphone ne rend presque
  rien sous 200 Hz : un whump tout en grave y sonne plat) ; la part sous 120 Hz est affichée pour information
  retombée sans mot ≥ 0,8 s entre le pic et le mot suivant
  mouvement à l'image dans les 0,6 s après le contact ≥ 10 × la médiane du film pour un gros impact (secousse, débris ; la chute sur le pare-brise de l'autoroute du Reel neige sur le toit fait 80 ×) ; images figées (gel) comptées
--json : une ligne JSON (mesures, criteres{nom: bool}, ok). Code de sortie : 0 si tous les critères sont OK, 1 sinon, 2 si erreur.
Dépendances : ffmpeg, numpy. Aucun réseau."""
import argparse, json, subprocess, sys
import numpy as np

SR = 48000


def audio(f):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"])
    return np.frombuffer(raw, np.float32).astype(np.float64)


def rms_db(x, n):
    m = len(x) // n
    r = np.sqrt((x[: m * n].reshape(m, n) ** 2).mean(1)) + 1e-9
    return 20 * np.log10(r)


def part_grave(x):
    if len(x) < 256:
        return 0.0
    X = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return float(X[f < 120].sum() / (X.sum() + 1e-12))


def telephone(x):
    """Ce qu'un haut-parleur de téléphone rend du choc : part de l'énergie au-dessus de 300 Hz, attaque (10 % → pic, ms) en bande > 350 Hz."""
    if len(x) < 2048:
        return 0.0, float("nan")
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); E = np.abs(X) ** 2
    part = float(E[f >= 300].sum() / (E.sum() + 1e-12))
    X[f < 350] = 0; y = np.fft.irfft(X, n=len(x)); n = SR // 200; m = len(y) // n
    env = np.sqrt((y[: m * n].reshape(m, n) ** 2).mean(1)); k = int(env.argmax()); j = k
    while j > 0 and env[j] > 0.1 * env[k]: j -= 1
    return part, (k - j) * 5.0


def mouvement(f, t0, t1, w=135, h=240):
    """Différence moyenne entre images successives (0-255), image réduite, sur [t0, t1] ; None si pas de vidéo."""
    try:
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", str(max(0, t0)), "-t", str(t1 - t0), "-i", f,
                                       "-vf", f"fps=30,scale={w}:{h},format=gray", "-f", "rawvideo", "-"])
    except subprocess.CalledProcessError:
        return None
    a = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.int16)
    return np.abs(np.diff(a, axis=0)).mean((1, 2)) if len(a) > 1 else None


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("fichier"); p.add_argument("t", type=float); p.add_argument("--mot", type=float)
    p.add_argument("--json", action="store_true", help="une ligne JSON au lieu du texte")
    a = p.parse_args()
    x = audio(a.fichier); n = SR // 10; L = rms_db(x, n); T = np.arange(len(L)) * 0.1
    voix = float(np.percentile(L[L > -40], 75))
    w = (T >= a.t - 0.1) & (T <= a.t + 0.5)
    if not w.any():
        print("instant hors du fichier", file=sys.stderr); sys.exit(2)
    ip = int(np.argmax(np.where(w, L, -200))); pic, tp = float(L[ip]), float(T[ip])
    av = L[(T >= tp - 0.45) & (T < tp - 0.05)]                 # creux avant : silence ou anticipation discrète
    sil = float(pic - (20 * np.log10(np.mean(10 ** (av / 20))) if len(av) else pic))
    gi = part_grave(x[int(max(0, tp - 0.05) * SR): int((tp + 0.25) * SR)])
    tel, att = telephone(x[int(max(0, tp - 0.15) * SR): int((tp + 0.25) * SR)])
    loud = np.where(L > voix - 3)[0]; gv = part_grave(x[loud[0] * n: loud[0] * n + SR]) if len(loud) else 0.0
    if a.mot is not None:
        mot, est = a.mot, ""
    else:   # 1er retour au niveau de la voix après que l'impact est retombé de 10 dB
        k = ip; mot = None
        while k < len(L) and L[k] > pic - 10: k += 1
        while k < len(L):
            if L[k] > voix - 4: mot = float(T[k]); break
            k += 1
        est = " (estimé au son : passer --mot pour la valeur exacte)"
    ret = (mot - tp) if mot is not None else float("nan")
    m = mouvement(a.fichier, a.t - 0.05, a.t + 0.6); mf = mouvement(a.fichier, 0, min(T[-1], 60.0))
    res = {"voix_db": round(voix, 1), "impact_db": round(pic, 1), "impact_t": round(tp, 2), "creux_avant_db": round(sil, 1),
           "grave_impact": round(gi, 2), "part_300hz": round(tel, 2), "attaque_ms": att, "retombee_s": round(ret, 2), "mot_estime": a.mot is None}
    crit = {"impact_sur_voix": pic >= voix + 3, "creux_avant": sil >= 15, "telephone": tel >= 0.6, "retombee": ret >= 0.8}
    if m is not None and mf is not None and len(mf):
        med = float(np.median(mf)) or 0.01
        res.update(mouvement_max=round(float(m.max()), 1), mouvement_mediane=round(med, 2), images_gelees=int((m < 0.05).sum()))
        crit["mouvement"] = bool(m.max() >= 10 * med)
    res["criteres"] = {k: bool(v) for k, v in crit.items()}; res["ok"] = all(crit.values())
    if a.json:
        print(json.dumps(res, ensure_ascii=False))
    else:
        ok = lambda c: "OK      " if c else "À REVOIR"
        print(f"voix (75e centile)      {voix:6.1f} dB RMS")
        print(f"{ok(crit['impact_sur_voix'])} impact {pic:6.1f} dB à {tp:.1f} s, soit {pic - voix:+.1f} dB / voix (cible ≥ +3)")
        print(f"{ok(crit['creux_avant'])} creux avant : les 0,4 s d'avant sont {sil:.0f} dB sous l'impact (cible ≥ 15)")
        print(f"{ok(crit['telephone'])} au téléphone : {tel:.0%} de l'énergie au-dessus de 300 Hz (repère ≥ 60 %), attaque {att:.0f} ms (information, mesure bruitée par la voix) ; grave < 120 Hz {gi:.0%} (inaudible au téléphone, information)")
        print(f"{ok(crit['retombee'])} retombée sans mot {ret:.2f} s (cible ≥ 0,8){est}")
        if "mouvement" in crit:
            print(f"{ok(crit['mouvement'])} mouvement après contact : max {res['mouvement_max']} contre médiane {res['mouvement_mediane']} "
                  f"(cible ≥ 10× pour un gros impact) ; {res['images_gelees']} image(s) identique(s) (gel)")
    sys.exit(0 if res["ok"] else 1)

if __name__ == "__main__":
    main()
