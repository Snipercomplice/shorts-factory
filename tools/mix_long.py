#!/usr/bin/env python3
"""Mixage d'une vidéo longue (chaîne FR) : appelé par `mix.py --long` (checkpoints 6.2, 6.3, 6.4).
  python3 tools/mix.py --long episodes_fr/<id> [--musiques DOSSIER] [--sfx sfx.wav] [--bruits bruits.wav] [--sortie mix.wav]

Entrées : `voix.mp3`, `chapitres.json` (chapitres_long.py preparer), `voix_morceaux.json` (blancs de chapitre), et
la musique de chaque chapitre (`script.json` → chapitres[].musique, nom de fichier sans extension du pack Mixkit ;
dossier `--musiques`, sinon SOUND_PACK, sinon /mnt/project-files/son/pack_v1/norm). Une musique Mixkit ou CC0
seulement, licence relue (6.4) ; aucun crédit.
Ce que fait le mixage :
- voix à −16 LUFS ; chaque musique bouclée sur son chapitre, normalisée à −16 LUFS puis posée à MUSIC_DB sous la voix
  (défaut −32 dB, décision de h du 1/11) ; fondu enchaîné de 1,5 s centré dans le blanc entre deux chapitres ;
- dans chaque blanc de chapitre (et avant le 1er mot, après le dernier) la musique monte à SWELL_DB (défaut −20 dB)
  avec des rampes de 0,4 s, puis redescend avant le premier mot (6.3) ;
- bruitages éventuels (`--sfx`, déjà calés sur la vidéo) à −9 dB sous la crête de la voix ;
- ambiances et bruitages déjà dosés par `tools/piste_sons.py` (`--bruits`, référence voix à −16 LUFS) : ajoutés tels quels ;
- gain final pour −14 LUFS intégrés, puis limiteur à −2,5 dBFS (alimiter, ffmpeg ; −1,5 laissait passer −0,8 dBTP de crête vraie, ép. 2 FR 17/11) : crête vraie ≤ −1 dBTP (6.2) ;
  mesure finale ebur128 ; ALERTE si hors −14 ± 0,5 LUFS ou crête > −1 dBTP.
Écrit `mix.wav` (48 kHz stéréo, dans build/<id>_long/) et `mix_rapport.json` dans l'épisode : niveaux mesurés, rapport
musique/voix sur 3 fenêtres de 10 s par chapitre (écart ≤ 2 dB à la consigne), montées présentes."""
import json
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio_lib as A
import long_lib as L

SR = 48000
MUSIC_DB = float(os.environ.get("MUSIC_DB", "-32"))
SWELL_DB = float(os.environ.get("SWELL_DB", "-20"))
RAMP, XFADE = 0.4, 1.5
TARGET, TOL, TP_MAX = -14.0, 0.5, -1.0


