#!/usr/bin/env python3
"""Bande-son des films du gabarit « geste + coupe » (tools/usine.py), en enregistrements Mixkit seulement.

  python3 tools/son_geste.py essais/usine/<id>        # → essais/usine/<id>/mix.wav

Lit dans le dossier du film : timeline.json (événements exportés par production/gabarit_geste/geste.js ; menace),
voix/voix_montee.wav (prise Kore, 48 kHz mono). Banque : production/gabarit_geste/sons.json (Mixkit Sound Effects Free
License, sans crédit) ; fichiers hors dépôt dans /mnt/project-files/son/gabarit_geste/, repris d'eux-mêmes s'ils
manquent (tools/sons_mixkit.py prendre). Aucun son de synthèse (h 3/12 18:54 : « Les bruitages sont horribles »).

Partition : un fond par lieu (habitacle ou station-service, plus sourd dans les plans « intérieur ») ; une nappe de
tension qui culmine à la relance et s'éteint au bon geste ; un souffle bref à chaque coupe ; les sons du geste nets
(pédale, valve ABS qui crépite tant qu'elle travaille, déclic du pistolet, essence qui coule, compteur) ; la voix
au-dessus (ducking), sonie finale −14 LUFS, crête ≤ −1,5 dBTP.
"""
import json, os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from son_canvas import SR, lire, bande, courbe, boucle, poser, rms, db, ducking

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAB = os.path.join(RACINE, "production", "gabarit_geste")
BANQUE = json.load(open(os.path.join(GAB, "sons.json"), encoding="utf-8"))["sons"]
_cache = {}


def son(nom):
    if nom not in _cache:
        f = BANQUE[nom]["fichier"]
        if not os.path.exists(f):
            subprocess.run([sys.executable, os.path.join(RACINE, "tools", "sons_mixkit.py"), "prendre", GAB, f"{BANQUE[nom]['id']}:{nom}"], check=True)
        _cache[nom] = lire(f)
    return _cache[nom].copy()


def attaque(x, dur):
    """Le coup le plus fort d'un enregistrement, à partir de 10 ms avant son attaque, sur dur secondes."""
    env = np.convolve(np.abs(x).mean(1), np.ones(96) / 96, "same"); i = int(np.argmax(env))
    j = i
    while j > 0 and env[j] > env[i] * 0.15:
        j -= 1
    a = max(0, j - int(0.01 * SR)); return x[a:a + int(dur * SR)]


def ticks(x, n):
    m = np.abs(x).mean(1); env = np.convolve(m, np.ones(240) / 240, "same"); seuil = env.max() * 0.35
    out, i = [], 0
    while i < len(env) and len(out) < n:
        if env[i] > seuil:
            a = max(0, i - 120); out.append(x[a:a + int(0.12 * SR)]); i += int(0.25 * SR)
        else:
            i += 1
    return out


def plages(ev, on, off, DUR):
    a = sorted((t, 1) for t in ev.get(on, [])) + sorted((t, 0) for t in ev.get(off, []))
    a.sort(); out, deb = [], None
    for t, k in a:
        if k and deb is None:
            deb = t
        elif not k and deb is not None:
            out.append((deb, t)); deb = None
    if deb is not None:
        out.append((deb, DUR))
    return out


