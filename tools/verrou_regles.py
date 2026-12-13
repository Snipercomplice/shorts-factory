#!/usr/bin/env python3
"""Verrou des règles d'un film, V2 (cahier de h du 8/12/2026, docs/refonte_2026-12-08.md §4.1).
Une règle non rattachée à un contrôle n'est pas appliquée : ce script est ce contrôle. Un script, deux moments.

  python3 tools/verrou_regles.py essais/<nom> --video muet.mp4 --son mix.wav   # « export » : avant tout encodage (tools/export.sh)
  python3 tools/verrou_regles.py --sortie episodes/<id> [--video export.mp4]   # « sortie » : avant toute publication
  python3 tools/verrou_regles.py --liste                      # chaque règle : moment, preuve, ce que le code regarde
  python3 tools/verrou_regles.py --empreinte fichier…         # SHA-256, à recopier dans un fichier de verdict
  python3 tools/verrou_regles.py --gabarit essais/<nom> images|voix [voix/prise_B.mp3]   # verdict_<x>_gabarit.json, empreintes
                                                              # remplies, à rendre par un fil séparé (film : tools/relecteur.py)
  python3 tools/verrou_regles.py --exports essais/<nom> export.mp4…            # empreintes des exports au reçu (export.sh)
  python3 tools/verrou_regles.py --sans-verrou essais/<nom> "raison" "accord"  # reçu d'un export parti sans verrou (export.sh)
  python3 tools/verrou_regles.py --chaine-fixe <id>           # 0 si l'épisode est nommé dans config → verrou_sortie.chaine_fixe
  python3 tools/verrou_regles.py --duree <id> <vidéo>         # note la durée du film dans mesures/durees_reels.csv (tools/export.sh le fait)
                                                              # (studio/produce.sh et export.sh CHAINE_FIXE=1 : seul cas où la
                                                              # chaîne fixe, en réserve, encode un Reel ; il repasse « sortie »)
  python3 tools/verrou_regles.py --essai                      # chaque règle sait refuser (tools/essai_verrou.py)
Code de sortie : 0 = tenu ; 1 = refusé, avec la liste de ce qui manque.

Les règles, leur moment et leur sorte de preuve se lisent dans editorial/regles_film.json, champ « verrou » ; rien
n'est en dur ici, sauf le contrôle de chaque règle (CONTROLES). Quatre sortes de preuve :
  mesure       un nombre lu sur les fichiers du film (timeline.json, musique.wav, script.json, la vidéo) ;
  verdict      le fichier d'un fil séparé, lié à ce qu'il a jugé par une empreinte SHA-256 :
               {"fil": "<nom du fil qui juge>", "date": "2026-12-09T10:02Z", "fichiers": {"images_cles.jpg": "<sha256>"},
                "verdicts": {"R24": "au niveau", "R25": "compris"}}
               verdict_images.json (R24, R25 ; juge images_cles.jpg), verdict_voix.json (R08 ; juge la prise retenue de
               voix/), verdict_film.json (R02, R29 ; juge l'export Instagram). Un verdict rendu par le fil nommé à la
               ligne « Fil fabricant : <nom> » de CONTROLE.md est refusé ; un fichier changé depuis le verdict aussi ;
  fichier      une pièce présente (planches, prises de voix, statut.json, ligne de codage) ;
  declaration  une ligne de CONTROLE.md « | Rxx | … | fait : … | » qui cite une seconde du film ou un fichier qui
               existe, ou « sans objet : … » avec sa raison. Le code ne juge pas le fond : huit règles en sont là.
Une règle qui porte « ligne » demande la ligne de CONTROLE.md en plus de son contrôle. Une règle qui porte « accord_h »
se lève par « accord de h <date> <heure> « ses mots » » écrit sur sa ligne : l'accord part dans
mesures/passages_outre.csv (à committer avec le film).

Événements attendus dans essais/<nom>/timeline.json (window.timeline() du film, tools/rendu_html.mjs --timeline),
en plus de ceux du son : texte_hook {t, fin, zone}, texte {t, fin}, serie {t, fin}, relance1, relance2, payoff,
ouverture {t}, pause_prediction {t, fin}, pause_payoff {t, fin}, raton_regard {t}, sting {t, fin}. Les fenêtres
(relances, payoff, ouverture, sortie du hook, fin de la musique) se lisent dans editorial/en_vigueur.json →
reperes.film.fenetres ; les mots et la durée dans reperes.film.

Le reçu : un film qui passe l'export laisse essais/<nom>/verrou_export.json (empreintes de film.html et de
timeline.json, accords, puis empreintes des exports). La sortie le relit : un film sans reçu, ou changé depuis, ne sort
pas. La sortie applique aussi le rythme de config/publication.json → rythme (une sortie par jour de Bruxelles ; une de
plus le même jour ne passe que si statut.json → rythme_hors_regle porte l'accord daté de h avec ses mots) et la
baisse (config → baisse : une sortie tous les 2 jours quand elle est déclenchée, calculée sur les films V2 seuls), et
exige les pronostics écrits avant la sortie : statut.json → pronostic_claude et pronostic_h commencent chacun par une
bande de editorial/en_vigueur.json → reperes.mesure.bandes_pronostic (« 3-10 k : raison ») ; si h n'en donne pas,
pronostic_h dit « non donné (demandé le <date> <heure>) ». R27 exige la ligne de codage de la V2 (pause de prédiction,
type de hook, type de fin, promesse et sa source) et refuse une fin codée qui n'est pas celle de publication.json.
Les outils de publication appellent refus_sortie() avant d'envoyer : un épisode dont publish_at est postérieur à
config → verrou_sortie.depuis ne part pas tant que la sortie le refuse ; le motif s'écrit dans statut.json →
verrou_sortie.

Ce que ce verrou ne sait pas faire (à ne pas présenter comme appliqué) : juger le fond d'une déclaration ; vérifier
que h a écrit les mots recopiés dans statut.json ou CONTROLE.md ; vérifier qu'un fil « séparé » l'est vraiment (il
compare deux noms déclarés) ; lire une source (R06 vérifie que chaque nombre dit figure dans sources.md, pas qu'il est
vrai) ; appliquer le seuil mesuré de R29 (point P7), tant que mesures/barre_references.json n'existe pas.
"""
import csv, glob, hashlib, json, os, re, statistics, subprocess, sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, ICI)
import creneau, passages_outre  # noqa: E402

RECU = "verrou_export.json"
GAGNANTS = ("pince", "garage", "volant", "cle_morte", "buee")   # barre R29 : trois parmi ces cinq
TEXTES = ("texte_hook", "texte", "serie")                        # textes incrustés, en plus des sous-titres
ETAPES = ("video_validee", "programme", "publie")
NOMBRES = ("two three four five six seven eight nine ten eleven twelve fifteen twenty thirty forty fifty sixty seventy "
           "eighty ninety hundred thousand million billion half twice double triple").split()
LISTE_NOIRE = [r"follow for more", r"in conclusion", r"thanks for watching", r"\bsubscribe\b",
               r"\bfollow (me|us|for|along)\b", r"\b(hit|smash|tap|drop) (the |that |a )?like\b",
               r"\blike and (share|subscribe|follow)\b", r"\bcomment below\b", r"\b(drop|leave) (a|your) comment\b",
               r"\bshare this\b", r"\bsend (this|it) to\b", r"\btag (a|your|someone)\b", r"\blink in (the |my )?bio\b",
               r"\bdon'?t forget to (follow|like|share|subscribe|comment)\b"]
