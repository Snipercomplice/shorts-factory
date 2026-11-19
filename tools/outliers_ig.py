#!/usr/bin/env python3
"""Récolteur des petits comptes Instagram qui percent (h 19/11 : « Oui, maintenant », après la légende du Reel
@shirley.contenu, recherche/reel_DfsIMU4oofm/analyse.md). Nos autres récolteurs (outliers.py, radar.py,
moteur_sujets.py) ne lisent que de grosses chaînes YouTube ; on publie sur Instagram. Un petit compte qui perce
prouve le SUJET : il n'a ni audience ni marque pour porter la vidéo.

  python3 tools/outliers_ig.py config/ig_comptes.txt --chrome         # MAC : lit les grilles dans Google Chrome
  python3 tools/outliers_ig.py config/ig_comptes.txt --grille g.json  # partout : grilles déjà lues (voir --js)
  python3 tools/outliers_ig.py --js                                   # imprime le code JS qui lit une grille
  options : --out recherche/outliers_ig/<date>.md (défaut), --json sujets/moteur/recolte_ig_<date>.json (défaut),
            --defile 12 (défilements au plus par grille ; arrêt quand la grille ne grandit plus), --sans-legendes (pas de lecture des légendes des outliers)

config/ig_comptes.txt : un compte par ligne (`@nom` ou `nom`), commentaire après `#`. Viser 10-15 comptes voiture
de 5 000 à 100 000 abonnés (hors de cette plage : signalé, gardé).

Lecture :
  - grille : page instagram.com/<nom>/reels/ ; chaque vignette porte le nombre de lectures (« 250 k », « 1,2 M »).
    --chrome l'ouvre dans un onglet neuf de Chrome par AppleScript (Chrome > Affichage > Options pour les
    développeurs > « Autoriser JavaScript à partir des Apple Events » doit être coché), défile, lit, ferme l'onglet.
    Lecture seule, avec la session Instagram du Chrome. Sans Mac : ouvrir la grille, lancer le code de --js
    plusieurs fois (il défile à chaque appel), coller le dernier résultat dans g.json sous {"nom": {...}}.
  - abonnés : embed public instagram.com/<nom>/embed/ (nombre exact) ;
  - date : tirée de l'identifiant du Reel (pas de requête) ;
  - légende, durée, j'aime, commentaires des outliers seulement : embed /reel/<id>/embed/captioned/ (2 s entre deux).
  Lectures de la grille ≠ video_view_count de l'embed (environ ×2,5 : 785 k contre 307 k le 14/11) : on ne compare
  que des lectures de grille entre elles.

Calcul, par compte :
  - référence = médiane des lectures des Reels de 2 à 180 jours (au moins 6 ; sinon fenêtre élargie à 365 j,
    puis compte ignoré) ;
  - sponsorisés écartés (#ad, sponsored, paid partnership, code promo… dans la légende) : vues achetées ;
  - x = lectures ÷ référence ; xa = lectures ÷ abonnés ;
  - OUTLIER = x ≥ 2 ET xa ≥ 3 (le sujet a porté au-delà du public du compte) ; un Reel de moins de 2 jours qui
    passe déjà ces seuils est listé « jeune ».
Sortie : rapport .md (outliers triés par x, puis l'état de chaque compte) et .json au format de la récolte de
moteur_sujets.py (champ « explosent ») pour passer les mêmes portes (`moteur_sujets.py classer`, après sourçage).
Usage commercial : on lit des chiffres publics pour choisir un sujet ; on ne copie ni vidéo, ni texte, ni image,
et on ne traduit ni ne revoice jamais un script (content protection d'Instagram)."""
import argparse, datetime as dt, json, os, re, statistics, subprocess, sys, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) "
      "Version/17.0 Mobile/15E148 Safari/604.1")
B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
MIN_X, MIN_XA, AGE, MIN_BASE = 2.0, 3.0, (2, 180), 6
AGE_LARGE = 365   # compte qui publie peu : fenêtre élargie si < MIN_BASE Reels sur 2-180 j
SPONSOR = re.compile(r"#ad\b|#sponsored|sponsored|paid partnership|partenariat|#pub\b|#collab|code promo|promo code|use code", re.I)
PLAGE = (5_000, 100_000)

JS = ("window.__g=window.__g||{};document.querySelectorAll('a[href*=\"/reel/\"]').forEach(a=>{"
      "window.__g[a.getAttribute('href')]=a.innerText.trim()});window.scrollBy(0,4000);JSON.stringify(window.__g)")


def comptes(path):
    out = []
    for l in open(path, encoding="utf-8"):
        l = l.split("#")[0].strip()
        if l:
            out.append(l.split()[0].lstrip("@").strip("/"))
    return out


