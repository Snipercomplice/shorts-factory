#!/usr/bin/env python3
"""Bande-son du Reel « jusqu'ici » (film.html, en_ep72_sinking), v3 (deux lieux, retour en arrière). Instants = timeline.json exportée par la scène.
Règle son de h (17/11 12:16) : une AMBIANCE de fond qui sublime + des sons NETS sur 2-3 moments clés, jamais un bruitage par geste.
  - ambiance : l'eau contre la carrosserie (Mixkit 1323, passe-bas), bulles basses (Mixkit 3017) ; dans le creux (12,9-17,6 s)
    tout passe « sous l'eau » (Mixkit 1209, passe-bas 400 Hz), la musique se retire ; on entend la respiration (Mixkit 2232, très bas) ;
  - net 1 (0,0 s, avant la voix) : la voiture frappe l'eau (Mixkit 1180 « Jump into the water ») ;
  - net 2 (la révélation du piège, « the glass », 11,28 s) : coup sec du marteau sur le verre (Mixkit 759, le seul choc avant la
    casse, + Mixkit 2183 pour l'éclat 1-5 kHz) ;
  - net 3 (le geste) : clic de l'interrupteur, moteur de vitre (Mixkit 1563), puis l'eau qui s'engouffre (Mixkit 1311 + 1323 fort) ;
  - pic (21,62 s) : on crève la surface (Mixkit 1198), une inspiration (Mixkit 968), la musique part pleinement.
Enregistrements (Mixkit Sound Effects Free License, sans crédit) : /mnt/project-files/son/en_ep72_sinking/ (episodes/en_ep72_sinking/sons.json) ;
musique « Vastness » (Mixkit 292, Stock Music Free License), /mnt/project-files/son/essence/musique/292.mp3.
  python3 essais/eau/son.py sortie.wav"""
import sys, os, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sons_synth import source, nappe_film

