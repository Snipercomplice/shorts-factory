#!/usr/bin/env python3
"""Les oreilles de Claude : contrôle mesuré de la bande-son d'un film exporté, avant de le montrer à h.
Claude n'entend pas ; ce script transforme le son en chiffres et en une image que Claude lit (carte), puis, en option, fait
écouter le mix par Gemini avec des questions fermées. Il dit où le son est faux ou plat ; l'oreille de h reste le juge final.

Usage :
  python3 tools/ecoute_mix.py film.mp4 --timeline essais/<film>/timeline.json --impacts whump,hit \\
          --voix essais/<film>/voix/voix_montee.wav --decalage 0.3 --carte /tmp/carte.png [--json rapport.json]
  options : --sons "12.32:whump" "23.74:impact"   instants à la place de (ou en plus de) --timeline
            --sync brush1,brush2,...                événements de la timeline dont le son doit tomber à l'image près
                                                    (par défaut : ceux de --impacts ; « tous » = toute la timeline)
            --silences 11.8-12.3                     plages qui doivent s'entendre comme un silence
            --gemini [--reference pince.mp4:3.2] [--passes 2] [--telephone]
                                                    écoute par Gemini (quota gratuit : 1 appel par passe)
            --reperes "3.9-5.0:souffle" --question "…"  ancien usage, toujours accepté (passe à Gemini)

Ce qu'il mesure (sans réseau, numpy + ffmpeg seulement) :
  1. Global : sonie intégrée (LUFS), crête vraie (dBTP) et plage (LRA) par ebur128 ; échantillons écrêtés.
     BLOQUANT si crête vraie > −1 dBTP ou écrêtage (défaut technique mesurable, leçons A2).
  2. Haut-parleur de téléphone : tout est aussi mesuré à travers un filtre « téléphone » (passe-haut 4e ordre à 350 Hz,
     passe-bas 14 kHz ; approximation d'un haut-parleur de smartphone, qui ne joue presque rien sous 200 Hz).
     Un choc dont l'énergie vit sous 300 Hz est puissant au casque et PLAT au téléphone.
  3. Synchronisation : attaques détectées (flux spectral 300 Hz-12 kHz, trames de 10 ms) ; pour chaque événement, écart entre
     l'image et l'attaque la plus proche, en images. Alerte : son en avance de plus de 45 ms ou en retard de plus de 125 ms
     (seuils de détection ITU-R BT.1359) ; pour un impact, plus d'une image d'écart. Précision vérifiée sur des chocs
     synthétiques posés dans un mix réel : 0 ms quand l'attaque est isolée ; deux attaques à moins de 30 ms se confondent.
  4. Impacts : appelle tools/mesure_impact.py (critères et seuils du point 10 « Impact » de film-canvas, définis là-bas
     seulement) et ajoute ce qu'il ne mesure pas : contraste dans la bande téléphone (pic 10 ms contre les 0,4 s d'avant),
     part de l'énergie du choc que le téléphone joue (> 300 Hz), temps d'attaque, choc écrasé par le limiteur
     (pic collé au plafond du fichier et facteur de crête faible).
  5. Voix contre fond (avec --voix) : la voix seule est recalée dans le mix (corrélation, gain par moindres carrés) puis
     soustraite ; le reste = musique + ambiances + bruitages. Niveau du fond sous la voix et dans les respirations, seconde
     par seconde. Cibles de h (16/11 17:22) : musique ≈ −20 dB sous la voix, audible dans les respirations (≈ −14 dB).
     Vérifié sur le Reel neige sur le toit contre les pistes séparées de son.py (écart ≤ 1,5 dB, voir LISEZMOI en bas).
  6. Silences : profondeur de chaque plage --silences par rapport au niveau médian du film.
  7. Carte (--carte) : spectrogramme en fréquences logarithmiques, niveau plein et téléphone, voix et fond, attaques,
     événements nommés ; plus un zoom de 3 s autour de chaque impact. Claude la lit avec l'outil Read.

Sorties : texte sur stdout, --json rapport complet. Code de sortie : 0 rien à signaler, 1 au moins un point À REVOIR,
3 au moins un BLOQUANT, 2 erreur. Les seuils À REVOIR sont provisoires (calés le 16/11 sur la pince, aimée de h, contre la
neige sur le toit, jugée plate) : un seuil se change au vu d'un nouveau cas, en le notant dans lecons_archive.md.

Gemini (--gemini) : envoie l'audio (MP3 mono 96 kb/s, inline) à gemini-3.5-flash avec des questions fermées par temps fort
(audible ? plus fort que la voix ? reconnaissable ? le silence d'avant se sent-il ?) et une réponse JSON. --reference
film.mp4:t ajoute un 2e audio et demande une comparaison A/B des chocs (un jugement relatif est plus stable qu'une note).
--passes 2 relance la même question pour mesurer l'accord. Consultatif : sur un mix inchangé, Gemini s'est contredit
d'un passage à l'autre (13/11) ; seules les réponses identiques sur toutes les passes sont rapportées comme stables.
Quota gratuit : 20 requêtes/jour pour gemini-3.5-flash, partagées par tout le projet (lecture aveugle, juges) ; un 429
« per day » ne se réessaie pas. Clé jamais dans le code : en-tête x-goog-api-key injecté par le proxy dans le cloud, ailleurs GEMINI_API_KEY.
"""
import argparse, base64, json, os, re, subprocess, sys, time, urllib.error, urllib.request
import numpy as np