def main():
    d = sys.argv[1].rstrip("/")
    tl = json.load(open(f"{d}/timeline.json"))
    menace = tl["menace"]; DUR = tl["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
    ev = {}
    for e in tl["events"]:
        ev.setdefault(e["name"], []).append(e["t"])
    coupes = sorted(ev.get("coupe", []))
    dedans = np.zeros(N, bool)                                   # plans « intérieur » : B1 et B2 (entre coupes 1-2 et 3-4)
    if len(coupes) >= 4:
        for a, b in ((coupes[0], coupes[1]), (coupes[2], coupes[3])):
            dedans[int(a * SR):int(b * SR)] = True
    sourd = np.convolve(dedans.astype(float), np.ones(int(0.05 * SR)) / int(0.05 * SR), "same")
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    t_pic = ev.get("tension_pic", [DUR * 0.4])[0]; t_geste = ev.get("regard", [DUR * 0.7])[0]

    # ---- fond par lieu, plus bas dans l'intérieur de la machine
    if menace == "freins_abs":
        r = son("roulement"); r = bande(r[int(0.3 * SR):int(9.4 * SR)], None, 1800); f = boucle(r, 0, len(r) / SR, N, xf=0.4)
        fin = ev.get("abs_off", [DUR])[-1]
        amb += f / rms(f) * courbe([(0, -28), (max(0.1, fin - 0.6), -30), (fin + 0.4, -60), (DUR, -60)], T)[:, None]
    else:
        s = son("station"); s = boucle(s[int(1 * SR):int(23 * SR)], 0, 22, N, xf=0.6); amb += s / rms(s) * db(-27)
    amb *= (1 - 0.7 * sourd)[:, None]
    # ---- tension : culmine à la relance (pic du fichier à 3,86 s), s'éteint au bon geste
    tn = son("tension"); tt = np.arange(len(tn)) / SR; deb = t_pic - 3.86
    tn *= courbe([(0, 1), (max(0.1, t_geste - 0.6 - deb), 1), (t_geste + 0.3 - deb, 0.001)], tt)[:, None]
    poser(amb, tn, max(0.0, deb), max(0.0, -deb), None, -21, fi=0.3, fo=0.4)
    # ---- coupes : souffle bref et bas
    for t in coupes:
        poser(fx, bande(son("coupe"), None, 2500), t - 0.18, 0, 0.6, -22, fi=0.01, fo=0.15)
    for t in ev.get("clac", []):
        poser(fx, son("clac"), t - 0.01, 0, 0.25, -10, fi=0.0005, fo=0.05)
    if menace == "freins_abs":
        for t in ev.get("arret", []):
            a = son("arret"); poser(fx, bande(a[int(0.2 * SR):], 300, 6000), t, 0, 2.2, -17, fi=0.02, fo=0.6)
        ped = attaque(son("pedale"), 0.18)
        for t in ev.get("pedale", []):
            poser(fx, bande(ped, None, 3000), t, 0, None, -12, fi=0.001, fo=0.05)
        tap = bande(attaque(son("abs_tap"), 0.07), 120, 2200)          # la valve qui crépite : un coup tous les 1/14 s
        for a, b in plages(ev, "abs_on", "abs_off", DUR):
            t = a; k = 0
            while t < b - 0.03:
                g = -19 if not dedans[min(N - 1, int(t * SR))] else -14
                poser(fx, tap, t, 0, None, g - 3 * (k % 2), fi=0.0005, fo=0.01, vitesse=0.92 + 0.08 * (k % 3)); t += 1 / 14; k += 1
    else:
        rp = son("remplir"); rp = bande(rp[int(1 * SR):int(10 * SR)], 120, 5000)
        for a, b in plages(ev, "remplir_on", "remplir_off", DUR):
            seg = boucle(rp, 0, len(rp) / SR, int((b - a) * SR) + 1, xf=0.3)
            poser(fx, seg, a, 0, None, -22 if not dedans[min(N - 1, int(a * SR))] else -17, fi=0.05, fo=0.04)
        dc = attaque(son("declic"), 0.25)
        for t in ev.get("declic", []):
            poser(fx, dc, t - 0.005, 0, None, -9, fi=0.0005, fo=0.04)
        for t in ev.get("verse", []):
            poser(fx, bande(son("verse"), 150, 6000), t, 0, 0.35, -18, fi=0.01, fo=0.08)
        for t in ev.get("bulles", []):
            poser(fx, bande(son("bulles"), None, 2500), t, 0, 3.5, -20, fi=0.2, fo=0.8)
        if ev.get("tic"):
            tk = ticks(son("tic"), 8)
            for i, t in enumerate(ev["tic"]):
                poser(fx, tk[i % len(tk)], t, 0, None, -16, fi=0.001, fo=0.03)
        for t in ev.get("raccroche", []):
            poser(fx, bande(attaque(son("pedale"), 0.2), None, 4000), t, 0, None, -13, fi=0.001, fo=0.05)
    # ---- voix
    vx = lire(f"{d}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx, amb_db=-6, fx_db=-2)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    parle = np.abs(np.convolve(vx, np.ones(2400) / 2400, "same")) > 0.004
    fond = 20 * np.log10(rms((amb + fx)[parle]) / rms(voixm[parle]))
    mix = amb + fx + voixm
    mix[-int(0.25 * SR):] *= np.linspace(1, 0, int(0.25 * SR))[:, None]
    mix = mix / np.abs(mix).max() * db(-1.5)
    sortie = f"{d}/mix.wav"; tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    lufs = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={-14 - lufs}dB,aresample=192000,alimiter=limit=0.70:attack=0.5:release=40:level=disabled,aresample=48000", sortie], check=True)
    os.remove(tmp)
    json.dump({"fond_sous_voix_db": round(fond, 1), "sons": sorted(ev)}, open(f"{d}/son.json", "w"))
    print(sortie, f"fond sous la voix {fond:+.1f} dB")


if __name__ == "__main__":
    main()
