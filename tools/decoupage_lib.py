#!/usr/bin/env python3
"""Bibliothèque commune de la chaîne fixe flat2d (pas un outil à lancer) : lecture du schéma, grammaire des heures
(« hook:slam-0.15 »), résolution des heures sur words.json/timeline.json comme le fait studio/build.mjs, et
chargement d'un épisode. Utilisée par tools/make_episode.py, tools/lint_episode.py, tools/planche.sh (via planche.py)
et tools/qa_video.py. Mode d'emploi du format : studio/flat2d/SCENES.md ; schéma : studio/flat2d/schema.json."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA_PATH = os.path.join(ROOT, "studio", "flat2d", "schema.json")


def load_schema():
    return json.load(open(SCHEMA_PATH, encoding="utf-8"))


def load_json(ep, name, required=True):
    p = os.path.join(ep, name)
    if not os.path.exists(p):
        if required:
            raise SystemExit(f"{name} manquant dans {ep}")
        return None
    return json.load(open(p, encoding="utf-8"))


def load_episode_dir(ep):
    """script, timeline, words, decoupage (ou None), episode (ou None)."""
    return dict(script=load_json(ep, "script.json"), timeline=load_json(ep, "timeline.json"),
                words=load_json(ep, "words.json"), decoupage=load_json(ep, "decoupage.json", False),
                episode=load_json(ep, "episode.json", False))


# ---------------------------------------------------------------- grammaire des heures
_SCHEMA = load_schema()
TIME_KEYS = re.compile(_SCHEMA["time_keys"])
TIME_RE = re.compile(_SCHEMA["time_grammar"])


def parse_time(s):
    """« hook:slam-0.15 » → {"word": "slam", "line": "hook", "offset": -0.15} ; « hook$ » → {"line": "hook", "end": True} ;
    « 2.5 » → 2.5. Nombres rendus tels quels. Lève ValueError si la chaîne ne suit pas la grammaire."""
    if isinstance(s, (int, float)):
        return s
    if not isinstance(s, str):
        raise ValueError(f"heure illisible : {s!r}")
    m = TIME_RE.match(s.strip())
    if not m:
        raise ValueError(f"heure illisible : « {s} » (attendu : secondes, ligne, ligne$, ligne:mot, ligne:mot#n, ±décalage)")
    if m.group("num") is not None:
        return float(m.group("num"))
    ref = {"line": m.group("line")}
    if m.group("word"):
        ref = {"word": m.group("word"), "line": m.group("line")}
        if m.group("nth"):
            ref["nth"] = int(m.group("nth"))
    if m.group("end"):
        ref["end"] = True
    if m.group("off"):
        ref["offset"] = float(m.group("off"))
    return ref


def convert_times(v, key=""):
    """Parcourt un objet du découpage et traduit les chaînes d'heure sous les clés d'heure (at, out, from, *_at),
    y compris dans les listes (lift_at), les paires (gaps_at, hide) et les images clés ({at, v})."""
    if isinstance(v, dict):
        out = {}
        for k, x in v.items():
            if k == "hide" and isinstance(x, list):   # [[at, out]…] ou [{at, out}…]
                x = [{"at": p[0], "out": p[1]} if isinstance(p, list) else p for p in x]
            out[k] = convert_times(x, k)
        return out
    if isinstance(v, list):
        return [convert_times(x, key) for x in v]
    if isinstance(v, str) and TIME_KEYS.match(key):
        return parse_time(v)
    return v


# ---------------------------------------------------------------- résolution (copie de build.mjs)
def norm(x):
    return re.sub(r"[^a-zàâäéèêëîïôöùûüç0-9]", "", x.lower())


class Resolver:
    def __init__(self, words, timeline):
        self.words = words
        self.lines = {l["key"]: l for l in timeline["lines"]}
        self.total = timeline["total"]

    def absolute(self, ref, where="?"):
        if isinstance(ref, (int, float)):
            return float(ref)
        if not isinstance(ref, dict):
            raise ValueError(f"{where} : heure illisible {ref!r}")
        if ref.get("word") is not None:
            pre = norm(ref["word"])
            c = [w for w in self.words if (ref.get("line") is None or w["key"] == ref["line"]) and norm(w["w"]).startswith(pre)]
            n = ref.get("nth", 0)
            if n >= len(c):
                raise ValueError(f"{where} : mot introuvable « {ref['word']} »" + (f" dans « {ref['line']} »" if ref.get("line") else ""))
            w = c[n]
            t = w["end"] if ref.get("end") else w["start"]
        elif ref.get("line") is not None:
            l = self.lines.get(ref["line"])
            if not l:
                raise ValueError(f"{where} : phrase introuvable « {ref['line']} »")
            t = l["end"] if ref.get("end") else l["start"]
        else:
            raise ValueError(f"{where} : heure illisible {ref!r}")
        return round(t + ref.get("offset", 0), 3)

    def resolve(self, v, where="", key=""):
        """Même règle que build.mjs pour le fond (base 0) : toute valeur sous une clé d'heure devient absolue."""
        if isinstance(v, list):
            return [self.resolve(x, f"{where}[{i}]", key) for i, x in enumerate(v)]
        if isinstance(v, dict):
            if TIME_KEYS.match(key):
                return self.absolute(v, where)
            return {k: self.resolve(x, f"{where}.{k}", k) for k, x in v.items()}
        return v


def time_events(obj, key="", acc=None):
    """Toutes les heures (déjà résolues, en secondes) présentes sous les clés d'heure d'un objet : sert au contrôle
    « au moins un changement visuel toutes les 4 s »."""
    if acc is None:
        acc = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if TIME_KEYS.match(k):
                _collect(v, acc)
            else:
                time_events(v, k, acc)
    elif isinstance(obj, list):
        for x in obj:
            time_events(x, key, acc)
    return acc


def _collect(v, acc):
    if isinstance(v, (int, float)):
        acc.append(float(v))
    elif isinstance(v, list):
        for x in v:
            _collect(x, acc)
    elif isinstance(v, dict):   # images clés sous une clé d'heure ? (rare) : on garde leurs « at »
        time_events(v, "", acc)


def caption_groups(words, max_chars=18, group=3):
    """Mêmes groupes que runtime/elements/captions.js."""
    groups, cur = [], []
    for w in words:
        if cur and len(" ".join(x["w"] for x in cur + [w])) > max_chars:
            groups.append(cur); cur = []
        cur.append(w)
        last = w["w"][-1:]
        if len(cur) >= group or last in ".?!" or (last in ",:" and len(cur) >= 2):
            groups.append(cur); cur = []
    if cur:
        groups.append(cur)
    return groups
