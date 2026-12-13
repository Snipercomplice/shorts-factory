#!/usr/bin/env python3
"""Essai du verrou des règles (tools/verrou_regles.py) : prouve que chaque règle sait refuser, et seule.

  python3 tools/essai_verrou.py          # ou : python3 tools/verrou_regles.py --essai
Code de sortie 1 si un seul cas ne rend pas ce qui est attendu.

Méthode : un film de référence complet est construit dans un dossier temporaire (dossier essais/ref, épisode
en_ep900_ref, vidéo et son de synthèse, verdicts de fils séparés, reçu d'export). Il doit passer l'export et la sortie.
Puis, pour chaque règle de editorial/regles_film.json, une seule chose est abîmée dans une copie : le verrou doit
refuser, et les règles citées dans le refus doivent être exactement celles attendues. Des cas s'ajoutent pour les
accords de h, le reçu, le rythme (une sortie par jour de Bruxelles), la baisse et la promesse de série. Enfin une
tournée à blanc : les trois outils de publication (instagram_publish.py, facebook_publish.py, youtube_uploadpost.py)
sont lancés pour de bon sur un dépôt de synthèse, sans réseau, sur un épisode hors créneau, un deuxième du jour et
une promesse non tenue : aucun ne publie, et le motif s'écrit dans statut.json.
Export de la chaîne fixe (en réserve) : tools/export.sh CHAINE_FIXE=1 est lancé pour de bon sur un clip de 2 s ; un
épisode non nommé dans config → verrou_sortie.chaine_fixe n'est pas encodé, un épisode nommé l'est sans reçu, sa
relecture est préparée (RELECTURES pointe sur un dossier temporaire) et il ne sort qu'avec le verdict du film.
L'essai lit les vraies règles, les vrais repères (editorial/en_vigueur.json) et la vraie config : une règle ajoutée
sans cas ici fait échouer l'essai (« règle sans cas »). Rien n'est écrit dans le dépôt.
Dépendances : ffmpeg, numpy (comme tools/attention.py).
"""
import csv
import json, os, re, shutil, sys, tempfile, wave

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, ICI)
import attention, verrou_regles as V  # noqa: E402

EP, PROMIS = "en_ep900_ref", "en_ep901_promis"
SCRIPT = ["My car door bit me again this morning.",
          "I used to blame the cheap seat covers, so I swapped them out.",
          "But the spark is not hiding in the seat.",
          "It builds on me every time I slide out, and it jumps when my hand nears the metal.",
          "So now I hold the door frame while I step out, and the charge drains away.",
          "Ten winters of zaps, gone with one hand on the frame."]
EVENTS = [{"name": "texte_hook", "t": 0.0, "fin": 3.6, "zone": "haut", "texte": "WHY DOES MY DOOR BITE?"},
          {"name": "serie", "t": 4.5, "fin": 7.0}, {"name": "relance1", "t": 10.0},
          {"name": "texte", "t": 12.0, "fin": 15.0, "texte": "STATIC"}, {"name": "relance2", "t": 20.0},
          {"name": "pause_prediction", "t": 20.6, "fin": 21.3}, {"name": "raton_regard", "t": 20.7},
          {"name": "payoff", "t": 22.0}, {"name": "sting", "t": 22.0, "fin": 22.8}, {"name": "raton_regard", "t": 23.5},
          {"name": "pause_payoff", "t": 24.0, "fin": 24.6}, {"name": "ouverture", "t": 26.5}, {"name": "serie", "t": 26.0, "fin": 28.0}]
CONTROLE = """# Contrôle : film de référence de l'essai du verrou
Fil fabricant : fil-fabrication
Procédés : aucun

| Règle | État |
|---|---|
| R01 | fait : profil de la portière à 2,0 s parce que l'étincelle saute entre la main et la tôle |
| R03 | fait : à 0,5 s la poignée occupe le centre du cadre, la question reste ouverte jusqu'à 22 s |
| R04 | fait : orange sur l'étincelle seule à 22,0 s, fond de nuit |
| R09 | sans objet : aucun voyant ni température dans ce film |
| R10 | fait : le raton lâche la poignée trop tôt à 9,5 s (son erreur), objets en gros plan |
| R11 | fait : planche pl_a.jpg lue autour du geste et des coupes |
| R12 | fait : ecoute_mix.txt, voix au-dessus de tout, fond 18 dB sous la voix |
| R13 | fait : à 22,0 s la main tient le cadre et rien ne saute, plus fort que l'ouverture |
| R14 | fait : six tests notés, relance 1 à 10,0 s, relance 2 à 20,0 s, payoff à 22,0 s |
| R17 | fait : la main sur le cadre de porte en gros plan à 21,5 s |
| R18 | fait : la jauge de charge monte de 3 s à 20 s |
| R19 | sans objet : une seule pièce à l'écran, la poignée, sans étiquette utile |
| R20 | sans objet : pas d'intérieur caché dans une étincelle de portière |
| R21 | fait : contraste_pic.txt et spectateur.txt, 0 alerte |
"""
ACCORD = "accord de h 9/12 18:02 Bruxelles « publie quand même »"


def ecrire(chemin, contenu):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    mode = "wb" if isinstance(contenu, bytes) else "w"
    with open(chemin, mode, **({} if mode == "wb" else {"encoding": "utf-8"})) as f:
        f.write(contenu if isinstance(contenu, (bytes, str)) else json.dumps(contenu, ensure_ascii=False, indent=1))


def jmod(chemin, fn):
    d = json.load(open(chemin, encoding="utf-8"))
    r = fn(d)
    ecrire(chemin, d if r is None else r)


