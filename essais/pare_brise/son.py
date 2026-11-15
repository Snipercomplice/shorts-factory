#!/usr/bin/env python3
"""Bande-son du Reel « eau chaude sur pare-brise gelé » (film.html v5.1, 23,5 s). Les instants viennent de la scène (window.timeline() → timeline.json) :
chaque bruitage part d'un changement d'état dessiné, aucun temps posé à la main ici.
Enregistrements réels Mixkit (licence lue le 12/11, son/jasmin/preuves/ ; manifeste son/pare_brise/MANIFEST.md) : bouilloire qui bout 1817 (vapeur, filtrée aiguë),
eau versée 1324, éclaboussure 1311, verre 759 (le tintement après l'amorce, le thud coupé), vent 1175 très bas (v5 : démarrage et soufflerie retirés, la voisine dégivre au spray),
case cochée 1120 (✓), « Vastness » 292 en ambiance constante (h 14/11). Synthèse numpy (tools/son_canvas.py) : l'amorce de la fissure (claquement bref + résonance),
crépitements de la fissure qui court, étirement (glissando montant), gémissement grave (les couches qui tirent), grattoir (bruit modulé), tocks des cartons, whoosh de la loupe.
Moment conçu (v5) : trois matins (coulée + ✓), le 3e CRAC ; dans la tranche, la tension converge (gémissement), musique coupée 0,45 s avant la RUPTURE (C3), puis crépitement jusqu'à la caméra ; pschit du spray, un passage de grattoir.

  node tools/rendu_html.mjs essais/pare_brise/film.html x --frames 0 --out /tmp/x --timeline essais/pare_brise/timeline.json
  python3 essais/pare_brise/son.py sortie.wav [--jusqua 10.6]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json")
DUR = 23.5; N = int(SR * DUR); T = np.arange(N) / SR
rng = np.random.default_rng(7)


def crac(seed=1, f=3200, dur=0.5, sr=SR):   # amorce d'une fissure : claquement large bande 25 ms + résonance aiguë qui meurt
    u = np.arange(int(dur * sr)) / sr; r = np.random.default_rng(seed)
    burst = bande(r.standard_normal((len(u), 2)) * 0.6, 1500, 9000) * np.exp(-u * 90)[:, None]
    ring = (np.sin(2 * np.pi * f * u) * np.exp(-u * 22) + 0.4 * np.sin(2 * np.pi * f * 1.37 * u) * np.exp(-u * 30)) * 0.35
    return burst + np.stack([ring, ring], 1)


def crepite(seed, n=5, dur=0.6, sr=SR):     # la fissure qui court : petits claquements irréguliers
    out = np.zeros((int(dur * sr), 2)); r = np.random.default_rng(seed)
    for k in range(n): poser(out, crac(seed * 10 + k, 2600 + r.uniform(-600, 900), 0.18), r.uniform(0, dur - 0.2), 0, None, -6 - k * 1.5)
    return out


def glisse(f0, f1, dur, sr=SR):              # glissando sinus (étirement)
    u = np.arange(int(dur * sr)) / sr; ph = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * u / dur) / sr
    x = np.sin(ph) * np.sin(np.pi * u / dur) ** 0.7 * 0.3; return np.stack([x, x], 1)


def gemit(dur=0.8, sr=SR):                   # gémissement grave : les couches qui tirent
    u = np.arange(int(dur * sr)) / sr; f = 88 + 6 * np.sin(2 * np.pi * 7 * u); x = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.sin(np.pi * u / dur) ** 0.8
    x += 0.3 * np.sin(2 * np.pi * np.cumsum(f * 2.02) / sr) * np.sin(np.pi * u / dur); return np.stack([x, x], 1) * 0.4


def gratte(seed, dur=0.6, sr=SR):            # grattoir plastique sur le givre : bruit filtré, modulé, qui s'éteint
    u = np.arange(int(dur * sr)) / sr; r = np.random.default_rng(seed)
    x = bande(r.standard_normal((len(u), 2)) * 0.3, 700, 5000) * (0.6 + 0.4 * np.sin(2 * np.pi * 38 * u))[:, None]
    return x * (np.sin(np.pi * np.clip(u / dur, 0, 1)) ** 0.5)[:, None]


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "son.wav"
    jusqua = float(sys.argv[sys.argv.index("--jusqua") + 1]) if "--jusqua" in sys.argv else None
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    kout = EV["kettle_out"][0]
    fiche, rip = EV["fiche"][0], EV["rip"][0]
    # 1. ambiance : vent d'hiver très bas, musique Vastness constante
    w = lire(f"{S}/demarrage/src/1175.wav"); w = bande(boucle(w, 0.5, 12.5, N, 0.8), 80, 4000); w /= rms(w)
    amb += w * courbe([(0, -37), (DUR - 0.5, -37), (DUR, -60)], T)[:, None]
    mu = lire(f"{S}/essence/musique/292.mp3"); off = int(20.0 * SR)
    m = mu[off:off + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    amb += m * courbe([(0, -40), (0.5, -31), (rip - 0.9, -31), (rip - 0.45, -60), (rip + 0.4, -60), (rip + 1.2, -31), (DUR - 0.5, -31), (DUR, -60)], T)[:, None]
    # 2. la bouilloire : vapeur (1817 filtrée aiguë) de 0 s à sa sortie, plus forte pendant les trois coulées
    st = lire(f"{S}/pare_brise/src/1817.wav"); st = bande(st[int(3.0 * SR):int(7.0 * SR)], 1500, 9000); st /= rms(st)
    st = boucle(st, 0.0, 3.9, N, 0.5); amb += st * courbe([(0, -30), (kout, -32), (kout + 0.5, -60)], T)[:, None]
    # 3. trois matins : coulée (1324) à chaque matin, éclaboussure, transition de jour (whoosh doux + ✓ de la pastille du jour)
    pr = norm(lire(f"{S}/pare_brise/src/1324.wav"))
    for t in EV.get("pour", []): poser(fx, pr, max(0, t - 0.05), 0.55, 1.45, -15, fi=0.05, fo=0.3)
    for t in EV.get("splash", []): poser(fx, norm(lire(f"{S}/pare_brise/src/1311.wav")), t, 0.1, 1.0, -14, fi=0.005, fo=0.3)
    tick = norm(bande(lire(f"{S}/portiere/src/1120.wav"), 1200, None))
    for t in EV.get("morning", []): poser(fx, whoosh(0.5, 500, 4000, seed=2), t - 0.15, 0, None, -24); poser(fx, tick, t + 0.1, 0.0, 0.5, -16, fi=0.001)
    # 4. l'éclat, puis LA FISSURE du 3e matin : claquement sec + tintement de verre (759), crépitements quand elle court
    glass = norm(bande(lire(f"{S}/pare_brise/src/759.wav"), 1800, None))
    for t in EV.get("chip", []): poser(fx, tock(1900, 0.05), t, 0, None, -16)
    for t in EV.get("crack", []): poser(fx, crac(1), t, 0, None, -1); poser(fx, glass, t + 0.03, 0.06, 0.7, -12, fi=0.004, fo=0.25)
    for k, t in enumerate(EV.get("run", [])): poser(fx, crepite(20 + k, 5, 0.7), t, 0, None, -5)
    for t in EV.get("crack_end", []): poser(fx, crac(5, 2400, 0.3), t, 0, None, -14)
    for t in EV.get("price", []): poser(fx, tock(480), t, 0, None, -10)
    # 5. plongée dans la tranche du verre : whoosh ; chaud (vapeur courte + glissando), gelé (ping froid), ✓ intact, encoche, plus froid, tension qui converge (gémissement), RUPTURE
    for t in EV.get("dive", []): poser(fx, whoosh(0.9, 400, 4000, seed=3), t, 0, None, -19)
    for t in EV.get("hot", []): poser(fx, st[:int(1.3 * SR)], t, 0, None, -27, fi=0.2, fo=0.5)
    for t in EV.get("stretch", []): poser(fx, glisse(280, 520, 1.3), t, 0, None, -20)
    for t in EV.get("frozen", []): poser(fx, ping(220, 1.0, 4, 0.1), t, 0, None, -17)
    for t in EV.get("ok", []): poser(fx, tick, t, 0.0, 0.5, -15, fi=0.001)
    for t in EV.get("notch", []): poser(fx, tock(1500, 0.06), t, 0, None, -14)
    for t in EV.get("deep", []): poser(fx, ping(160, 1.2, 3, 0.1), t, 0, None, -18)
    for t in EV.get("focus", []): poser(fx, gemit(0.75), t, 0, None, -12)
    for t in EV.get("rip", []): poser(fx, crac(9, 2900, 0.5), t, 0, None, -3); poser(fx, crepite(31, 4, 0.6), t + 0.12, 0, None, -11); poser(fx, glass, t + 0.05, 0.06, 0.6, -15, fi=0.004, fo=0.25)
    # 6. ressortie : la fissure traverse la caméra ; pastille caméra, recalibrage, facture
    for t in EV.get("out", []): poser(fx, whoosh(0.8, 200, 2500, seed=4), t, 0, None, -20)
    for t in EV.get("camcrack", []): poser(fx, crepite(44, 4, 0.6), t, 0, None, -6)
    for t in EV.get("campill", []): poser(fx, ping(880, 0.5, 9), t, 0, None, -18)
    for t in EV.get("recal", []): poser(fx, ping(660, 0.4, 10), t, 0, None, -18); poser(fx, ping(990, 0.4, 10), t + 0.12, 0, None, -20)
    for t in EV.get("bill", []): poser(fx, tock(300, 0.18), t, 0, None, -8)
    # 7. la voisine : glissement, pschit du spray (bruit filtré aigu), un passage de grattoir, ✓ sans choc, fiche
    for t in EV.get("pan", []): poser(fx, whoosh(1.0, 300, 3500, seed=9), t, 0, None, -20)
    for t in EV.get("spray", []):
        u = np.arange(int(0.95 * SR)) / SR; ps = bande(rng.standard_normal((len(u), 2)) * 0.4, 2500, 11000) * (np.minimum(1, u / 0.03) * np.exp(-np.maximum(0, u - 0.7) * 12))[:, None]
        poser(fx, ps, t, 0, None, -15)
    for k, t in enumerate(EV.get("scrape", [])): poser(fx, gratte(40 + k, 0.6), t, 0, None, -13)
    for t in EV.get("tick_ok", []): poser(fx, tick, t, 0.0, 0.5, -12, fi=0.001)
    for t in EV.get("fiche", []): poser(fx, tock(480), t, 0, None, -10)
    # 9. voix : voix_montee.wav à 0 s ; ambiance −9 dB sous la voix, bruitages −4 dB
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("0 s", 0.0, 0.5), ("matin 2", 0.9, 1.5), ("crac", EV["crack"][0], EV["crack"][0] + 0.4), ("gémit", EV["focus"][0], EV["focus"][0] + 0.6), ("rupture", rip, rip + 0.4), ("caméra", EV["camcrack"][0], EV["camcrack"][0] + 0.5), ("spray", EV["spray"][0], EV["spray"][0] + 0.8), ("gratte", EV["scrape"][0], EV["scrape"][0] + 0.5)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:12s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance+musique {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    if jusqua:
        n = int(jusqua * SR); mix = mix[:n]; mix[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
