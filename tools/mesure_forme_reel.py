#!/usr/bin/env python3
"""Mesurer la forme d'un Reel image par image : mouvement, images figées, changements visuels, coupes, fin en boucle, son.

Usage :
  python3 tools/mesure_forme_reel.py exports/<id>/<film>_Instagram.mp4      # un film : mesures + repères
  python3 tools/mesure_forme_reel.py --json sortie.json v1.mp4 v2.mp4 ...    # plusieurs films, reprise possible

Repères (étude du 3/12/2026, recherche/2026-12-03_cinematique_virales.md ; médianes de 26 virales, 30 ratées
des mêmes comptes et 21 de nos Reels) :
  mouvement_0_3s       virales 1,12 · ratées 0,45 · nous 0,43  -> viser >= 1,0 (flux optique moyen, px/image à 144x256)
  part_mouvement       virales 0,76 · ratées 0,47 · nous 0,49  (part du temps où quelque chose bouge)
  part_arret           virales 0,05 · ratées 0,19 · nous 0,11  -> viser < 0,05 (part du temps figé)
  changements_par_s    virales 0,92 · ratées 0,86 · nous 0,49  (pics de différence entre images)
  sim_premiere_derniere virales 0,77 · ratées 0,60 · nous 0,19 (> 0,9 = la fin reboucle sur l'ouverture)
Chez nous (21 Reels), mouvement_0_3s suit la rétention (rho 0,64), pas les vues : le sujet reste premier.
La sonie est inutile pour comparer : Instagram ramène tout à -14 LUFS.

Dépendances : ffmpeg, numpy, opencv-python-headless (Apache-2.0), librosa (ISC). Écrit le 3/12/2026.
"""
import cv2, json, sys, subprocess, re, os, tempfile
import numpy as np
import librosa

FPS = 10

def video(p):
    cap = cv2.VideoCapture(p)
    src = cap.get(cv2.CAP_PROP_FPS) or 30
    step = max(1, round(src / FPS))
    frames, hsv = [], []
    i = 0
    while True:
        ok = cap.grab()
        if not ok:
            break
        if i % step == 0:
            ok, f = cap.retrieve()
            if not ok:
                break
            s = cv2.resize(f, (144, 256), interpolation=cv2.INTER_AREA)
            frames.append(cv2.cvtColor(s, cv2.COLOR_BGR2GRAY).astype(np.float32))
            hsv.append(cv2.cvtColor(s, cv2.COLOR_BGR2HSV))
        i += 1
    dt = step / src
    n = len(frames)
    dur = n * dt
    mad = np.array([np.abs(frames[k] - frames[k - 1]).mean() for k in range(1, n)])
    # histogrammes pour les coupes franches
    hists = [cv2.calcHist([h], [0, 1], None, [16, 8], [0, 180, 0, 256]) for h in hsv]
    hists = [cv2.normalize(x, x).flatten() for x in hists]
    hd = np.array([cv2.compareHist(hists[k - 1], hists[k], cv2.HISTCMP_BHATTACHARYYA) for k in range(1, n)])
    cut = (hd > 0.35) | (mad > 28)
    # fusion des coupes à moins de 0,3 s
    cuts = []
    for k in np.where(cut)[0]:
        t = (k + 1) * dt
        if not cuts or t - cuts[-1] > 0.3:
            cuts.append(t)
    # flux optique global : translation, zoom (divergence), part d'images en mouvement
    tx, zoom, mag = [], [], []
    ys, xs = np.mgrid[0:256, 0:144]
    xc, yc = xs - 72, ys - 128
    rr = np.sqrt(xc ** 2 + yc ** 2) + 1e-6
    for k in range(1, n):
        if cut[k - 1]:
            tx.append(0); zoom.append(0); mag.append(0); continue
        fl = cv2.calcOpticalFlowFarneback(frames[k - 1].astype(np.uint8), frames[k].astype(np.uint8), None, 0.5, 3, 15, 3, 5, 1.2, 0)
        u, v = fl[..., 0], fl[..., 1]
        mag.append(float(np.sqrt(u ** 2 + v ** 2).mean()))
        tx.append(float(np.hypot(np.median(u), np.median(v))))
        zoom.append(float(np.median((u * xc + v * yc) / rr)))
    mag, tx, zoom = map(np.array, (mag, tx, zoom))
    moving = mag > 0.25          # quelque chose bouge à l'écran
    cam = (tx > 0.3) | (np.abs(zoom) > 0.15)   # mouvement d'ensemble (caméra : travelling ou zoom)
    # plus long arrêt sur image (rien ne bouge)
    still, run, longest = mad < 0.4, 0, 0
    for s in still:
        run = run + 1 if s else 0
        longest = max(longest, run)
    # « changements visuels » : pics de différence au-dessus d'un seuil bas, espacés d'au moins 0,4 s
    ev, last = [], -9
    sm = np.convolve(mad, np.ones(3) / 3, mode="same")
    for k in range(1, len(sm) - 1):
        if sm[k] > 3 and sm[k] >= sm[k - 1] and sm[k] >= sm[k + 1] and (k - last) * dt >= 0.4:
            ev.append(k * dt); last = k
    H = np.stack(hsv)
    sat, val = H[..., 1].mean() / 255, H[..., 2].mean() / 255
    contrast = float(np.mean([f.std() for f in frames]) / 255)
    third = n // 3 or 1
    seg = lambda a, i: float(np.mean(a[i * third:(i + 1) * third])) if len(a) else 0
    return dict(duree=round(dur, 2), coupes=len(cuts), coupes_par_10s=round(len(cuts) / dur * 10, 2),
                plan_moyen_s=round(dur / (len(cuts) + 1), 2),
                changements_par_s=round(len(ev) / dur, 2),
                part_mouvement=round(float(moving.mean()), 3), part_camera=round(float(cam.mean()), 3),
                part_zoom=round(float((np.abs(zoom) > 0.15).mean()), 3),
                arret_max_s=round(longest * dt, 2), part_arret=round(float(still.mean()), 3),
                mouvement_moyen=round(float(mag.mean()), 3),
                mouvement_tiers=[round(seg(mag, i), 3) for i in range(3)],
                mad_tiers=[round(seg(mad, i), 2) for i in range(3)],
                mouvement_0_3s=round(float(mag[:int(3 / dt)].mean()), 3),
                coupes_0_3s=sum(1 for c in cuts if c < 3),
                saturation=round(float(sat), 3), luminosite=round(float(val), 3), contraste=round(contrast, 3))