S = "/mnt/project-files/son"; P = f"{S}/en_ep72_sinking"; H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline.json")); EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.0
VOIX_DB = -15
haut = lambda x, f=300: bande(x, f, None)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    fx = np.zeros((N, 2)); amb = np.zeros((N, 2))
    R0 = VOIX_DB - 20
    # ambiance : l'eau qui clapote contre la portière (constante, plus forte au début, puis « sous l'eau » dans le creux)
    eau = bande(src(f"{P}/eau_qui_coule.wav"), 60, 2600); eau = boucle(eau, 1.0, 11.0, N, xf=0.6); eau /= rms(eau)
    g_eau = courbe([(0, -80), (0.25, R0 + 4), (1.2, R0 - 3), (e("B"), R0 - 4), (e("D") - 0.3, R0 - 5), (e("D") + 0.4, -80), (e("E") - 0.2, -80), (e("E") + 0.3, R0 - 4), (e("spill") - 0.05, R0 - 4), (e("F"), -80), (DUR, -80)], T)
    amb += eau * g_eau[:, None]
    bu = bande(src(f"{P}/bulles_longues.wav"), 80, 1500); bu = boucle(bu, 0.3, 4.4, N, xf=0.5); bu /= rms(bu)
    amb += bu * courbe([(0, -80), (0.5, R0 - 8), (e("D") - 0.3, R0 - 9), (e("D") + 0.3, -80), (DUR, -80)], T)[:, None]
    # creux : tout passe sous l'eau (grave, étouffé) ; respiration très basse
    sl = bande(src(f"{P}/sous_leau.wav"), 40, 420); sl = boucle(sl, 0.3, 4.8, N, xf=0.6); sl /= rms(sl)
    amb += sl * courbe([(0, -80), (e("D") - 0.2, -80), (e("D") + 0.5, R0 - 3), (e("E") + 0.3, R0 - 4), (e("press") - 0.4, R0 - 10), (e("press") - 0.1, -80), (e("F"), -80), (DUR, -80)], T)[:, None]
    br = bande(src(f"{P}/respiration.wav"), 150, 3000)
    poser(amb, br, e("D") + 0.7, 0.0, 4.6, -9, fi=0.3, fo=0.6)
    # net 1 : la voiture frappe l'eau
    poser(fx, src(f"{P}/plongeon.wav"), e("splash"), 0.0, 1.0, 2, fi=0.001, fo=0.35)
    poser(fx, claque(), e("splash"), 0, None, -4, fi=0.0005, fo=0.05)
    poser(fx, haut(src(f"{P}/vague_eclabousse.wav"), 500), e("splash") + 0.05, 0.0, 0.8, -8, fi=0.002, fo=0.3)
    # trousseau : les clés tintent quand la main tire (ambiance, pas un son net)
    poser(amb, haut(src(f"{P}/cles.wav"), 800), e("pull") - 0.15, 0.1, 1.1, R0 + 12, fi=0.01, fo=0.2)
    # net 2 : le coup du marteau sur le verre (sec, sans casse)
    poser(fx, haut(src(f"{P}/verre_marteau.wav"), 400), e("hit") - 0.004, 0.0, 0.2, 0, fi=0.0003, fo=0.08)
    poser(fx, haut(src(f"{P}/verre_metal.wav"), 1200), e("hit") - 0.006, 0.0, 0.5, -3, fi=0.0003, fo=0.2)
    # l'eau monte sur la vitre (« up here ») : grondement sourd ; retour en arrière : souffle d'eau inversé, puis tout s'étouffe
    poser(amb, bande(src(f"{P}/bulles_profondes.wav"), 60, 900), e("rise"), 0.0, 1.6, R0 + 4, fi=0.15, fo=0.4)
    rv = haut(src(f"{P}/eau_qui_coule.wav"), 400)[int(2.0 * SR):int(2.7 * SR)][::-1].copy()
    poser(fx, rv, e("rew"), 0, None, -8, fi=0.25, fo=0.06)
    # v4 (R26) : avant le geste, les bulles remontent et enflent (17,9-19,1 s), sinon 1,4 s sans voix ni son net
    poser(fx, bande(src(f"{P}/bulles_longues.wav"), 300, 2600), e("E") - 1.2, 0.3, 1.55, -9, fi=0.9, fo=0.04)
    # net 3 : clic de l'interrupteur, moteur de vitre, l'eau qui s'engouffre
    clic = haut(src(f"{S}/en_ep67_epbbrake/interrupteur_tap.wav"), 900)
    poser(fx, clic, e("press") - 0.002, 0, 0.3, 9, fi=0.0003, fo=0.06)
    poser(fx, bande(src(f"{P}/vitre_electrique.wav"), 350, 5000), e("press") + 0.06, 0.15, 1.15, -4 if os.path.exists(f"{P}/vitre_electrique.wav") else -13, fi=0.04, fo=0.15)
    poser(fx, haut(src(f"{P}/eclabousse.wav"), 300), e("spill") - (0.11 if os.path.exists(f"{P}/eclabousse.wav") else 0.004), 0.0, None, -2, fi=0.002, fo=0.3)
    rush = bande(src(f"{P}/eau_qui_coule.wav"), 150, 7000); rush = boucle(rush, 2.0, 11.0, N, xf=0.4); rush /= rms(rush)
    fx += rush * courbe([(0, -80), (e("spill"), -80), (e("spill") + 0.15, R0 + 11), (e("F") + 0.05, R0 + 10), (e("F") + 0.3, -80), (DUR, -80)], T)[:, None]
    # pic : sous l'eau (grave) pendant la remontée, puis on crève la surface ; une inspiration ; l'air libre
    poser(fx, bande(src(f"{P}/bulles_profondes.wav"), 60, 900), e("F"), 0.5, 0.82, -6, fi=0.02, fo=0.08)
    poser(fx, haut(src(f"{P}/vague_eclabousse.wav"), 250), e("surface") - (0.03 if os.path.exists(f"{P}/vague_eclabousse.wav") else 0.004), 0.0, None, 0 if os.path.exists(f"{P}/vague_eclabousse.wav") else 4, fi=0.002, fo=0.4)
    poser(fx, claque(), e("surface") - 0.002, 0, None, 0, fi=0.0005, fo=0.05)
    poser(fx, bande(src(f"{P}/souffle_surpris.wav"), 200, 6000), e("surface") + 0.12, 0.0, 0.8, -6, fi=0.01, fo=0.2)
    eau_libre = bande(src(f"{P}/eau_qui_coule.wav"), 200, 4000); eau_libre = boucle(eau_libre, 3.0, 9.0, N, xf=0.4); eau_libre /= rms(eau_libre)
    amb += eau_libre * courbe([(0, -80), (e("surface"), -80), (e("surface") + 0.3, R0 - 2), (DUR, R0 - 4)], T)[:, None]
    # musique : Vastness en fond ; retirée dans le creux ; part pleinement à la surface
    if os.path.exists(f"{S}/essence/musique/292.mp3"): nappe = lire(f"{S}/essence/musique/292.mp3"); o = int(20 * SR); m = nappe[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0)))
    else: m = nappe_film(N, e("surface")); SYNTH.append("musique")
    m /= rms(m)
    MB = -37
    env = courbe([(0, -80), (1.0, -80), (2.5, MB), (e("D") - 0.4, MB), (e("D") + 0.8, -80), (e("E") + 0.5, -80), (e("F") - 0.2, MB - 6), (e("surface") - 0.05, MB - 2),
                  (e("surface") + 0.25, MB + 13), (DUR - 0.5, MB + 12), (DUR, -55)], T)[:, None]
    musq = m * env
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(musq, amb, vx, amb_db=-8, fx_db=-6)
    # voix : un peu plus basse et plus proche dans le creux (« What actually… »)
    gv = db(courbe([(0, 0), (e("D") + 0.5, 0), (e("D") + 0.9, -3), (e("E") - 0.2, -3), (e("E") + 0.4, 0), (DUR, 0)], T))
    voixm = st(vx * gv) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix = musq + amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    def mes(a0, a1, x): i, j = int(a0 * SR), int(a1 * SR); return 20 * np.log10(rms(x[i:j]) / vref + 1e-9)
    print("  niveaux (dB / voix) : bruitages · ambiance · musique")
    for nom, a0, a1 in [("impact eau", 0.0, 0.5), ("marteau", e("hit"), e("hit") + 0.1), ("clic", e("press"), e("press") + 0.08), ("eau qui entre", e("spill"), e("spill") + 0.8),
                        ("ambiance A", 1.0, 4.0), ("creux", e("D") + 0.5, e("E") - 0.2), ("surface", e("surface"), e("surface") + 0.6)]:
        print(f"  {nom:15s} {mes(a0, a1, fx):6.1f} · {mes(a0, a1, amb):6.1f} · {mes(a0, a1, musq):6.1f}")
    on = moyenne(np.abs(vx) > 0.01, int(0.3 * SR)) > 0.5; i0, i1 = int(1.5 * SR), int((e("D")) * SR)
    x = musq[i0:i1]; print(f"  musique sous la voix (0-12,9 s) {20 * np.log10(rms(x[on[i0:i1]]) / vref + 1e-9):.1f} dB · dans les respirations {20 * np.log10(rms(x[~on[i0:i1]]) / vref + 1e-9):.1f} dB")
    if SYNTH: print(f"  sons de secours (numpy) : {len(set(SYNTH))} sources, banque Mixkit absente")
    ecrire(mix, sortie)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sortie, "-af", "aresample=192000,alimiter=limit=0.45:attack=0.5:release=40:level=disabled,aresample=48000", sortie + ".lim.wav"], check=True)
    shutil.move(sortie + ".lim.wav", sortie); print(sortie)


SYNTH = []


def src(f):
    """L'enregistrement Mixkit s'il est là ; sinon le son de secours fait en numpy (sons_synth.py)."""
    if os.path.exists(f): return lire(f)
    SYNTH.append(os.path.basename(f)); return source(os.path.basename(f))


def st(x): return np.stack([x, x], 1)


def claque(dur=0.12, seed=3):
    """Claquement d'eau maison (bruit filtré 900-6000 Hz, attaque 1 ms, déclin 35 ms) : l'éclat net que les éclaboussures Mixkit n'ont pas."""
    rng = np.random.default_rng(seed); u = np.arange(int(dur * SR)) / SR
    x = bande(rng.standard_normal((len(u), 2)) * 0.5, 900, 6000) * (np.minimum(1, u / 0.001) * np.exp(-u / 0.035))[:, None]
    return x / np.abs(x).max() * 0.7


if __name__ == "__main__":
    main()
