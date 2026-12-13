#!/usr/bin/env python3
"""Bande-son du Reel « le tête-à-queue rejoué dans la farine » (essais/farine_derapage, en_ep148_flourskid).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (tools/sons_mixkit.py, provenance dans
episodes/en_ep148_flourskid/sons.json, fichiers dans /mnt/project-files/son/en_ep148_flourskid/). Ici on coupe, filtre, pose, mixe.
Partition, calée sur les événements du film (window.timeline) :
  la nuit (0 s à l'interrupteur) : le vent d'hiver, la glissade (du sable qu'on balaie), le choc sourd dans la congère, le tic
  des warnings ; l'interrupteur coupe le vent net : la cuisine, des oiseaux derrière la fenêtre, la farine qui tombe du tamis.
  Sur la table : la voiture prise et reposée (plastique sur bois), poussée dans la farine (un frottement), le tas (choc doux),
  le doigt qui tape la route, le second écart.
  node tools/rendu_html.mjs essais/farine_derapage/film.html muet.mp4 --timeline tl.json
  python3 essais/farine_derapage/son.py tl.json mix.wav"""
import sys, os, json, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import SR, lire, bande, ss, rms, db, boucle, poser, ducking, courbe

H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(sys.argv[1])); DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
EV = {e["name"]: e["t"] for e in TL["events"]}
SON = "/mnt/project-files/son/en_ep148_flourskid"
VOIX = f"{H}/voix/voix_montee.wav"; VOIX_DB = -15
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y
rec = lambda nom: st(lire(f"{SON}/{nom}.wav"))
crete = lambda x: x / (np.abs(x).max() or 1)


def debut(x, seuil=0.12):
    """seconde où le son commence vraiment (pour poser l'attaque sur l'image)"""
    m = np.abs(x).max(1); return int(np.argmax(m > seuil * m.max())) / SR


def coup(piste, nom, t, gain, lo=None, hi=None, vitesse=1.0, fi=0.004, fo=0.08, dur=None):
    x = crete(bande(rec(nom), lo, hi) if (lo or hi) else rec(nom)); d = debut(x)
    poser(piste, x, max(0, t - 0.01), max(0, d - 0.01), None if dur is None else d + dur, gain, fi=fi, fo=fo, vitesse=vitesse)