def lectures(t):
    """« 250 k » -> 250000 ; « 1,2 M » -> 1200000 ; « 12.3K » ; « 1 234 »."""
    t = (t or "").replace(" ", " ").replace("\xa0", " ").strip().lower()
    m = re.search(r"([\d][\d .,]*)\s*(k|m|md|b)?\b", t)
    if not m:
        return None
    num, suf = m.group(1).strip(), m.group(2)
    if suf:
        n = float(num.replace(" ", "").replace(",", "."))
        return int(round(n * {"k": 1e3, "m": 1e6, "md": 1e9, "b": 1e9}[suf]))
    return int(re.sub(r"[ .,]", "", num))


def date_reel(code):
    n = 0
    for c in code:
        n = n * 64 + B64.index(c)
    return dt.datetime.fromtimestamp(((n >> 23) + 1314220021721) / 1000, dt.timezone.utc)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")


def abonnes(nom):
    try:
        m = re.search(r'edge_followed_by\\*":\{\\*"count\\*":(\d+)', get(f"https://www.instagram.com/{nom}/embed/"))
        return int(m.group(1)) if m else None
    except Exception:
        return None


def fiche(code):
    """Légende, durée, j'aime, commentaires d'un Reel par l'embed public (None si refusé)."""
    try:
        h = get(f"https://www.instagram.com/reel/{code}/embed/captioned/")
        m = re.search(r'"contextJSON":"((?:[^"\\]|\\.)*)"', h)
        sm = json.loads(json.loads('"' + m.group(1) + '"'))["gql_data"]["shortcode_media"]
        cap = (sm.get("edge_media_to_caption") or {}).get("edges") or []
        com = sm.get("edge_media_to_comment") or sm.get("edge_media_to_parent_comment") or {}
        return {"legende": cap[0]["node"]["text"] if cap else "", "duree": sm.get("video_duration"),
                "jaime": (sm.get("edge_liked_by") or {}).get("count"), "commentaires": com.get("count")}
    except Exception:
        return None


def osa(script):
    r = subprocess.run(["osascript", "-e", script], capture_output=True, text=True, timeout=120)
    if r.returncode:
        raise RuntimeError(r.stderr.strip())
    return r.stdout.strip()


def grille_chrome(nom, defile):
    q = lambda s: s.replace("\\", "\\\\").replace('"', '\\"')
    tid = osa('tell application "Google Chrome"\nif (count of windows) = 0 then make new window\n'
              f'set t to make new tab at end of tabs of front window with properties {{URL:"https://www.instagram.com/{nom}/reels/"}}\n'
              'return id of t\nend tell')
    time.sleep(8)
    res, avant, stable = "{}", -1, 0
    try:
        for _ in range(defile):
            res = osa('tell application "Google Chrome"\nrepeat with w in windows\nrepeat with t in tabs of w\n'
                      f'if (id of t as text) is "{tid}" then return execute t javascript "{q(JS)}"\n'
                      'end repeat\nend repeat\nend tell') or res
            n = len(json.loads(res or "{}"))
            stable = stable + 1 if n == avant else 0
            if stable >= 2:
                break
            avant = n
            time.sleep(3)
    finally:
        osa('tell application "Google Chrome"\nrepeat with w in windows\nrepeat with t in tabs of w\n'
            f'if (id of t as text) is "{tid}" then close t\nend repeat\nend repeat\nend tell')
    return json.loads(res or "{}")