def audio(p):
    out = subprocess.run(["ffmpeg", "-nostats", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", out)
    LRA = re.findall(r"LRA:\s+([\d.]+) LU", out)
    w = os.path.join(tempfile.gettempdir(), "_mesure_forme.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-ac", "1", "-ar", "22050", w])
    try:
        y, sr = librosa.load(w, sr=22050, mono=True)
    except Exception:
        return dict(lufs=float(I[-1]) if I else None, son=False)
    if len(y) < sr:
        return dict(lufs=None, son=False)
    on = librosa.onset.onset_detect(y=y, sr=sr, units="time", backtrack=False)
    rms = librosa.feature.rms(y=y)[0]
    silence = float((rms < 0.01).mean())
    # part d'énergie hors bande vocale (≈ bruitages, musique) : > 4 kHz et < 150 Hz
    S = np.abs(librosa.stft(y, n_fft=2048)) ** 2
    f = librosa.fft_frequencies(sr=sr, n_fft=2048)
    tot = S.sum() + 1e-9
    hi, lo = S[f > 4000].sum() / tot, S[f < 150].sum() / tot
    # attaques fortes (bruitages) : flux spectral au-dessus du 95e centile
    oenv = librosa.onset.onset_strength(y=y, sr=sr)
    fortes = librosa.onset.onset_detect(onset_envelope=oenv, sr=sr, units="time", delta=0.3)
    dur = len(y) / sr
    return dict(lufs=float(I[-1]) if I else None, lra=float(LRA[-1]) if LRA else None,
                attaques_par_s=round(len(on) / dur, 2), attaques_fortes_par_s=round(len(fortes) / dur, 2),
                part_silence=round(silence, 3), energie_aigus=round(float(hi), 4), energie_graves=round(float(lo), 4))



def fin_boucle(p):
    """Mouvement des 3 dernières secondes et ressemblance entre la première et la dernière image."""
    cap = cv2.VideoCapture(p); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); fps = cap.get(cv2.CAP_PROP_FPS) or 30
    def fr(i):
        cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, min(n - 1, i))); ok, f = cap.read()
        return cv2.cvtColor(cv2.resize(f, (72, 128)), cv2.COLOR_BGR2GRAY).astype(float) if ok else None
    a, z = fr(2), fr(n - 3)
    last = [x for x in (fr(int(n - 1 - fps * t)) for t in np.arange(0, 3, 0.25)) if x is not None]
    r = dict(mad_fin3s=round(float(np.mean([np.abs(last[i] - last[i + 1]).mean() for i in range(len(last) - 1)])), 2))
    if a is not None and z is not None:
        r["sim_premiere_derniere"] = round(float(np.corrcoef(a.flatten(), z.flatten())[0, 1]), 3)
    return r


REPERES = [("mouvement_0_3s", ">=", 1.0), ("part_arret", "<", 0.05), ("changements_par_s", ">=", 0.85)]


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print(__doc__); sys.exit(1)
    outp = None
    if args[0] == "--json":
        outp, args = args[1], args[2:]
    res = json.load(open(outp)) if outp and os.path.exists(outp) else {}
    for p in args:
        k = os.path.basename(p)[:-4]
        if k in res:
            continue
        try:
            r = video(p); r.update(audio(p)); r.update(fin_boucle(p)); res[k] = r
        except Exception as e:
            print(k, "ERREUR", e, flush=True); continue
        if outp:
            json.dump(res, open(outp, "w"), indent=1)
            print(k, r["mouvement_0_3s"], r["part_arret"], r["changements_par_s"], flush=True)
        else:
            for a in ["duree", "mouvement_0_3s", "part_mouvement", "part_arret", "changements_par_s", "coupes_par_10s",
                      "part_camera", "sim_premiere_derniere", "mad_fin3s"]:
                print(f"{a:22} {r.get(a)}")
            for a, op, v in REPERES:
                ok = r[a] >= v if op == ">=" else r[a] < v
                print(f"repère {a} {op} {v} : {'oui' if ok else 'NON'}")
