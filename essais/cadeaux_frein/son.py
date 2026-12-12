#!/usr/bin/env python3
"""Bande-son du Reel « les cadeaux sur la banquette » (essais/cadeaux_frein, en_ep147_giftsbrake). Pour l'instant : l'ouverture
(image clé, première phrase). Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit
(tools/sons_mixkit.py, provenance dans episodes/en_ep147_giftsbrake/sons.json, fichiers dans /mnt/project-files/son/en_ep147_giftsbrake/).
Ici on coupe, filtre, ralentit, pose, mixe.
Partition de l'ouverture : le monde ralentit et s'arrête (un disque qui freine), puis le temps suspendu : un souffle long quand
la caméra avance, une poussière de paillettes, un cœur lent et grave, un tintement de cristal sur « Christmas » ;
après « back seat. », le miaulement du chat, ralenti lui aussi.
  node tools/rendu_html.mjs essais/cadeaux_frein/cle.html muet.mp4 --timeline tl.json
  python3 essais/cadeaux_frein/son.py tl.json mix.wav [fin_de_la_voix_en_s]"""
import sys, os, json, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import SR, lire, bande, ss, rms, db, boucle, poser, ducking

H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(sys.argv[1])); DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
EV = {e["name"]: e["t"] for e in TL["events"]}
SON = "/mnt/project-files/son/en_ep147_giftsbrake"
VOIX = f"{H}/voix/voix_montee.wav"; VOIX_DB = -15
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y
rec = lambda nom: st(lire(f"{SON}/{nom}.wav"))
crete = lambda x: x / (np.abs(x).max() or 1)


def main():
    sortie = sys.argv[2] if len(sys.argv) > 2 else f"{H}/mix.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2))
    # le monde freine : un disque qui ralentit, grave
    poser(fx, crete(bande(rec("ralenti_vinyle"), 40, 3500)), 0.0, 0.0, 2.2, -13, fi=0.005, fo=0.6)
    # le temps suspendu : la caméra avance, un souffle long (ralenti de moitié)
    poser(amb, crete(bande(rec("souffle_tunnel"), 80, 2400)), EV.get("avance", 0.4), 0.0, None, -24, fi=0.8, fo=1.2, vitesse=0.5)
    # la poussière de paillettes, en boucle légère
    p = crete(bande(rec("paillettes"), 1800, None)); p = boucle(p, 0.1, len(p) / SR - 0.1, N) if len(p) < N else p[:N]
    amb += p[:N] * (db(-27) * ss(0.5, 1.8, T))[:, None]
    # le cœur, lent et grave
    c = crete(bande(rec("coeur_lent"), None, 700)); m = np.abs(c).max(1); a = int(np.argmax(m > 0.2)) / SR
    poser(amb, c, 1.0, max(0, a - 0.05), None, -20, fi=0.3, fo=0.5, vitesse=0.8)
    # un tintement de cristal sur « Christmas »
    poser(fx, crete(rec("carillon_cristal")), EV.get("christmas", 1.6), 0.0, 2.4, -19, fo=0.8)
    # le chat, après la phrase : son miaulement, ralenti
    if "chat" in EV: poser(fx, crete(rec("chat_miaou")), EV["chat"], 0.0, None, -15, fo=0.15, vitesse=0.6)
    fin = float(sys.argv[3]) if len(sys.argv) > 3 else None
    vx = lire(VOIX, mono=True)
    if fin: vx = vx[:int(fin * SR)]; vx[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))
    vx = np.pad(vx[:N], (0, max(0, N - len(vx))))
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