def musique(chemin, fin=3.0, fondu=0.6, sting=(22.0, 22.8), duree=24.0):
    """Piste de musique de synthèse, pour l'essai seulement (un film ne sort jamais avec un son de synthèse)."""
    import numpy as np
    sr = 16000
    t = np.arange(int(sr * duree)) / sr
    env = np.clip((fin + fondu - t) / fondu, 0, 1)
    if sting:
        env = np.maximum(env, ((t >= sting[0]) & (t < sting[1])).astype(float))
    x = 0.2 * np.sin(2 * np.pi * 440 * t) * env
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with wave.open(chemin, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


CODAGE_TETE = "date_codage,episode,dossier,gros_plan,lumiere,geste,mouvement,hiver,pause_prediction,type_hook,type_fin,promesse_serie,source_promesse\n"


def _codage(c, ligne):
    """Une ligne de codage de plus pour le film de référence (la dernière compte)."""
    f = os.path.join(c.racine, "mesures/codage_prealable.csv")
    ecrire(f, open(f, encoding="utf-8").read() + ligne + "\n")


def statut(**plus):
    return {"etape": "video_validee", "special": "film_canvas", "essai": "ref", "controle": "essais/ref/CONTROLE.md",
            "pitch": "sujets/pitch_ref.md", "ok_ep": "h 9/12 10:02 Bruxelles « ok ép. »",
            "ok_planche": "h 9/12 14:30 Bruxelles « ok planche »", "ok_video": "h 9/12 17:40 Bruxelles « ok vidéo »",
            "pronostic_claude": "3-10 k : geste ordinaire, sujet large", "pronostic_h": "> 10 k (h 9/12 17:41 Bruxelles « ça va percer »)",
            "publish_at": "2026-12-10T17:00:00Z", **plus}


def construire(racine, commun):
    """Le film de référence. → chemins utiles."""
    for f in ("editorial/regles_film.json", "editorial/en_vigueur.json", "config/publication.json"):
        os.makedirs(os.path.dirname(os.path.join(racine, f)), exist_ok=True)
        shutil.copy(os.path.join(RACINE, f), os.path.join(racine, f))
    jmod(os.path.join(racine, "config/publication.json"),
         lambda c: c.update(verrou_sortie={"depuis": "2026-12-08T22:17:00Z", "chaine_fixe": []}))
    F, E = os.path.join(racine, "essais", "ref"), os.path.join(racine, "episodes", EP)
    ecrire(os.path.join(racine, "mesures/codage_prealable.csv"),
           CODAGE_TETE + "2026-12-09T09:00Z,%s,ref,o,o,o,o,o,o,prediction,boucle,-,-\n" % EP)
    ecrire(os.path.join(racine, "mesures/stats_reels.csv"),
           "releve,episode,plateforme,heures,vues,portee,duree_moy_s,partages,enregistrements,likes,commentaires,erreur\n")
    ecrire(os.path.join(racine, "sujets/pitch_ref.md"), "# Pitch accepté\nPremière phrase : « %s »\n" % SCRIPT[0])
    ecrire(os.path.join(F, "film.html"), "<html><!-- film de référence de l'essai --></html>")
    ecrire(os.path.join(F, "timeline.json"), {"events": EVENTS})
    ecrire(os.path.join(F, "CONTROLE.md"), CONTROLE)
    ecrire(os.path.join(F, "sources.md"), "- « ten winters » : image, pas un fait chiffré. Électricité statique en sortant du siège : "
           "https://www.nhtsa.gov/ (page lue le 9/12)\n")
    for f in ("images_cles.jpg", "pl_a.jpg", "contraste_pic.txt", "spectateur.txt", "ecoute_mix.txt",
              "voix/prise_A.mp3", "voix/prise_B.mp3", "voix/prise_C.mp3"):
        ecrire(os.path.join(F, f), ("pièce de l'essai : " + f).encode())
    musique(os.path.join(F, "musique.wav"))
    ecrire(os.path.join(E, "script.json"), {"id": EP, "lang": "en", "lines": [{"text": l} for l in SCRIPT]})
    ecrire(os.path.join(E, "sons.json"), {"licence": "Mixkit Sound Effects Free License", "sons": {
        "zap": {"id": 1, "url": "https://assets.mixkit.co/active_storage/sfx/1/1.wav", "page": "https://mixkit.co/free-sound-effects/"}}})
    ecrire(os.path.join(E, "publication.json"), {
        "instagram": {"caption": "The spark builds on you, not on the seat. Hold the door frame while you step out."},
        "couverture": {"t": 0.5, "lignes": ["WHY DOES", "MY DOOR", "*BITE?*"]},
        "serie": {"nom": "WHAT YOUR CAR HIDES", "n": 1, "t": 4.5, "fin": True, "suite": {"fin": "boucle"}},
        "exceptions": [{"texte": "Humid days: much weaker charge.", "source": "https://www.nhtsa.gov/"}]})
    ecrire(os.path.join(E, "images/couverture.jpg"), b"couverture de l'essai")
    ecrire(os.path.join(E, "statut.json"), statut())
    export = os.path.join(racine, "exports", EP, "Ref_Instagram.mp4")
    ecrire(export, b"export de l'essai")
    h = lambda f: V.sha256(os.path.join(F, f))
    ecrire(os.path.join(F, "verdict_images.json"), {"fil": "fil-juge-images", "date": "2026-12-09T13:05Z",
           "fichiers": {"images_cles.jpg": h("images_cles.jpg")}, "verdicts": {"R24": "au niveau", "R25": "compris"}})
    ecrire(os.path.join(F, "verdict_voix.json"), {"fil": "fil-juge-voix", "date": "2026-12-09T15:10Z",
           "fichiers": {"voix/prise_B.mp3": h("voix/prise_B.mp3")}, "verdicts": {"R08": "au niveau"}})
    ecrire(os.path.join(F, "verdict_film.json"), {"fil": "fil-relecteur", "date": "2026-12-09T17:20Z",
           "fichiers": {"Ref_Instagram.mp4": V.sha256(export)},
           "verdicts": {"R02": "au niveau", "R29": {"gagnants": ["pince", "garage", "buee"], "image": "au niveau",
                                                    "son": "au niveau", "rythme": "au niveau"}}})
    video, son = attention._film_essai(commun, "ref", 28.0, [(20.6, 21.3), (24.0, 24.6)])
    return {"racine": racine, "F": F, "E": E, "video": video, "son": son, "export": export}


class Copie:
    """Une copie du film de référence, qu'un cas abîme."""

    def __init__(self, base, dossier, commun):
        shutil.copytree(base["racine"], dossier)
        self.racine, self.commun = dossier, commun
        self.F, self.E = os.path.join(dossier, "essais", "ref"), os.path.join(dossier, "episodes", EP)
        self.video, self.son = base["video"], base["son"]
        self.export = os.path.join(dossier, "exports", EP, "Ref_Instagram.mp4")

    def ligne(self, rid, texte):
        p = os.path.join(self.F, "CONTROLE.md")
        garde = [l for l in open(p, encoding="utf-8").read().splitlines() if not re.match(rf"\|\s*{rid}\s*\|", l)]
        ecrire(p, "\n".join(garde + ([f"| {rid} | {texte} |"] if texte else [])) + "\n")

    def tl(self, fn):
        jmod(os.path.join(self.F, "timeline.json"), lambda d: {"events": fn(d["events"])})

    def script(self, fn):
        jmod(os.path.join(self.E, "script.json"), lambda d: d.update(lines=[{"text": l} for l in fn(list(SCRIPT))]))

    def j(self, ou, nom, fn):
        jmod(os.path.join(ou, nom), fn)

    def episode(self, eid, statut_, publication=None):
        ecrire(os.path.join(self.racine, "episodes", eid, "statut.json"), statut_)
        if publication is not None:
            ecrire(os.path.join(self.racine, "episodes", eid, "publication.json"), publication)


def _set(e, nom, **kv):
    return [{**x, **kv} if x["name"] == nom else x for x in e]


def cas_export():
    """(nom, ce qu'on abîme, règles attendues dans le refus). Ensemble vide = le film doit passer."""
    cas = []
    for rid in ("R01", "R04", "R09", "R13", "R17", "R18", "R19", "R20"):
        cas.append((f"{rid} : ligne de CONTROLE.md réduite à « fait : oui »", lambda c, r=rid: c.ligne(r, "fait : oui"), {rid}))
    cas += [
        ("R01 : « fait » sans seconde ni fichier", lambda c: c.ligne("R01", "fait : le cadrage sert bien l'histoire de ce Reel"), {"R01"}),
        ("R03 : texte du hook sorti à 2,0 s", lambda c: c.tl(lambda e: _set(e, "texte_hook", fin=2.0)), {"R03"}),
        ("R03 et R05 : texte du hook encore là à 5,2 s, sur le repère de série", lambda c: c.tl(lambda e: _set(e, "texte_hook", fin=5.2)), {"R03", "R05"}),
        ("R03 : texte du hook en bas", lambda c: c.tl(lambda e: _set(e, "texte_hook", zone="bas")), {"R03"}),
        ("R05 : un texte de plus pendant le repère de série", lambda c: c.tl(lambda e: e + [{"name": "texte", "t": 5.0, "fin": 6.5}]), {"R05"}),
        ("R06 : le nombre dit n'est plus dans sources.md", lambda c: ecrire(os.path.join(c.F, "sources.md"), "Source : https://www.nhtsa.gov/\n"), {"R06"}),
        ("R06 : sources.md sans lien", lambda c: ecrire(os.path.join(c.F, "sources.md"), "« ten winters » : image.\n"), {"R06"}),
        ("R07 : « Follow for more » à la fin du script", lambda c: c.script(lambda l: l[:-1] + [l[-1] + " Follow for more."]), {"R07"}),
        ("R07 : « send this to » dans la légende", lambda c: c.j(c.E, "publication.json", lambda d: d["instagram"].update(caption="Send this to a friend.")), {"R07"}),
        ("R07 : « Save this » en deuxième phrase", lambda c: c.script(lambda l: [l[0], "Save this."] + l[1:]), {"R07"}),
        ("R08 : verdict de voix rendu par le fil qui fabrique", lambda c: c.j(c.F, "verdict_voix.json", lambda d: d.update(fil="Fil-Fabrication")), {"R08"}),
        ("R08 : prise changée depuis le verdict", lambda c: ecrire(os.path.join(c.F, "voix/prise_B.mp3"), b"autre prise"), {"R08"}),
        ("R10 : aucun regard du raton pendant le payoff", lambda c: c.tl(lambda e: [x for x in e if not (x["name"] == "raton_regard" and x["t"] > 22)]), {"R10"}),
        ("R11 : la planche citée n'existe pas", lambda c: c.ligne("R11", "fait : planche pl_zz.jpg lue autour du geste"), {"R11"}),
        ("R12 : musique encore là à 8 s", lambda c: musique(os.path.join(c.F, "musique.wav"), fin=8.0), {"R12"}),
        ("R12 : sting de 2 s", lambda c: (musique(os.path.join(c.F, "musique.wav"), sting=(22.0, 24.0)), c.tl(lambda e: _set(e, "sting", fin=24.0))), {"R12"}),
        ("R12 : un son hors de Mixkit", lambda c: c.j(c.E, "sons.json", lambda d: d["sons"].update(bip={"url": "numpy", "licence": "maison"})), {"R12"}),
        ("R14 : relance 1 à 13 s", lambda c: (c.tl(lambda e: _set(e, "relance1", t=13.0))), {"R14"}),
        ("R16 : première phrase changée, sans écart signalé", lambda c: c.script(lambda l: ["My car door zapped me again this morning."] + l[1:]), {"R16"}),
        ("R16 : première phrase changée, écart daté sur la ligne R16", lambda c: (c.script(lambda l: ["My car door zapped me again this morning."] + l[1:]),
                                                                           c.ligne("R16", "fait : écart signalé à h le 9/12 à 11:40, « zapped » au lieu de « bit »")), set()),
        ("R21 : les fichiers de résultat cités n'existent pas", lambda c: c.ligne("R21", "fait : contraste_zz.txt et spectateur_zz.txt, 0 alerte"), {"R21"}),
        ("R23 : deux prises de voix seulement", lambda c: os.remove(os.path.join(c.F, "voix/prise_C.mp3")), {"R23"}),
        ("R24 : images clés jugées en dessous", lambda c: c.j(c.F, "verdict_images.json", lambda d: d["verdicts"].update(R24="en dessous")), {"R24"}),
        ("R24 : « sans objet » vers un film sans verdict", lambda c: c.j(c.F, "verdict_images.json", lambda d: d["verdicts"].update(R24="sans objet : essais/inconnu")), {"R24"}),
        ("R24 et R25 : images clés changées depuis le verdict", lambda c: ecrire(os.path.join(c.F, "images_cles.jpg"), b"autres images"), {"R24", "R25"}),
        ("R25 : une image clé non comprise à l'aveugle", lambda c: c.j(c.F, "verdict_images.json", lambda d: d["verdicts"].update(R25="non compris")), {"R25"}),
        ("R25 : non comprise, accord de h daté sur la ligne", lambda c: (c.j(c.F, "verdict_images.json", lambda d: d["verdicts"].update(R25="non compris")),
                                                                    c.ligne("R25", ACCORD)), set()),
        ("R25 : non comprise, accord de h sans heure", lambda c: (c.j(c.F, "verdict_images.json", lambda d: d["verdicts"].update(R25="non compris")),
                                                             c.ligne("R25", "accord de h « publie quand même »")), {"R25"}),
        ("R08, R24, R25 : CONTROLE.md sans « Fil fabricant »", lambda c: ecrire(os.path.join(c.F, "CONTROLE.md"), CONTROLE.replace("Fil fabricant : fil-fabrication\n", "")), {"R08", "R24", "R25"}),
        ("R26 : 2,5 s sans voix ni son net à 12 s", lambda c: setattr(c, "son", attention._film_essai(c.commun, "trou", 28.0, [(12.0, 14.5)])[1]), {"R26"}),
        ("R26 : pause de prédiction déclarée de 1,4 s", lambda c: c.tl(lambda e: _set(e, "pause_prediction", fin=22.0)), {"R26"}),
        ("R27 : traits non codés", lambda c: ecrire(os.path.join(c.racine, "mesures/codage_prealable.csv"), "date_codage,episode,dossier\n"), {"R27"}),
        ("R27 : ligne d'avant la V2, sans pause de prédiction, type de hook ni type de fin", lambda c: ecrire(os.path.join(c.racine, "mesures/codage_prealable.csv"),
            "date_codage,episode,dossier,gros_plan,lumiere,geste,mouvement,hiver\n2026-12-09T09:00Z,%s,ref,o,o,o,o,o\n" % EP), {"R27"}),
        ("R27 : type de hook hors de la liste", lambda c: _codage(c, "2026-12-09T09:30Z,%s,ref,o,o,o,o,o,o,choc,boucle,-,-" % EP), {"R27"}),
        ("R27 : fin codée « save », publication.json dit « boucle »", lambda c: _codage(c, "2026-12-09T09:30Z,%s,ref,o,o,o,o,o,o,prediction,save,-,-" % EP), {"R27"}),
        ("R27 : recodé avant la sortie, la dernière ligne dit « boucle »", lambda c: (_codage(c, "2026-12-09T09:30Z,%s,ref,o,o,o,o,o,o,prediction,save,-,-" % EP),
                                                                             _codage(c, "2026-12-09T09:40Z,%s,ref,o,o,o,o,o,n,affirmation,boucle,-,-" % EP)), set()),
        ("R30 : « Tomorrow » promet un épisode sans « ok vidéo »", lambda c: _promesse(c, "Tomorrow", {"ok_ep": "h 9/12 10:05 « ok ép. »"}), {"R30"}),
        ("R30 : « Tomorrow » promet un épisode qui a son « ok vidéo »", lambda c: _promesse(c, "Tomorrow", {"ok_ep": "h 9/12 10:05 « ok ép. »", "ok_video": "h 9/12 17:45 « ok vidéo »"}), set()),
        ("R30 : « Next » promet un épisode qui a son « ok ép. »", lambda c: _promesse(c, "Next", {"ok_ep": "h 9/12 10:05 « ok ép. »"}), set()),
        ("R30 : « Next » promet un épisode que h n'a pas accepté", lambda c: _promesse(c, "Next", {}), {"R30"}),
        ("R30 : promesse sans source", lambda c: _promesse(c, "Next", {"ok_ep": "h 9/12 10:05 « ok ép. »"}, source=""), {"R30"}),
        ("R31 : script de 112 mots", lambda c: c.script(lambda l: l[:3] + ["And every dry cold day the charge on my coat climbs higher than the day before, because the air "
                                                               "outside holds almost no water to carry it away from me while I drive to work and back home."] + l[3:]), {"R31"}),
        ("R31 : film de 20 s", lambda c: setattr(c, "video", attention._film_essai(c.commun, "court", 20.0, [])[0]), {"R31"}),
        ("R31 : film de 20 s, accord de h sur R31 et R14", lambda c: (setattr(c, "video", attention._film_essai(c.commun, "court", 20.0, [])[0]),
                                                                 c.ligne("R31", ACCORD), c.ligne("R14", ACCORD)), set()),
    ]
    return cas


def _promesse(c, mot, statut_promis, source="https://www.nhtsa.gov/"):
    c.episode(PROMIS, {"etape": "script", **statut_promis})
    c.j(c.E, "publication.json", lambda d: d["serie"].update(suite={"episode": PROMIS, "mot": mot, "source": source}))
    _codage(c, "2026-12-09T09:30Z,%s,ref,o,o,o,o,o,o,prediction,serie,%s,%s" % (EP, PROMIS, source or "-"))   # la fin codée suit celle de publication.json (R27)
    c.script(lambda l: l[:-1] + [f"{mot}: the click my key makes when its battery is dying."])


def _recu(c, fn):
    jmod(os.path.join(c.F, V.RECU), fn)


def _lot_v2(c, vues_apres, levee=None):
    """14 Reels V2 sortis du 26/11 au 9/12, relevés à 24 h : 7 à 3 000 vues, puis 7 à « vues_apres »."""
    lignes = open(os.path.join(c.racine, "mesures/stats_reels.csv"), encoding="utf-8").read()
    for i in range(14):
        eid = f"en_ep8{i:02d}_lot"
        jour = f"2026-11-{26 + i:02d}" if i < 5 else f"2026-12-{i - 4:02d}"
        c.episode(eid, {"etape": "video_validee", "publish_at": f"{jour}T17:00:00Z", "instagram_id": "1"},
                  {"serie": {"nom": "WHAT YOUR CAR HIDES", "n": i, "suite": {"fin": "boucle"}}})
        lignes += f"{jour}T18:00+00:00,{eid},instagram,25.0,{3000 if i < 7 else vues_apres},2000,15.0,1,1,1,1,\n"
    ecrire(os.path.join(c.racine, "mesures/stats_reels.csv"), lignes)
    jmod(os.path.join(c.racine, "config/publication.json"),
         lambda d: (d["verrou_sortie"].update(depuis="2026-11-01T00:00:00Z"), d.setdefault("baisse", {}).update(levee_h=levee)) and None)


def cas_sortie():
    promet = lambda eid: {"serie": {"nom": "WHAT YOUR CAR HIDES", "n": 0, "suite": {"episode": eid, "mot": "Next", "source": "https://www.nhtsa.gov/"}}}
    avant = {"etape": "video_validee", "publish_at": "2026-12-09T17:00:00Z", "instagram_id": "1"}
    return [
        ("R02 : dessin jugé en dessous", lambda c: c.j(c.F, "verdict_film.json", lambda d: d["verdicts"].update(R02="en dessous")), {"R02"}),
        ("R02 : en dessous, accord de h daté", lambda c: (c.j(c.F, "verdict_film.json", lambda d: d["verdicts"].update(R02="en dessous")), c.ligne("R02", ACCORD)), set()),
        ("R15 : « ok planche » absent", lambda c: c.j(c.E, "statut.json", lambda d: d.pop("ok_planche") and None), {"R15"}),
        ("R15 : « ok vidéo » sans heure", lambda c: c.j(c.E, "statut.json", lambda d: d.update(ok_video="ok vidéo")), {"R15"}),
        ("R22 : couverture absente", lambda c: os.remove(os.path.join(c.E, "images/couverture.jpg")), {"R22"}),
        ("R22 : ni exceptions ni « exceptions_aucune »", lambda c: c.j(c.E, "publication.json", lambda d: d.pop("exceptions") and None), {"R22"}),
        ("R28 : sortie à 23:30 Bruxelles sans raison", lambda c: c.j(c.E, "statut.json", lambda d: d.update(publish_at="2026-12-10T22:30:00Z")), {"R28"}),
        ("R28 : sortie à 23:30 Bruxelles, raison écrite", lambda c: c.j(c.E, "statut.json", lambda d: d.update(publish_at="2026-12-10T22:30:00Z", heure_hors_creneau="h 9/12 : test du soir")), set()),
        ("R29 : rythme en dessous des gagnants", lambda c: c.j(c.F, "verdict_film.json", lambda d: d["verdicts"]["R29"].update(rythme="en dessous")), {"R29"}),
        ("R29 : deux gagnants seulement", lambda c: c.j(c.F, "verdict_film.json", lambda d: d["verdicts"]["R29"].update(gagnants=["pince", "garage"])), {"R29"}),
        ("R02 et R29 : verdict rendu par le fil qui fabrique", lambda c: c.j(c.F, "verdict_film.json", lambda d: d.update(fil="fil-fabrication")), {"R02", "R29"}),
        ("R30 : le Reel précédent a promis un autre épisode", lambda c: c.episode("en_ep899_avant", avant, promet("en_ep777_autre")), {"R30"}),
        ("R30 : le Reel précédent a promis celui-ci", lambda c: c.episode("en_ep899_avant", avant, promet(EP)), set()),
        ("reçu : film sans reçu d'export", lambda c: os.remove(os.path.join(c.F, V.RECU)), {"reçu"}),
        ("reçu : film.html changé depuis l'export", lambda c: ecrire(os.path.join(c.F, "film.html"), "<html>retouché</html>"), {"reçu"}),
        ("reçu, R02, R29 : la vidéo qui sort n'est pas l'export jugé", lambda c: ecrire(c.export, b"autre export"), {"reçu", "R02", "R29"}),
        ("reçu : export parti sans verrou, sans accord", lambda c: _recu(c, lambda d: d.update(sans_verrou="pressé", accord_h="")), {"reçu"}),
        ("reçu : export parti sans verrou, accord daté de h", lambda c: _recu(c, lambda d: d.update(sans_verrou="test", accord_h="h 9/12 18:02 « vas-y sans le verrou »")), set()),
        ("rythme : un autre épisode validé sort le même jour, plus tôt", lambda c: c.episode("en_ep898_matin", {"etape": "video_validee", "publish_at": "2026-12-10T13:30:00Z"}), {"rythme"}),
        ("rythme : un autre épisode déjà sorti le même jour, plus tard", lambda c: c.episode("en_ep898_soir", {"etape": "video_validee", "publish_at": "2026-12-10T18:30:00Z", "facebook_id": "1"}), {"rythme"}),
        ("rythme : deuxième sortie du jour, accord daté de h dans statut.json", lambda c: (c.episode("en_ep898_matin", {"etape": "video_validee", "publish_at": "2026-12-10T13:30:00Z"}), c.j(c.E, "statut.json", lambda d: d.update(rythme_hors_regle="h 10/12 12:00 « go, publie maintenant »"))), set()),
        ("rythme : deuxième sortie du jour, accord sans date ni mots de h", lambda c: (c.episode("en_ep898_matin", {"etape": "video_validee", "publish_at": "2026-12-10T13:30:00Z"}), c.j(c.E, "statut.json", lambda d: d.update(rythme_hors_regle="h est d'accord"))), {"rythme"}),
        ("rythme : l'autre épisode du jour est abandonné partout", lambda c: c.episode("en_ep898_matin", {"etape": "video_validee", "publish_at": "2026-12-10T13:30:00Z", "plateformes": {"instagram": "abandonné par h"}}), set()),
        ("rythme : baisse déclenchée (médiane 3 000 puis 1 500), sortie la veille", lambda c: _lot_v2(c, 1500), {"rythme"}),
        ("rythme : même baisse, levée écrite de h", lambda c: _lot_v2(c, 1500, {"le": "2026-12-10T08:00:00Z", "mots": "h 10/12 09:00 « on reprend une par jour »"}), set()),
        ("rythme : pas de baisse (3 000 puis 2 800), sortie la veille", lambda c: _lot_v2(c, 2800), set()),
        ("pronostics : celui de Claude absent", lambda c: c.j(c.E, "statut.json", lambda d: d.pop("pronostic_claude") and None), {"pronostics"}),
        ("pronostics : celui de Claude en probabilité, sans bande", lambda c: c.j(c.E, "statut.json", lambda d: d.update(pronostic_claude="P(> 10 k à H+24) = 30 %")), {"pronostics"}),
        ("pronostics : celui de h absent", lambda c: c.j(c.E, "statut.json", lambda d: d.pop("pronostic_h") and None), {"pronostics"}),
        ("pronostics : h n'en donne pas, demande datée", lambda c: c.j(c.E, "statut.json", lambda d: d.update(pronostic_h="non donné (demandé le 9/12 17:20 Bruxelles)")), set()),
        ("pronostics : « non donné » sans date ni heure", lambda c: c.j(c.E, "statut.json", lambda d: d.update(pronostic_h="non donné")), {"pronostics"}),
    ]


def tournee_a_blanc(base, tmp, commun, dire):
    """Les trois outils de publication, lancés pour de bon sur un dépôt de synthèse : un épisode refusé ne part pas.
    Aucun réseau : le verrou rend la main avant tout appel (mandataire HTTPS pointé sur un port mort, faux jetons)."""
    import glob, subprocess
    print("-- tournée à blanc (instagram_publish.py, facebook_publish.py, youtube_uploadpost.py)")
    maison = os.path.join(tmp, "maison")
    ecrire(os.path.join(maison, ".config/shorts-factory/facebook_token.json"), {"access_token": "essai", "page_id": "0"})
    env = {**os.environ, "HOME": maison, "VERROU": "0", "HTTPS_PROXY": "http://127.0.0.1:9", "https_proxy": "http://127.0.0.1:9"}
    promet = {"serie": {"nom": "WHAT YOUR CAR HIDES", "n": 0, "suite": {"episode": "en_ep777_autre", "mot": "Next", "source": "https://www.nhtsa.gov/"}}}
    cas = [("épisode hors créneau, sans raison", lambda c: c.j(c.E, "statut.json", lambda d: d.update(publish_at="2026-12-10T22:30:00Z")), "R28"),
           ("deuxième épisode du même jour", lambda c: c.episode("en_ep898_matin", {"etape": "video_validee", "publish_at": "2026-12-10T13:30:00Z"}), "rythme"),
           ("promesse de série non tenue", lambda c: c.episode("en_ep899_avant", {"etape": "video_validee", "publish_at": "2026-12-09T17:00:00Z", "instagram_id": "1"}, promet), "R30")]
    for i, (nom, abimer, attendu) in enumerate(cas):
        c = Copie(base, os.path.join(tmp, f"tournee{i}"), commun)
        os.makedirs(os.path.join(c.racine, "tools"))
        for f in glob.glob(os.path.join(ICI, "*.py")):
            shutil.copy(f, os.path.join(c.racine, "tools"))
        abimer(c)
        t = os.path.join(c.racine, "tools")
        commandes = {"Instagram": [sys.executable, "-c", f"import sys; sys.path.insert(0, {t!r}); import instagram_publish as m; m.publier('essai', '0', {c.E!r})"],
                     "Facebook": [sys.executable, os.path.join(t, "facebook_publish.py"), c.E],
                     "YouTube": [sys.executable, os.path.join(t, "youtube_uploadpost.py"), c.E]}
        for plateforme, cmd in commandes.items():
            r = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=c.racine, timeout=120)
            st = json.load(open(os.path.join(c.E, "statut.json"), encoding="utf-8"))
            retenu = "rien envoyé, verrou de sortie" in r.stdout and attendu in r.stdout and r.returncode == 0
            note = (st.get("verrou_sortie") or {}).get("etat") == "refusé" and not any(st.get(k) for k in ("instagram_id", "facebook_id", "youtube_url", "youtube_request"))
            dire(retenu and note, f"{nom} : {plateforme} ne publie pas, motif {attendu} écrit dans statut.json", {attendu},
                 [(r.stdout + r.stderr).strip()[-300:]])