DATE = r"\b\d{1,2}/\d{1,2}\b"
HEURE = r"\b\d{1,2}\s?[:h]\s?\d{2}\b"
SECONDE = r"\b\d+(?:[.,]\d+)?\s?s\b"
FICHIER = r"[\w./-]+\.(?:jpe?g|png|json|md|txt|csv|wav|mp3|mp4|html|py|js)\b"
_cache_attention = {}


# ---------- lecture ----------

def sha256(chemin):
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def charger(chemin, defaut=None):
    try:
        return json.load(open(chemin, encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        return defaut


def regles(racine=RACINE):
    return json.load(open(os.path.join(racine, "editorial", "regles_film.json"), encoding="utf-8"))["regles"]


def date_heure(texte):
    """Vrai si le texte porte une date et une heure (ISO, ou « 9/12 18:02 »)."""
    t = str(texte or "")
    return bool(re.search(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}", t) or (re.search(DATE, t) and re.search(HEURE, t)))


def accord_ecrit(texte):
    """Vrai si le texte est un accord daté de h : date, heure et ses mots entre « »."""
    return date_heure(texte) and bool(re.search(r"«\s*\S[^»]*»", str(texte or "")))


def bande_pronostic(texte, bandes):
    """La bande par laquelle un pronostic commence (« 3-10 k : raison »), parmi celles de reperes.mesure.bandes_pronostic ;
    None sinon. Une bande citée plus loin dans la phrase (« P(> 10 k) = 30 % ») n'est pas un pronostic en bande."""
    t = str(texte or "").strip().lstrip("«\"' ").lower().replace("\u202f", " ").replace("\xa0", " ")
    for b in bandes or []:
        motif = r"\s*".join(re.escape(x) for x in re.sub(r"\s+", "", b.lower()))
        if re.match(motif + r"(?![a-z0-9])", t):
            return b
    return None


def _instant(z):
    try:
        t = datetime.fromisoformat(str(z).replace("Z", "+00:00"))
        return t if t.tzinfo else t.replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def _norme(t):
    return " ".join(re.sub(r"[^\w\s]", " ", str(t).lower().replace("’", "'")).split())


class Film:
    """Un film et ses pièces : essais/<nom> (F), episodes/<id> (E), la vidéo et le son quand ils sont donnés."""

    def __init__(self, dossier=None, episode=None, video=None, son=None, racine=RACINE):
        self.racine, self.video, self.son = racine, video, son
        self.F = os.path.abspath(dossier) if dossier else None
        self.E = os.path.abspath(episode) if episode else None
        self.accords, self.avis = [], []
        if self.F and not self.E:
            eid = self._episode_du_dossier()
            self.E = os.path.join(racine, "episodes", eid) if eid else None
        self.statut = charger(self.E and os.path.join(self.E, "statut.json"), {}) or {}
        if self.E and not self.F:
            ctl = str(self.statut.get("controle") or "")
            nom = ctl.split("/")[1] if ctl.startswith("essais/") and ctl.count("/") >= 2 else self.statut.get("essai")
            self.F = os.path.join(racine, "essais", nom) if nom else None
        lire = lambda d, f: (open(os.path.join(d, f), encoding="utf-8").read()
                             if d and os.path.exists(os.path.join(d, f)) else "")
        self.controle = lire(self.F, "CONTROLE.md") or lire(self.E, "CONTROLE.md")   # chaîne fixe : CONTROLE.md dans l'épisode
        tl = charger(self.F and os.path.join(self.F, "timeline.json"), {}) or {}
        self.events = [e for e in (tl.get("events") if isinstance(tl, dict) else tl) or [] if isinstance(e, dict)]
        self.publication = charger(self.E and os.path.join(self.E, "publication.json"), {}) or {}
        self.script = charger(self.E and os.path.join(self.E, "script.json"), {}) or {}
        self.config = charger(os.path.join(racine, "config", "publication.json"), {}) or {}
        self.reperes = ((charger(os.path.join(racine, "editorial", "en_vigueur.json"), {}) or {}).get("reperes") or {}).get("film") or {}
        self.fenetres = self.reperes.get("fenetres") or {}   # seul endroit où ces secondes s'écrivent ; absentes : le contrôle refuse
        self.recu = charger(self.F and os.path.join(self.F, RECU), None)

    def _episode_du_dossier(self):
        nom, eid = os.path.basename(self.F), None
        codes = os.path.join(self.racine, "mesures", "codage_prealable.csv")
        if os.path.exists(codes):
            for l in csv.DictReader(open(codes, encoding="utf-8")):
                if l.get("dossier") == nom:
                    eid = l.get("episode")
        if eid:
            return eid
        for f in sorted(glob.glob(os.path.join(self.racine, "episodes", "*", "statut.json"))):
            s = charger(f, {}) or {}
            if s.get("essai") == nom or str(s.get("controle") or "").startswith(f"essais/{nom}/"):
                return os.path.basename(os.path.dirname(f))
        return None

    def id(self):
        return os.path.basename(self.E) if self.E else ""

    def nom(self):
        return "essais/" + os.path.basename(self.F) if self.F else "episodes/" + self.id()

    def ligne(self, rid):
        return " ".join(l for l in self.controle.splitlines() if re.match(rf"\|\s*{rid}\s*\|", l))

    def ev(self, nom):
        return sorted((e for e in self.events if e.get("name") == nom and isinstance(e.get("t"), (int, float))), key=lambda e: e["t"])

    def trouver(self, nom):
        for d in (self.F, self.E, self.racine, os.path.join(self.racine, "exports", self.id())):
            if d and nom and os.path.isfile(os.path.join(d, nom)):
                return os.path.join(d, nom)
        return None

    def texte(self):
        return " ".join((l.get("text") or "") if isinstance(l, dict) else str(l) for l in self.script.get("lines") or []).strip()

    def phrases(self):
        return [p.strip() for p in re.split(r"(?<=[.!?…])\s+", self.texte()) if p.strip()]

    def fabricant(self):
        m = re.search(r"^[\s>*|-]*Fil fabricant\s*:\s*(.+?)[\s|]*$", self.controle, re.M | re.I)
        return m[1].strip() if m else ""

    def video_sortie(self):
        """La vidéo qui part : celle qu'on a donnée, sinon exports/<id>/*Instagram*.mp4 (ce que lit la tournée)."""
        if self.video and os.path.isfile(self.video):
            return self.video
        v = sorted(glob.glob(os.path.join(self.racine, "exports", self.id(), "*Instagram*.mp4"))) if self.id() else []
        return v[0] if v else None


# ---------- les quatre sortes de preuve ----------

def fichiers_cites(film, texte):
    return [p for p in (film.trouver(n) for n in re.findall(FICHIER, texte)) if p]


def declaration(film, rid):
    """→ motif de refus ou None. La ligne de CONTROLE.md existe, observe quelque chose et dit où ça se voit."""
    l = film.ligne(rid)
    if not l:
        return f"ligne « | {rid} | … | » absente de CONTROLE.md"
    m = re.search(r"(fait|sans objet)\s*:\s*([^\s|].*)", l, re.I)
    if not m:
        return "ligne sans « fait : … » ni « sans objet : … »"
    if m[1].lower() == "fait" and not re.search(SECONDE, l) and not fichiers_cites(film, l):
        return "« fait » sans seconde du film ni fichier qui existe (écrire où ça se voit : « à 4,2 s », « pl_a.jpg »)"
    return None


def accord(film, rid):
    """→ (texte de l'accord, erreur). « accord de h » sur la ligne de la règle, avec date, heure et mots cités."""
    m = re.search(r"accord de h\b.*", film.ligne(rid), re.I)
    if not m:
        return None, None
    t = m[0].strip(" |")
    return (t, None) if accord_ecrit(t) else (None, "« accord de h » sans date, heure ou mots cités entre « »")


def _empreintes(film, nom, fichiers):
    if nom == "verdict_film.json":   # l'export n'est pas dans le dépôt : on passe par le reçu et par la vidéo qui part
        connus = set(((film.recu or {}).get("exports") or {}).values())
        v = film.video_sortie()
        if v:
            connus.add(sha256(v))
        if not connus:
            return f"{nom} : aucun export à comparer (reçu sans exports, pas de vidéo dans exports/<id>/, pas de --video)"
        if not set(fichiers.values()) <= connus:
            return f"{nom} juge un autre fichier que l'export (empreinte différente) : rejuger"
        if v and sha256(v) not in fichiers.values():
            return f"la vidéo qui sort n'est pas celle qui a été jugée (son empreinte manque dans {nom})"
        return None
    for f, h in fichiers.items():
        p = film.trouver(f)
        if not p:
            return f"{nom} : « {f} » introuvable"
        if sha256(p) != h:
            return f"{nom} : « {f} » a changé depuis le verdict (empreinte différente) : rejuger"
    return None


def verdict(film, nom, rid, exige=None):
    """→ (valeur, erreur). Fichier de verdict d'un fil séparé, lié à ce qu'il a jugé par une empreinte."""
    chemin = film.trouver(nom)
    if not chemin:
        return None, f"{nom} absent (verdict d'un fil séparé, gabarit en tête de tools/verrou_regles.py)"
    v = charger(chemin)
    if not isinstance(v, dict):
        return None, f"{nom} illisible"
    fil, fab = str(v.get("fil") or "").strip(), film.fabricant()
    if not fab:
        return None, "CONTROLE.md sans ligne « Fil fabricant : <nom du fil qui fabrique> »"
    if not fil:
        return None, f"{nom} sans « fil » (le nom du fil qui a jugé)"
    if _norme(fil) == _norme(fab):
        return None, f"{nom} rendu par le fil qui fabrique (« {fil} ») : un juge se rend par un fil séparé"
    if not date_heure(v.get("date")):
        return None, f"{nom} sans date et heure"
    fichiers = v.get("fichiers") or {}
    if not fichiers or (exige and not any(re.match(exige, f) for f in fichiers)):
        return None, f"{nom} sans empreinte de ce qui a été jugé (« fichiers » : nom → SHA-256" + (f", attendu {exige}" if exige else "") + ")"
    err = _empreintes(film, nom, fichiers)
    if err:
        return None, err
    val = (v.get("verdicts") or {}).get(rid)
    return (val, None) if val is not None else (None, f"{nom} sans verdict pour {rid}")


def _au_niveau(val, mot="au niveau"):
    return isinstance(val, str) and val.strip().lower().startswith(mot)


# ---------- un contrôle par règle : chacun rend la liste de ce qui manque ----------

def c_r02(film):
    val, err = verdict(film, "verdict_film.json", "R02")
    return [err] if err else [] if _au_niveau(val) else [f"dessin jugé « {val} » par le fil séparé : le film ne sort pas sans accord écrit de h"]


def c_r03(film):
    h = film.ev("texte_hook")
    if not h:
        return ["timeline.json sans événement texte_hook {t, fin, zone}"]
    e, (a, b) = h[0], film.fenetres["texte_hook_fin"]
    out = []
    if e["t"] > 0.1:
        out.append(f"texte du hook entré à {e['t']:.2f} s (attendu : dès 0:00)")
    if not isinstance(e.get("fin"), (int, float)) or not a <= e["fin"] <= b:
        out.append(f"texte du hook sorti à {e.get('fin')} s (attendu : entre {a} et {b} s)")
    if e.get("zone") not in ("haut", "centre"):
        out.append(f"texte du hook en zone « {e.get('zone')} » (attendu : haut ou centre)")
    return out


def c_r05(film):
    bornes, out = [], []
    for nom in TEXTES:
        for e in film.ev(nom):
            if not isinstance(e.get("fin"), (int, float)) or e["fin"] <= e["t"]:
                out.append(f"événement {nom} à {e['t']} s sans « fin »")
            else:
                bornes += [(e["t"], 1), (e["fin"], -1)]
    n = 0
    for t, d in sorted(bornes, key=lambda x: (x[0], x[1])):
        n += d
        if n > 1:
            out.append(f"deux textes incrustés à l'écran à {t:.2f} s, en plus des sous-titres")
            break
    return out


def nombres(texte):
    """Nombres dits : chiffres et nombres en lettres (liste NOMBRES), tels qu'ils sont écrits dans le script."""
    t = texte.lower()
    vus = re.findall(r"\d+(?:[.,]\d+)?", t) + [m for m in re.findall(r"[a-z]+", t) if m in NOMBRES]
    return list(dict.fromkeys(vus))


def c_r06(film):
    p = film.trouver("sources.md")
    if not p:
        return ["sources.md absent du dossier du film (chaque fait avec son lien)"]
    src = open(p, encoding="utf-8").read().lower()
    out = [] if re.search(r"https?://\S+", src) else ["sources.md sans lien vers une source"]
    manque = [n for n in nombres(film.texte()) if not re.search(rf"(?<![\w.,]){re.escape(n)}(?![\w]|[.,]\d)", src)]
    if manque:
        out.append("nombre dit sans source dans sources.md : " + ", ".join(manque))
    return out


def c_r07(film):
    pub, out = film.publication, []
    champs = {"script": film.texte(),
              "textes à l'écran": " . ".join(str(e.get("texte") or "") for e in film.events),
              "légende": " . ".join(str(x) for bloc in ("instagram", "facebook", "youtube", "tiktok")
                                    for x in ((pub.get(bloc) or {}).values() if isinstance(pub.get(bloc), dict) else [pub.get(bloc) or ""])
                                    if isinstance(x, str)),
              "couverture": " . ".join((pub.get("couverture") or {}).get("lignes") or [])}
    for ou, t in champs.items():
        for motif in LISTE_NOIRE:
            m = re.search(motif, t, re.I)
            if m:
                out.append(f"« {m[0]} » dans {ou} (appel générique interdit)")
    ph = film.phrases()
    for i, p in enumerate(ph):
        if re.search(r"\bsave this\b", p, re.I):
            if i < len(ph) - 2:
                out.append("« save this » avant la fin (permis dans les deux dernières phrases seulement)")
            elif len(p.split()) < 8:
                out.append("« save this » sans sa raison dans la même phrase (8 mots au moins)")
    return out


def c_r08(film):
    val, err = verdict(film, "verdict_voix.json", "R08", exige=r"voix/")
    return [err] if err else [] if _au_niveau(val) else [f"voix jugée « {val} » par le fil séparé"]


def c_r10(film):
    regards, r2, pay = [e["t"] for e in film.ev("raton_regard")], film.ev("relance2"), film.ev("payoff")
    if not r2 or not pay:
        return ["timeline.json sans relance2 ou sans payoff : le regard du raton ne peut pas être situé"]
    fin = (film.ev("ouverture") or [{"t": pay[0]["t"] + 6}])[0]["t"]
    out = []
    if not any(r2[0]["t"] - 0.5 <= t <= r2[0]["t"] + 2.5 for t in regards):
        out.append(f"aucun raton_regard à la question de prédiction (relance 2 à {r2[0]['t']:.1f} s)")
    if not any(pay[0]["t"] <= t <= fin for t in regards):
        out.append(f"aucun raton_regard pendant le payoff ({pay[0]['t']:.1f} à {fin:.1f} s)")
    return out


def c_r11(film):
    cites = [p for p in fichiers_cites(film, film.ligne("R11")) if p.lower().endswith((".jpg", ".jpeg", ".png"))]
    if not cites:
        return ["la ligne R11 ne cite aucune planche qui existe"]
    html = film.trouver("film.html")
    vieux = [os.path.basename(p) for p in cites if html and os.path.getmtime(p) < os.path.getmtime(html) - 60]
    return [f"planche plus ancienne que film.html : {', '.join(vieux)} (à refaire sur le film actuel)"] if vieux else []


def _niveaux(chemin):
    """Niveau RMS par fenêtre de 0,1 s, en dB pleine échelle."""
    import numpy as np
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", chemin, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"])
    x = np.frombuffer(raw, np.float32)
    k = len(x) // 1600
    return 20 * np.log10(np.sqrt(np.mean(x[:k * 1600].reshape(k, 1600) ** 2, axis=1)) + 1e-9) if k else np.array([])


def c_r12(film):
    out = []
    p = film.trouver("musique.wav")
    if not p:
        out.append("musique.wav absente du dossier du film (la piste de musique seule, écrite par son.py)")
    else:
        db, fin, fen = _niveaux(p), film.fenetres["musique_silence"], film.fenetres
        d0 = fen["musique_fondu_debut"]
        k = int(round(d0 * 10)) - 3
        debut = db[3:k]
        if len(debut) < k - 3 or (debut > -50).mean() < 0.8:
            out.append(f"musique absente de 0 à {d0:g} s (musique.wav sous −50 dB)")
        stings = [e for e in film.ev("sting") if isinstance(e.get("fin"), (int, float))]
        for e in film.ev("sting"):
            if e not in stings or e["fin"] - e["t"] > fen["sting_max"] + 1e-6:
                out.append(f"sting à {e['t']} s sans « fin » ou de plus de {fen['sting_max']} s")
            elif not fen["payoff"][0] <= e["t"] <= fen["payoff"][1]:
                out.append(f"sting à {e['t']} s hors du payoff ({fen['payoff'][0]} à {fen['payoff'][1]} s)")
        apres = [i / 10 for i in range(int(round(fin * 10)), len(db)) if db[i] > -60
                 and not any(e["t"] - 0.1 <= i / 10 <= e["fin"] + 0.1 for e in stings)]
        if apres:
            out.append(f"musique encore audible après {fin} s (à {apres[0]:.1f} s, {len(apres) / 10:.1f} s en tout) : fondu réel jusqu'au silence")
    sons = charger(film.E and os.path.join(film.E, "sons.json"))
    if not isinstance(sons, dict) or not sons.get("sons"):
        out.append("sons.json absent ou vide dans l'épisode (chaque son avec sa page Mixkit et sa licence)")
    else:
        for nom, s in sons["sons"].items():
            if "mixkit.co" not in str(s.get("url") or "") + str(s.get("page") or ""):
                out.append(f"son « {nom} » hors de Mixkit (aucun son de synthèse maison, aucun média CC BY)")
            elif not (s.get("licence") or sons.get("licence")):
                out.append(f"son « {nom} » sans licence notée")
    return out


def c_r14(film):
    out = []
    for nom in ("relance1", "relance2", "payoff", "ouverture"):
        e, (a, b) = film.ev(nom), film.fenetres[nom]
        if not e:
            out.append(f"timeline.json sans événement {nom}")
        elif not a <= e[0]["t"] <= b:
            out.append(f"{nom} à {e[0]['t']:.1f} s (attendu : entre {a} et {b} s)")
    return out


def c_r15(film):
    return [f"statut.json sans « {k} » daté (les mots de h, la date et l'heure)"
            for k in ("ok_ep", "ok_planche", "ok_video") if not date_heure(film.statut.get(k))]


def c_r16(film):
    ph = film.phrases()
    if not ph:
        return ["script.json sans phrase (épisode introuvable ou vide)"]
    l = film.ligne("R16")
    if re.search(r"écart", l, re.I) and date_heure(l):
        return []
    p = str(film.statut.get("pitch") or "")
    chemin = film.trouver(p) if p else None
    if not chemin:
        return ["statut.json → pitch ne nomme pas la fiche de sélection acceptée par h (fichier qui existe)"]
    if _norme(ph[0]) not in _norme(open(chemin, encoding="utf-8").read()):
        return [f"première phrase du script absente du pitch accepté ({p}) : la reprendre mot pour mot, ou écrire l'« écart » "
                "sur la ligne R16 avec la date et l'heure du signalement à h"]
    return []


def c_r21(film):
    return [] if fichiers_cites(film, film.ligne("R21")) else ["la ligne R21 ne cite aucun fichier de résultat qui existe"]


def c_r22(film):
    pub, out = film.publication, []
    s, c = pub.get("serie"), pub.get("couverture") or {}
    if not isinstance(s, dict) or not s.get("nom") or not isinstance(s.get("n"), int) or not isinstance(s.get("suite"), dict):
        out.append("publication.json → serie incomplet (nom, n entier, suite en objet)")
    elif (film.config.get("serie") or {}).get("nom") not in (None, s["nom"]):
        out.append(f"publication.json → serie.nom « {s['nom']} » (config/publication.json → serie.nom : « {film.config['serie']['nom']} »)")
    if not isinstance(c.get("t"), (int, float)) or not c.get("lignes"):
        out.append("publication.json → couverture incomplet (t, lignes)")
    exc = pub.get("exceptions")
    if exc:
        if not isinstance(exc, list) or any(not isinstance(x, dict) or not x.get("texte") or not x.get("source") for x in exc):
            out.append("publication.json → exceptions : chaque entrée porte « texte » et « source »")
    elif not str(pub.get("exceptions_aucune") or "").strip():
        out.append("publication.json sans « exceptions » ni « exceptions_aucune » (la raison)")
    if not film.E or not os.path.isfile(os.path.join(film.E, "images", "couverture.jpg")):
        out.append("images/couverture.jpg absente de l'épisode")
    return out


def c_r23(film):
    n = len(glob.glob(os.path.join(film.F or "", "voix", "prise_*"))) if film.F else 0
    return [] if n >= 3 else [f"{n} prise(s) dans voix/prise_* (trois au moins, comparées)"]


def c_r24(film):
    val, err = verdict(film, "verdict_images.json", "R24", exige=r"images_cles\.jpg$")
    if err:
        return [err]
    if _au_niveau(val):
        return []
    m = re.match(r"\s*sans objet\s*:\s*(?:essais/)?([\w-]+)", str(val), re.I)
    if m:
        autre = charger(os.path.join(film.racine, "essais", m[1], "verdict_images.json"), {}) or {}
        if _au_niveau((autre.get("verdicts") or {}).get("R24")):
            return []
        return [f"« sans objet » renvoie à essais/{m[1]}, qui n'a pas de verdict_images.json « au niveau »"]
    return [f"images clés jugées « {val} » par le fil séparé : les refaire"]


def c_r25(film):
    val, err = verdict(film, "verdict_images.json", "R25", exige=r"images_cles\.jpg$")
    return [err] if err else [] if _au_niveau(val, "compris") else [f"images clés « {val} » à l'aveugle : refaire l'image ou changer de sujet"]


def c_r26(film):
    if not film.video or not os.path.isfile(film.video):
        return ["vidéo non fournie (--video muet.mp4 --son mix.wav) : l'attention ne peut pas être mesurée"]
    cmd = [sys.executable, os.path.join(ICI, "attention.py"), film.video]
    cle = [sha256(film.video)]
    if film.son:
        cmd += ["--son", film.son]
        cle.append(sha256(film.son))
    tl = film.trouver("timeline.json")
    if tl:
        cmd += ["--pauses", tl]
        cle.append(sha256(tl))
    cle = tuple(cle)
    if cle not in _cache_attention:
        r = subprocess.run(cmd, capture_output=True, text=True)
        _cache_attention[cle] = (r.returncode, [l.strip() for l in r.stdout.splitlines() if "BLOQUANT" in l] or [r.stderr.strip()[-300:]])
    code, lignes = _cache_attention[cle]
    return [] if code == 0 else ["tools/attention.py : " + " ; ".join(l.replace("BLOQUANT : ", "") for l in lignes)]


def c_r27(film):
    """La dernière ligne codée pour ce dossier porte les colonnes de la V2, et la fin codée est celle de publication.json."""
    import codage_prealable as CP
    codes, nom = os.path.join(film.racine, "mesures", "codage_prealable.csv"), os.path.basename(film.F or "")
    ls = [l for l in csv.DictReader(open(codes, encoding="utf-8")) if l.get("dossier") == nom] if os.path.exists(codes) else []
    if not ls:
        return [f"traits non codés avant la sortie (python3 tools/codage_prealable.py ajouter <episode> essais/{nom} …)"]
    l, out = ls[-1], []
    vides = [c for c in CP.TRAITS[:4] + CP.V2 if not (l.get(c) or "").strip()]
    if vides:
        return [f"codage incomplet pour un film de la V2, colonnes vides : {', '.join(vides)} (python3 tools/codage_prealable.py ajouter …)"]
    if l["pause_prediction"] not in ("o", "n") or l["type_hook"] not in CP.HOOKS or l["type_fin"] not in CP.FINS:
        out.append(f"codage : pause_prediction « {l['pause_prediction']} », type_hook « {l['type_hook']} » ou type_fin « {l['type_fin']} » hors des valeurs admises")
    ecrit = CP.fin_ecrite(film.id(), film.racine) if film.id() else None
    if ecrit and (ecrit[:2] != (l["type_fin"], l["promesse_serie"]) or (ecrit[2] and ecrit[2] != l["source_promesse"])):   # source absente : R30 le dit
        out.append(f"fin codée avant la sortie ({l['type_fin']}, {l['promesse_serie']}) différente de publication.json → serie.suite "
                   f"({ecrit[0]}, {ecrit[1]}) : recoder avant la sortie, la ligne d'avant reste au fichier")
    return out


def c_r28(film):
    c = film.config.get("creneau_defaut")
    if not c:
        return ["config/publication.json sans creneau_defaut"]
    v, d = creneau.juger(film.statut, c)
    if v == "sans heure":
        return ["statut.json sans publish_at"]
    return [f"sortie hors créneau ({d}) sans « {c['raison_hors_creneau']} » dans statut.json"] if v == "hors créneau, sans raison" else []


def c_r29(film):
    val, err = verdict(film, "verdict_film.json", "R29")
    if err:
        return [err]
    if not isinstance(val, dict):
        return ["verdict_film.json → R29 : attendu {gagnants: [trois], image, son, rythme}"]
    g, out = val.get("gagnants") or [], []
    if len(set(g)) != 3 or not set(g) <= set(GAGNANTS):
        out.append(f"barre : trois gagnants différents parmi {', '.join(GAGNANTS)} (reçu : {g})")
    out += [f"barre : {k} jugé « {val.get(k)} » (un seul volet en dessous retient la sortie)"
            for k in ("image", "son", "rythme") if not _au_niveau(val.get(k))]
    if not os.path.exists(os.path.join(film.racine, "mesures", "barre_references.json")):
        film.avis.append("R29 : seuil mesuré (point P7) non appliqué, mesures/barre_references.json n'existe pas")
    return out


def _suite(film):
    s = film.publication.get("serie")
    return s.get("suite") if isinstance(s, dict) else None


def c_r30(film):
    suite, ph = _suite(film), film.phrases()
    if not isinstance(suite, dict):
        return ["publication.json → serie.suite absent : {\"fin\": \"boucle\"} ou {\"episode\", \"mot\", \"source\"}"]
    if suite.get("fin") in ("boucle", "save"):
        if suite["fin"] == "save" and not any(re.search(r"\bsave this\b", p, re.I) for p in ph[-2:]):
            return ["fin « save » déclarée, sans « Save this » dans les deux dernières phrases"]
        return []
    eid, mot = str(suite.get("episode") or ""), str(suite.get("mot") or "")
    if mot not in ("Tomorrow", "Next"):
        return ["serie.suite.mot : « Tomorrow » ou « Next » (sinon {\"fin\": \"boucle\"})"]
    promis = charger(os.path.join(film.racine, "episodes", eid, "statut.json")) if eid else None
    if not isinstance(promis, dict):
        return [f"épisode promis « {eid} » introuvable dans episodes/"]
    out = []
    cle = "ok_video" if mot == "Tomorrow" else "ok_ep"
    if not date_heure(promis.get(cle)):
        out.append(f"« {mot}: » promet {eid}, qui n'a pas son « {cle} » daté" + (" (dire « Next: », ou finir en boucle)" if mot == "Tomorrow" else " (finir en boucle)"))
    if not re.search(r"https?://\S+", str(suite.get("source") or "")):
        out.append("serie.suite.source : le lien de la source du sujet promis")
    if not ph or not re.search(rf"\b{mot}\b", ph[-1], re.I):
        out.append(f"« {mot} » absent de la dernière phrase du script")
    return out


def _statuts(racine):
    for f in sorted(glob.glob(os.path.join(racine, "episodes", "*", "statut.json"))):
        s = charger(f)
        if isinstance(s, dict):
            yield os.path.basename(os.path.dirname(f)), s


def _sorti(s):
    return bool(s.get("instagram_id") or s.get("facebook_id") or s.get("youtube_id") or s.get("youtube_url") or s.get("etape") == "publie")


def _depuis(config):
    return _instant((config.get("verrou_sortie") or {}).get("depuis") or "")


def c_r30_sortie(film):
    """À la sortie : la promesse de ce film tient toujours, et ce film est celui que le précédent a promis."""
    out, t, d = c_r30(film), _instant(film.statut.get("publish_at")), _depuis(film.config)
    avant = [(u, eid) for eid, s in _statuts(film.racine) if eid != film.id() and _sorti(s)
             for u in [_instant(s.get("publish_at"))] if u and t and u < t and (not d or u >= d)]
    if avant:
        eid = max(avant)[1]
        suite = ((charger(os.path.join(film.racine, "episodes", eid, "publication.json"), {}) or {}).get("serie") or {}).get("suite")
        if isinstance(suite, dict) and suite.get("episode") and suite["episode"] != film.id():
            out.append(f"le Reel précédent ({eid}) a promis {suite['episode']} : c'est lui qui sort ensuite, pas {film.id()}")
    return out


def c_r31(film):
    out, mots = [], len(film.texte().split())
    if not film.reperes.get("mots") or not film.reperes.get("duree_s"):   # seul endroit où ce repère s'écrit
        return ["editorial/en_vigueur.json → reperes.film sans « mots » ou « duree_s » : refusé par défaut"]
    (m0, m1), (d0, d1) = film.reperes["mots"], film.reperes["duree_s"]
    if not m0 <= mots <= m1:
        out.append(f"{mots} mots (repère : {m0} à {m1})")
    if not film.video or not os.path.isfile(film.video):
        out.append("vidéo non fournie (--video) : la durée ne peut pas être mesurée")
    else:
        d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", film.video]).decode().strip())
        if not d0 <= round(d, 1) <= d1:
            out.append(f"{d:.1f} s (repère : {d0} à {d1} s)")
    n = nombres(film.texte())
    if len(n) > 1:
        film.avis.append(f"R31 : {len(n)} nombres dits ({', '.join(n)}) pour un seul chiffre visé")
    return out


CONTROLES = {"R02": c_r02, "R03": c_r03, "R05": c_r05, "R06": c_r06, "R07": c_r07, "R08": c_r08, "R10": c_r10,
             "R11": c_r11, "R12": c_r12, "R14": c_r14, "R15": c_r15, "R16": c_r16, "R21": c_r21, "R22": c_r22,
             "R23": c_r23, "R24": c_r24, "R25": c_r25, "R26": c_r26, "R27": c_r27, "R28": c_r28, "R29": c_r29,
             "R30": c_r30, "R31": c_r31}
CONTROLES_SORTIE = {"R30": c_r30_sortie}


# ---------- la sortie : reçu de l'export, rythme, baisse ----------

def chaine_fixe(eid, racine=RACINE):
    """→ (admis, liste). Un épisode de la chaîne fixe (en réserve) ne s'encode et ne sort comme Reel que s'il est nommé
    dans config/publication.json → verrou_sortie.chaine_fixe : seul endroit où cette liste s'écrit."""
    cfg = charger(os.path.join(racine, "config", "publication.json"), {}) or {}
    liste = [str(x) for x in (cfg.get("verrou_sortie") or {}).get("chaine_fixe") or []]
    return bool(eid) and eid in liste, liste


def c_recu(film):
    if not film.F or not os.path.isdir(film.F):
        if chaine_fixe(film.id(), film.racine)[0]:
            return []
        return ["film sans dossier essais/<nom> (statut.json → controle) : seul un épisode nommé dans "
                "config/publication.json → verrou_sortie.chaine_fixe sort sans reçu d'export"]
    r = film.recu
    if not isinstance(r, dict):
        return [f"{RECU} absent : le film n'a pas passé le verrou d'export (tools/export.sh)"]
    out = []
    if r.get("sans_verrou"):
        if not accord_ecrit(r.get("accord_h")):
            out.append("export parti sans verrou, sans accord daté de h dans le reçu")
        else:
            film.avis.append(f"export parti sans verrou : {r['sans_verrou']} ({r['accord_h']})")
    for f, h in (r.get("fichiers") or {}).items():
        p = os.path.join(film.F, f)
        if not os.path.isfile(p) or sha256(p) != h:
            out.append(f"{f} a changé depuis le verrou d'export : réexporter")
    v = film.video_sortie()
    if v and r.get("exports") and sha256(v) not in r["exports"].values():
        out.append("la vidéo qui sort n'est pas un export noté au reçu")
    return out


def baisse(film):
    """→ (déclenchée, détail). 7 derniers films V2 contre les 7 d'avant, premier relevé Instagram à 24 h ou plus."""
    b, d = film.config.get("baisse") or {}, _depuis(film.config)
    n = int(b.get("fenetre", 7))
    v2 = sorted((u, eid) for eid, s in _statuts(film.racine) if _sorti(s)
                for u in [_instant(s.get("publish_at"))] if u and d and u >= d)
    releves, stats = {}, os.path.join(film.racine, "mesures", "stats_reels.csv")
    if os.path.exists(stats):
        for l in csv.DictReader(open(stats, encoding="utf-8")):
            try:
                h, vues = float(l["heures"]), float(l["vues"])
            except (KeyError, ValueError, TypeError):
                continue
            if l.get("plateforme") == "instagram" and h >= float(b.get("releve_h", 24)) and (l["episode"] not in releves or h < releves[l["episode"]][0]):
                releves[l["episode"]] = (h, vues, float(l["duree_moy_s"]) if l.get("duree_moy_s") else None)
    mesures = [releves[eid] for _, eid in v2 if eid in releves]
    if len(mesures) < 2 * n:
        return False, f"baisse non calculée : {len(mesures)} film(s) V2 relevé(s) à 24 h sur les {2 * n} qu'il faut"
    avant, apres = mesures[-2 * n:-n], mesures[-n:]
    med = lambda xs, i: statistics.median([x[i] for x in xs if x[i] is not None] or [0])
    dv = 1 - med(apres, 1) / med(avant, 1) if med(avant, 1) else 0
    dd = 1 - med(apres, 2) / med(avant, 2) if med(avant, 2) else 0
    detail = f"médiane des vues {med(avant, 1):.0f} puis {med(apres, 1):.0f} ({-dv:+.0%}), durée moyenne regardée {med(avant, 2):.1f} s puis {med(apres, 2):.1f} s ({-dd:+.0%})"
    if dv <= float(b.get("vues_mediane", 0.30)) and dd <= float(b.get("duree_regardee", 0.15)):
        return False, "baisse non déclenchée : " + detail
    levee = b.get("levee_h") or {}
    if accord_ecrit(levee.get("mots")) and _instant(levee.get("le") or "") and _instant(levee["le"]) > v2[-1][0]:
        return False, f"baisse levée par h ({levee['mots']}) : " + detail
    return True, "baisse déclenchée : " + detail


def c_pronostics(film):
    """Avant la sortie, une bande chacun dans statut.json : pronostic_claude toujours ; pronostic_h, ou « non donné »
    avec la date et l'heure de la demande (le pronostic de h ne se devine pas et ne retient pas un film qu'il a validé)."""
    bandes = (((charger(os.path.join(film.racine, "editorial", "en_vigueur.json"), {}) or {}).get("reperes") or {}).get("mesure") or {}).get("bandes_pronostic")
    if not bandes:
        return ["editorial/en_vigueur.json → reperes.mesure.bandes_pronostic absent : refusé par défaut"]
    out, liste = [], ", ".join(bandes)
    if not bande_pronostic(film.statut.get("pronostic_claude"), bandes):
        out.append(f"statut.json → pronostic_claude ne commence pas par une bande ({liste}) : le pronostic s'écrit avant la sortie")
    h = str(film.statut.get("pronostic_h") or "")
    if not bande_pronostic(h, bandes) and not (re.match(r"\s*non donné", h, re.I) and date_heure(h)):
        out.append(f"statut.json → pronostic_h ne commence pas par une bande ({liste}) ; si h n'en donne pas : « non donné (demandé le <date> <heure>) »")
    return out


def c_rythme(film):
    cfg, t = film.config.get("rythme") or {}, _instant(film.statut.get("publish_at"))
    if not t:
        return []   # R28 refuse déjà une sortie sans heure
    tz = ZoneInfo(cfg.get("jour", "Europe/Brussels"))
    jour, moi = t.astimezone(tz).date(), (t, film.id())
    autres = []
    for eid, s in _statuts(film.racine):
        u = _instant(s.get("publish_at"))
        if eid == film.id() or not u or s.get("etape") not in ETAPES:
            continue
        plats = (s.get("plateformes") or {}).values()
        if plats and all(str(p).startswith("abandonné") for p in plats):
            continue
        autres.append((u, eid, _sorti(s)))
    out = []
    meme = [(u, eid) for u, eid, sorti in autres if u.astimezone(tz).date() == jour and (sorti or (u, eid) < moi)]
    if len(meme) >= int(cfg.get("max_par_jour", 1)):
        # Une sortie de plus le même jour ne passe que sur l'accord daté de h, écrit avec ses mots dans statut.json
        # (h 13/12/2026 13:58, carte « Modifier le verrou, sortir ce soir »). Sans cet accord, refus comme avant.
        cle = cfg.get("accord_hors_rythme", "rythme_hors_regle")
        mot = f"rythme : {min(meme)[1]} sort déjà le {jour:%d/%m} (jour de {tz.key}) ; {cfg.get('max_par_jour', 1)} sortie par jour au plus"
        if accord_ecrit(film.statut.get(cle)):
            film.avis.append(f"{mot} ; passé sur l'accord daté de h (statut.json → {cle})")
        else:
            out.append(f"{mot} ; pour passer : statut.json → {cle}, l'accord daté de h avec ses mots entre « »")
    declenchee, detail = baisse(film)
    film.avis.append(detail)
    if declenchee and any(u.astimezone(tz).date() == jour - timedelta(days=1) for u, _, _ in autres):
        out.append("rythme : " + detail + " ; une sortie tous les 2 jours jusqu'à la levée écrite de h (config → baisse.levee_h)")
    return out


# ---------- application ----------

def _appliquer(film, moment):
    manque = []
    for r in regles(film.racine):
        v, rid, motifs = r["verrou"], r["id"], []
        if moment not in v["moment"].split(" et "):
            continue
        leve, err = accord(film, rid) if v.get("accord_h") else (None, None)
        if err:
            motifs.append(err)
        if leve:
            film.accords.append((rid, leve))
        else:
            if v["preuve"] == "declaration" or v.get("ligne"):
                e = declaration(film, rid)
                if e:
                    motifs.append(e)
            c = (CONTROLES_SORTIE.get(rid) if moment == "sortie" else None) or CONTROLES.get(rid)
            if c:
                try:
                    motifs += c(film)
                except Exception as ex:   # un contrôle en panne ne laisse rien passer
                    motifs.append(f"contrôle en panne ({type(ex).__name__} : {ex}) : refusé par défaut")
            elif v["preuve"] != "declaration":
                motifs.append("aucun contrôle dans tools/verrou_regles.py : règle sans code, refusée par défaut")
        manque += [f"{rid} : {m}" for m in motifs]
    return manque


def _journal(film):
    for rid, texte in film.accords:
        passages_outre.noter("attention" if rid == "R26" else "exception", film.nom(), f"verrou tenu avec l'accord de h sur {rid}",
                             episode=film.id(), regles=rid, accord=texte, source="tools/verrou_regles.py",
                             chemin=os.path.join(film.racine, "mesures", "passages_outre.csv"))


def ecrire_recu(film, sans_verrou=None, accord_h=None):
    r = {"date": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "film": film.nom(), "episode": film.id(),
         "fichiers": {f: sha256(os.path.join(film.F, f)) for f in ("film.html", "timeline.json") if os.path.isfile(os.path.join(film.F, f))},
         "video": sha256(film.video) if film.video and os.path.isfile(film.video) else None,
         "son": sha256(film.son) if film.son and os.path.isfile(film.son) else None,
         "accords": [list(a) for a in film.accords], "avis": film.avis, "sans_verrou": sans_verrou, "accord_h": accord_h, "exports": {}}
    json.dump(r, open(os.path.join(film.F, RECU), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return r


def verifier_export(dossier, video=None, son=None, racine=RACINE):
    """→ (manque, film). Sans rien qui manque, le reçu est écrit et les accords partent au journal."""
    film = Film(dossier=dossier, video=video, son=son, racine=racine)
    manque = ([] if film.controle else [f"{film.nom()}/CONTROLE.md absent"]) + _appliquer(film, "export")
    if not manque:
        _journal(film)
        ecrire_recu(film)
    return manque, film


def verifier_sortie(episode, video=None, racine=RACINE):
    """→ (manque, film). Règles du moment « sortie », reçu de l'export, rythme et baisse."""
    film = Film(episode=episode, video=video, racine=racine)
    if not film.statut:
        return [f"{film.nom()}/statut.json absent ou illisible"], film
    manque = _appliquer(film, "sortie")
    for nom, c in (("reçu", c_recu), ("rythme", c_rythme), ("pronostics", c_pronostics)):
        try:
            manque += [m if m.startswith(nom) else f"{nom} : {m}" for m in c(film)]
        except Exception as ex:
            manque.append(f"{nom} : contrôle en panne ({type(ex).__name__} : {ex}) : refusé par défaut")
    if not manque:
        _journal(film)
    return manque, film


def refus_sortie(episode, video=None, racine=RACINE):
    """Pour les outils de publication : [] si l'épisode peut partir, sinon les motifs. Ne lève jamais d'exception.
    Hors champ (publish_at antérieur à config → verrou_sortie.depuis) : [], les sorties d'avant la V2 finissent leur
    tournée comme avant. Config sans « depuis » lisible : tout est retenu."""
    try:
        s = charger(os.path.join(episode, "statut.json"), {}) or {}
        d = _depuis(charger(os.path.join(racine, "config", "publication.json"), {}) or {})
        t = _instant(s.get("publish_at") or "")
        if not d:   # sans champ d'application lisible, le verrou retient tout plutôt que de se taire
            return ["config/publication.json → verrou_sortie.depuis absent ou illisible : rien ne part"]
        if t and t < d:
            return []
        return verifier_sortie(episode, video, racine)[0]
    except Exception as ex:
        return [f"verrou de sortie en panne ({type(ex).__name__} : {ex}) : rien ne part"]


def noter_duree(eid, video, racine=RACINE):
    """Durée du film exporté → mesures/durees_reels.csv : la part regardée (durée moyenne regardée / durée) en dépend,
    et la vidéo n'est plus là quand les relevés arrivent. Seule la ligne de cet épisode change ; les autres restent
    à l'octet près, fin de ligne du fichier gardée (tools/vue_reels.py complète le même fichier quand la vidéo est
    sur la machine). → durée en secondes."""
    d = round(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video]).decode().strip()), 1)
    f = os.path.join(racine, "mesures", "durees_reels.csv")
    brut = open(f, encoding="utf-8", newline="").read() if os.path.exists(f) else ""
    fin = "\r\n" if "\r\n" in brut else "\n"
    lignes = [l for l in brut.split(fin) if l] or ["episode,duree_s"]
    corps = [l for l in lignes[1:] if l.split(",")[0] != eid] + [f"{eid},{d}"]
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "w", encoding="utf-8", newline="") as h:
        h.write(fin.join([lignes[0]] + sorted(corps, key=lambda l: l.split(",")[0])) + fin)
    return d