def analyser(nom, grille, ab, maintenant):
    reels = []
    for href, txt in grille.items():
        m = re.search(r"/reel/([A-Za-z0-9_-]+)", href)
        v = lectures(txt)
        if not m or v is None:
            continue
        code = m.group(1)
        d = date_reel(code)
        reels.append({"code": code, "lectures": v, "date": d, "age_j": (maintenant - d).total_seconds() / 86400})
    fin = AGE[1]
    base = [r["lectures"] for r in reels if AGE[0] <= r["age_j"] <= fin]
    if len(base) < MIN_BASE:
        fin = AGE_LARGE
        base = [r["lectures"] for r in reels if AGE[0] <= r["age_j"] <= fin]
    etat = {"compte": nom, "abonnes": ab, "reels": len(reels), "base": len(base)}
    if fin != AGE[1]:
        etat["note"] = f"fenêtre élargie à {fin} j"
    if len(base) < MIN_BASE:
        etat["note"] = f"ignoré : {len(base)} Reels de {AGE[0]}-{fin} j (< {MIN_BASE})"
        return etat, []
    med = statistics.median(base)
    etat["mediane"] = int(med)
    if ab and not PLAGE[0] <= ab <= PLAGE[1]:
        etat["note"] = (etat.get("note", "") + " ; " if etat.get("note") else "") + f"hors plage {PLAGE[0]:,}-{PLAGE[1]:,} abonnés"
    out = []
    for r in reels:
        if r["age_j"] > fin:
            continue
        x = r["lectures"] / med
        xa = r["lectures"] / ab if ab else None
        if x >= MIN_X and (xa is None or xa >= MIN_XA):
            out.append({"chaine": nom, "x": round(x, 1), "xa": round(xa, 1) if xa else None, "vues": r["lectures"],
                        "abonnes": ab, "date": r["date"].strftime("%Y-%m-%d %H:%MZ"),
                        "jeune": r["age_j"] < AGE[0], "titre": "",
                        "url": f"https://www.instagram.com/reel/{r['code']}/"})
    etat["outliers"] = len(out)
    return etat, out


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("comptes", nargs="?")
    p.add_argument("--chrome", action="store_true")
    p.add_argument("--grille")
    p.add_argument("--js", action="store_true")
    p.add_argument("--defile", type=int, default=12)
    p.add_argument("--sans-legendes", action="store_true")
    p.add_argument("--out")
    p.add_argument("--json")
    a = p.parse_args()
    if a.js:
        print(JS); return
    if not a.comptes or not (a.chrome or a.grille):
        p.error("donner le fichier des comptes et --chrome ou --grille")
    noms = comptes(a.comptes)
    grilles = json.load(open(a.grille, encoding="utf-8")) if a.grille else {}
    maintenant = dt.datetime.now(dt.timezone.utc)
    etats, rows = [], []
    for nom in noms:
        g = grilles.get(nom) or grilles.get("@" + nom)
        if g is None and a.chrome:
            try:
                g = grille_chrome(nom, a.defile)
            except Exception as e:
                etats.append({"compte": nom, "note": f"grille illisible : {e}"}); continue
        if not g:
            etats.append({"compte": nom, "note": "pas de grille"}); continue
        etat, out = analyser(nom, g, abonnes(nom), maintenant)
        etats.append(etat); rows += out
        print(f"@{nom}: {etat.get('abonnes') or '?'} abonnés, {etat['reels']} Reels, médiane {etat.get('mediane', '-')}, "
              f"{len(out)} outlier(s) {etat.get('note', '')}", file=sys.stderr)
    rows.sort(key=lambda r: -r["x"])
    if not a.sans_legendes:
        for r in rows:
            f = fiche(r["url"].rstrip("/").split("/")[-1])
            if f:
                r.update(f)
                r["titre"] = next((l.strip() for l in f["legende"].splitlines() if l.strip()), "")[:140]
                r["sponsorise"] = bool(SPONSOR.search(f["legende"]))
            time.sleep(2)
        ecartes = [r for r in rows if r.get("sponsorise")]
        rows = [r for r in rows if not r.get("sponsorise")]
        for e in etats:
            k = sum(1 for r in ecartes if r["chaine"] == e["compte"])
            if k:
                e["outliers"] = e.get("outliers", 0) - k
                e["note"] = (e.get("note", "") + " ; " if e.get("note") else "") + f"{k} sponsorisé(s) écarté(s)"
    date = maintenant.date().isoformat()
    out_md = a.out or os.path.join(ROOT, "recherche", "outliers_ig", f"{date}.md")
    out_js = a.json or os.path.join(ROOT, "sujets", "moteur", f"recolte_ig_{date}.json")
    for f in (out_md, out_js):
        os.makedirs(os.path.dirname(os.path.abspath(f)), exist_ok=True)
    json.dump({"date": date, "source": "instagram", "seuils": {"x": MIN_X, "xa": MIN_XA, "age_j": AGE},
               "chaines": etats, "explosent": rows}, open(out_js, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = [f"# Petits comptes Instagram qui percent ({date})", "",
         f"Seuils : x = lectures ÷ médiane du compte (Reels de {AGE[0]}-{AGE[1]} j) ≥ {MIN_X:g} ET xa = lectures ÷ abonnés "
         f"≥ {MIN_XA:g}. Lectures de la grille (≈ ×2,5 les vues de l'embed). Outil : `tools/outliers_ig.py`.", "",
         "## Outliers", "", "| x | xa | Lectures | Compte | Abonnés | Date | Durée | Sujet (début de légende) |",
         "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        sujet = (r["titre"] or "?").replace("|", "/")
        L.append(f"| {r['x']} | {r['xa'] if r['xa'] is not None else '?'} | {r['vues']:,} | @{r['chaine']} | "
                 f"{r['abonnes'] or '?'} | {r['date']}{' (jeune)' if r['jeune'] else ''} | "
                 f"{round(r['duree']) if r.get('duree') else '?'} s | [{sujet}]({r['url']}) |")
    if not rows:
        L.append("| | | | aucun | | | | |")
    L += ["", "## Comptes lus", "", "| Compte | Abonnés | Reels lus | Base | Médiane | Outliers | Note |",
          "|---|---|---|---|---|---|---|"]
    for e in etats:
        L.append(f"| @{e['compte']} | {e.get('abonnes') or '?'} | {e.get('reels', '-')} | {e.get('base', '-')} | "
                 f"{e.get('mediane', '-')} | {e.get('outliers', '-')} | {e.get('note', '')} |")
    open(out_md, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"-> {out_md}\n-> {out_js}  "
          "(étape suivante : sourcer chaque sujet, puis `moteur_sujets.py classer`)")


if __name__ == "__main__":
    main()