def export_chaine_fixe(base, tmp, commun, dire):
    """tools/export.sh CHAINE_FIXE=1, lancé pour de bon sur un dépôt de synthèse : un épisode non nommé dans la config
    n'est pas encodé ; un épisode nommé l'est, sans reçu d'export, sa relecture est préparée, et le verdict rendu sur
    cet export le laisse passer la sortie."""
    import glob, subprocess
    print("-- export de la chaîne fixe (tools/export.sh CHAINE_FIXE=1, encodage réel d'un clip de 2 s)")
    c = Copie(base, os.path.join(tmp, "fixe"), commun)
    t = os.path.join(c.racine, "tools")
    os.makedirs(t)
    for f in glob.glob(os.path.join(ICI, "*.py")) + [os.path.join(ICI, "export.sh")]:
        shutil.copy(f, t)
    clip, son = os.path.join(tmp, "fixe_muet.mp4"), os.path.join(tmp, "fixe_mix.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=size=270x480:rate=30:duration=2", "-pix_fmt", "yuv420p", clip], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=frequency=330:duration=2", son], check=True)
    eid = "en_ep143_fixe"
    c.episode(eid, statut(essai=None, controle=None, publish_at="2026-12-11T17:00:00Z"),
              json.load(open(os.path.join(c.E, "publication.json"), encoding="utf-8")))
    ep, out = os.path.join(c.racine, "episodes", eid), os.path.join(c.racine, "exports", eid)
    ecrire(os.path.join(ep, "images/couverture.jpg"), b"couverture")
    ecrire(os.path.join(ep, "CONTROLE.md"), "Fil fabricant : fil-fabrication\n")
    ecrire(os.path.join(ep, "timeline.json"), {"lines": [{"start": 0.0, "end": 1.8}]})   # minutage de la chaîne fixe : aucun événement V2
    relectures = os.path.join(tmp, "relectures")
    base_env = {k: v for k, v in os.environ.items() if k not in ("SANS_VERROU", "HORS_REEL", "ACCORD_H", "ATTENTION_OK", "CHAINE_FIXE", "DEBRUIT")}

    def lancer(env, *args):
        r = subprocess.run(["bash", os.path.join(t, "export.sh"), clip, son, "Fixe", out, *args], capture_output=True, text=True,
                           env={**base_env, "RELECTURES": relectures, **env}, cwd=c.racine, timeout=300)
        return r.returncode, (r.stdout + r.stderr).strip()

    mp4 = lambda: sorted(os.path.basename(f) for f in glob.glob(os.path.join(out, "*.mp4")))
    code, msg = lancer({"SANS_VERROU": "Shorts EN à voix, format en réserve (studio)"})
    dire(code != 0 and not mp4(), "ancien appel de studio/produce.sh (SANS_VERROU sans dossier ni accord) : rien n'est encodé", set(), [msg[-300:]])
    code, msg = lancer({"CHAINE_FIXE": "1"}, ep)
    dire(code != 0 and "CHAÎNE FIXE refusée" in msg and not mp4(), "épisode non nommé dans la config : export refusé, rien n'est encodé", set(), [msg[-300:]])
    jmod(os.path.join(c.racine, "config/publication.json"), lambda d: d["verrou_sortie"].update(chaine_fixe=[eid]))
    code, msg = lancer({"CHAINE_FIXE": "1"})
    dire(code != 0 and not mp4(), "épisode nommé mais dossier de l'épisode non donné : export refusé", set(), [msg[-300:]])
    dur = os.path.join(c.racine, "mesures/durees_reels.csv")
    os.makedirs(os.path.dirname(dur), exist_ok=True)
    open(dur, "w", encoding="utf-8", newline="").write("episode,duree_s\nen_ep001_avant,27.3\n")
    code, msg = lancer({"CHAINE_FIXE": "1"}, ep)
    attendu = ["Fixe_Instagram.mp4", "Fixe_Snapchat.mp4", "Fixe_TikTok.mp4", "Fixe_YouTube_60fps.mp4"]
    dire(code == 0 and mp4() == attendu and not os.path.exists(os.path.join(ep, V.RECU)),
         "épisode nommé dans la config : quatre exports, pas de reçu d'export", set(), [msg[-300:]])
    notee = {l["episode"]: float(l["duree_s"]) for l in csv.DictReader(open(dur, encoding="utf-8"))} if os.path.isfile(dur) else {}
    dire(1.5 <= notee.get(eid, 0) <= 2.5, "la durée du film exporté est notée dans mesures/durees_reels.csv (clip de 2 s)", set(), [str(notee)])
    brut = open(dur, encoding="utf-8", newline="").read()
    dire(brut.startswith("episode,duree_s\nen_ep001_avant,27.3\n") and "\r" not in brut and len(notee) == 2,
         "la ligne d'un autre Reel reste à l'octet près, fin de ligne gardée", set(), [repr(brut)])
    gab = os.path.join(relectures, eid, "verdict_film_gabarit.json")
    g = json.load(open(gab, encoding="utf-8")) if os.path.isfile(gab) else {}
    lie = bool(mp4()) and g.get("fichiers") == {"Fixe_Instagram.mp4": V.sha256(os.path.join(out, "Fixe_Instagram.mp4"))}
    dire(lie and os.path.isfile(os.path.join(relectures, eid, "BRIEF.md")),
         "la relecture séparée est préparée, gabarit du verdict lié à l'export par son empreinte", set(), [msg[-300:]])
    m = V.refus_sortie(ep, None, c.racine)
    dire(_regles_du_refus(m) == {"R02", "R29"}, "sans verdict du film, l'épisode encodé ne sort pas", {"R02", "R29"}, m)
    if lie:
        g.update(fil="fil-relecteur", date="2026-12-10T12:00Z",
                 verdicts={"R02": "au niveau", "R29": {"gagnants": ["pince", "garage", "buee"], "image": "au niveau", "son": "au niveau", "rythme": "au niveau"}})
        ecrire(os.path.join(ep, "verdict_film.json"), g)
        m = V.refus_sortie(ep, None, c.racine)
        dire(m == [], "verdict rendu par un fil séparé sur cet export : l'épisode passe la sortie", set(), m)
    dire(not os.path.isdir("/mnt/project-files/relectures/" + eid), "rien n'est écrit dans le dossier partagé des relectures", set(), [])