SR = 48000
HOP = 480            # 10 ms
ICI = os.path.dirname(os.path.abspath(__file__))


# ───────────────────────────── lecture et filtres ─────────────────────────────
def lire(f, mono=True, debut=0.0):
    """Mono = moyenne des canaux (ffmpeg -ac 1 additionne, ce qui fausse les dBFS)."""
    raw = subprocess.check_output(["ffmpeg", "-nostdin", "-v", "error"] + (["-ss", str(debut)] if debut else []) +
                                  ["-i", f, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"])
    x = np.frombuffer(raw, np.float32).astype(np.float64).reshape(-1, 2)
    return x.mean(1) if mono else x


def fps_video(f):
    try:
        r = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                                     "-of", "csv=p=0", f]).decode().strip()
        a, b = r.split("/"); return int(a) / int(b)
    except Exception:
        return 30.0


def filtre_fft(x, gain_f):
    n = len(x); m = 1 << (n - 1).bit_length()
    X = np.fft.rfft(x, n=m); f = np.fft.rfftfreq(m, 1 / SR)
    return np.fft.irfft(X * gain_f(f), n=m)[:n]


def telephone(f):
    """Haut-parleur de smartphone, ordre de grandeur : passe-haut Butterworth 4e ordre 350 Hz, passe-bas 2e ordre 14 kHz."""
    f = np.maximum(f, 1e-3)
    return 1 / np.sqrt(1 + (350 / f) ** 8) / np.sqrt(1 + (f / 14000) ** 4)


def env_db(x, n=HOP):
    m = len(x) // n
    return 20 * np.log10(np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-9)


