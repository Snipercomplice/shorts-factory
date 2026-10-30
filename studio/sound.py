#!/usr/bin/env python3
"""Fond sonore « documentaire » + bruitages, pour n'importe quel épisode (tout est synthétisé, sans droits).
Même synthèse que les sound_v3.py des épisodes 1 et 2 ; les repères viennent de sound.json,
écrit par build.mjs à partir de episode.json (transitions, chapitres, mots qui surgissent, « sound.cues »).
Usage : python3 sound.py build/<épisode>/sound.json musique.wav sfx.wav
Pack son (fichiers libres de droits, /mnt/project-files/son/pack_v1/norm ou SOUND_PACK=…) : si « sound.music.file »
est donné, la musique vient du pack, calée pour que son pic (peak_in_file, s) tombe sur peak_at (s, ou mot résolu
par build.mjs) ; chaque repère peut nommer un « file » du pack, sinon la banque (« sound.bank ») choisit un fichier
par type de bruitage en alternant ; sans pack, tout reste synthétisé comme avant. Écrit aussi credits.txt (CC BY)."""
import sys, json, os, numpy as np, soundfile as sf

SND = json.load(open(sys.argv[1]))
DUR = SND["total"]
SR = 44100
N = int(DUR * SR)
t = np.arange(N) / SR
# variantes de la nappe (« sound.music » dans episode.json) : à changer d'un épisode à l'autre pour
# ne jamais reprendre le fond du short précédent (Melvynx/video-agent-skills, music.md).
MUS = SND.get("music") or {}
rng = np.random.default_rng(MUS.get("seed", 11))

def midi(n): return 440 * 2 ** ((n - 69) / 12)

def lowpass(x, cutoff):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))

def bandnoise(n, lo, hi):
    x = rng.standard_normal(n); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    y = np.fft.irfft(X, n); return y / (np.max(np.abs(y)) + 1e-9)

# ---------------- musique : nappe en ré mineur, basse tenue, pulsation sourde, réverbe
PROGRESSIONS = [
    [(50, 53, 57, 62), (46, 50, 53, 58), (41, 45, 48, 53), (48, 52, 55, 60)],   # 0 : Dm Bb F C (épisodes 1 à 3)
    [(45, 48, 52, 57), (41, 45, 48, 53), (48, 52, 55, 60), (43, 47, 50, 55)],   # 1 : Am F C G
    [(52, 55, 59, 64), (48, 52, 55, 60), (43, 47, 50, 55), (50, 54, 57, 62)],   # 2 : Em C G D
    [(50, 53, 57, 62), (45, 48, 52, 57), (46, 50, 53, 58), (48, 52, 55, 60)],   # 3 : Dm Am Bb C
]
def synth_music():
    CH = [tuple(n + MUS.get("transpose", 0) for n in c) for c in PROGRESSIONS[MUS.get("progression", 0)]]
    BPM = MUS.get("bpm", 76)
    BAR = 60 / BPM * 4
    music = np.zeros(N)
    for b in range(int(DUR / BAR) + 2):
        c = CH[b % 4]; s0 = int(b * BAR * SR); n = int(BAR * 1.6 * SR)
        if s0 >= N: break
        n = min(n, N - s0); tt = np.arange(n) / SR
        env = np.minimum(1, tt / 1.2) * np.minimum(1, (n / SR - tt) / 1.0)
        chord = np.zeros(n)
        for note in c:
            f = midi(note)
            for det in (0.997, 1.003):
                ph = rng.random() * 6.28
                chord += (np.sin(2 * np.pi * f * det * tt + ph) + 0.35 * np.sin(4 * np.pi * f * det * tt + ph) + 0.12 * np.sin(6 * np.pi * f * det * tt)) * 0.035
        music[s0:s0 + n] += chord * env
        fb = midi(c[0] - 12)
        music[s0:s0 + n] += np.sin(2 * np.pi * fb * tt) * env * 0.10
    music = lowpass(music, 1800)
    beat = 60 / BPM
    pulse = np.zeros(N)
    for k in range(int(DUR / beat)):
        s = int(k * beat * SR); m = int(0.35 * SR)
        if s + m >= N or k * beat < SND["pulse_from"]: continue
        tt = np.arange(m) / SR
        fr = 38 + 40 * np.exp(-tt * 25)
        pulse[s:s + m] += np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 9) * (0.28 if k % 2 == 0 else 0.16)
    music += pulse
    music += lowpass(bandnoise(N, 2500, 9000), 8000) * 0.008 * (0.5 + 0.5 * np.sin(2 * np.pi * t / 7))
    ir_n = int(2.2 * SR)
    ir = rng.standard_normal(ir_n) * np.exp(-np.arange(ir_n) / SR * 2.5); ir /= np.sqrt((ir ** 2).sum())
    wet = np.fft.irfft(np.fft.rfft(music, 2 * N) * np.fft.rfft(ir, 2 * N), 2 * N)[:N]
    music = music * 0.75 + wet * 0.35
    fi = int(0.6 * SR); music[:fi] *= np.linspace(0, 1, fi)
    fo = int(2.0 * SR); music[-fo:] *= np.linspace(1, 0, fo)
    music /= np.max(np.abs(music)) + 1e-9
    return music

