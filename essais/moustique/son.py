#!/usr/bin/env python3
"""Bande son du Reel « 3 AM — The Mosquito Boss Fight » : tout vient de la scène (timeline.json), sans voix ni musique.
  node tools/rendu_html.mjs essais/moustique/scene.html muet.mp4 --timeline timeline.json
  python3 essais/moustique/son.py timeline.json mix.wav [--from 0 --to 14]
Le bourdonnement est synthétisé (numpy) et suit la trajectoire du moustique image par image : panoramique selon x,
volume selon la distance à l'oreille, hauteur selon la vitesse d'approche (effet Doppler), vibrato « ricanement » (trill).
Bruitages : gifle, interrupteur (clic), grincement de la patte, ronflement, froissement, chute sur l'oreiller, tic-tac
d'horloge = synthèse maison (aucune licence) ; souffles et montée = pack CC0/Mixkit (son/pack_v1/norm, sans crédit).
Sortie : WAV 48 kHz stéréo 16 bits, crête −1 dBFS ; tools/export.sh applique ensuite loudnorm −14 LUFS."""
import json, os, sys, wave
import numpy as np

SR = 48000
PACK = os.environ.get("SOUND_PACK", "/mnt/project-files/son/pack_v1/norm")
rng = np.random.default_rng(3)


def read_wav(name):
    with wave.open(os.path.join(PACK, name)) as w:
        n, ch, sw, sr = w.getnframes(), w.getnchannels(), w.getsampwidth(), w.getframerate()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    x = x.reshape(-1, ch)
    if ch == 1: x = np.repeat(x, 2, axis=1)
    if sr != SR:
        idx = np.arange(0, len(x), sr / SR); x = np.stack([np.interp(idx, np.arange(len(x)), x[:, c]) for c in range(2)], 1)
    return x


def noise_band(dur, f_lo, f_hi, slope=2.0):
    n = int(dur * SR); x = rng.standard_normal(n)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    mask = 1 / (1 + (f_lo / np.maximum(f, 1)) ** (2 * slope)) / (1 + (f / f_hi) ** (2 * slope))
    y = np.fft.irfft(X * mask, n); return y / (np.abs(y).max() + 1e-9)


def env(n, a, r, hold=0.0):
    t = np.arange(n) / SR; d = n / SR
    return np.clip(t / max(a, 1e-4), 0, 1) * np.clip((d - t) / max(r, 1e-4), 0, 1) if hold == 0 else \
        np.minimum(np.clip(t / max(a, 1e-4), 0, 1), np.clip((d - t) / max(r, 1e-4), 0, 1))


def tone(dur, f, amp=1.0):
    t = np.arange(int(dur * SR)) / SR
    f = np.broadcast_to(np.asarray(f, dtype=float), t.shape) if np.ndim(f) else np.full_like(t, f)
    return amp * np.sin(2 * np.pi * np.cumsum(f) / SR)


# ---- bruitages maison
def sfx_slap():
    n = int(0.12 * SR); t = np.arange(n) / SR
    crack = noise_band(0.12, 900, 4200) * np.exp(-t * 55)
    thump = np.sin(2 * np.pi * np.cumsum(np.linspace(130, 55, n)) / SR) * np.exp(-t * 22) * 0.9
    x = np.tanh((crack * 1.6 + thump) * 2.2); x[: int(0.002 * SR)] *= np.linspace(0, 1, int(0.002 * SR))
    return x / np.abs(x).max()


def sfx_click(soft=False):
    n = int(0.09 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for at, f, k, a in [(0.0, 3400, 220, 1.0), (0.016, 650, 90, 0.8), (0.03, 2600, 260, 0.5)]:
        i = int(at * SR); m = n - i; tt = t[:m]
        x[i:] += (np.sin(2 * np.pi * f * tt) + 0.5 * noise_band(m / SR, 1200, 6000)) * np.exp(-tt * k) * a
    x = np.tanh(x * 2.0); x /= np.abs(x).max()
    return x * (0.7 if soft else 1.0)


def sfx_creak():  # effort de la patte sur le levier : petit grincement qui monte
    n = int(0.16 * SR); t = np.arange(n) / SR
    f = np.linspace(1500, 2400, n) * (1 + 0.04 * np.sin(2 * np.pi * 28 * t))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 28 * t)) * env(n, 0.03, 0.04)
    return x / np.abs(x).max()


