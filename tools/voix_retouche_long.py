#!/usr/bin/env python3
"""Retouche phrase par phrase de la voix d'une vidéo longue déjà assemblée (chaîne FR), sans refaire les paragraphes.
  python3 tools/voix_retouche_long.py episodes_fr/<id> --ancien <ancien script.json> --sec   # montre le plan, n'appelle rien
  python3 tools/voix_retouche_long.py episodes_fr/<id> --ancien <ancien script.json>         # génère, recolle, écrit voix.mp3
  … --prises 1 --prises-de c3p3=2   # une prise partout, deux pour un paragraphe dont la collure s'écartait

Pourquoi (14/11, retouche rétention de l'ép. 1) : `voix_gemini.py --long --refaire cXpY` régénère un paragraphe entier
(30-60 s) pour changer une phrase, et les morceaux en cache peuvent manquer (ils vivaient dans les fichiers d'un autre
projet). Ici on garde l'audio validé par h et on ne refait que les phrases changées :
- compare l'ancien script.json et le nouveau, paragraphe par paragraphe (difflib sur le texte dit) : phrases gardées,
  remplacées, supprimées, ajoutées ;
- l'ancien minutage vient de timeline.json (calage Whisper de la voix actuelle) ;
- chaque suite de phrases nouvelles = un appel Gemini (même voix Algieba, même modèle, même gabarit et même profil que
  voix_long.py, la phrase d'avant en contexte), `--prises` prises (2 par défaut, jamais plus de 3 : payant), on garde
  celle dont la F0 médiane est la plus proche du paragraphe d'origine ; débit ramené à celui du paragraphe (atempo
  ±8 %), volume aligné sur le paragraphe (LUFS) ;
- remplacement : on coupe [début de la 1re ancienne phrase, fin de la dernière] et on colle la prise ; suppression :
  on coupe jusqu'au début de la phrase suivante (la pause part avec) ; fondus de 15 ms à chaque collure ;
- sortie : voix.mp3 (l'ancienne reste dans l'historique git) et voix_retouches.json (chaque collure : où, quoi, prise,
  F0, débit, atempo). Ensuite : recaler (align_voice.py), refaire le découpage, rendre, `qa_voice.py --long`.
Limite : l'oreille de h tranche les collures ; ce script ne mesure que F0, débit et volume."""
import difflib
import json
import os
import subprocess
import sys
import tempfile
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio_lib as A  # noqa: E402
import long_lib as L  # noqa: E402
import voix_long as V  # noqa: E402

SR_OUT = 48000
FADE = 0.015


def decode(path, sr):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", path, "-ac", "1", "-ar", str(sr), f"{d}/a.wav"], check=True)
        import soundfile as sf
        x, _ = sf.read(f"{d}/a.wav", dtype="float32")
    return x


def resample(x, sr_in, sr_out):
    import soundfile as sf
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/a.wav", x, sr_in)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{d}/a.wav", "-ar", str(sr_out), f"{d}/b.wav"], check=True)
        y, _ = sf.read(f"{d}/b.wav", dtype="float32")
    return y


def prise(texte, k, cache):
    """Prise k du texte, gardée sur disque (une prise payée ne se repaie jamais) ; 429 par minute = attendre."""
    import hashlib
    import soundfile as sf
    h = hashlib.sha256((V.MODEL + V.VOICE + texte).encode()).hexdigest()[:16]
    f = os.path.join(cache, f"{h}_{k}.wav")
    if os.path.exists(f):
        y, _ = sf.read(f, dtype="float32")
        return y
    for essai in range(6):
        try:
            y = A.trim(V.appel(texte), V.SR)
            break
        except SystemExit as e:
            if "429" not in str(e) or "aujourd'hui" in str(e) or essai == 5:
                raise
            print("  429 (quota par minute) : j'attends 65 s")
            time.sleep(65)
    sf.write(f, y, V.SR)
    return y