# ---- pack son (fichiers libres) ----------------------------------------------------------------
PACK = os.environ.get("SOUND_PACK") or ("/mnt/project-files/son/pack_v1/norm" if os.path.isdir("/mnt/project-files/son/pack_v1/norm") else "")
# pack_v2 (29/10) : sons de voiture, d'ambiance et de montage (Mixkit), à côté de pack_v1 ; SOUND_PACK2=… ailleurs
PACK2 = os.environ.get("SOUND_PACK2") or os.path.join(os.path.dirname(os.path.dirname(PACK.rstrip("/"))), "pack_v2", "norm") if PACK else ""
USED = []   # fichiers du pack utilisés (pour credits.txt)
def load(name, dur=None, tail=False):
    """Fichier du pack (nom sans .wav), mono 44,1 kHz, crête à 1. dur : coupe à dur s (la tête ; la queue si tail,
    pour un riser dont l'énergie est à la fin) avec fondu de sortie de 0,25 s."""
    f = os.path.join(PACK, name if name.endswith(".wav") else name + ".wav")
    if not os.path.isfile(f) and PACK2: f = os.path.join(PACK2, os.path.basename(f))
    x, sr = sf.read(f, dtype="float32"); x = x.mean(1) if x.ndim > 1 else x
    if sr != SR: x = np.interp(np.arange(int(len(x) * SR / sr)) / SR, np.arange(len(x)) / sr, x).astype(np.float32)
    if dur:
        n = int(dur * SR)
        if len(x) > n: x = x[-n:].copy() if tail else x[:n].copy()
        fo = min(len(x), int(0.25 * SR)); x[-fo:] *= np.linspace(1, 0, fo)
        if tail: fi = min(len(x), int(0.3 * SR)); x[:fi] *= np.linspace(0, 1, fi)
    USED.append(os.path.basename(f))
    return x / (np.max(np.abs(x)) + 1e-9)

if PACK and MUS.get("file"):
    y = load(MUS["file"])
    off = float(MUS.get("peak_in_file", 0)) - float(MUS.get("peak_at", 0))   # seconde du fichier à t = 0
    music = np.zeros(N); i0 = int(round(off * SR))
    if i0 >= 0: seg = y[i0:i0 + N]; music[:len(seg)] = seg
    else: seg = y[:max(0, N + i0)]; music[-i0:-i0 + len(seg)] = seg
    if i0 + N > len(y): print(f"attention : la musique {MUS['file']} finit {(i0 + N - len(y)) / SR:.1f} s avant la vidéo")
    fi = int(MUS.get("fade_in", 0.5) * SR); music[:fi] *= np.linspace(0, 1, fi)
    fo = int(MUS.get("fade_out", 2.0) * SR); music[-fo:] *= np.linspace(1, 0, fo)
    if MUS.get("duck_at") is not None:   # silence soudain avant le pic (duck_at, duck_dur) : rampes de 30 ms
        d0 = int(float(MUS["duck_at"]) * SR); d1 = min(N, d0 + int(float(MUS.get("duck_dur", 0.4)) * SR)); r = int(0.03 * SR)
        if 0 <= d0 < d1:
            music[d0:d1] = 0.0
            if d0 - r >= 0: music[d0 - r:d0] *= np.linspace(1, 0, r)
            if d1 + r <= N: music[d1:d1 + r] *= np.linspace(0, 1, r)
    music /= np.max(np.abs(music)) + 1e-9
else:
    music = synth_music()

# ---------------- bruitages
def whoosh(dur=0.7, lo=300, hi=6000):
    n = int(dur * SR); tt = np.arange(n) / SR
    x = bandnoise(n, lo, hi)
    env = np.sin(np.pi * tt / dur) ** 2
    out = np.zeros(n); seg = n // 12
    for i in range(12):
        c = lo + (hi - lo) * np.sin(np.pi * (i + 0.5) / 12)
        out[i * seg:(i + 1) * seg] = lowpass(x[i * seg:(i + 1) * seg], c)
    return out * env

def impact(dur=1.4):
    n = int(dur * SR); tt = np.arange(n) / SR
    boom = np.sin(2 * np.pi * np.cumsum(30 + 90 * np.exp(-tt * 18)) / SR) * np.exp(-tt * 4.5)
    crack = bandnoise(n, 800, 7000) * np.exp(-tt * 30)
    return boom * 0.9 + crack * 0.35

def tick(dur=0.06):
    n = int(dur * SR); tt = np.arange(n) / SR
    return bandnoise(n, 2000, 8000) * np.exp(-tt * 90)

