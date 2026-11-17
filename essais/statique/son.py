#!/usr/bin/env python3
"""Bande-son du Reel « statique à la pompe » (film.html). Instants = timeline.json exportée par la scène.
Le son raconte la station de nuit (bourdon des néons, essence qui coule dans le réservoir pendant tout le film), l'intérieur chaud et étouffé
(portière qui se ferme, souffle du chauffage, frottement du tissu, petits crépitements qui montent avec la tension), puis l'étincelle et
le feu éclair au goulot, le retour arrière et le geste calme. v2 : ouverture sur le feu déjà allumé (0 s), ralenti, ◀◀ sur « But » (petite décharge sur la portière, pistolet repris sans bruit d'arc).
Enregistrements Mixkit (Mixkit Sound Effects Free License, sans crédit ; MANIFEST : /mnt/project-files/son/statique/MANIFEST.md) :
statique/src/2967 « Electric static » (étincelles), 2939 « Static electric crackles » (charge qui monte), 1344 « Fast ignition fire »,
817 « Car door close » ; réutilisés : essence/src/3140 (essence qui coule), essence/src/2858 (pistolet), clim/src/1833 (souffle),
pack_v2 (whoosh, clic) ; musique « Vastness » (292) en nappe très basse.
  node tools/rendu_html.mjs essais/statique/film.html x --frames 0 --out /tmp/x --timeline essais/statique/timeline.json
  python3 essais/statique/son.py sortie.wav"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import *

S = "/mnt/project-files/son"; P2 = f"{S}/pack_v2/norm"; Q = f"{S}/statique/src"; H = os.path.dirname(os.path.abspath(__file__))
EV = evenements(f"{H}/timeline.json"); e = lambda k, i=0: EV[k][i]
DUR = json.load(open(f"{H}/timeline.json"))["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DECALAGE = 0.4          # film.html : VD
rng = np.random.default_rng(31)


def frottement(dur, f_osc=2.4, seed=5):
    """Tissu contre tissu : bruit filtré (500-4000 Hz) modulé au rythme du tortillement sur le siège."""
    n = int(dur * SR); u = np.arange(n) / SR; r = np.random.default_rng(seed)
    x = bande(r.standard_normal((n, 2)), 500, 4000)
    env = (0.25 + 0.75 * np.abs(np.sin(np.pi * f_osc * u)) ** 2) * np.clip(u / 0.15, 0, 1) * np.clip((dur - u) / 0.2, 0, 1)
    return norm(x * env[:, None])


def froissement(dur=0.35, seed=8):
    """Téléphone glissé dans la poche : court froissement doux."""
    n = int(dur * SR); u = np.arange(n) / SR; r = np.random.default_rng(seed)
    return norm(bande(r.standard_normal((n, 2)), 900, 6000) * (np.sin(np.pi * u / dur) ** 2)[:, None])


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "mix.wav"
    cutB, cutA, card = e("cutB"), e("cutA"), e("card")
    inB = ((T >= cutB) & (T < cutA)).astype(float)
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    # 1. musique très basse (identité de la série), coupée sous le feu
    mu = lire(f"{S}/essence/musique/292.mp3"); o = int(6 * SR)
    m = mu[o:o + N].copy(); m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
    sp = e("spark")
    amb += m * courbe([(0, -48), (1.0, -40), (sp - 0.2, -40), (sp, -64), (e("rew") + 0.3, -64), (e("ok") + 0.4, -40), (DUR - 0.4, -38), (DUR, -60)], T)[:, None]
    # 2. la station : bourdon des néons (60 Hz + harmoniques) et air froid ; étouffés dans la voiture
    hum = (np.sin(2 * np.pi * 120 * T) + 0.4 * np.sin(2 * np.pi * 240 * T) + 0.2 * np.sin(2 * np.pi * 360 * T)) * 0.5
    air = bande(rng.standard_normal((N, 2)), 150, 2500)[:, 0]
    st = np.stack([hum + air * 3, hum * 0.97 + air * 3], 1); st /= rms(st)
    amb += st * (courbe([(0, -52), (DUR, -52)], T) * (1 - 0.8 * inB))[:, None]
    # 3. l'essence coule dans le réservoir pendant tout le plein (étouffée et plus loin depuis l'habitacle)
    fl = lire(f"{S}/essence/src/3140.wav"); fl = bande(fl, 80, 2200); fl = np.resize(fl / rms(fl), (N, 2))
    flB = bande(fl, 60, 500)
    fx += fl * (db(-34) * (1 - inB))[:, None] + flB * (db(-40) * inB)[:, None]
    # 3 bis. ouverture (v2) : le feu est déjà là à 0 s (souffle de flamme), ralenti, puis retour arrière sur « But »
    fire0 = norm(lire(f"{Q}/1344.wav"))
    poser(fx, bande(fire0, 60, 9000), 0.0, 0.05, 0.6, -8, fi=0.002, fo=0.2)
    poser(fx, bande(fire0, 60, 3000), 0.45, 0.5, 0.5 + e("rewh") - 0.45, -25, fi=0.15, fo=0.4)   # sous la voix : feu étouffé (ralenti)
    poser(fx, norm(bande(norm(lire(f"{P2}/trans_fast_whoosh.wav"))[::-1].copy(), 200, 5000)), e("rewh"), 0, 0.6, -15)
    # 4. A1 : téléphone en poche, autocollant, registre (comptage), « Static. », charges sur le sweat
    poser(fx, froissement(), e("pocket") - 0.3, 0, None, -24, fi=0.02, fo=0.1)
    poser(fx, tock(380, 0.1), e("sign"), 0, None, -20)
    poser(fx, tock(300, 0.14), e("zero"), 0, None, -16)
    clk = norm(lire(f"{P2}/ui_type_soft_click.wav"))
    for k in range(16): poser(fx, clk, e("count") + k * 0.085, 0, 0.08, -32 + k * 0.5, fi=0.001, fo=0.02)
    zap = norm(lire(f"{Q}/2967.wav")); crk = norm(lire(f"{Q}/2939.wav"))
    poser(fx, bande(zap, 800, 9000), e("static"), 0.0, 0.35, -20, fi=0.002, fo=0.1)
    poser(fx, bande(crk, 1500, 9000), e("plus"), 0.0, 1.1, -27, fi=0.05, fo=0.3)
    # 5. B : portière qui se ferme, souffle du chauffage, frottement, crépitements qui montent avec la tension
    poser(fx, norm(lire(f"{Q}/817.wav")), e("seat"), 0, None, -15, fi=0.002, fo=0.2)
    fan = lire(f"{S}/clim/src/1833.wav"); fan = fan / rms(fan); a, b = e("seat") + 0.3, cutA; n = int((b - a) * SR)
    env = np.clip(np.arange(n) / (0.8 * SR), 0, 1) * np.clip((n - np.arange(n)) / (0.1 * SR), 0, 1)
    fx[int(a * SR):int(a * SR) + n] += bande(np.resize(fan, (n, 2)), 100, 3000) * env[:, None] * db(-36)
    r0, r1 = e("rub"), e("volts") + 1.4
    poser(fx, frottement(r1 - r0), r0, 0, None, -24)
    cr = bande(crk, 1500, 9000); seg = np.resize(cr, (int((r1 - r0) * SR), 2)); u = np.arange(len(seg)) / SR
    poser(fx, seg * (np.clip((u - (e("dry") - r0)) / 1.6, 0.08, 1) ** 1.5)[:, None], r0, 0, None, -24, fi=0.1, fo=0.15)
    # 6. C : la portière qui pique
    poser(fx, bande(zap, 600, 10000), e("zap"), 0.0, 0.4, -12, fi=0.001, fo=0.12)
    wh = norm(lire(f"{P2}/trans_fast_whoosh.wav"))
    poser(fx, bande(wh, 200, 5000), e("memo"), 0, 0.5, -26, vitesse=1.1)
    # 7. A2 : l'étincelle au pistolet, le feu éclair au goulot ; ◀◀ ; geste calme
    poser(fx, bande(zap, 500, 11000), sp - 0.01, 0.0, 0.45, -9, fi=0.001, fo=0.12)
    fire = norm(lire(f"{Q}/1344.wav"))
    poser(fx, bande(fire, 60, 9000), e("fire"), 0.0, e("rew") - e("fire") + 0.1, -15, fi=0.005, fo=0.12)
    poser(fx, norm(bande(wh[::-1].copy(), 200, 5000)), e("rew"), 0, 0.6, -15)
    poser(fx, tock(520, 0.12), e("ok"), 0, None, -20)
    poser(fx, bande(crk, 1500, 9000), e("charge2"), 0.0, 0.5, -27, fi=0.05, fo=0.1)
    poser(fx, bande(zap, 900, 9000), e("spark2"), 0.0, 0.25, -17, fi=0.001, fo=0.08)
    poser(fx, norm(lire(f"{S}/essence/src/2858.wav")), e("grab2"), 0, 0.5, -16, fi=0.001)
    poser(fx, tock(480), card, 0, None, -14)
    # 8. voix
    vx = lire(f"{H}/voix/voix_montee.wav", mono=True); vx = np.pad(vx, (int(VOIX_DECALAGE * SR), 0))[:N]; vx = np.pad(vx, (0, N - len(vx)))
    ducking(amb, fx, vx)
    voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(-15)
    mix = amb + fx + voixm
    mix[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    vref = rms(voixm[np.abs(voixm[:, 0]) > 0.003])
    for nom, a0, a1 in [("feu 0 s", 0.0, 0.4), ("feu sous voix", 0.6, 2.0), ("station", 3.2, 5.0), ("portière", e("seat"), e("seat") + 0.4), ("frottement", r0 + 0.2, e("dry")), ("crépit. sec", e("volts"), e("volts") + 1.2),
                        ("zap portière", e("zap"), e("zap") + 0.25), ("étincelle", sp, sp + 0.25), ("feu", e("fire") + 0.2, e("rew")), ("décharge", e("spark2"), e("spark2") + 0.2), ("pistolet", e("grab2"), e("grab2") + 0.3)]:
        i, j = int(a0 * SR), int(a1 * SR)
        print(f"  {nom:13s} bruitages {20 * np.log10(rms(fx[i:j]) / vref + 1e-9):6.1f} dB · ambiance {20 * np.log10(rms(amb[i:j]) / vref + 1e-9):6.1f} dB")
    ecrire(mix, sortie); print(sortie)


if __name__ == "__main__":
    main()