def noter_refus(episode, motifs):
    """Écrit le motif dans statut.json → verrou_sortie (stable : pas d'heure, pour ne pas réécrire à chaque tournée)."""
    f = os.path.join(episode, "statut.json")
    s = charger(f, {}) or {}
    neuf = {"etat": "refusé", "motifs": motifs} if motifs else None
    if s.get("verrou_sortie") != neuf:
        s.pop("verrou_sortie", None)
        if neuf:
            s["verrou_sortie"] = neuf
        json.dump(s, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def _imprimer(film, manque, moment):
    for a in film.avis:
        print("avis (non bloquant) : " + a)
    for rid, t in film.accords:
        print(f"{rid} levée par {t} (notée dans mesures/passages_outre.csv, à committer)")
    if manque:
        print(f"VERROU ({moment}) : refusé, {len(manque)} point(s) :\n  - " + "\n  - ".join(manque))
        return 1
    print(f"verrou ({moment}) : toutes les règles tenues" + (f" ; reçu écrit dans {film.nom()}/{RECU}" if moment == "export" else ""))
    return 0


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 1
    opt = lambda nom: argv[argv.index(nom) + 1] if nom in argv and argv.index(nom) + 1 < len(argv) else None
    if argv[0] == "--liste":
        for r in regles():
            v = r["verrou"]
            print(f"{r['id']}  {v['moment']:<16} {v['preuve']:<11} {'ligne ' if v.get('ligne') else ''}{'accord_h ' if v.get('accord_h') else ''}| {v['verifie']}")
        return 0
    if argv[0] == "--empreinte":
        for f in argv[1:]:
            print(f"{sha256(f)}  {f}")
        return 0
    if argv[0] == "--gabarit":
        dossier, sorte = argv[1].rstrip("/"), (argv[2:3] or [""])[0]
        if sorte not in ("images", "voix") or (sorte == "voix" and not argv[3:]):
            print("usage : --gabarit essais/<nom> images   |   --gabarit essais/<nom> voix voix/prise_B.mp3")
            return 1
        fichiers = ["images_cles.jpg"] if sorte == "images" else argv[3:]
        manquants = [f for f in fichiers if not os.path.isfile(os.path.join(dossier, f))]
        if manquants:
            print(f"introuvable dans {dossier} : {', '.join(manquants)}")
            return 1
        g = {"fil": "", "date": "", "fichiers": {f: sha256(os.path.join(dossier, f)) for f in fichiers},
             "verdicts": {"R24": "", "R25": ""} if sorte == "images" else {"R08": ""}}
        chemin = os.path.join(dossier, f"verdict_{sorte}_gabarit.json")
        json.dump(g, open(chemin, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{chemin} : à remplir par un fil séparé (fil, date, verdicts : « au niveau » ou « en dessous »"
              + (", R25 « compris » ou « non compris »" if sorte == "images" else "") + f"), puis à enregistrer sous verdict_{sorte}.json")
        return 0
    if argv[0] == "--essai":
        import essai_verrou
        return essai_verrou.main()
    if argv[0] == "--exports":
        chemin = os.path.join(argv[1].rstrip("/"), RECU)
        r = charger(chemin)
        if not isinstance(r, dict):
            print(f"{chemin} absent : pas de reçu d'export à compléter")
            return 1
        r["exports"] = {**(r.get("exports") or {}), **{os.path.basename(f): sha256(f) for f in argv[2:]}}
        json.dump(r, open(chemin, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"reçu : {len(argv) - 2} export(s) noté(s) dans {chemin} (à committer avec le film)")
        eid, video = Film(dossier=argv[1].rstrip("/")).id(), next((f for f in argv[2:] if "Instagram" in os.path.basename(f)), (argv[2:] or [None])[0])
        if eid and video:
            try:
                print(f"durée : {eid} {noter_duree(eid, video)} s dans mesures/durees_reels.csv (à committer avec le film)")
            except Exception as ex:   # noqa: BLE001 (une durée non notée ne retient pas l'export : la part regardée dira « non relevé »)
                print(f"AVERTISSEMENT : durée non notée ({type(ex).__name__} : {ex})")
        else:
            print("AVERTISSEMENT : durée non notée (épisode du film introuvable : mesures/codage_prealable.csv ou statut.json → controle)")
        return 0
    if argv[0] == "--duree":
        if len(argv) < 3 or not os.path.isfile(argv[2]):
            print("usage : --duree <id d'épisode> <vidéo exportée>")
            return 1
        print(f"durée : {argv[1]} {noter_duree(argv[1], argv[2])} s dans mesures/durees_reels.csv (à committer avec le film)")
        return 0
    if argv[0] == "--sans-verrou":
        dossier, raison, acc = argv[1].rstrip("/"), (argv[2:3] or [""])[0], (argv[3:4] or [""])[0]
        if not raison.strip() or not accord_ecrit(acc):
            print("SANS_VERROU refusé : il faut la raison et ACCORD_H=\"h 9/12 18:02 « ses mots »\" (date, heure, mots de h)")
            return 1
        film = Film(dossier=dossier)
        passages_outre.noter("verrou", film.nom(), raison, episode=film.id(), accord=acc, source="tools/export.sh")
        if os.path.isdir(dossier):
            ecrire_recu(film, sans_verrou=raison, accord_h=acc)
        print(f"export sans verrou noté : « {raison} », {acc} (mesures/passages_outre.csv et {RECU}, à committer)")
        return 0
    if argv[0] == "--chaine-fixe":
        eid = (argv[1:2] or [""])[0].rstrip("/").split("/")[-1]
        admis, liste = chaine_fixe(eid, opt("--racine") or RACINE)
        if admis:
            print(f"chaîne fixe : {eid} est nommé dans config/publication.json → verrou_sortie.chaine_fixe ; il s'encode sans "
                  "reçu d'export et repasse le verrou de sortie avant de partir")
            return 0
        print(f"CHAÎNE FIXE refusée : {eid or '(sans id)'} n'est pas dans config/publication.json → verrou_sortie.chaine_fixe "
              f"({', '.join(liste) or 'liste vide'}). La chaîne fixe est en réserve (h 8/12 23:17) : y nommer un épisode demande "
              "l'accord de h. Aperçu qui ne sort pas : HORS_REEL=1 SANS_VERROU=\"raison\"")
        return 1
    if argv[0] == "--sortie":
        manque, film = verifier_sortie(argv[1].rstrip("/"), opt("--video"))
        return _imprimer(film, manque, "sortie")
    manque, film = verifier_export(argv[0].rstrip("/"), opt("--video"), opt("--son"))
    if film.controle and not re.search(r"^\s*[-*|]?\s*Procédés\s*:", film.controle, re.M | re.I):
        print("avertissement (non bloquant) : CONTROLE.md sans ligne « Procédés : … » (tools/procedes.py brief)")
    return _imprimer(film, manque, "export")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