def riser(dur=1.0):
    n = int(dur * SR); tt = np.arange(n) / SR
    x = bandnoise(n, 400, 8000) * (tt / dur) ** 2
    tone = np.sin(2 * np.pi * np.cumsum(200 + 600 * (tt / dur) ** 2) / SR) * (tt / dur) ** 3 * 0.3
    return x * 0.6 + tone

def hiss(dur=0.7):
    n = int(dur * SR); tt = np.arange(n) / SR
    return bandnoise(n, 3500, 12000) * np.minimum(1, tt / 0.03) * np.exp(-tt * 2.5)

def hum(dur=1.0):
    n = int(dur * SR); tt = np.arange(n) / SR
    env = np.minimum(1, tt / 0.6) * np.minimum(1, (dur - tt) / 0.3)
    return (np.sin(2 * np.pi * 100 * tt) + 0.4 * np.sin(2 * np.pi * 200 * tt) + 0.15 * bandnoise(n, 1500, 4000)) * env

def wind(dur=2.0):   # souffle d'air continu, pour les plans d'aérodynamique
    n = int(dur * SR); tt = np.arange(n) / SR
    env = np.minimum(1, tt / 0.4) * np.minimum(1, (dur - tt) / 0.5)
    return lowpass(bandnoise(n, 150, 2500), 1200) * env * (0.7 + 0.3 * np.sin(2 * np.pi * tt * 0.8))

SFX = {"whoosh": whoosh, "impact": impact, "tick": tick, "riser": riser, "hiss": hiss, "hum": hum, "wind": wind, "pop": tick, "click": tick, "chime": tick}
# banque par défaut : nom de bruitage → fichiers du pack, en alternance (deux souffles de suite ne sont jamais identiques)
BANK = {"whoosh": ["whoosh_1", "whoosh_3", "whoosh_2"], "impact": ["impact_1_big_cinematic", "impact_3_trailer_synth", "impact_2_movie_sub"],
        "riser": ["riser_1_court_2s", "riser_2_swell_12s"], "hum": ["hum_hologram_1_machine_40s", "hum_hologram_2_reactor_12s"],
        "wind": ["wind_1_tunnel_30s", "wind_2_swell_10s"], "zap": ["zap_2_machine_on", "zap_1_power_up"],
        "glitch": ["glitch_1_cinematic", "glitch_2_buzz"], "tick": ["tick_2_tech", "tick_1_scifi", "tick_3_select"],
        "pop": ["list_dry_pop", "list_bubble_pop", "list_hard_pop_click"], "click": ["ui_type_soft_click", "ui_check_box"], "chime": ["ui_positive_beep", "ui_click_tone"]}
BANK.update(SND.get("bank") or {})
TAIL = {"riser"}   # l'énergie est à la fin : la fin du fichier tombe sur at + dur
counts = {}
sfx = np.zeros(N)
for c in SND["cues"]:
    name = c.get("file")
    if not name and PACK and c["sfx"] in BANK:
        lst = BANK[c["sfx"]]; k = counts.get(c["sfx"], 0); counts[c["sfx"]] = k + 1; name = lst[k % len(lst)]
    if name and PACK:
        x = load(name, c.get("dur"), tail=(c["sfx"] in TAIL or c.get("align") == "end"))
    else:
        make = SFX[c["sfx"]]
        x = make(c["dur"]) if "dur" in c else make()
    s = int(max(0.0, c["at"]) * SR)
    if s >= N: continue
    e = min(N, s + len(x)); sfx[s:e] += x[: e - s] * c.get("gain", 0.5)
sfx /= np.max(np.abs(sfx)) + 1e-9

sf.write(sys.argv[2], np.stack([music, music], 1).astype(np.float32), SR)
sf.write(sys.argv[3], np.stack([sfx, sfx], 1).astype(np.float32), SR)
# crédits à coller dans la description (CC BY) : credits.json à côté de norm/
creds = [os.path.join(os.path.dirname(d.rstrip("/")), "credits.json") for d in (PACK, PACK2) if d]
creds = [c for c in creds if os.path.isfile(c)]
if creds and USED:
    cj = {"files": {}}
    for c in creds: cj["files"].update(json.load(open(c)).get("files", {}))
    lines = []
    for f in dict.fromkeys(USED):
        e = cj.get("files", {}).get(f)
        if e and e.get("credit"): lines.append(e["credit"])
        elif e: lines.append(f"{f} : {e.get('author', '?')}, {e.get('license', '?')} (crédit non requis)")
    with open(os.path.join(os.path.dirname(sys.argv[2]), "credits.txt"), "w") as fh: fh.write("\n".join(dict.fromkeys(lines)) + "\n")
print("ok", round(DUR, 2), len(SND["cues"]), "bruitages", "pack " + PACK if PACK else "synthèse")