def sfx_snore(out=False):
    if out:
        n = int(0.55 * SR); t = np.arange(n) / SR
        x = noise_band(0.55, 120, 900) * np.exp(-t * 4) * env(n, 0.08, 0.2); return x / np.abs(x).max()
    n = int(0.65 * SR); t = np.arange(n) / SR
    flutter = 0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 26 * t))
    x = noise_band(0.65, 90, 700) * flutter * env(n, 0.12, 0.15) * (0.5 + 0.5 * t / t[-1])
    return x / np.abs(x).max()


def sfx_tick(tock=False):
    n = int(0.03 * SR); t = np.arange(n) / SR
    x = noise_band(0.03, 1400 if tock else 2200, 5000) * np.exp(-t * 260); return x / np.abs(x).max()


def sfx_rustle():
    n = int(0.4 * SR); x = noise_band(0.4, 300, 2500) * env(n, 0.1, 0.2) * (0.6 + 0.4 * rng.random(n)); return x / np.abs(x).max()


def sfx_flop():
    n = int(0.3 * SR); t = np.arange(n) / SR
    thump = np.sin(2 * np.pi * np.cumsum(np.linspace(95, 50, n)) / SR) * np.exp(-t * 14)
    puff = noise_band(0.3, 150, 1500) * np.exp(-t * 12) * 0.8
    x = np.tanh((thump + puff) * 1.8); return x / np.abs(x).max()


def buzz(tl, total):
    cols = tl["cols"]; tr = tl["track"]
    tt = np.array([r[0] for r in tr]); x = np.array([r[1] for r in tr], float); y = np.array([r[2] for r in tr], float)
    fly = np.array([1.0 if r[3] == "fly" else 0.0 for r in tr]); spd = np.array([r[4] for r in tr], float)
    trill = np.array([r[5] for r in tr], float); ex = np.array([r[6] for r in tr], float); ey = np.array([r[7] for r in tr], float)
    far = np.array([r[8] for r in tr], float)
    n = int(total * SR); t = np.arange(n) / SR
    I = lambda v: np.interp(t, tt, v)
    X, Y, FLY, SPD, TR, FAR = I(x), I(y), I(fly), I(spd), I(trill), I(far)
    d = np.hypot(X - I(ex), Y - I(ey))
    vr = -np.gradient(d, 1 / SR)                                   # vitesse d'approche (px/s), > 0 quand il fonce vers l'oreille
    vr = np.convolve(vr, np.ones(2400) / 2400, mode="same")
    wob = 1 + 0.028 * np.sin(2 * np.pi * 0.7 * t) + 0.015 * np.sin(2 * np.pi * 1.9 * t + 1)
    f0 = 560 * (1 + 0.22 * SPD) * wob * (1 + np.clip(vr / 4500, -0.12, 0.22)) * (1 + 0.09 * TR * np.sin(2 * np.pi * 13 * t))
    ph = 2 * np.pi * np.cumsum(f0) / SR
    amps = [1, .55, .42, .3, .22, .15, .1]
    s = sum(a * np.sin(ph * (k + 1) + 0.3 * k) for k, a in enumerate(amps))
    s += 0.06 * noise_band(total, 300, 6000)
    gate = np.convolve(FLY, np.ones(480) / 480, mode="same")       # 10 ms d'attaque et de relâchement
    gain = (0.16 + 0.84 / (1 + (d / 260) ** 2)) * (1 - 0.85 * FAR)
    loud = 1 + 0.7 * (((t >= 7.9) & (t < 8.4)) | ((t >= 12.5) & (t < 13.4)))
    s = s * gate * gain * loud / sum(amps)
    pan = np.clip((X - 540) / 600, -1, 1); a = (pan + 1) * np.pi / 4
    return np.stack([s * np.cos(a), s * np.sin(a)], 1)


