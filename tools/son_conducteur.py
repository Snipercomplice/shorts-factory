#!/usr/bin/env python3
"""Bande-son des films du gabarit « vue conducteur » (tools/usine.py), en enregistrements Mixkit seulement.

  python3 tools/son_conducteur.py essais/usine/<id>        # → essais/usine/<id>/mix.wav

Lit dans le dossier du film : timeline.json (événements exportés par conducteur.js : clac, klaxon, passage, camion,
tension_pic, eclaboussure, abs, tic, stop_pic, regard ; menace), voix/voix_montee.wav (prise Kore, 48 kHz mono).
Banque : production/gabarit_conducteur/sons.json (Mixkit Sound Effects Free License, sans crédit) ; fichiers hors dépôt
dans /mnt/project-files/son/gabarit_conducteur/, repris d'eux-mêmes s'ils manquent (tools/sons_mixkit.py prendre).
Aucun son de synthèse (h 3/12 18:54, Reel du pot sous la neige : « Les bruitages sont horribles »).

Partition commune : roulement continu étouffé (habitacle) ; nappe de tension qui culmine au contre-pied et s'éteint au
geste ; sons nets aux événements ; la voix au-dessus (fond ≈ −15 dB sous elle pendant qu'elle parle, ducking) ;
sonie finale −14 LUFS, crête ≤ −1,5 dBTP. Par menace : pluie (route + vitre) pour l'aquaplaning, trafic de jour pour le
freinage, camion qui passe dans le brouillard.
"""
import json, os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from son_canvas import SR, lire, bande, courbe, boucle, poser, rms, db, ducking

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAB = os.path.join(RACINE, "production", "gabarit_conducteur")
BANQUE = json.load(open(os.path.join(GAB, "sons.json"), encoding="utf-8"))["sons"]
_cache = {}


def son(nom):
    if nom not in _cache:
        f = BANQUE[nom]["fichier"]
        if not os.path.exists(f):
            subprocess.run([sys.executable, os.path.join(RACINE, "tools", "sons_mixkit.py"), "prendre", GAB, f"{BANQUE[nom]['id']}:{nom}"], check=True)
        _cache[nom] = lire(f)
    return _cache[nom].copy()


def ticks(x, n):
    """Découpe les n premiers « tics » nets d'un enregistrement de compteur (attaques détectées, 0,12 s chacun)."""
    m = np.abs(x).mean(1); env = np.convolve(m, np.ones(240) / 240, "same"); seuil = env.max() * 0.35
    out, i = [], 0
    while i < len(env) and len(out) < n:
        if env[i] > seuil:
            a = max(0, i - 120); out.append(x[a:a + int(0.12 * SR)]); i += int(0.25 * SR)
        else:
            i += 1
    return out


def main():
    d = sys.argv[1].rstrip("/")
    tl = json.load(open(f"{d}/timeline.json"))
    menace = tl["menace"]; DUR = tl["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
    ev = {}
    for e in tl["events"]:
        ev.setdefault(e["name"], []).append(e["t"])
    e = lambda k, i=0, dflt=None: ev.get(k, [dflt])[i] if k in ev or dflt is not None else None
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    t_pic = e("tension_pic", 0, DUR * 0.3); t_geste = e("regard", 0, None) or DUR * 0.6

    # ---- fond : roulement étouffé (on est dans l'habitacle), boucle
    r = son("roulement"); r = bande(r[int(0.3 * SR):int(9.4 * SR)], None, 2200)
    rl = boucle(r, 0, len(r) / SR, N, xf=0.4)
    amb += rl / rms(rl) * courbe([(0, -30), (DUR, -30)], T)[:, None]
    if menace == "aquaplaning":
        p = son("pluie_route"); p = boucle(p[int(5 * SR):int(60 * SR)], 0, 55, N, xf=0.5); amb += p / rms(p) * db(-27)
        v = son("pluie_vitre"); v = boucle(v[int(2 * SR):int(30 * SR)], 0, 28, N, xf=0.5); amb += v / rms(v) * db(-31)
    if menace == "freinage_devant":
        tr = son("trafic"); tr = boucle(bande(tr[int(3 * SR):int(50 * SR)], 200, None), 0, 47, N, xf=0.5); amb += tr / rms(tr) * db(-33)
    # ---- tension : la nappe culmine au contre-pied (pic du fichier à 3,86 s), s'éteint au geste
    tn = son("tension"); tt = np.arange(len(tn)) / SR; deb = t_pic - 3.86
    tn *= courbe([(0, 1), (max(0.1, t_geste - 0.6 - deb), 1), (t_geste + 0.3 - deb, 0.001)], tt)[:, None]
    poser(amb, tn, max(0.0, deb), max(0.0, -deb), None, -20, fi=0.3, fo=0.4)
    # ---- sons nets
    for t in ev.get("clac", []):
        poser(fx, son("clac"), t - 0.01, 0, 0.25, -6, fi=0.0005, fo=0.05)
    for t in ev.get("klaxon", []):
        k = son("klaxon_double" if menace == "freinage_devant" else "klaxon"); k[:, 1] *= 0.6; poser(fx, k, t, 0, None, -15, fi=0.005, fo=0.08)
    for t in ev.get("passage", []):
        pa = son("passage"); pa[:, 1] *= 0.45; poser(fx, pa, t - 1.22, 0, None, -3, fi=0.3, fo=0.5)
    for t in ev.get("camion", []):
        c = son("camion"); poser(fx, bande(c[int(6 * SR):int(12 * SR)], 120, 4000), t, 0, 3.5, -16, fi=0.6, fo=0.8)
    for t in ev.get("eclaboussure", []):
        poser(fx, son("eclaboussure"), t, 0, None, -9, fi=0.005, fo=0.2)
    for t in ev.get("abs", []):              # ABS qui broute : le cœur qui bat sert de pulsation sourde
        poser(fx, bande(son("coeur"), None, 900), t, 0, None, -12, fi=0.005, fo=0.1)
    if ev.get("tic"):
        tk = ticks(son("tic"), len(ev["tic"]))
        for t, s in zip(ev["tic"], tk):
            poser(fx, s, t, 0, None, -8, fi=0.001, fo=0.03)
    for t in ev.get("stop_pic", []):
        poser(fx, bande(son("coeur"), None, 900), t, 0, None, -14, fi=0.005, fo=0.1)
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