def plan(old, new):
    """[(paragraphe, op, anciennes clés, nouvelles phrases, phrase d'avant)] pour chaque différence."""
    po = {}
    for p in L.phrases(old):
        po.setdefault(p["paragraphe"], []).append(p)
    pn = {}
    for p in L.phrases(new):
        pn.setdefault(p["paragraphe"], []).append(p)
    out = []
    for pid, nl in pn.items():
        ol = po.get(pid, [])
        sm = difflib.SequenceMatcher(a=[x["dit"] for x in ol], b=[x["dit"] for x in nl], autojunk=False)
        for op, a1, a2, b1, b2 in sm.get_opcodes():
            if op == "equal":
                continue
            avant = nl[b1 - 1]["dit"] if b1 > 0 else (ol[a1 - 1]["dit"] if a1 > 0 else "")
            out.append({"paragraphe": pid, "op": op, "anciennes": [x["key"] for x in ol[a1:a2]],
                        "apres_cle": ol[a2]["key"] if a2 < len(ol) else None,
                        "avant_cle": ol[a1 - 1]["key"] if a1 > 0 else None,
                        "nouvelles": nl[b1:b2], "contexte": avant, "profil": nl[0].get("profil", "explication")})
    return out


def main(argv):
    ep = next(a for a in argv if not a.startswith("--") and argv[argv.index(a) - 1] != "--ancien")
    old = json.load(open(argv[argv.index("--ancien") + 1], encoding="utf-8"))
    new = L.load(ep)
    prises = min(3, int(argv[argv.index("--prises") + 1])) if "--prises" in argv else 2
    extra = {}   # --prises-de c3p3=2 : plus de prises pour un paragraphe dont la collure s'écarte
    if "--prises-de" in argv:
        for kv in argv[argv.index("--prises-de") + 1].split(","):
            k, v = kv.split("=")
            extra[k] = min(3, int(v))
    tl = {l["key"]: l for l in json.load(open(os.path.join(ep, "timeline.json"), encoding="utf-8"))["lines"]}
    morceaux = json.load(open(os.path.join(ep, "voix_morceaux.json"), encoding="utf-8"))["morceaux"]
    mo = {m["paragraphe"]: m for m in morceaux}
    rep = V.prononciation(ep)
    cache = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(ep.rstrip("/")))), "build", f"{os.path.basename(ep.rstrip('/'))}_retouches")
    os.makedirs(cache, exist_ok=True)
    ops = plan(old, new)
    for o in ops:
        print(f"{o['paragraphe']} {o['op']:8s} {','.join(o['anciennes']) or '-':22s} → "
              f"{' / '.join(x['dit'] for x in o['nouvelles']) or '(coupé)'}")
    if "--sec" in argv:
        print(f"{len(ops)} retouche(s), {sum(1 for o in ops if o['nouvelles'])} appel(s) × {prises} prise(s) ; rien n'a été envoyé (--sec)")
        return 0
    x = decode(os.path.join(ep, "voix.mp3"), SR_OUT)
    edits = []   # (début, fin, audio à coller) en secondes de l'ancienne voix
    rapport = []
    for o in ops:
        m = mo[o["paragraphe"]]
        if o["anciennes"]:
            a = tl[o["anciennes"][0]]["start"]
            b = tl[o["anciennes"][-1]]["end"]
            if not o["nouvelles"]:   # suppression : la pause qui suit part avec
                b = tl[o["apres_cle"]]["start"] if o["apres_cle"] else b
        else:                       # insertion : après la phrase d'avant, avec une pause de phrase
            a = b = tl[o["avant_cle"]]["end"] if o["avant_cle"] else tl[o["apres_cle"]]["start"]
        colle = np.zeros(0, dtype="float32")
        info = {"paragraphe": o["paragraphe"], "op": o["op"], "anciennes": o["anciennes"],
                "nouvelles": [p["dit"] for p in o["nouvelles"]], "coupe": [round(a, 3), round(b, 3)]}
        if o["nouvelles"]:
            ref = x[int(m["debut"] * SR_OUT):int(m["fin"] * SR_OUT)]
            # hauteur visée : celle des phrases remplacées (la fin d'un paragraphe descend), sinon le paragraphe
            vieux = x[int(a * SR_OUT):int(tl[o["anciennes"][-1]]["end"] * SR_OUT)] if o["anciennes"] else ref
            f0_ref, _ = A.f0_stats(vieux, SR_OUT)
            lufs_ref = A.lufs(ref, SR_OUT)
            debit_ref = m["debit"]
            mots = sum(len(L.words(p["dit"])) for p in o["nouvelles"])
            p = {"contexte": o["contexte"], "profil": o["profil"], "cle_texte": None, "texte": ""}
            texte = V.consigne(p) + " ".join(V.a_dire(q["text"], rep) for q in o["nouvelles"])
            best = None
            for k in range(max(prises, extra.get(o["paragraphe"], 0))):
                y = prise(texte, k, cache)
                me = V.mesure(y, mots)
                if me["debit"] and me["debit"] < 2.0:
                    print(f"  prise {k + 1} : {me['duree']} s pour {mots} mots, Gemini a sans doute lu le texte deux fois : "
                          "écouter, couper au silence du milieu dans le cache, ou refaire")
                ecart = abs(A.semitones(me["f0"], f0_ref)) if me["f0"] else 99
                print(f"  prise {k + 1} : {me['duree']} s, {me['debit']} mots/s, F0 {me['f0']} Hz (paragraphe {f0_ref:.1f}, écart {ecart:.2f} dt)")
                if best is None or ecart < best[0]:
                    best = (ecart, y, me, k + 1)
            ecart, y, me, k = best
            fac = max(0.92, min(1.08, debit_ref / me["debit"])) if me["debit"] else 1.0
            if abs(fac - 1) > 0.005:
                y = V.atempo(y, fac)
            y = resample(y, V.SR, SR_OUT)
            y = A.normalize(y, SR_OUT, lufs_ref)
            if o["anciennes"] and o["apres_cle"] is None and o["avant_cle"] is None:
                pass
            if not o["anciennes"]:
                y = np.concatenate([np.zeros(int(0.4 * SR_OUT), dtype="float32"), y])
            colle = y.astype("float32")
            info.update({"prise": k, "f0": me["f0"], "f0_paragraphe": round(f0_ref, 1), "ecart_dt": round(ecart, 2),
                         "debit_prise": me["debit"], "debit_paragraphe": debit_ref, "atempo": round(fac, 3),
                         "duree": round(len(colle) / SR_OUT, 2), "lufs": round(lufs_ref, 1)})
        edits.append((a, b, colle))
        rapport.append(info)
    edits.sort(key=lambda e: e[0])
    out, pos = [], 0
    nf = int(FADE * SR_OUT)
    ramp = np.linspace(0, 1, nf, dtype="float32")
    for a, b, colle in edits:
        ia, ib = int(a * SR_OUT), int(b * SR_OUT)
        seg = x[pos:ia].copy()
        if len(seg) > nf:
            seg[-nf:] *= ramp[::-1]
        out.append(seg)
        if len(colle) > 2 * nf:
            colle = colle.copy()
            colle[:nf] *= ramp
            colle[-nf:] *= ramp[::-1]
        out.append(colle)
        pos = ib
    tail = x[pos:].copy()
    if len(tail) > nf:
        tail[:nf] *= ramp
    out.append(tail)
    y = np.concatenate(out)
    import soundfile as sf
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/v.wav", y, SR_OUT)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{d}/v.wav", "-c:a", "libmp3lame", "-b:a", "256k",
                        os.path.join(ep, "voix.mp3")], check=True)
    json.dump({"ancienne_duree": round(len(x) / SR_OUT, 2), "nouvelle_duree": round(len(y) / SR_OUT, 2), "retouches": rapport},
              open(os.path.join(ep, "voix_retouches.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"voix.mp3 : {len(x) / SR_OUT:.2f} s → {len(y) / SR_OUT:.2f} s ; détail dans voix_retouches.json")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
