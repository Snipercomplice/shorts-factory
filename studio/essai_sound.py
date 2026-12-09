#!/usr/bin/env python3
"""Essai de studio/sound.py : les deux modes (Reel, HORS_REEL=1), chaque refus, et le silence de la musique mesuré.

  python3 studio/essai_sound.py        # ou : python3 studio/sound.py --essai
Code de sortie 1 si un seul cas ne rend pas ce qui est attendu.

Méthode : un pack son de quelques fichiers est écrit dans un dossier temporaire (bruit filtré : il tient lieu
d'enregistrement pour l'essai, rien n'en sort), avec un sound.json de 28 s. studio/sound.py est lancé pour de bon,
dans un sous-processus, une fois par cas ; on lit son code de sortie, son message et la piste musique.wav qu'il écrit.
Les secondes attendues (début du fondu, silence) sont lues dans editorial/en_vigueur.json → reperes.film.fenetres,
comme le fait l'outil : l'essai ne les réécrit pas. Rien n'est écrit dans le dépôt.
Dépendances : numpy, soundfile (comme studio/sound.py).
"""
import json, os, subprocess, sys, tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
SR = 44100


def main():
    import numpy as np, soundfile as sf
    fen = json.load(open(os.path.join(RACINE, "editorial", "en_vigueur.json"), encoding="utf-8"))["reperes"]["film"]["fenetres"]
    d0, d1 = fen["musique_fondu_debut"], fen["musique_silence"]
    rate = total = 0

    def dire(ok, nom, detail=""):
        nonlocal rate, total
        total += 1
        rate += 0 if ok else 1
        print(f"  {'ok ' if ok else 'RATÉ'} {nom}" + ("" if ok else f"\n       {detail}"))

    with tempfile.TemporaryDirectory() as tmp:
        pack = os.path.join(tmp, "pack", "norm")
        os.makedirs(pack)
        rng = np.random.default_rng(7)
        for nom, dur in (("music_essai", 40.0), ("whoosh_1", 0.7), ("whoosh_2", 0.7), ("whoosh_3", 0.7), ("porte", 0.5), ("maison_clunk", 0.9)):
            sf.write(os.path.join(pack, nom + ".wav"), (rng.standard_normal(int(dur * SR)) * 0.2).astype("float32"), SR)

        def lancer(music, cues, hors_reel=False, pack_dir=pack):
            """→ (code, message, piste musique mono ou None)."""
            d = tempfile.mkdtemp(dir=tmp)
            json.dump({"total": 28.0, "pulse_from": 3.0, "music": music, "bank": None, "cues": cues}, open(os.path.join(d, "sound.json"), "w"))
            env = {k: v for k, v in os.environ.items() if k not in ("HORS_REEL", "SOUND_PACK", "SOUND_PACK2")}
            env["SOUND_PACK"] = pack_dir
            if hors_reel:
                env["HORS_REEL"] = "1"
            r = subprocess.run([sys.executable, os.path.join(ICI, "sound.py"), os.path.join(d, "sound.json"),
                                os.path.join(d, "musique.wav"), os.path.join(d, "sfx.wav")], capture_output=True, text=True, env=env)
            m = None
            if r.returncode == 0 and os.path.isfile(os.path.join(d, "musique.wav")):
                m = sf.read(os.path.join(d, "musique.wav"))[0].mean(1)
            return r.returncode, (r.stdout + r.stderr).strip(), m

        def niveau(m, a, b):
            x = m[int(a * SR):int(b * SR)]
            return float(np.sqrt((x ** 2).mean())) if len(x) else 0.0

        MUS = {"file": "music_essai"}
        PORTE = [{"sfx": "whoosh", "at": 5.0, "gain": 0.4, "dur": 0.6}, {"sfx": "impact", "file": "porte", "at": 21.0, "gain": 0.4}]

        # ---- Reel : ce qui doit passer
        c, msg, m = lancer(MUS, PORTE)
        dire(c == 0 and m is not None, "Reel, musique et bruitages du pack : accepté", msg)
        if m is not None:
            dire(niveau(m, 0.3, d0) > 0.05, f"la musique est là de 0,3 à {d0:g} s", f"niveau {niveau(m, 0.3, d0):.4f}")
            dire(float(np.abs(m[int(round(d1 * SR)) + 1:]).max()) == 0.0, f"zéro exact après {d1:g} s, jusqu'à la fin",
                 f"crête après le silence : {float(np.abs(m[int(d1 * SR) + 1:]).max())}")
            dire(0 < niveau(m, d0 + 0.05, d1 - 0.05) < niveau(m, 0.3, d0), "le fondu descend entre les deux (ni coupe sèche ni palier)",
                 f"fondu {niveau(m, d0 + 0.05, d1 - 0.05):.4f}, avant {niveau(m, 0.3, d0):.4f}")
        c, msg, m = lancer({**MUS, "out_at": d0, "out_fade": d1 - d0}, PORTE)
        dire(c == 0 and m is not None and float(np.abs(m[int(round(d1 * SR)) + 1:]).max()) == 0.0,
             "Reel, out_at et out_fade écrits aux bornes de la règle : accepté, même silence", msg)

        # ---- Reel : chaque refus
        for nom, music, cues, mot in (
            ("Reel sans « sound.music.file » : la nappe synthétisée est refusée", {}, PORTE, "nappe synthétisée"),
            ("Reel, bruitage sans fichier du pack (souffle « hiss ») : refusé", MUS, PORTE + [{"sfx": "hiss", "at": 8.0}], "serait synthétisé"),
            ("Reel, fichier « maison_ » (synthèse de sfx_maison.py) : refusé", MUS, PORTE + [{"sfx": "impact", "file": "maison_clunk", "at": 9.0}], "synthèse maison"),
            (f"Reel, fondu qui finit après {d1:g} s (out_fade trop long) : refusé", {**MUS, "out_at": d0, "out_fade": d1 - d0 + 0.1}, PORTE, "sortent de R12"),
            (f"Reel, musique coupée avant {d0:g} s (out_at trop tôt) : refusé", {**MUS, "out_at": d0 - 1.0, "out_fade": 0.5}, PORTE, "sortent de R12"),
        ):
            c, msg, m = lancer(music, cues)
            dire(c != 0 and mot in msg and "HORS_REEL=1" in msg, nom, f"code {c} : {msg[-300:]}")
        c, msg, m = lancer(MUS, PORTE, pack_dir=os.path.join(tmp, "absent"))
        dire(c != 0 and "introuvable dans le pack" in msg, "Reel, pack son absent : refusé, rien n'est synthétisé à la place", f"code {c} : {msg[-300:]}")

        # ---- hors Reel : comme avant la V2
        c, msg, m = lancer({}, [{"sfx": "hiss", "at": 8.0}], hors_reel=True)
        dire(c == 0 and m is not None and niveau(m, d1 + 1, 20) > 0.01, "HORS_REEL=1 sans musique du pack : nappe et bruitage synthétisés, musique tout du long", msg)
        c, msg, m = lancer(MUS, PORTE + [{"sfx": "impact", "file": "maison_clunk", "at": 9.0}], hors_reel=True)
        dire(c == 0 and m is not None and niveau(m, d1 + 1, 20) > 0.01, "HORS_REEL=1 avec le pack, sans out_at : musique tout du long, « maison_ » admis", msg)
        c, msg, m = lancer({**MUS, "out_at": 2.0, "out_fade": 0.5}, PORTE, hors_reel=True)
        dire(c == 0 and m is not None and niveau(m, 0.3, 2.0) > 0.05 and float(np.abs(m[int(2.5 * SR) + 1:]).max()) == 0.0,
             "HORS_REEL=1 avec out_at 2 s et out_fade 0,5 s : valeurs libres, silence après 2,5 s", msg)

    print(f"== essai de studio/sound.py : {'RATÉ, ' + str(rate) + ' cas sur ' + str(total) if rate else str(total) + ' sur ' + str(total) + ' comme attendu'}")
    return 1 if rate else 0


if __name__ == "__main__":
    sys.exit(main())
