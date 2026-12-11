#!/usr/bin/env python3
"""Bande-son du Reel « le sapin et le coffre ouvert », film en un seul décor (essais/sapin_coffre/film2.html, en_ep146_treetrunk).
Règle de h du 3/12 : aucun son de synthèse. Tout vient d'enregistrements Mixkit (tools/sons_mixkit.py, provenance dans
episodes/en_ep146_treetrunk/sons.json, fichiers dans /mnt/project-files/son/en_ep146_treetrunk/). Ici on coupe, filtre, boucle, pose, mixe.
Partition (instants lus dans timeline2.json, écrit par le rendu) :
  la chanson de Noël de l'autoradio est le fil du film : entendue de dehors (étouffée par la tôle) dès 0 s, plus présente quand la
  caméra est à la vitre du conducteur, en avant sur « I blamed that one Christmas song » ; elle tombe d'un coup sur « Then my kid
  went quiet » ; elle revient pleine et chaude au dernier plan (le sapin sur le toit).
  route + moteur + vent d'hiver sous tout le trajet ; le cahot ; le cœur qui cogne sur « pounding » ;
  le souffle quand la caméra file vers le pot, le grondement du pot, le tourbillon sur « back into » ;
  sur « you can't smell » tout s'efface avec la fumée (elle devient invisible, le son aussi) ;
  la page de la notice ; l'arrêt : plus de route, la vitre qui descend, la brise, le bâillement de l'enfant qui se réveille.
  node tools/rendu_html.mjs essais/sapin_coffre/film2.html muet.mp4 --timeline essais/sapin_coffre/timeline2.json \
    && python3 essais/sapin_coffre/son2.py essais/sapin_coffre/mix2.wav
Sans voix/voix2_montee.wav (prise Kore pas encore faite), le mix sort sans voix : épreuve de travail, jamais une sortie."""
import sys, os, json, subprocess
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from son_canvas import SR, lire, bande, ss, rms, db, boucle, poser, ducking, ecrire_musique

H = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{H}/timeline2.json")); TT, C = TL["T"], TL["C"]
EV = {e["name"]: e["t"] for e in TL["events"]}
DUR = TL["dur"]; N = int(SR * DUR); T = np.arange(N) / SR
VOIX_DB = -15
SON = "/mnt/project-files/son/en_ep146_treetrunk"
VOIX = f"{H}/voix/voix2_montee.wav"
st = lambda y: np.stack([y, y], 1) if y.ndim == 1 else y


def rec(nom, mono=False): return lire(f"{SON}/{nom}", mono=mono)


def choc(piste, nom, t, gain, dur=None, lo=None, hi=None, fo=0.08):
    """Un son ponctuel calé sur son attaque, normalisé à sa crête puis posé à `gain` dB."""
    x = st(rec(nom)); m = np.abs(x).max(1); a = int(np.argmax(m > 0.15 * m.max())) / SR
    if lo or hi: x = bande(x, lo, hi)
    x = x / (np.abs(x).max() or 1)
    poser(piste, x, t - 0.005, a, a + dur if dur else None, gain, fi=0.001, fo=fo)