def main():
    tlp, outp = sys.argv[1], sys.argv[2]
    tl = json.load(open(tlp)); total = float(tl["dur"])
    t_from = float(sys.argv[sys.argv.index("--from") + 1]) if "--from" in sys.argv else 0.0
    t_to = float(sys.argv[sys.argv.index("--to") + 1]) if "--to" in sys.argv else total
    n = int(total * SR); mix = np.zeros((n, 2))

    def put(at, x, g=1.0, pan=0.0):
        i = int(at * SR)
        if i >= n: return
        if x.ndim == 1: x = np.stack([x, x], 1)
        x = x[: n - i].copy(); a = (pan + 1) * np.pi / 4
        mix[i:i + len(x), 0] += x[:, 0] * g * np.cos(a) * 1.414; mix[i:i + len(x), 1] += x[:, 1] * g * np.sin(a) * 1.414

    mix += buzz(tl, total) * 0.42
    whoosh1, whoosh2, whoosh3, riser = read_wav("alt_whoosh_cc0_1.wav"), read_wav("alt_whoosh_cc0_2.wav"), read_wav("alt_whoosh_cc0_3_air.wav"), read_wav("riser_1_court_2s.wav")
    for e in tl["events"]:
        at, ty = e["t"], e["type"]
        if ty == "tick": put(at, sfx_tick(), 0.045, 0.45)
        elif ty == "tock": put(at, sfx_tick(True), 0.04, 0.45)
        elif ty == "snore": put(at, sfx_snore(), 0.16)
        elif ty == "snore_out": put(at, sfx_snore(True), 0.07)
        elif ty == "whoosh_strike": put(at, whoosh1, 0.35, 0.3)
        elif ty == "slap": put(at, sfx_slap(), 0.95, 0.25)
        elif ty in ("click_on", "click_off"): put(at, sfx_click(), 0.6, 0.45)
        elif ty == "click_bug": put(at, sfx_click(True), 0.6, 0.45)
        elif ty == "creak": put(at, sfx_creak(), 0.14, 0.45)
        elif ty == "dive": put(at, whoosh3, 0.3, 0.5)
        elif ty == "rustle": put(at, sfx_rustle(), 0.12, -0.5)
        elif ty == "whoosh_raise": put(at, whoosh2, 0.3, -0.4)
        elif ty == "riser": put(at - 0.1, riser, 0.22)
        elif ty == "flop": put(at, sfx_flop(), 0.55)
    peak = np.abs(mix).max(); mix = mix / peak * 0.89 if peak > 0 else mix
    seg = mix[int(t_from * SR):int(t_to * SR)]
    with wave.open(outp, "w") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(seg, -1, 1) * 32767).astype(np.int16).tobytes())
    print(f"{outp} : {len(seg)/SR:.2f} s, crête {20*np.log10(np.abs(seg).max()+1e-9):.1f} dBFS, {len(tl['events'])} événements")
    if "--sans-norm" not in sys.argv:
        normaliser(outp)


def normaliser(path, I=-14, TP=-2.5, LRA=11):
    """loudnorm en deux passes (mesure puis application linéaire) : la passe unique de export.sh sortait à −14,8 LUFS avec
    une crête vraie à −0,2 dB sur ce mixage sans voix (transitoires de la gifle) ; après ceci, export.sh confirme −13,7 / −1,3."""
    import subprocess, tempfile
    log = subprocess.run(["ffmpeg", "-i", path, "-af", f"loudnorm=I={I}:TP={TP}:LRA={LRA}:print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = json.loads(log[log.rfind("{"):log.rfind("}") + 1])
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-af",
                    f"loudnorm=I={I}:TP={TP}:LRA={LRA}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
                    f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true", "-ar", str(SR), tmp], check=True)
    os.replace(tmp, path)
    print(f"normalisé : {m['input_i']} LUFS → {I} LUFS, crête vraie ≤ {TP} dB")


if __name__ == "__main__":
    main()