def ebur128(f):
    out = subprocess.run(["ffmpeg", "-nostdin", "-v", "info", "-i", f, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    tail = out[out.rfind("Summary:"):]
    g = lambda k: (lambda m: float(m.group(1)) if m else None)(re.search(k + r":\s*(-?[\d.]+|-inf)", tail))
    return {"lufs": g("I"), "lra": g("LRA"), "crete_vraie_dbtp": g("Peak")}


# ───────────────────────────── spectre et attaques ─────────────────────────────
def stft_mag(x, n=1024):
    pad = np.pad(x, (n // 2, n // 2))
    k = (len(pad) - n) // HOP + 1
    idx = np.arange(n)[None, :] + HOP * np.arange(k)[:, None]
    return np.abs(np.fft.rfft(pad[idx] * np.hanning(n), axis=1)), np.fft.rfftfreq(n, 1 / SR)


def attaques(mag, freqs):
    """Flux spectral (300 Hz-12 kHz, log) → (temps des attaques, force en écarts robustes, courbe)."""
    b = (freqs >= 300) & (freqs <= 12000)
    L = np.log1p(1000 * mag[:, b])
    flux = np.r_[0, np.maximum(0, np.diff(L, axis=0)).sum(1)]
    w = 100                                                  # 1 s
    pad = np.pad(flux, (w // 2, w // 2), mode="edge")
    win = np.lib.stride_tricks.sliding_window_view(pad, w + 1)[:len(flux)]
    med = np.median(win, 1); mad = np.median(np.abs(win - med[:, None]), 1) + 1e-6
    z = (flux - med) / (1.4826 * mad)
    pics = [i for i in range(2, len(z) - 2) if z[i] > 4 and z[i] == z[max(0, i - 3):i + 4].max()]
    return np.array(pics) * HOP / SR, z[pics] if pics else np.array([]), z


# ───────────────────────────── voix contre fond ─────────────────────────────
def separer_voix(mix, voix, decalage):
    """Recale la voix seule dans le mix (corrélation d'enveloppes puis d'échantillons), gain par moindres carrés,
    soustraction. Renvoie (voix_dans_le_mix, fond, décalage trouvé, gain)."""
    e = lambda s: np.sqrt(np.convolve(s ** 2, np.ones(240) / 240, "same")[::240])        # 5 ms
    em, ev = e(mix), e(voix)
    best, d0 = -1, int(decalage * 200)
    for d in range(max(0, d0 - 100), d0 + 101):                                         # ± 0,5 s
        n = min(len(em) - d, len(ev))
        if n <= 0: continue
        c = np.dot(em[d:d + n], ev[:n]) / (np.linalg.norm(em[d:d + n]) * np.linalg.norm(ev[:n]) + 1e-12)
        if c > best: best, dbest = c, d
    s0 = dbest * 240
    bestc, sfin = -np.inf, s0
    seg = slice(0, min(len(voix), SR * 8))
    for s in range(max(0, s0 - 240), s0 + 241, 4):
        n = min(len(mix) - s, seg.stop)
        c = np.dot(mix[s:s + n], voix[:n])
        if c > bestc: bestc, sfin = c, s
    v = np.zeros_like(mix); n = min(len(mix) - sfin, len(voix)); v[sfin:sfin + n] = voix[:n]
    act = np.abs(v) > 0.01 * np.abs(v).max()
    g = np.dot(mix[act], v[act]) / np.dot(v[act], v[act])
    # gain local par fenêtres de 1 s (le limiteur et loudnorm dynamique font varier le gain de la voix dans le temps)
    w = SR; gl = np.full(len(mix) // w + 1, g)
    for k in range(len(gl)):
        s_ = slice(max(0, k * w - w // 2), (k + 1) * w + w // 2); vv = np.dot(v[s_], v[s_])
        if vv > 0.05 * np.dot(v[act], v[act]) / max(1, act.sum()) * w: gl[k] = np.clip(np.dot(mix[s_], v[s_]) / vv, 0.5 * g, 1.5 * g)
    gs = np.interp(np.arange(len(mix)), np.arange(len(gl)) * w + w // 2, gl)
    return gs * v, mix - gs * v, sfin / SR, g


# ───────────────────────────── carte (image) ─────────────────────────────
PAL = np.array([[13, 8, 35], [60, 15, 110], [140, 35, 105], [215, 75, 60], [250, 160, 30], [252, 250, 190]], float)


def couleur(v):
    v = np.clip(v, 0, 1) * (len(PAL) - 1); i = np.minimum(v.astype(int), len(PAL) - 2); u = (v - i)[..., None]
    return (PAL[i] * (1 - u) + PAL[i + 1] * u).astype(np.uint8)


def spectro_log(mag, freqs, rows=110, fmin=50, fmax=16000):
    edges = np.geomspace(fmin, fmax, rows + 1); S = np.zeros((rows, mag.shape[0]))
    for r in range(rows):
        b = (freqs >= edges[r]) & (freqs < edges[r + 1])
        S[r] = mag[:, b].mean(1) if b.any() else mag[:, np.argmin(np.abs(freqs - edges[r]))]
    S = 20 * np.log10(S + 1e-7); top = np.percentile(S, 99.5)
    return (np.clip((S - (top - 70)) / 70, 0, 1))[::-1], edges


def carte(png, dur, mag, freqs, Lf, Lt, Lv, Lb, att, evs, impacts, silences, titre):
    from PIL import Image, ImageDraw, ImageFont
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
        petit = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 11)
    except Exception:
        font = petit = ImageFont.load_default()
    W, G = 1800, 60                                  # largeur utile, marge gauche
    px = lambda t: G + int(t / dur * W)
    S, edges = spectro_log(mag, freqs)
    spec = Image.fromarray(couleur(S)).resize((W, 220), Image.BILINEAR)
    Hs, He, Hv = 220, 170, 120
    zoom_h = 230 if impacts else 0
    H = 30 + Hs + 10 + He + 10 + (Hv + 10 if Lv is not None else 0) + 70 + zoom_h
    im = Image.new("RGB", (G + W + 20, H), (250, 250, 247)); d = ImageDraw.Draw(im)
    d.text((G, 8), titre, fill=(20, 20, 20), font=font)
    y0 = 30; im.paste(spec, (G, y0))
    for f in (100, 300, 1000, 3000, 10000):
        yy = y0 + int((1 - np.log(f / 50) / np.log(16000 / 50)) * Hs)
        d.line([(G - 6, yy), (G, yy)], fill=(0, 0, 0)); d.text((4, yy - 7), f"{f if f < 1000 else str(f // 1000) + 'k'} Hz", fill=(0, 0, 0), font=petit)
    y300 = y0 + int((1 - np.log(300 / 50) / np.log(16000 / 50)) * Hs)
    d.line([(G, y300), (G + W, y300)], fill=(120, 220, 255))
    d.text((G + W - 330, y300 + 2), "sous cette ligne : presque muet au téléphone", fill=(120, 220, 255), font=petit)

    def courbe(y, h, series, lo, hi, label):
        d.rectangle([G, y, G + W, y + h], outline=(180, 180, 180))
        for v in range(int(np.ceil(lo / 10) * 10), int(hi) + 1, 10):
            yy = y + h - int((v - lo) / (hi - lo) * h); d.line([(G, yy), (G + W, yy)], fill=(232, 232, 232))
            d.text((10, yy - 7), f"{v}", fill=(90, 90, 90), font=petit)
        for s, col, nom in series:
            if s is None: continue
            n = len(s); xs = G + np.arange(n) / n * W
            k = max(1, n // W); s2 = s[:n // k * k].reshape(-1, k).max(1); xs = xs[:n // k * k:k]
            ys = y + h - (np.clip(s2, lo, hi) - lo) / (hi - lo) * h
            d.line(list(zip(xs.tolist(), ys.tolist())), fill=col, width=2 if "téléphone" in nom or "voix" in nom else 1)
        lx = G + 8
        for s, col, nom in series:
            if s is None: continue
            d.rectangle([lx, y + 4, lx + 12, y + 14], fill=col); d.text((lx + 16, y + 2), nom, fill=(30, 30, 30), font=petit); lx += 24 + 7 * len(nom)
        d.text((G + W - 200, y + 2), label, fill=(90, 90, 90), font=petit)

    y1 = y0 + Hs + 10
    courbe(y1, He, [(Lf, (170, 170, 170), "niveau plein (10 ms)"), (Lt, (220, 90, 20), "niveau téléphone")], -60, 0, "dBFS")
    y2 = y1 + He + 10
    if Lv is not None:
        courbe(y2, Hv, [(Lv, (30, 90, 200), "voix"), (Lb, (20, 150, 70), "fond (musique+ambiance+bruitages)")], -60, -5, "dBFS, 100 ms")
        y2 += Hv + 10
    # axe du temps, attaques, événements
    for s in range(int(dur) + 1):
        d.line([(px(s), y0), (px(s), y2)], fill=(255, 255, 255) if s % 5 else (255, 255, 0), width=1)
        d.text((px(s) - 4, y2 + 2), str(s), fill=(0, 0, 0), font=petit)
    for a, b in silences:
        d.rectangle([px(a), y2 + 16, px(b), y2 + 22], fill=(120, 120, 120))
    for t in att:
        d.line([(px(t), y2 + 24), (px(t), y2 + 32)], fill=(0, 0, 0))
    lane = 0
    for t, nom in sorted(evs):
        col = (200, 0, 0) if nom in impacts else (40, 40, 160)
        d.line([(px(t), y1), (px(t), y1 + He)], fill=col)
        d.text((px(t) + 2, y2 + 34 + 12 * (lane % 3)), nom, fill=col, font=petit); lane += 1
    # zooms de 3 s autour des impacts
    if impacts:
        yz = y2 + 72; zw = min(440, (W - 20) // max(1, len(impacts)))
        for k, (t, nom) in enumerate([(t, n) for t, n in sorted(evs) if n in impacts]):
            a, b = max(0, t - 1.5), min(dur, t + 1.5); i, j = int(a * 100), int(b * 100)
            x0 = G + k * (zw + 10)
            sub = Image.fromarray(couleur(S[:, int(a / dur * S.shape[1]):int(b / dur * S.shape[1])])).resize((zw, 130), Image.BILINEAR)
            im.paste(sub, (x0, yz + 16)); d.text((x0, yz), f"{nom} {t:.2f} s (± 1,5 s)", fill=(200, 0, 0), font=font)
            for s, col in ((Lf[i:j], (150, 150, 150)), (Lt[i:j], (220, 90, 20))):
                if len(s) < 2: continue
                xs = x0 + np.arange(len(s)) / len(s) * zw; ys = yz + 150 + 60 - (np.clip(s, -60, 0) + 60) / 60 * 60
                d.line(list(zip(xs.tolist(), ys.tolist())), fill=col, width=2)
            xm = x0 + int((t - a) / (b - a) * zw); d.line([(xm, yz + 16), (xm, yz + 212)], fill=(255, 0, 0))
    im.save(png)


# ───────────────────────────── Gemini ─────────────────────────────
def gemini(parts, schema=None, modele="gemini-3.5-flash"):
    body = {"contents": [{"parts": parts}]}
    if schema: body["generationConfig"] = {"responseMimeType": "application/json"}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{modele}:generateContent"
    for essai in range(5):
        try:
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json",
                                         "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")})
            r = json.load(urllib.request.urlopen(req, timeout=150))
            return "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"]), r.get("usageMetadata", {})
        except urllib.error.HTTPError as e:
            corps = e.read()
            if e.code == 429 and b"PerDay" in corps:
                raise SystemExit("Gemini : quota gratuit du jour épuisé (20 requêtes/jour/modèle) ; les mesures ci-dessus restent valables")
            if e.code in (429, 500, 502, 503) and essai < 4:
                time.sleep(6 * (essai + 1)); continue
            raise SystemExit(f"Gemini {e.code} : {corps[:300]!r}")


def mp3_b64(f, tel=False):
    af = ["-af", "highpass=f=350:poles=2,highpass=f=350:poles=2,lowpass=f=14000"] if tel else []
    return base64.b64encode(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-vn", "-ac", "1"] + af +
                                           ["-b:a", "96k", "-f", "mp3", "-"], capture_output=True, check=True).stdout).decode()


CONSIGNE = """You are a professional film sound mixer checking the soundtrack of a short animated Instagram Reel before release.
The listener is on a phone. Listen to the whole audio. Answer ONLY with JSON, in French, no prose outside JSON.
Do not invent sounds: if you are unsure, answer "incertain". Times are in seconds from the start of the audio.
Schema:
{"temps_forts": [{"t": <number>, "nom": "<cue name>", "audible": "oui|non|incertain",
  "force_par_rapport_voix": "inaudible|bien_plus_faible|plus_faible|egal|plus_fort|bien_plus_fort",
  "percutant": "oui|moyen|plat", "reconnaissable": "oui|non|incertain", "silence_avant_ressenti": "oui|non|sans_objet",
  "ce_que_j_entends": "<max 15 words>"}],
 "musique_couvre_la_voix": [{"de": <s>, "a": <s>}], "musique_audible_dans_les_pauses": "oui|non|incertain",
 "saturation_ou_clic": [{"t": <s>, "quoi": "<max 8 words>"}], "moment_le_plus_plat": {"t": <s>, "pourquoi": "<max 15 words>"},
 "son_enfantin_ou_cartoon": [{"t": <s>, "quoi": "<max 8 words>"}]}
Cues (time: name: intended sound):
"""

CONSIGNE_AB = """You hear two soundtracks of short animated Reels: audio A (reference, liked by the producer) then audio B (new).
Compare impact moments as a film sound mixer listening on a phone. Answer ONLY with JSON, in French.
Reference hit in A at {ta:.2f} s ({na}). For each cue of B below, compare its punch to A's reference hit.
Schema: {{"comparaisons": [{{"t": <number>, "nom": "<cue>", "par_rapport_a_A": "bien_moins|moins|pareil|plus|bien_plus",
  "pourquoi": "<max 15 words: attack, weight, contrast, silence before>"}}], "B_global_plus_plat_que_A": "oui|non|incertain"}}
Cues of B:
"""


def ecoute_gemini(a, cues, rapport):
    parts_txt = "\n".join(f"- {t:.2f} s: {n}" for t, n in cues) + "".join(f"\n- {r}" for r in a.reperes)
    if a.question: parts_txt += f"\nExtra question (answer in a field \"reponse_libre\"): {a.question}"
    son = mp3_b64(a.media, a.telephone)
    passes, usage = [], 0
    for p in range(a.passes):
        txt, u = gemini([{"text": CONSIGNE + parts_txt}, {"inline_data": {"mime_type": "audio/mp3", "data": son}}], schema=True, modele=a.modele)
        usage += u.get("totalTokenCount", 0)
        try: passes.append(json.loads(txt))
        except json.JSONDecodeError: passes.append({"brut": txt})
    out = {"passes": passes, "tokens": usage}
    # stabilité : une réponse n'est retenue que si elle est identique sur toutes les passes
    stables = []
    if all("temps_forts" in p for p in passes):
        for i, (t, n) in enumerate(cues):
            rep = [next((x for x in p["temps_forts"] if abs(float(x.get("t", -99)) - t) < 0.6), None) for p in passes]
            if None in rep: continue
            for k in ("audible", "force_par_rapport_voix", "percutant", "silence_avant_ressenti"):
                vals = {r.get(k) for r in rep}
                stables.append((t, n, k, vals.pop() if len(vals) == 1 else "INSTABLE " + "/".join(sorted(map(str, vals)))))
    out["stables"] = stables
    if a.reference:
        ref, _, tr = a.reference.rpartition(":"); tr = float(tr)
        txt, u = gemini([{"text": CONSIGNE_AB.format(ta=tr, na="reference hit") + parts_txt},
                         {"text": "Audio A:"}, {"inline_data": {"mime_type": "audio/mp3", "data": mp3_b64(ref, a.telephone)}},
                         {"text": "Audio B:"}, {"inline_data": {"mime_type": "audio/mp3", "data": son}}], schema=True, modele=a.modele)
        out["tokens"] += u.get("totalTokenCount", 0)
        try: out["ab"] = json.loads(txt)
        except json.JSONDecodeError: out["ab"] = {"brut": txt}
    rapport["gemini"] = out
    print(f"\n== Écoute Gemini ({a.modele}, {a.passes} passe(s){', filtre téléphone' if a.telephone else ''}, {out['tokens']} tokens) — CONSULTATIF")
    if stables:
        for t, n, k, v in stables: print(f"  {t:6.2f} s {n:12s} {k:24s} {v}")
    for p in passes[:1]:
        for k in ("musique_couvre_la_voix", "musique_audible_dans_les_pauses", "saturation_ou_clic", "moment_le_plus_plat", "son_enfantin_ou_cartoon", "reponse_libre"):
            if k in p: print(f"  {k} : {json.dumps(p[k], ensure_ascii=False)}")
        for x in p.get("temps_forts", []): print(f"  {x.get('t')} s {x.get('nom')} : {x.get('ce_que_j_entends')}")
        if "brut" in p: print(p["brut"][:1500])
    if "ab" in out:
        print("  A/B contre la référence :")
        for x in out["ab"].get("comparaisons", []): print(f"    {x.get('t')} s {x.get('nom')} : {x.get('par_rapport_a_A')} — {x.get('pourquoi')}")
        print(f"    B plus plat que A : {out['ab'].get('B_global_plus_plat_que_A')}")


# ───────────────────────────── programme ─────────────────────────────
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("media")
    ap.add_argument("--timeline"); ap.add_argument("--sons", nargs="*", default=[]); ap.add_argument("--impacts", default="")
    ap.add_argument("--sync", default=""); ap.add_argument("--silences", nargs="*", default=[])
    ap.add_argument("--voix", nargs="*", default=[], help="voix seule(s) : fichier[@décalage_s[@début_dans_le_fichier_s]]")
    ap.add_argument("--decalage", type=float, default=0.0, help="décalage de la 1re voix si --voix n'a pas de @")
    ap.add_argument("--carte"); ap.add_argument("--json")
    ap.add_argument("--gemini", action="store_true"); ap.add_argument("--reference"); ap.add_argument("--passes", type=int, default=1)
    ap.add_argument("--telephone", action="store_true"); ap.add_argument("--modele", default="gemini-3.5-flash")
    ap.add_argument("--reperes", nargs="*", default=[]); ap.add_argument("--question", default="")
    a = ap.parse_args()
    if a.reperes or a.question: a.gemini = True

    # événements : timeline.json exportée par la scène, plus --sons "t:nom"
    evs = []
    if a.timeline:
        evs += [(float(e["t"]), e["name"]) for e in json.load(open(a.timeline))["events"]]
    for s in a.sons:
        t, _, n = s.partition(":"); evs.append((float(t), n or f"t{t}"))
    nom_t = {n: t for t, n in evs}
    impacts = [x for x in a.impacts.split(",") if x]
    for n in impacts:
        if n not in nom_t:
            try: evs.append((float(n), n)); nom_t[n] = float(n)
            except ValueError: sys.exit(f"impact inconnu : {n}")
    sync = [t_n for t_n in evs if a.sync == "tous" or t_n[1] in (a.sync.split(",") if a.sync else impacts)]
    silences = [tuple(map(float, s.split("-"))) for s in a.silences]

    x = lire(a.media); st = lire(a.media, mono=False); dur = len(x) / SR; fps = fps_video(a.media)
    xt = filtre_fft(x, telephone)
    Lf, Lt = env_db(x), env_db(xt)
    rapport = {"fichier": a.media, "duree_s": round(dur, 2), "fps": fps, "alertes": [], "bloquants": []}
    A = lambda m: (rapport["alertes"].append(m), print("  À REVOIR  " + m))
    B = lambda m: (rapport["bloquants"].append(m), print("  BLOQUANT  " + m))

    # 1. global
    g = ebur128(a.media); ecr = int((np.abs(st) >= 0.999).sum())
    perte_tel = 10 * np.log10((xt ** 2).mean() / (x ** 2).mean())
    rapport["global"] = {**g, "echantillons_ecretes": ecr, "perte_au_telephone_db": round(perte_tel, 1)}
    print(f"== {os.path.basename(a.media)} · {dur:.1f} s · {fps:g} i/s")
    print(f"  sonie {g['lufs']} LUFS · crête vraie {g['crete_vraie_dbtp']} dBTP · LRA {g['lra']} LU · {ecr} échantillon(s) écrêté(s)")
    print(f"  au téléphone, le mix perd {perte_tel:.1f} dB d'énergie (ce qui vit sous ≈ 300 Hz)")
    if g["crete_vraie_dbtp"] is not None and g["crete_vraie_dbtp"] > -1: B(f"crête vraie {g['crete_vraie_dbtp']} dBTP > −1")
    if ecr > 10: B(f"{ecr} échantillons écrêtés")
    if g["lufs"] is not None and abs(g["lufs"] + 14) > 1.5: A(f"sonie {g['lufs']} LUFS, cible −14 ± 1,5")

    # 3. attaques et synchronisation
    mag, freqs = stft_mag(x)
    att, force, _ = attaques(mag, freqs)
    rapport["attaques"] = [round(float(t), 3) for t in att]
    if sync:
        print(f"\n== Synchronisation son ↔ image (attaque la plus proche, ± 150 ms ; 1 image = {1000 / fps:.0f} ms)")
        rapport["sync"] = []
        for t, n in sorted(sync):
            if len(att):
                k = int(np.argmin(np.abs(att - t))); dt = float(att[k] - t)
            if not len(att) or abs(dt) > 0.15:
                print(f"  {t:6.2f} s {n:12s} aucune attaque nette à moins de 150 ms"); rapport["sync"].append({"t": t, "nom": n, "ecart_ms": None})
                A(f"{n} ({t:.2f} s) : aucun son ne démarre sur l'image") if n in impacts else None
                continue
            im = dt * fps
            print(f"  {t:6.2f} s {n:12s} attaque à {att[k]:6.2f} s · écart {dt * 1000:+5.0f} ms = {im:+.1f} image(s) · force {force[k]:.0f}")
            rapport["sync"].append({"t": t, "nom": n, "ecart_ms": round(dt * 1000), "images": round(im, 1), "force": round(float(force[k]), 1)})
            if n in impacts and abs(im) > 1.01: A(f"{n} : le choc tombe {dt * 1000:+.0f} ms ({im:+.1f} images) {'après' if dt > 0 else 'avant'} l'image (un choc se cale à l'image près)")
            elif dt < -0.045 or dt > 0.125: A(f"{n} : le son tombe {dt * 1000:+.0f} ms {'après' if dt > 0 else 'avant'} l'image (seuil de détection ITU-R BT.1359 : 45 ms d'avance, 125 ms de retard)")

    # 4. impacts
    if impacts:
        print("\n== Impacts")
        rapport["impacts"] = []
        voix_ref = np.percentile(Lt[Lt > -45], 90)
        for n in impacts:
            t = nom_t[n]; i0, i1 = max(0, int((t - 0.05) * 100)), int((t + 0.3) * 100); p0 = max(0, int((t - 0.45) * 100))
            pic = float(Lt[i0:i1].max()); ip = i0 + int(Lt[i0:i1].argmax())
            avant = float(20 * np.log10(np.mean(10 ** (Lt[max(0, ip - 45):max(1, ip - 5)] / 20))))
            seg = x[max(0, int((t - 0.02) * SR)):int((t + 0.3) * SR)]
            X = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2; f = np.fft.rfftfreq(len(seg), 1 / SR)
            part_tel = float((X * telephone(f) ** 2).sum() / X.sum())
            base = Lf[ip - 45:ip - 5].mean() if ip > 45 else Lf[:max(1, ip)].mean()
            k = ip
            while k > ip - 15 and Lf[k] > base + 3: k -= 1
            attaque_ms = (int(Lf[i0:i1].argmax()) + i0 - k) * 10
            plafond = 20 * np.log10(np.abs(x).max() + 1e-9); crete = 20 * np.log10(np.abs(seg).max() + 1e-9)
            crest = crete - 20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-9)
            r = {"nom": n, "t": t, "pic_tel_db": round(pic, 1), "contraste_tel_db": round(pic - avant, 1),
                 "pic_sur_voix_tel_db": round(pic - voix_ref, 1), "part_jouee_au_telephone": round(part_tel, 2),
                 "attaque_ms": attaque_ms, "crete_dbfs": round(crete, 1), "plafond_fichier_dbfs": round(plafond, 1), "facteur_crete_db": round(crest, 1)}
            print(f"  {n} ({t:.2f} s) · bande téléphone : pic {pic:.1f} dBFS, {pic - voix_ref:+.1f} dB sur la voix (90e centile), "
                  f"contraste {pic - avant:+.1f} dB sur les 0,4 s d'avant ; le téléphone joue {part_tel:.0%} de son énergie ; "
                  f"attaque {attaque_ms} ms ; crête {crete:.1f} dBFS (plafond du fichier {plafond:.1f}), facteur de crête {crest:.1f} dB")
            if part_tel < 0.5: A(f"{n} : {1 - part_tel:.0%} de l'énergie du choc est sous ≈ 300 Hz, presque muette au téléphone (ajouter le claquement, le craquement, l'éclat 1-5 kHz)")
            if pic - avant < 8: A(f"{n} : contraste au téléphone {pic - avant:+.1f} dB sur les 0,4 s d'avant (provisoire : ≥ 8 dB ; la pince, aimée, fait 10 à 16)")
            if pic - voix_ref < -3: A(f"{n} : au téléphone le choc est {pic - voix_ref:+.1f} dB sous la voix")
            if attaque_ms > 60 or not any(abs(t_ - t) <= 0.15 for t_ in att): A(f"{n} : choc mou, attaque {attaque_ms} ms{'' if any(abs(t_ - t) <= 0.15 for t_ in att) else ', aucune attaque détectée'} (provisoire : ≤ 60 ms ; pince 10-40 ms, whump jugé plat 110 ms)")
            if crete > plafond - 0.5 and crest < 9: A(f"{n} : choc collé au plafond avec un facteur de crête de {crest:.1f} dB, probablement écrasé par le limiteur")
            mi = os.path.join(ICI, "mesure_impact.py")
            if os.path.exists(mi):
                p = subprocess.run([sys.executable, mi, a.media, str(t), "--json"], capture_output=True, text=True)
                try:
                    j = json.loads(p.stdout.strip().splitlines()[-1]); r["mesure_impact"] = j
                    ko = [c for c, ok in j.get("criteres", {}).items() if not ok]
                    print(f"    mesure_impact.py (point 10 de film-canvas) : {'tout OK' if not ko else 'hors cible : ' + ', '.join(ko)}"
                          f" — affiché pour information, non compté dans le bilan (ses seuils vivent dans mesure_impact.py)")
                except Exception:
                    print(f"    mesure_impact.py : pas de résultat lisible ({p.stderr.strip()[:120]})")
            rapport["impacts"].append(r)

    # 5. voix contre fond
    Lv = Lb = None
    if a.voix:
        vm, fond, decs = np.zeros_like(x), x.copy(), []
        for k, spec in enumerate(a.voix):
            f_, *o = spec.split("@"); d_ = float(o[0]) if o else (a.decalage if k == 0 else 0.0); deb = float(o[1]) if len(o) > 1 else 0.0
            v1, fond, dec1, gain = separer_voix(fond, lire(f_, debut=deb), d_)
            vm += v1; decs.append(f"{dec1:.3f} s (gain {gain:.2f})")
        dec = ", ".join(decs)
        Lv, Lb = env_db(vm, 4800), env_db(fond, 4800)                        # 100 ms
        act = Lv > Lv.max() - 30
        on = np.convolve(act, np.ones(3) / 3, "same") > 0.5
        ref_v = float(10 * np.log10(np.mean(10 ** (Lv[on] / 10))))
        sous = float(10 * np.log10(np.mean(10 ** (Lb[on] / 10)))) - ref_v
        resp = float(10 * np.log10(np.mean(10 ** (Lb[~on] / 10)))) - ref_v if (~on).any() else float("nan")
        corr = np.corrcoef(vm, x)[0, 1]
        rapport["voix_fond"] = {"recalage": dec, "fond_sous_voix_db": round(sous, 1), "fond_dans_respirations_db": round(resp, 1),
                                "par_seconde": []}
        print(f"\n== Voix contre fond (voix recalée à {dec} ; corrélation voix/mix {corr:.2f})")
        print(f"  fond pendant que la voix parle : {sous:+.1f} dB par rapport à la voix · dans les respirations : {resp:+.1f} dB")
        print("  seconde par seconde (voix / fond, dB par rapport au niveau moyen de la voix) :")
        ligne = []
        for s in range(int(dur)):
            vv = float(10 * np.log10(np.mean(10 ** (Lv[s * 10:s * 10 + 10] / 10)))) - ref_v
            bb = float(10 * np.log10(np.mean(10 ** (Lb[s * 10:s * 10 + 10] / 10)))) - ref_v
            rapport["voix_fond"]["par_seconde"].append({"s": s, "voix": round(vv, 1), "fond": round(bb, 1)})
            ligne.append(f"{s:2d}s {vv:+4.0f}/{bb:+4.0f}")
            if vv > -12 and bb > vv - 6: A(f"à {s} s le fond ({bb:+.0f} dB) est à moins de 6 dB de la voix ({vv:+.0f}) : risque de masquer les mots")
        for i in range(0, len(ligne), 8): print("   " + "  ".join(ligne[i:i + 8]))
        if sous > -12: A(f"fond à {sous:+.1f} dB sous la voix pendant qu'elle parle (cible h ≈ −20)")
        if sous < -28: A(f"fond à {sous:+.1f} dB sous la voix : inaudible (cible h ≈ −20, audible sans saturer)")
        if resp == resp and resp < -24: A(f"fond à {resp:+.1f} dB dans les respirations : la musique ne s'entend pas dans les pauses (cible ≈ −14)")

    # 6. silences
    if silences:
        print("\n== Silences voulus")
        med = float(np.median(Lf[Lf > -70])); rapport["silences"] = []
        for s0, s1 in silences:
            niv = float(10 * np.log10(np.mean(10 ** (Lf[int(s0 * 100):int(s1 * 100)] / 10))))
            print(f"  {s0:.2f}-{s1:.2f} s : {niv:.1f} dBFS, soit {niv - med:+.1f} dB sous le niveau médian du film ({med:.1f})")
            rapport["silences"].append({"de": s0, "a": s1, "niveau_db": round(niv, 1), "sous_mediane_db": round(niv - med, 1)})
            if niv - med > -15: A(f"silence {s0:.2f}-{s1:.2f} s seulement {niv - med:+.1f} dB sous le film : il ne s'entendra pas comme un silence (≥ 15 dB)")

    if a.carte:
        carte(a.carte, dur, mag, freqs, Lf, Lt, Lv, Lb, att, evs if a.sync == "tous" or not sync else sorted(set(sync) | {(nom_t[n], n) for n in impacts}),
              impacts, silences, f"{os.path.basename(a.media)} · {g['lufs']} LUFS · {g['crete_vraie_dbtp']} dBTP · orange = ce que joue un téléphone")
        print(f"\ncarte : {a.carte}")

    if a.gemini:
        cues = sorted({(nom_t[n], n) for n in impacts} | set(sync))
        ecoute_gemini(a, cues, rapport)

    nb, na = len(rapport["bloquants"]), len(rapport["alertes"])
    print(f"\n== Bilan : {nb} bloquant(s), {na} point(s) à revoir")
    if a.json: json.dump(rapport, open(a.json, "w"), ensure_ascii=False, indent=1)
    sys.exit(3 if nb else 1 if na else 0)


if __name__ == "__main__":
    try: main()
    except subprocess.CalledProcessError as e:
        print(f"erreur ffmpeg : {e}", file=sys.stderr); sys.exit(2)
