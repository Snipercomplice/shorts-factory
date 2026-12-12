#!/usr/bin/env python3
"""Bande-son du Reel « les cadeaux sur la banquette » (essais/cadeaux_frein, en_ep147_giftsbrake).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (tools/sons_mixkit.py, provenance dans
episodes/en_ep147_giftsbrake/sons.json, fichiers dans /mnt/project-files/son/en_ep147_giftsbrake/). Ici on coupe, filtre,
ralentit, pose, mixe.
Partition, calée sur les événements du film (window.timeline) :
  le temps arrêté (0 s, puis du frein jusqu'au choc de la boîte, puis tout le calcul) : un souffle long ralenti, une poussière
  de paillettes, un cœur lent et grave ; le temps qui court (après la boîte, puis dehors) : presque rien, puis le vent d'hiver.
  Sur ce lit : le disque qui freine, le cristal sur « Christmas », le chat, la bande qu'on rembobine, le coup du frein,
  l'écharpe (un souffle), trois clémentines sur le bonnet (coups doux), la cloche lente sur « fruitcake », le fouet quand
  elle file, le mètre ruban sur « an inch », la tôle sur la planche, la pile qui retombe, une page sur « manual », le choc,
  une carte par étiquette qui sort puis qui se retourne, le coup sourd des quarante livres, la chute, la portière, la voiture qui s'éloigne, le chat.
  node tools/rendu_html.mjs essais/cadeaux_frein/film.html muet.mp4 --timeline tl.json
  python3 essais/cadeaux_frein/son.py tl.json mix.wav"""
import sys, os, json, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import SR, lire, bande, ss, rms, db, boucle, poser, ducking, courbe

H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(sys.argv[1])); DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
EV = {e["name"]: e["t"] for e in TL["events"]}
SON = "/mnt/project-files/son/en_ep147_giftsbrake"
VOIX = f"{H}/voix/voix_montee.wav"; VOIX_DB = -15
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y
rec = lambda nom: st(lire(f"{SON}/{nom}.wav"))
crete = lambda x: x / (np.abs(x).max() or 1)


def debut(x, seuil=0.12):
    """seconde où le son commence vraiment (pour poser l'attaque sur l'image)"""
    m = np.abs(x).max(1); return int(np.argmax(m > seuil * m.max())) / SR


def coup(piste, nom, t, gain, lo=None, hi=None, vitesse=1.0, fi=0.004, fo=0.08):
    x = crete(bande(rec(nom), lo, hi) if (lo or hi) else rec(nom)); d = debut(x)
    poser(piste, x, max(0, t - 0.01), max(0, d - 0.01), None, gain, fi=fi, fo=fo, vitesse=vitesse)