def lit(x, n, depuis=0.0):
    """Une piste continue de n échantillons : bouclée si l'enregistrement est trop court, normalisée en RMS."""
    x = st(x)[int(depuis * SR):]
    x = boucle(x, 0.2, len(x) / SR - 0.2, n) if len(x) < n + int(0.5 * SR) else x[:n]
    x = np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n]
    return x / rms(x)


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else f"{H}/mix2.wav"
    amb = np.zeros((N, 2)); fx = np.zeros((N, 2)); mus = np.zeros((N, 2))
    s7, s8, s9 = C["s7"], C["s8"], C["s9"]
    roule = (1 - ss(s8 - 0.5, s8 + 0.15, T)) + ss(s9 - 0.05, s9 + 0.25, T)            # la voiture roule (tout sauf l'arrêt)
    notice = ss(s7 - 0.05, s7 + 0.15, T) * (1 - ss(s8 - 0.3, s8, T))
    efface = 1 - 0.8 * ss(TT["and"], TT["monoxide"] + 0.1, T) * (1 - ss(s7 - 0.1, s7 + 0.1, T))   # « you can't smell » : tout s'efface
    efface = efface * (1 - 0.5 * ss(TT["then"], TT["then"] + 0.3, T) * (1 - ss(TT["turns"] - 0.3, TT["turns"] + 0.2, T)))   # « my kid went quiet » : le fond se retire aussi
    # ---- la route, le moteur, le vent d'hiver
    route = lit(rec("route.wav"), N)
    amb += bande(route, 60, 4000) * (db(-33) * roule * efface * (1 - 0.6 * notice))[:, None]
    mot = lit(bande(rec("moteur.wav"), 35, 300), N, 2.0)
    amb += mot * (db(-38) * roule * efface * (1 - 0.5 * notice) + db(-44) * (1 - roule))[:, None]      # à l'arrêt : le ralenti, loin
    vent = lit(rec("vent_hiver.wav"), N)
    amb += vent * (db(-34) * roule * efface * (1 - 0.6 * notice) + db(-40) * (1 - roule))[:, None]
    brise = lit(rec("brise_arbres.wav"), N)
    amb += brise * (db(-33) * (1 - roule) * ss(EV["vitre"], EV["vitre"] + 0.8, T))[:, None]             # vitre baissée : l'air du dehors
    # ---- la chanson de Noël de l'autoradio (Mixkit 93), entendue de dehors : étouffée, puis pleine au dernier plan
    ch = lit(rec("chanson_noel.mp3"), N, 5.0)
    pres = ss(TT["halfway"] - 0.3, TT["pounding"], T)                                   # la caméra arrive à la vitre du conducteur
    blame = ss(TT["blamed"] - 0.1, TT["blamed"] + 0.3, T) * (1 - ss(TT["one"] + 0.1, TT["one"] + 0.5, T))
    tait = 1 - ss(TT["then"] - 0.05, TT["then"] + 0.12, T)                              # « Then my kid went quiet » : elle tombe d'un coup
    lvl = (db(-36) + (db(-31) - db(-36)) * pres + (db(-25) - db(-31)) * blame) * tait + db(-45) * (1 - tait) * (1 - ss(TT["turns"] - 0.3, TT["turns"], T))
    mus += bande(ch, 280, 2600) * lvl[:, None]
    fin = ss(s9 - 0.02, s9 + 0.5, T)
    mus += bande(ch, 120, 9000) * (db(-25) * fin)[:, None]
    # ---- le cahot du début (le hayon ficelé qui tape)
    choc(fx, "clac.wav", EV["cahot"], -15, 0.3, hi=1200)
    # ---- le cœur qui cogne
    for k in range(4): choc(fx, "coeur_lent.wav", TT["pounding"] + 0.55 * k + 0.03, -16 - 2 * k, 0.5, hi=900)
    # ---- la caméra file vers le pot : un souffle ; le pot gronde ; le tourbillon sur « back into »
    poser(fx, bande(vent, 300, 3000) / 3, EV["souffle_camera"], 1.0, 1.0 + (TT["exhaust"] - EV["souffle_camera"]), -27, fi=0.9, fo=0.5)
    poser(fx, bande(mot, 40, 240) / 3, TT["exhaust"] - 0.3, 3.0, 3.0 + (TT["and"] - TT["exhaust"]) + 0.6, -17, fi=0.35, fo=0.9)
    choc(fx, "tourbillon.wav", TT["back"] - 0.1, -16, 1.8, fo=0.5)
    # ---- la page de la notice
    choc(fx, "page.wav", s7 + 0.06, -12, 0.8)
    # ---- l'arrêt : la vitre descend, l'enfant se réveille
    choc(fx, "vitre_auto.wav", EV["vitre"], -19, min(1.6, TT["cold"] - EV["vitre"] - 0.2), fo=0.25)
    choc(fx, "baille.wav", TT["cold"] + 0.25, -22, 1.4, fo=0.3)
    # ---- le dernier plan : un tintement à la coupe
    choc(fx, "noel_tons.wav", s9 + 0.02, -24, 2.2, fo=0.8)
    # ---- voix
    ecrire_musique(mus, H)
    amb += mus
    if os.path.exists(VOIX):
        vx = lire(VOIX, mono=True)[:N]; vx = np.pad(vx, (0, N - len(vx)))
        ducking(amb, fx, vx, amb_db=-7, fx_db=-4)
        voixm = np.stack([vx, vx], 1) / 2 ** 0.5 / rms(vx[np.abs(vx) > 0.01]) * db(VOIX_DB)
    else:
        print("ATTENTION : pas de voix (voix/voix2_montee.wav absent), épreuve de travail", file=sys.stderr); voixm = 0
    mix = amb + fx + voixm
    mix[-int(0.4 * SR):] *= np.linspace(1, 0, int(0.4 * SR))[:, None]
    cible = -14 if os.path.exists(VOIX) else -24                                         # sans voix, on ne remonte pas le fond à -14 LUFS
    mix = mix / np.abs(mix).max() * db(-1.5)
    tmp = sortie + ".brut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=mix.astype(np.float64).tobytes(), check=True)
    lufs = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    gain = cible - lufs
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={gain}dB,aresample=192000,alimiter=limit=0.70:attack=0.5:release=40:level=disabled,aresample=48000", sortie], check=True)
    os.remove(tmp); print(sortie, f"(gain {gain:+.1f} dB)")


if __name__ == "__main__":
    main()