def main():
    sortie = sys.argv[2] if len(sys.argv) > 2 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2)); e = EV.get
    lum = e("lumiere", 2.7)
    # --- la nuit : le vent ; l'interrupteur le coupe net
    v = crete(bande(rec("vent_hiver"), 100, 5000))
    amb += boucle(v, 0.5, len(v) / SR - 0.5, N, xf=0.8)[:N] * courbe([(0, -19), (lum - 0.02, -18), (lum + 0.03, -70), (DUR, -70)], T)[:, None]
    # --- la cuisine : des oiseaux derrière la fenêtre, très bas
    o = crete(bande(rec("oiseaux_matin"), 900, 9000))[: int(60 * SR)]
    amb += boucle(o, 2.0, 50.0, N, xf=1.0)[:N] * courbe([(0, -70), (lum, -70), (lum + 0.25, -29), (DUR, -29)], T)[:, None]
    # --- la farine qui tombe du tamis : un sable fin, aigu ; la nuit c'est la neige, on ne l'entend presque pas
    f = crete(bande(rec("sable"), 2500, None)); tf, sp, spf = e("tamisfin", 5.7), e("saupoudre", 14.4), e("saupoudrefin", 17.1)
    amb += boucle(f, 0.3, len(f) / SR - 0.3, N, xf=0.3)[:N] * courbe([(0, -44), (lum, -44), (lum + 0.2, -27), (tf, -27), (tf + 0.6, -70), (sp - 0.1, -70), (sp + 0.2, -25), (spf, -25), (spf + 0.5, -70), (DUR, -70)], T)[:, None]

    # --- 1. la nuit dernière
    coup(fx, "sable_glisse", 0.0, -9, lo=150, hi=5000, vitesse=0.85, fo=0.25)
    coup(fx, "chute_sable", e("congere", 0.76), -6, hi=1800, fo=0.3)
    for k in range(8):
        if f"warn{k}" in EV: coup(fx, "tic", EV[f"warn{k}"], -21, hi=3500, dur=0.08); coup(fx, "tic", EV[f"warnoff{k}"], -25, hi=2500, vitesse=0.9, dur=0.08)
    # --- 2. la lumière, la cuisine
    coup(fx, "interrupteur", lum, -7)
    if "prend" in EV: coup(fx, "papier_glisse", EV["prend"] - 0.05, -22, hi=4000, dur=0.35)
    if "pose" in EV: coup(fx, "jouet_pose", EV["pose"], -15, hi=5000, dur=0.22)
    # --- 3. la course rejouée : poussée, l'arrière qui part, le tas
    if "pousseA" in EV: coup(fx, "sable_glisse", EV["pousseA"], -21, lo=300, hi=6000, vitesse=0.7, fi=0.15, fo=0.3)
    if "glisseA" in EV: coup(fx, "sable_glisse", EV["glisseA"], -13, lo=200, hi=6000, vitesse=0.6, fo=0.4)
    if "chocA" in EV: coup(fx, "chute_sable", EV["chocA"] - 0.45, -11, hi=2400, vitesse=1.25, fo=0.25)
    # --- 4. la farine fraîche, la voiture reposée
    if "prend2" in EV: coup(fx, "papier_glisse", EV["prend2"], -22, hi=4000, dur=0.35)
    if "pose2" in EV: coup(fx, "jouet_pose", EV["pose2"], -15, hi=5000, dur=0.22)
    # --- 5. la leçon : l'arrière part à gauche, le doigt tape la route, on braque, le second écart
    if "pousseB" in EV: coup(fx, "sable_glisse", EV["pousseB"], -22, lo=300, hi=6000, vitesse=0.7, fi=0.15, fo=0.3)
    if "glisseB" in EV: coup(fx, "sable_glisse", EV["glisseB"], -14, lo=200, hi=6000, vitesse=0.75, fo=0.4)
    if "tape" in EV: coup(fx, "jouet_pose", EV["tape"], -14, hi=1800, vitesse=0.8, dur=0.15)
    if "braque" in EV: coup(fx, "tic", EV["braque"], -19, hi=3000, vitesse=0.8, dur=0.08); coup(fx, "sable_glisse", EV["braque"] + 0.1, -20, lo=300, hi=6000, vitesse=0.8, fi=0.1, fo=0.4)
    if "retour" in EV: coup(fx, "sable_glisse", EV["retour"], -15, lo=200, hi=6000, vitesse=0.7, fo=0.4)
    if "droit" in EV: coup(fx, "sable_glisse", EV["droit"] + 0.4, -22, lo=300, hi=6000, vitesse=0.6, fi=0.2, fo=0.6)
    # --- 6. le gamin : sa manche glisse sur la table, sa patte se pose
    if "gamin" in EV: coup(fx, "papier_glisse", EV["gamin"] + 0.4, -23, hi=4000, dur=0.35); coup(fx, "jouet_pose", EV["gamin"] + 0.85, -22, hi=1500, vitesse=0.85, dur=0.15)

    vx = lire(VOIX, mono=True); vx = np.pad(vx[:N], (0, max(0, N - len(vx))))
    ducking(amb, fx, vx, amb_db=-6, fx_db=-5)
    mix = amb + fx + np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    mix[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    mix = mix / np.abs(mix).max() * db(-1.5)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    lufs = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={-14 - lufs}dB,aresample=192000,alimiter=limit=0.70:attack=0.5:release=40:level=disabled,aresample=48000", sortie], check=True)
    os.remove(tmp); print(sortie, f"(gain {-14 - lufs:+.1f} dB)")


if __name__ == "__main__":
    main()
