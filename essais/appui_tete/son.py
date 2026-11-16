#!/usr/bin/env python3
"""Bande-son du Reel « Could you break out of your own car? » (film.html). Instants = timeline.json exportée par la scène.
Référence de h (16/11, Reel Pixiom « How many folds to reach Mars? », mesuré : 36 s sans voix, pulsation 120 BPM dès la
1re image, une note par événement sur le temps, notes qui montent, silence puis gros coup aux relances). Appliqué ici :
  - MÉTRONOME : une pulsation maison à 120 BPM dès 0 s (grille 0,25 + 0,5 k, la même que la scène), petite note pincée sur
    chaque temps (arpège la mineur pentatonique) et nappe « Vastness » très basse ; toutes les frappes tombent sur un temps ;
  - COMPTEUR SONORE : les 6 outils d'AAA jouent 6 notes de cloche qui montent ; le « 0 » les coupe d'un « tok » sourd ;
    « 1 in 3 » = trois « ding » qui montent ; l'étiquette = un « ding » net (TEMPERED plus grave, LAMINATED plus aigu) ;
  - RUPTURES : la musique se tait ≈ 0,45 s avant R1 (la vitre trempée éclate) et ≈ 0,4 s avant R2 (le 1er outil) ;
  - CONTRASTE qui raconte : feuilleté = « tink » de verre + craquement sec + coup sourd, il tient ; trempé = vitre qui éclate
    puis pluie de cubes.
Enregistrements Mixkit (Mixkit Sound Effects Free License, sans crédit) dans /mnt/project-files/son/appui_tete/ (sons.json) :
1551 « Car window breaking », 759 « Glass break with hammer thud », 2183 « Glass hitting a metal », 172 « Sweeping glass
debris » ; déjà au projet : pack_v2 1490 (whoosh), 2356 (pop sec) ; musique essence/musique/292.mp3 « Vastness » (Mixkit Stock
Music Free License). Synthèse maison (numpy) : pulsation, notes pincées, cloches, craquements, coussin.
  node tools/rendu_html.mjs essais/appui_tete/film.html x --frames 0 --out /tmp/x --timeline essais/appui_tete/timeline.json
  python3 essais/appui_tete/son.py sortie.wav"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; AT = f"{S}/appui_tete"; MK = f"{S}/pack_v2/src/mixkit"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
BEAT0, SPB = TL.get("beat0", 0.25), 60 / TL.get("bpm", 120)
VOIX_DECALAGE = 0.45          # film.html : VD
VOIX_DB = -15
TAU_ = 2 * np.pi
NOTE = lambda m: 440 * 2 ** ((m - 69) / 12)
_poser = poser
def poser(piste, x, at, a=0.0, b=None, gain_db=0.0, **k):
    """poser() qui accepte un instant négatif (début coupé) : le souffle avant le 1er coup commence avant 0 s."""
    if at < 0:
        sr = k.get("sr", SR); x = x[int(int(a * sr) + int(-at * sr)):int(b * sr) if b else None]; at, a, b = 0.0, 0.0, None
        if len(x) == 0: return
    _poser(piste, x, at, a, b, gain_db, **k)


def st(x): return np.stack([x, x], 1)


def pince(f, dur=0.45, dec=9.0, bright=0.5):
    """Note pincée douce (harmoniques qui s'éteignent vite) : la petite note de chaque temps."""
    u = np.arange(int(dur * SR)) / SR
    x = sum((bright ** (h - 1)) * np.sin(TAU_ * f * h * u) * np.exp(-u * dec * (1 + 0.6 * (h - 1))) for h in range(1, 6))
    return st(x * np.minimum(1, u / 0.003))


def cloche(f, dur=1.4, gain=1.0):
    """Cloche nette (partiels inharmoniques de cloche) : le « ding » ; fondamentale ≥ 900 Hz pour le haut-parleur du téléphone."""
    u = np.arange(int(dur * SR)) / SR; x = np.zeros_like(u)
    for r, a, d in [(0.5, 0.25, 2.2), (1.0, 1.0, 3.0), (1.183, 0.45, 4.0), (1.506, 0.35, 5.0), (2.0, 0.5, 5.5), (2.514, 0.22, 7.0), (2.662, 0.2, 8.0), (3.011, 0.15, 9.0)]:
        x += a * np.sin(TAU_ * f * r * u) * np.exp(-u * d)
    x *= np.minimum(1, u / 0.0015)
    return st(norm(x) * gain)


def craque(dur=0.16, seed=1, lo=1800, hi=7000):
    """Craquement du verre feuilleté : une rafale de petits clics secs 2-7 kHz (on l'entend au téléphone)."""
    r = np.random.default_rng(seed); out = np.zeros(int(dur * SR)); k = 0.0
    while k < dur - 0.004:
        n = int(0.004 * SR); c = bande(r.standard_normal(n), lo, hi) * np.exp(-np.arange(n) / SR * 900)
        i = int(k * SR); out[i:i + n] += c * r.uniform(0.4, 1.0) * np.exp(-k * 12); k += r.uniform(0.004, 0.018)
    return st(norm(out))


def coup(f=95, dur=0.22):
    """Coup sourd (le choc dans le corps de la portière) : grave + un peu de médium pour le téléphone."""
    u = np.arange(int(dur * SR)) / SR; fr = f * (1 + 0.8 * np.exp(-u * 40))
    x = np.sin(TAU_ * np.cumsum(fr) / SR) * np.exp(-u * 16) + 0.3 * bande(np.random.default_rng(4).standard_normal(len(u)), 300, 1500) * np.exp(-u * 40)
    return st(norm(x))


CHOCS = []


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2))
    B, C_, D, E, F, G, Hh = (e(k) for k in ("B", "C", "D", "E", "F", "G", "H"))
    boom, t1 = e("boom"), e("tool1")
    # 1. musique = nappe « Vastness » seule (style pince, ≈ −20 dB sous la voix ; métronome retiré, h 16/11) ; se tait avant R1 et R2
    nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    MB = -33
    env = courbe([(0, MB), (boom - 0.5, MB), (boom - 0.42, -80), (boom - 0.02, -80), (boom + 0.5, MB),
                  (t1 - 0.48, MB), (t1 - 0.4, -80), (t1 - 0.02, -80), (t1 + 0.3, MB), (Hh - 0.2, MB), (Hh + 0.3, MB + 3), (DUR - 0.5, MB + 3), (DUR, -55)], T)[:, None]
    musq = m * env
    # 2. A : deux coups sur la vitre feuilletée (« tink » + craquement + coup sourd), elle tient
    tink = norm(lire(f"{AT}/verre_metal.wav")); tink_a = 0.066
    wh = norm(lire(f"{MK}/1490_trans_fast_whoosh.wav"))
    for k, g_ in (("hit1", 3), ("hit2", 0), ("hit3", 0)):
        t0 = e(k)
        poser(fx, bande(tink, 900, 12000), t0 - tink_a, 0, None, g_ + 2, fi=0.0005, fo=0.05)
        poser(fx, craque(0.18, seed=len(k) * 7 + int(t0 * 10)), t0, 0, None, g_ - 2, fi=0.0003, fo=0.03)
        poser(fx, coup(110, 0.18), t0, 0, None, g_ - 14)
        poser(fx, st(bande(whoosh(0.26, 400, 5000, seed=3)[:, 0], 400, 5000)) * np.linspace(0.2, 1, int(0.26 * SR))[:, None] ** 2, t0 - 0.30, 0, None, g_ - 24, fi=0.002, fo=0.01)
    # 3. recul, puis R1 : la vitre trempée éclate en cubes (le gros coup du film) ; retour sur A
    poser(fx, whoosh(1.0, 250, 3000, seed=6), e("back"), 0, None, -25)
    poser(fx, st(bande(whoosh(0.3, 500, 7000, seed=9)[:, 0], 500, 7000)) * np.linspace(0.2, 1, int(0.3 * SR))[:, None] ** 2, boom - 0.33, 0, None, -22, fi=0.002, fo=0.01)
    vit = norm(lire(f"{AT}/vitre_casse.wav")); poser(fx, bande(vit, 150, 14000), boom - 0.009, 0, None, 0, fi=0.0003, fo=0.3)
    deb = norm(lire(f"{AT}/debris_verre.wav")); poser(fx, bande(deb, 600, 14000), boom + 0.18 - 0.262, 0.15, 1.6, 0, fi=0.02, fo=0.4)
    poser(fx, coup(60, 0.35), boom, 0, None, -12)
    poser(fx, whoosh(0.9, 250, 3000, seed=7), e("toA"), 0, None, -27)
    # 4. B : la coupe ; les couches s'écartent (glissé), se collent (deux « clac » nets), le verre se fend, le film tient
    poser(fx, bande(wh, 200, 8000), B - 0.05, 0, None, -18, fi=0.005, fo=0.1)
    poser(fx, whoosh(0.4, 400, 4000, seed=11), e("sep") - 0.1, 0, None, -20)
    for k, f in (("glue1", 1760), ("glue2", 2093)):
        poser(fx, st(tock(f, 0.05)[:, 0]), e(k), 0, None, -9, fi=0.0003, fo=0.01); poser(fx, coup(140, 0.12), e(k), 0, None, -14)
    poser(fx, bande(tink, 600, 12000), e("crackB") - tink_a, 0, None, -5, fi=0.0005, fo=0.05); poser(fx, craque(0.3, 21), e("crackB"), 0, None, -6)
    # 5. C : le caillou arrive, frappe le pare-brise ; l'étoile court, rien ne tombe
    poser(fx, bande(wh, 300, 9000), C_ - 0.05, 0, None, -20, fi=0.005, fo=0.1)
    poser(fx, st(bande(whoosh(0.45, 600, 8000, seed=13)[:, 0], 600, 8000)) * np.linspace(0.1, 1, int(0.45 * SR))[:, None] ** 3, e("stone") - 0.45, 0, None, -15, fi=0.002, fo=0.002)
    poser(fx, bande(tink, 600, 12000), e("stone") - tink_a, 0, None, -2, fi=0.0005, fo=0.05); poser(fx, craque(0.5, 31), e("stone") + 0.01, 0, None, -7)
    # 6. D, R2 : silence, puis 6 outils = 6 notes de cloche qui montent + « tink » ; le « 0 » coupe net (tok sourd + basse)
    poser(fx, bande(wh, 200, 8000), D - 0.05, 0, None, -20, fi=0.005, fo=0.1)
    gamme = [69, 72, 74, 76, 79, 81]                       # la, do, ré, mi, sol, la : on entend monter le compteur
    for i in range(6):
        t0 = e(f"tool{i + 1}")
        poser(fx, bande(tink, 900, 12000), t0 - tink_a, 0, None, -9, fi=0.0005, fo=0.05)
        poser(fx, craque(0.1, 40 + i), t0, 0, None, -14)
        poser(fx, cloche(NOTE(gamme[i] + 12), 0.9), t0, 0, None, -17 + 0.5 * i)
    z0 = e("zero"); poser(fx, coup(70, 0.4), z0, 0, None, -9); poser(fx, st(tock(330, 0.14)[:, 0]), z0, 0, None, -6, fi=0.0003, fo=0.03)
    u = np.arange(int(0.07 * SR)) / SR; cl_ = norm(bande(np.random.default_rng(5).standard_normal(len(u)), 1000, 5000) * np.exp(-u * 60) * np.minimum(1, u / 0.0008)); poser(fx, st(cl_), z0, 0, None, -4, fi=0.0002, fo=0.02)
    # 7. E : trois « ding » qui montent ; la 3e voiture s'allume (petit scintillement)
    poser(fx, bande(wh, 200, 8000), E - 0.05, 0, None, -22, fi=0.005, fo=0.1)
    for k, mn in (("car1", 84), ("car2", 88), ("car3", 91)): poser(fx, cloche(NOTE(mn), 1.2), e(k), 0, None, -15)
    for j in range(5): poser(fx, cloche(NOTE(96 + 2 * j), 0.4), e("lam") + 0.04 * j, 0, None, -24)
    # 8. F : l'étiquette apparaît (ding), TEMPERED (plus grave), LAMINATED (plus aigu)
    poser(fx, whoosh(0.6, 300, 4000, seed=15), F, 0, None, -24)
    poser(fx, cloche(NOTE(86), 1.3), e("labelOn"), 0, None, -10)
    poser(fx, cloche(NOTE(81), 1.0), e("temp"), 0, None, -12); poser(fx, cloche(NOTE(93), 1.3), e("lami"), 0, None, -10)
    # 9. G : l'appui-tête retombe comme un oreiller (coussin : souffle étouffé 200-2000 Hz, pas de bruitage enfantin)
    u = np.arange(int(0.35 * SR)) / SR; fw = bande(np.random.default_rng(9).standard_normal(len(u)), 150, 1800) * np.exp(-u * 14) * np.minimum(1, u / 0.006)
    poser(fx, whoosh(0.5, 300, 2500, seed=17), e("flop") - 0.5, 0, None, -22); poser(fx, st(norm(fw)), e("flop"), 0, None, -9); poser(fx, coup(80, 0.25), e("flop"), 0, None, -12)
    # 10. A9 (fin du film, sans carton GUIDE : h 16/11)
    poser(fx, st(tock(480)[:, 0]), Hh, 0, None, -15)
    poser(fx, cloche(NOTE(84), 1.0), DUR - 1.3, 0, None, -16); poser(fx, cloche(NOTE(88), 1.2), DUR - 1.15, 0, None, -16)   # après « say? », pas dessus
    # 11. voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, np.zeros_like(musq), vx, amb_db=-5)
    voixm = st(vx) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(fx[i:j]) / vref + 1e-9), 20 * np.log10(rms(musq[i:j]) / vref + 1e-9)
    print("  niveaux (dB par rapport à la voix) : bruitages · musique")
    for nom, a0, a1 in [("coup 1", e("hit1"), e("hit1") + 0.2), ("R1 éclat", boom, boom + 0.4), ("cubes", boom + 0.4, boom + 1.5), ("coup 3", e("hit3"), e("hit3") + 0.2),
                        ("collage", e("glue1"), e("glue2") + 0.15), ("caillou", e("stone"), e("stone") + 0.3), ("6 outils", t1, e("zero")), ("zéro", e("zero"), e("zero") + 0.3),
                        ("1 in 3", e("car1"), e("car3") + 0.4), ("étiquette", e("labelOn"), e("labelOn") + 0.4), ("oreiller", e("flop"), e("flop") + 0.3), ("A9", Hh, DUR - 0.3)]:
        f_, a_ = mes(a0, a1); print(f"  {nom:12s} {f_:6.1f} · {a_:6.1f}")
    env_ = np.abs(vx) > 0.01; i0, i1 = int(0.5 * SR), int((Hh - 0.3) * SR)
    on = moyenne(env_[i0:i1], int(0.3 * SR)) > 0.5
    x = musq[i0:i1]; print(f"  musique sous la voix {20 * np.log10(rms(x[on]) / vref):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on]) / vref):.1f} dB")
    for a0 in (boom - 0.4, t1 - 0.35):
        i, j = int(a0 * SR), int((a0 + 0.3) * SR); print(f"  rupture {a0:5.2f}-{a0 + 0.3:5.2f} s : musique {20 * np.log10(rms(musq[i:j]) / vref + 1e-9):.1f} dB")
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