def ride(x, ref_db=None, win=1.0, smooth=5, lim=9.0):
    """« Fader » lent : ramène le niveau court terme (fenêtres de 1 s lissées sur ~5 s) vers le niveau médian de la piste,
    à ±9 dB au plus : les intros calmes et les crescendos restent à la consigne sous la voix (6.3)."""
    w = int(win * SR)
    k = max(1, len(x) // w)
    db = 20 * np.log10(np.sqrt(np.mean(x[: k * w].reshape(k, w) ** 2, axis=1) + 1e-10))
    db = np.convolve(np.pad(db, (smooth // 2, smooth // 2), mode="edge"), np.ones(smooth) / smooth, mode="valid")[:k]
    ref = np.median(db) if ref_db is None else ref_db
    g = np.clip(ref - db, -lim, lim)
    gs = np.interp(np.arange(len(x)), (np.arange(k) + 0.5) * w, g)
    return x * 10 ** (gs / 20)


def load_music(path, n):
    x = A.read(path, SR)
    # intro en fondu depuis le silence : on entre dans la piste là où elle atteint son niveau (fenêtres de 1 s)
    w = np.sqrt(np.mean(x[: len(x) // SR * SR].reshape(-1, SR) ** 2, axis=1) + 1e-12)
    db = 20 * np.log10(w)
    ok = np.nonzero(db >= np.median(db) - 4)[0]
    if len(ok) and ok[0] > 0:
        x = x[int(max(0, ok[0] - 0.5) * SR):]
    x = A.normalize(x, SR, -16.0)
    if len(x) < n:
        reps = int(np.ceil(n / len(x)))
        f = int(1.0 * SR)   # boucle : fondu enchaîné de 1 s à chaque raccord
        out = x.copy()
        for _ in range(reps):
            a, b = out[:-f], out[-f:] * np.linspace(1, 0, f) + x[:f] * np.linspace(0, 1, f)
            out = np.concatenate([a, b, x[f:]])
            if len(out) >= n:
                break
        x = out
    x = ride(x[:n])
    return A.normalize(x, SR, -16.0)


def ebur128(path):
    log = subprocess.run(["ffmpeg", "-nostdin", "-v", "info", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    i = re.search(r"Integrated loudness:\s*I:\s*(-?[\d.]+) LUFS", log)
    tp = re.search(r"True peak:\s*Peak:\s*(-?[\d.inf]+) dBFS", log)
    return (float(i.group(1)) if i else None), (float(tp.group(1)) if tp else None)


def main(argv):
    ep_dir = next(a for a in argv if not a.startswith("--") and not os.path.splitext(a)[1])
    opt = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
    s = L.load(ep_dir)
    chap = json.load(open(os.path.join(ep_dir, "chapitres.json"), encoding="utf-8"))["chapitres"]
    mor_p = os.path.join(ep_dir, "voix_morceaux.json")
    mor = json.load(open(mor_p, encoding="utf-8"))["morceaux"] if os.path.exists(mor_p) else []
    v = A.normalize(A.read(os.path.join(ep_dir, "voix.mp3"), SR), SR, -16.0)
    total = max(chap[-1]["fin"], len(v) / SR)
    n = int(round(total * SR))
    v = np.pad(v, (0, max(0, n - len(v))))[:n]
    mdir = opt("--musiques") or os.environ.get("SOUND_PACK") or "/mnt/project-files/son/pack_v1/norm"
    alerts = []
    # ---- musique par chapitre, fondus enchaînés centrés dans les blancs
    music = np.zeros(n, np.float32)
    names = {c["id"]: c.get("musique") for c in s["chapitres"]}
    for k, c in enumerate(chap):
        name = names.get(c["id"])
        if not name:
            alerts.append(f"{c['id']} : pas de musique (script.json → chapitres[].musique)")
            continue
        cands = [os.path.join(mdir, name + e) for e in (".wav", ".mp3", ".flac", ".ogg", "")]
        path = next((p for p in cands if os.path.isfile(p)), None)
        if not path:
            alerts.append(f"{c['id']} : musique « {name} » introuvable dans {mdir}")
            continue
        a = max(0.0, c["debut"] - (XFADE / 2 if k else 0))
        b = min(total, c["fin"] + (XFADE / 2 if k + 1 < len(chap) else 0))
        ia, ib = int(a * SR), int(b * SR)
        seg = load_music(path, ib - ia)
        env = np.ones(ib - ia, np.float32)
        f = int(XFADE * SR)
        if k:
            env[:f] = np.linspace(0, 1, f)
        if k + 1 < len(chap):
            env[-f:] = np.minimum(env[-f:], np.linspace(1, 0, f))
        music[ia:ib] += seg * env
    # ---- gain de la musique : MUSIC_DB sous la voix, SWELL_DB dans les blancs de chapitre, tête et queue
    gain_db = np.full(n, MUSIC_DB, np.float32)
    swells = []
    if mor:
        first, last = mor[0]["debut"], mor[-1]["fin"]
        swells.append((0.0, first))
        for i in range(1, len(mor)):
            if mor[i]["chapitre"] != mor[i - 1]["chapitre"]:
                swells.append((mor[i - 1]["fin"], mor[i]["debut"]))
        swells.append((last, total))
    for a, b in swells:
        ia, ib = int((a + 0.05) * SR), int((b - 0.05) * SR)
        if ib - ia < int(2 * RAMP * SR):
            continue
        r = int(RAMP * SR)
        seg = np.full(ib - ia, SWELL_DB, np.float32)
        seg[:r] = np.linspace(MUSIC_DB, SWELL_DB, r)
        seg[-r:] = np.linspace(SWELL_DB, MUSIC_DB, r)
        gain_db[ia:ib] = np.maximum(gain_db[ia:ib], seg)
    m = music * 10 ** (gain_db / 20)
    mix = v + m
    sfx_p = opt("--sfx")
    if sfx_p:
        sx = A.read(sfx_p, SR)
        sx = np.pad(sx, (0, max(0, n - len(sx))))[:n]
        mix += 10 ** (-9 / 20) * sx / (np.abs(sx).max() + 1e-9) * np.abs(v).max()
    br_p = opt("--bruits")
    if br_p:
        bx = A.read(br_p, SR)
        mix += np.pad(bx, (0, max(0, n - len(bx))))[:n]
    # ---- niveau final : gain pour −14 LUFS, limiteur −1,5 dBFS, mesure
    import pyloudnorm as pyln
    g = TARGET - pyln.Meter(SR).integrated_loudness(np.stack([mix, mix], 1))   # mesuré en stéréo (la mono dupliquée pèse +3 dB)
    mix = mix * 10 ** (g / 20)
    wd = os.path.join(L.ROOT, "build", f"{s['id']}_long")
    os.makedirs(wd, exist_ok=True)
    out = opt("--sortie") or os.path.join(wd, "mix.wav")
    with tempfile.TemporaryDirectory() as td:
        sf.write(f"{td}/a.wav", np.stack([mix, mix], 1).astype(np.float32), SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{td}/a.wav", "-af",
                        "alimiter=limit=0.75:attack=5:release=60:level=disabled", "-c:a", "pcm_s24le", out], check=True)
    lu, tp = ebur128(out)
    # ---- rapport musique / voix (6.3) : 3 fenêtres de 10 s par chapitre, pendant la parole
    rap = []
    for c in chap:
        fins = [m["fin"] for m in mor if m["chapitre"] == c["id"]]   # fenêtres pendant la parole, hors montée finale
        a, b = c["debut"] + c.get("carton", 0) + 1, min([c["fin"] - 1] + [f - 0.5 for f in fins[-1:]])
        if b - a < 10:
            continue
        for k in range(3):
            t0 = a + (b - a - 10) * k / 2
            ia, ib = int(t0 * SR), int((t0 + 10) * SR)
            lv, lm = A.lufs(v[ia:ib], SR), A.lufs(m[ia:ib], SR)
            if np.isfinite(lv) and np.isfinite(lm):
                rap.append({"chapitre": c["id"], "a": round(t0, 1), "voix_lufs": round(lv, 1), "musique_lufs": round(lm, 1), "ecart_db": round(lm - lv, 1)})
    for r in rap:
        if abs(r["ecart_db"] - MUSIC_DB) > 2:
            alerts.append(f"{r['chapitre']} à {L.mmss(r['a'])} : musique à {r['ecart_db']:+.1f} dB de la voix (consigne {MUSIC_DB:+.0f} ± 2)")
    if lu is None or abs(lu - TARGET) > TOL:
        alerts.append(f"niveau {lu} LUFS (attendu {TARGET} ± {TOL})")
    if tp is None or tp > TP_MAX:
        alerts.append(f"crête vraie {tp} dBTP (au plus {TP_MAX})")
    n_sw = len([1 for a, b in swells if b - a >= 2 * RAMP + 0.1])
    json.dump({"lufs": lu, "crete_dbtp": tp, "musique_db": MUSIC_DB, "montee_db": SWELL_DB, "montees": n_sw,
               "rapport_musique_voix": rap, "sortie": out}, open(os.path.join(ep_dir, "mix_rapport.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for a in alerts:
        print("  ALERTE   ", a)
    print(f"{out} : {lu} LUFS, crête {tp} dBTP, musique {MUSIC_DB:+.0f} dB sous la voix, {n_sw} montées, {len(alerts)} ALERTE")
    return 1 if alerts else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