def _regles_du_refus(manque):
    return {re.match(r"(R\d\d|reçu|rythme|pronostics)", m)[1] if re.match(r"(R\d\d|reçu|rythme|pronostics)", m) else m for m in manque}


def main():
    rate, vus = 0, set()

    def dire(ok, nom, attendu, manque):
        nonlocal rate
        rate += not ok
        print(f"  {'ok ' if ok else 'RATÉ'} {nom}" + ("" if ok else f"\n       attendu : {sorted(attendu) or 'accepté'}\n       rendu   : {manque or 'accepté'}"))

    with tempfile.TemporaryDirectory() as tmp:
        commun = os.path.join(tmp, "commun")
        os.makedirs(commun)
        base = construire(os.path.join(tmp, "base"), commun)
        manque, _ = V.verifier_export(base["F"], base["video"], base["son"], base["racine"])
        dire(not manque and os.path.exists(os.path.join(base["F"], V.RECU)), "référence : passe l'export, reçu écrit", set(), manque)
        jmod(os.path.join(base["F"], V.RECU), lambda d: d.update(exports={"Ref_Instagram.mp4": V.sha256(base["export"])}))
        manque, _ = V.verifier_sortie(base["E"], None, base["racine"])
        dire(not manque, "référence : passe la sortie", set(), manque)
        dire(V.refus_sortie(base["E"], None, base["racine"]) == [], "référence : la tournée de publication la laisse partir", set(), [])

        for moment, liste in (("export", cas_export()), ("sortie", cas_sortie())):
            print(f"-- {moment}")
            for i, (nom, abimer, attendu) in enumerate(liste):
                c = Copie(base, os.path.join(tmp, f"{moment}{i}"), commun)
                abimer(c)
                if moment == "export":
                    manque, _ = V.verifier_export(c.F, c.video, c.son, c.racine)
                else:
                    manque, _ = V.verifier_sortie(c.E, None, c.racine)
                dire(_regles_du_refus(manque) == attendu, nom, attendu, manque)
                vus |= attendu
                if "accord de h daté" in nom and not attendu:
                    journal = os.path.join(c.racine, "mesures", "passages_outre.csv")
                    dire(os.path.exists(journal) and "accord de h 9/12 18:02" in open(journal, encoding="utf-8").read(),
                         "   … et l'accord est écrit dans mesures/passages_outre.csv", set(), ["journal absent ou sans l'accord"])
                shutil.rmtree(c.racine)

        print("-- tournée de publication (refus_sortie)")
        c = Copie(base, os.path.join(tmp, "tournee"), commun)
        c.j(c.E, "statut.json", lambda d: d.pop("ok_video") and None)
        m = V.refus_sortie(c.E, None, c.racine)
        dire(_regles_du_refus(m) == {"R15"}, "épisode V2 sans « ok vidéo » : retenu", {"R15"}, m)
        V.noter_refus(c.E, m)
        dire(json.load(open(os.path.join(c.E, "statut.json"), encoding="utf-8")).get("verrou_sortie", {}).get("etat") == "refusé",
             "   … et le motif est écrit dans statut.json → verrou_sortie", set(), ["statut.json sans verrou_sortie"])
        c.episode("en_ep050_ancien", {"etape": "video_validee", "publish_at": "2026-12-07T13:30:00Z"})
        m = V.refus_sortie(os.path.join(c.racine, "episodes", "en_ep050_ancien"), None, c.racine)
        dire(m == [], "épisode programmé avant la V2 : hors champ, finit sa tournée", set(), m)
        c.episode("en_ep143_fixe", statut(essai=None, controle=None, publish_at="2026-12-11T17:00:00Z"),
                  json.load(open(os.path.join(c.E, "publication.json"), encoding="utf-8")))
        ep = os.path.join(c.racine, "episodes", "en_ep143_fixe")
        ecrire(os.path.join(ep, "images/couverture.jpg"), b"couverture")
        ecrire(os.path.join(c.racine, "exports", "en_ep143_fixe", "Fixe_Instagram.mp4"), b"export fixe")
        ecrire(os.path.join(ep, "CONTROLE.md"), "Fil fabricant : fil-fabrication\n")
        v = json.load(open(os.path.join(c.F, "verdict_film.json"), encoding="utf-8"))
        v["fichiers"] = {"Fixe_Instagram.mp4": V.sha256(os.path.join(c.racine, "exports", "en_ep143_fixe", "Fixe_Instagram.mp4"))}
        ecrire(os.path.join(ep, "verdict_film.json"), v)
        m = V.refus_sortie(ep, None, c.racine)
        dire(_regles_du_refus(m) == {"reçu"}, "épisode de la chaîne fixe non nommé dans la config : retenu", {"reçu"}, m)
        jmod(os.path.join(c.racine, "config/publication.json"), lambda d: d["verrou_sortie"].update(chaine_fixe=["en_ep143_fixe"]))
        m = V.refus_sortie(ep, None, c.racine)
        dire(m == [], "épisode de la chaîne fixe nommé dans la config, verdict du film lié à son export : part", set(), m)

        dire(V.chaine_fixe("en_ep143_fixe", c.racine)[0] and not V.chaine_fixe("en_ep144_autre", c.racine)[0] and not V.chaine_fixe("", c.racine)[0],
             "chaine_fixe() : vrai pour l'épisode nommé, faux pour un autre et pour un id vide", set(), [])

        export_chaine_fixe(base, tmp, commun, dire)
        tournee_a_blanc(base, tmp, commun, dire)

    ids = {r["id"] for r in V.regles()}
    sans = sorted(ids - vus)
    dire(not sans, f"chaque règle de regles_film.json a un cas qui la fait refuser ({len(ids & vus)} sur {len(ids)})", set(), [f"règle sans cas : {', '.join(sans)}"])
    print(f"== essai du verrou : {'RATÉ, ' + str(rate) + ' cas' if rate else 'tout est rendu comme attendu'}")
    return 1 if rate else 0


if __name__ == "__main__":
    sys.exit(main())