def main():
    sortie = sys.argv[2] if len(sys.argv) > 2 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2)); e = EV.get
    rep, rem, fr, mat, deh = e("repart", 13.2), e("rembobine", 4.95), e("frein", 5.6), e("remonte", 16.2), e("dehors", 28.0)
    # --- le lit du temps arrêté : souffle long, paillettes, cœur ; il se tait quand le temps court
    susp = courbe([(0, -60), (0.5, -60), (1.8, 0), (rem, 0), (rem + 0.15, -18), (fr, -18), (fr + 0.5, 0), (e("gel", 11.5), -2), (rep, -2), (rep + 0.25, -60), (mat, -60), (mat + 1.2, -3), (deh - 0.25, -3), (deh, -60), (DUR, -60)], T)
    s = crete(bande(rec("souffle_tunnel"), 80, 2400)); n2 = int(len(s) / 0.5)
    s2 = np.stack([np.interp(np.arange(n2) * 0.5, np.arange(len(s)), s[:, k]) for k in (0, 1)], 1)     # ralenti de moitié
    amb += boucle(s2, 0.6, len(s2) / SR - 0.8, N, xf=0.6)[:N] * (db(-27) * susp)[:, None]
    p = crete(bande(rec("paillettes"), 1800, None)); amb += boucle(p, 0.1, len(p) / SR - 0.1, N)[:N] * (db(-28) * susp)[:, None]
    c = crete(bande(rec("coeur_lent"), None, 700)); a0 = debut(c, 0.2)
    amb += np.pad(c[int(max(0, a0 - 0.05) * SR):], ((int(1.0 * SR), 0), (0, 0)))[:N] * (db(-21) * susp)[:, None]
    # --- quand le temps court : le vent d'hiver (très bas dedans, présent dehors), le moteur au ralenti
    v = crete(bande(rec("vent_hiver"), 120, 5000))
    amb += boucle(v, 0.5, len(v) / SR - 0.5, N, xf=0.8)[:N] * courbe([(0, -60), (rep + 0.2, -60), (rep + 1.2, -34), (mat, -34), (mat + 0.6, -60), (deh - 0.05, -60), (deh + 0.15, -21), (DUR, -21)], T)[:, None]
    m = crete(bande(rec("depart"), 50, 1200)); dp = e("depart", 30.2)
    amb += boucle(m, 0.5, 4.5, N, xf=0.5)[:N] * courbe([(0, -70), (deh - 0.02, -70), (deh + 0.2, -27), (dp, -27), (dp + 0.3, -70), (DUR, -70)], T)[:, None]

    # --- 1. le tableau arrêté
    poser(fx, crete(bande(rec("ralenti_vinyle"), 40, 3500)), 0.0, 0.0, 2.2, -13, fi=0.005, fo=0.6)
    poser(fx, crete(rec("carillon_cristal")), e("christmas", 1.6), 0.0, 2.4, -19, fo=0.8)
    if "chat" in EV: coup(fx, "chat_miaou", EV["chat"], -18, vitesse=0.6, fo=0.15)
    # --- 2. retour arrière, le frein, l'écharpe, les clémentines
    poser(fx, crete(bande(rec("rembobine"), 150, 7000)), rem, 0.22, 0.22 + (fr - rem) + 0.05, -13, fi=0.03, fo=0.06)
    coup(fx, "coeur_impact", fr, -10, hi=900, fo=0.5); coup(fx, "choc_bois", fr, -17, hi=2500)
    coup(fx, "souffle_court", e("echarpe", 5.7), -19, lo=200, vitesse=0.8)
    for i, (nom, vit) in enumerate((("coup_doux", 1.25), ("coup_doux2", 1.4), ("coup_doux", 1.1))):
        if f"bonk{i + 1}" in EV: coup(fx, nom, EV[f"bonk{i + 1}"], -15, hi=3500, vitesse=vit)
    # --- 3. la boîte : une cloche lente, le fouet, l'arrêt, le mètre, la tôle, la pile
    if "boite" in EV: poser(fx, crete(bande(rec("cloche_noel"), None, 2500)), EV["boite"] + 0.45, 0.0, 3.0, -21, fi=0.01, fo=1.5, vitesse=0.5)
    if "file" in EV:
        x = crete(rec("fouet")); pk = int(np.argmax(np.abs(x).max(1))) / SR; poser(fx, x, max(0, EV["file"] + 0.3 - pk), 0.0, None, -12, fi=0.05, fo=0.1)
    if "gel" in EV: poser(fx, crete(bande(rec("ralenti_vinyle"), 60, 3000)), EV["gel"] - 0.05, 0.9, 1.9, -17, fi=0.02, fo=0.5)
    if "pouce" in EV: coup(fx, "metre", EV["pouce"], -15)
    coup(fx, "souffle_court", rep - 0.05, -20, lo=300)
    if "cogne" in EV: coup(fx, "tole", EV["cogne"], -11, fo=0.4); coup(fx, "choc_bois", EV["cogne"], -9)
    if "tombe" in EV: coup(fx, "pile_tombe", EV["tombe"] - 0.15, -15, fo=0.4); coup(fx, "chute", EV["tombe"], -19, hi=1800, fo=0.3)
    # --- 4. le calcul : une page, tout remonte, le choc, une carte par étiquette
    if "page" in EV: coup(fx, "page", EV["page"], -17)
    poser(fx, crete(rec("carillon_cristal")), mat + 0.3, 0.0, 2.4, -22, fo=0.9, vitesse=0.75)
    if "choc" in EV: coup(fx, "coeur_impact", EV["choc"], -7, hi=1400, fo=0.8); coup(fx, "chute", EV["choc"], -13, hi=2500, fo=0.3)
    k = 0
    while f"etiq{k}" in EV:      # chaque étiquette qui sort : une carte, tout bas
        coup(fx, "carte", EV[f"etiq{k}"], -20); k += 1
    k = 0
    while f"poids{k}" in EV:
        coup(fx, "carte", EV[f"poids{k}"] - 0.1, -15); coup(fx, "coup_doux", EV[f"poids{k}"], -19, hi=600, vitesse=0.7 - 0.02 * k); k += 1
    # --- 5. quarante livres
    if "quarante" in EV:
        coup(fx, "carte", EV["quarante"] - 0.1, -13); coup(fx, "coeur_impact", EV["quarante"], -6, hi=1000, vitesse=0.7, fo=1.0)
        poser(fx, crete(bande(rec("cloche_noel"), None, 1800)), EV["quarante"], 0.0, 2.0, -20, fi=0.01, fo=1.0, vitesse=0.45)
    if "lache" in EV: coup(fx, "souffle_court", EV["lache"], -19, lo=300, vitesse=1.2)
    # --- 6. dehors : la chute, le hayon, le départ, le chat
    coup(fx, "chute", deh, -8, fo=0.4); coup(fx, "tole", deh, -17, fo=0.3)
    if "hayon" in EV: coup(fx, "souffle_court", EV["hayon"] + 0.15, -20, hi=3000, vitesse=0.8)
    if "claque" in EV: coup(fx, "portiere", EV["claque"], -8, fo=0.3)
    if "depart" in EV:
        x = crete(bande(rec("passage"), 60, 6000)); pk = int(np.argmax(np.abs(x).max(1))) / SR; poser(fx, x, EV["depart"], max(0, pk - 0.25), None, -15, fi=0.25, fo=1.2)
    if "chatfin" in EV: coup(fx, "chat_miaou2", EV["chatfin"], -14, fo=0.1)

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
