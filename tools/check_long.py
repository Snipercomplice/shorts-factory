#!/usr/bin/env python3
"""Contrôle du texte d'une vidéo longue (chaîne FR) avant la voix : appelé par `check_script.py --long`.
  python3 tools/check_script.py --long episodes_fr/<id>      (ou directement : python3 tools/check_long.py episodes_fr/<id>)

Lit `script.json` (format long, voir tools/long_lib.py), `sources.md` si présent, `timeline.json` si la voix existe
(sinon minutage estimé à 2,6 mots/s). Code de sortie 1 s'il y a une ALERTE. Contrôles de la carte
docs/chaine_fr/checkpoints_qualite_2026-11-01.md :
  2.1  ouverture : aucun « bonjour / aujourd'hui / dans cette vidéo » avant 30 s ; conséquence finie avant 15 s,
       promesse avant 30 s ;
  2.2  boucle : ouverte avant 90 s, rappel entre 35 et 65 % de la durée, fermée dans le dernier chapitre ;
  2.3  6-8 chapitres de 230-470 mots ; question dans les 3 premières phrases ou dans le pont qui les précède (sauf chapitre 1, l'ouverture à froid) ;
       une révélation déclarée ; pont « mais / alors / sauf que / pourtant » en fin de chapitre ; ponts interdits
       (« et puis », « ensuite », « passons à ») ;
  2.4  ≤ 2 nombres par chapitre (hors `nombres_libres` justifiés) ; un nombre sourcé est suivi d'une traduction
       (« soit », « autrement dit », « c'est… ») dans sa phrase ou la suivante (ATTENTION) ;
  2.5  relances : une à 3 min ± 30 s, une à 6 min ± 30 s, jamais plus de 3 min entre deux ;
  2.6  phrases de 5 à 30 mots (au-delà de 25 : ATTENTION), adresse unique (tu ou vous), aucun chiffre écrit en chiffres,
       au plus une question toutes les 45 s (ATTENTION) ; aucune question par inversion (« s'use-t-il », « faut-il »,
       « peut-on ») : forme écrite, et la voix de synthèse la lit mal (2/11/2026, h entend « suce-t-il » pour
       « s'use-t-il ») ; à l'oral : « est-ce que… » ou l'ordre normal avec l'intonation (« il faut attendre combien ? ») ;
  2.7  fin : ligne_cle dans le dernier chapitre, dernière phrase ≤ 15 mots, aucun « pour conclure », « abonne-toi »… ;
       exception (h, 2/11/2026) : les phrases {accueil} (≤ 2, après la promesse, avant 60 s) et {outro} (≤ 2, tout à
       la fin, juste après la ligne clé) disent bonjour et invitent à s'abonner ; elles sont hors 2.1, 2.6 adresse, 2.7, 2.14 ;
  2.8  chaque chapitre a son `image_mecanisme` et son `decor` (décors tous différents, 5.3) ;
  2.9  ≥ 3 éléments d'`originalite` ;
  2.10 durée 840-960 s (15 min ± 1), ou `duree_cible` du script ;
  2.13 deux colonnes voix / image : chaque segment `|` a son image ; ≤ 5 mots par image avant 30 s et dans les
       relances, ≤ 12 ailleurs (`"="` = l'image d'avant continue, ses mots s'ajoutent) ;
  2.14 BLOQUANT : aucune première personne du narrateur hors citation « … », aucune formule de persona
       (« je suis », « en tant que », « mon expérience », « je te conseille ») ; tout conseil (il faut, évite, installe,
       fais vérifier, ne jamais…) nomme une autorité dans la même phrase (ARS, Santé publique France, ADEME, fabricant…) ;
       ATTENTION si une même autorité est dite plus de 3 fois dans un chapitre (effet « brochure », 15/11).
  2.15 le spectateur agit (recherche du 19/11, docs/chaine_fr/percer_longue_fr_2026-11-19.md §3) : au moins 3 phrases où
       la voix lui demande de faire, chercher ou deviner quelque chose (« regarde autour de toi », « compte… », « devine… »,
       « pose ta main… ») et jamais plus de 5 min sans (ATTENTION) ;
  2.16 format liste (`"structure": "liste"` dans script.json) : le 1er élément promis par le titre (`ouverture.premier_element`)
       commence avant 35 s (les « Chaque X expliqué » qui percent entrent dans l'élément 1 dès la 1re seconde ; ép. 2 v1 :
       vers 1:25) ; chaque chapitre après le 1er dit où on en est dans ses 2 premières phrases (numéro, rang, « la moitié »,
       « le dernier ») (ATTENTION).
Le contrôle des sources (1.3, 5.6) est dans tools/lint_sources.py."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import long_lib as L
import nombres_fr as N

OUVERTURE_INTERDITS = ["bonjour", "salut", "bienvenue", "aujourd'hui", "aujourd’hui", "dans cette vidéo", "cette vidéo"]
PONTS_INTERDITS = ["et puis", "ensuite", "passons à", "passons maintenant", "dans le prochain chapitre", "voyons maintenant",
                   "maintenant, voyons", "maintenant voyons", "deuxième partie", "troisième partie"]
FIN_INTERDITS = ["pour conclure", "en conclusion", "on arrive à la fin", "pour finir", "abonne", "abonnez", "like",
                 "pouce bleu", "la cloche", "c'est tout pour", "merci d'avoir regardé"]
PONT_RE = re.compile(r"\b(mais|alors|sauf qu|pourtant|seulement|or,|du coup|résultat)", re.I)
TRAD_RE = re.compile(r"\b(soit|autrement dit|c'est|c’est|ça fait|ça représente|l'équivalent|comme si|à peu près|presque|"
                     r"une personne sur|un sur|une sur|chaque jour|par jour|par an|tous les)\b", re.I)
PERSONA = ["je suis", "en tant que", "mon expérience", "je te conseille", "je vous conseille", "je recommande",
           "crois-moi", "croyez-moi", "fais-moi confiance", "faites-moi confiance", "à mon avis", "selon moi", "moi, je"]
JE_RE = re.compile(r"(?<![\w’'])(je|j'|j’|moi|mon|ma|mes|me|m'|m’)(?![\w])", re.I)
CONSEIL_RE = re.compile(r"\b(il faut|faut|pense à|pensez à|n'oublie|n’oublie|évite|évitez|installe|installez|aère|aérez|"
                        r"appelle|appelez|sors|sortez|coupe|coupez|quitte|quittez|fais vérifier|faites vérifier|"
                        r"fais entretenir|faites entretenir|fais ramoner|faites ramoner|vérifie|vérifiez|"
                        r"conseill\w*|recommand\w*|ne (?:jamais|pas) (?:utiliser|chauffer|brancher|laisser|dormir|boucher)|"
                        r"n'utilise|n’utilise|ne bouche|ne laisse|tu dois|vous devez)\b", re.I)
AUTORITES = ["ARS", "agence régionale de santé", "Santé publique France", "SpF", "ADEME", "ministère", "gouvernement",
             "pompiers", "SAMU", "centre antipoison", "centres antipoison", "fabricant", "fabricants", "notice", "INRS",
             "Anses", "ANSES", "INC", "Institut national de la consommation", "arrêté", "la loi", "la norme", "OMS",
             "Haute Autorité de santé", "HAS", "CNIL", "DGCCRF", "Enedis", "GRDF", "Qualigaz"]
TU_RE = re.compile(r"(?<![\w])(tu|toi|ton|ta|tes|te|t'|t’)(?![\w])", re.I)
AGIT_RE = re.compile(r"(?:^|[,:;.!?]\s*|\bet\s|\balors\s)(regarde|regardez|compte|comptez|devine|devinez|imagine|imaginez|essaie|essayez|lève|levez|pose|posez|"
                     r"touche|touchez|ouvre|ouvrez|écoute|écoutez|réponds|répondez|choisis|choisissez|parie|pariez|note|notez|"
                     r"jette un œil|jette un oeil|va voir|allez voir|fais le test|faites le test|fais un petit test|"
                     r"mets ta main|mettez votre main|cherche|cherchez|retourne|retournez)\b", re.I)
REPERE_RE = re.compile(r"\b(numéro|n°|premier|première|deuxième|troisième|quatrième|cinquième|sixième|septième|huitième|"
                       r"dernier|dernière|moitié|classement|rang|podium|suivant|on passe|encore \w+ (?:appareils|objets|étapes)|"
                       r"plus que \w+)\b", re.I)
VOUS_RE = re.compile(r"(?<![\w])(vous|votre|vos)(?![\w])", re.I)


class R:
    def __init__(self):
        self.alerts, self.warns = [], []

    def __call__(self, level, num, msg):
        line = f"  {level:<9} {num:<5} {msg}" if level else f"  {'':<9} {num:<5} {msg}"
        print(line)
        (self.alerts if level == "ALERTE" else self.warns if level == "ATTENTION" else []).append(msg)


# verbe-pronom inversé : « s'use-t-il », « faut-il », « peut-on », « sait-elle », « dois-je » (pas « peut-être », « là-bas »)
INVERSION_RE = re.compile(r"\b[\w'’]+(?:-t)?-(?:il|elle|on|ils|elles|je|tu|nous|vous)\b(?!-)", re.I)


def hors_citations(text):
    return re.sub(r"«[^»]*»|\"[^\"]*\"|“[^”]*”", " ", text)


def main(ep_dir):
    s = L.load(ep_dir)
    ph = L.phrases(s)
    keys = {p["key"]: p for p in ph}
    tm, est = L.timing(ep_dir, s)
    total = max(e for _, e in tm.values())
    say = R()
    print(f"\n{s.get('id', os.path.basename(os.path.abspath(ep_dir)))} : texte long ({len(s['chapitres'])} chapitres, "
          f"{sum(len(L.words(p['dit'])) for p in ph)} mots, {L.mmss(total)}{(', minutage ESTIMÉ à ' + str(s.get('debit_cible', L.DEBIT)).replace('.', ',') + ' mots/s') if est else ''})")

    def ref(name, k):
        if not k:
            say("ALERTE", "", f"« {name} » non renseigné dans script.json")
            return None
        if k not in keys:
            say("ALERTE", "", f"« {name} » renvoie à une phrase inconnue : {k}")
            return None
        return keys[k]

    # ---- 2.1 ouverture
    o = s.get("ouverture", {})
    for p in ph:
        if tm[p["key"]][0] < 30 and not p.get("rituel"):
            low = p["dit"].lower()
            for w in OUVERTURE_INTERDITS:
                if re.search(r"(?<![\w])" + re.escape(w) + r"(?![\w])", low):
                    say("ALERTE", "2.1", f"« {w} » dans les 30 premières secondes ({p['key']})")
    c = ref("ouverture.consequence", o.get("consequence"))
    if c and tm[c["key"]][1] > 15:
        say("ALERTE", "2.1", f"conséquence finie à {tm[c['key']][1]:.1f} s (au plus 15 s)")
    pr = ref("ouverture.promesse", o.get("promesse"))
    if pr and tm[pr["key"]][1] > 30:
        say("ALERTE", "2.1", f"promesse finie à {tm[pr['key']][1]:.1f} s (au plus 30 s)")
    if c and pr and tm[c["key"]][1] <= 15 and tm[pr["key"]][1] <= 30:
        say("", "2.1", f"conséquence à {tm[c['key']][1]:.1f} s, promesse à {tm[pr['key']][1]:.1f} s")

    # ---- 2.2 boucle
    b = s.get("boucle", {})
    if not b.get("question"):
        say("ALERTE", "2.2", "boucle.question absente (la question dont la réponse arrive au dernier chapitre)")
    bo, br, bf = ref("boucle.ouverte", b.get("ouverte")), ref("boucle.rappel", b.get("rappel")), ref("boucle.fermee", b.get("fermee"))
    if bo and tm[bo["key"]][1] > 90:
        say("ALERTE", "2.2", f"boucle ouverte à {tm[bo['key']][1]:.0f} s (au plus 90 s)")
    if br and not (0.35 <= tm[br["key"]][0] / total <= 0.65):
        say("ALERTE", "2.2", f"rappel de la boucle à {100 * tm[br['key']][0] / total:.0f} % de la durée (35-65 %)")
    if bf and bf["ci"] != len(s["chapitres"]) - 1:
        say("ALERTE", "2.2", f"boucle fermée au chapitre {bf['chapitre']}, pas dans le dernier")

    # ---- 2.3 chapitres
    nch = len(s["chapitres"])
    if not 6 <= nch <= 8:
        say("ALERTE", "2.3", f"{nch} chapitres (6 à 8)")
    decors = {}
    for ci, ch in enumerate(s["chapitres"]):
        cp = [p for p in ph if p["chapitre"] == ch["id"]]
        n = sum(len(L.words(p["dit"])) for p in cp)
        if not 230 <= n <= 470:
            say("ALERTE", "2.3", f"{ch['id']} : {n} mots (230 à 470, soit 1 min 30 à 3 min)")
        if not ch.get("titre"):
            say("ALERTE", "2.3", f"{ch['id']} : pas de titre (la question du chapitre, aussi carton et horodatage)")
        # la question peut être posée par le pont qui ferme le chapitre d'avant (14/11, docs/chaine_fr/retention.md :
        # la reposer en tête de chapitre est une redite qui coûte ~4 s)
        prev = [p for p in ph if ci > 0 and p["chapitre"] == s["chapitres"][ci - 1]["id"]]
        pont_q = bool(prev) and prev[-1]["dit"].rstrip().endswith("?")
        if ci > 0 and not pont_q and not any(p["dit"].rstrip().endswith("?") for p in cp[:3]):
            say("ALERTE", "2.3", f"{ch['id']} : pas de question dans les 3 premières phrases ni dans le pont d'avant")
        rv = ch.get("revelation")
        if not rv or rv not in keys or keys[rv]["chapitre"] != ch["id"]:
            say("ALERTE", "2.3", f"{ch['id']} : « revelation » absente ou hors du chapitre")
        if ci < nch - 1 and cp and not PONT_RE.search(cp[-1]["dit"]):
            say("ALERTE", "2.3", f"{ch['id']} : la dernière phrase ne fait pas pont (« mais », « alors », « sauf que »…) : {cp[-1]['dit'][:60]}")
        # 2.8 / 5.3
        if not ch.get("image_mecanisme"):
            say("ALERTE", "2.8", f"{ch['id']} : « image_mecanisme » absente (ce qu'on verra du mécanisme)")
        d = (ch.get("decor") or "").strip().lower()
        if not d:
            say("ALERTE", "5.3", f"{ch['id']} : « decor » absent (un décor différent par chapitre)")
        elif d in decors:
            say("ALERTE", "5.3", f"{ch['id']} : même décor que {decors[d]} (« {d} »)")
        else:
            decors[d] = ch["id"]
    for p in ph:
        low = p["dit"].lower()
        for w in PONTS_INTERDITS:
            if re.search(r"(?<![\w])" + re.escape(w) + r"(?![\w])", low):
                say("ALERTE", "2.3", f"pont interdit « {w} » ({p['key']})")

    # ---- 2.4 nombres
    libres = {k.lower() for k in s.get("nombres_libres", {})}
    for ch in s["chapitres"]:
        cp = [p for p in ph if p["chapitre"] == ch["id"]]
        found = []
        for i, p in enumerate(cp):
            for nb in N.trouver(p["dit"]):
                if nb["texte"].lower() in libres:
                    continue
                found.append(nb["texte"])
                nxt = cp[i + 1]["dit"] if i + 1 < len(cp) else ""
                if not (TRAD_RE.search(p["dit"][nb["fin"]:]) or TRAD_RE.search(nxt)):
                    say("ATTENTION", "2.4", f"{p['key']} : « {nb['texte']} » sans traduction pour le spectateur (soit…, c'est…) dans la phrase ou la suivante")
        if len(found) > 2:
            say("ALERTE", "2.4", f"{ch['id']} : {len(found)} nombres ({', '.join(found)}) ; au plus 2 (ou les déclarer dans nombres_libres avec la raison)")

    # ---- 2.5 relances
    rel = sorted(tm[k][0] for k in s.get("relances", []) if k in keys)
    for k in s.get("relances", []):
        if k not in keys:
            say("ALERTE", "2.5", f"relance inconnue : {k}")
    for cible in (180, 360):
        if total > cible + 60 and not any(abs(t - cible) <= 30 for t in rel):
            say("ALERTE", "2.5", f"aucune relance à {L.mmss(cible)} ± 30 s (relances à {', '.join(L.mmss(t) for t in rel) or 'aucune'})")
    pts = [30.0] + rel + [total]
    gaps = [(a, b2) for a, b2 in zip(pts, pts[1:]) if b2 - a > 180]
    for a, b2 in gaps:
        say("ALERTE", "2.5", f"{(b2 - a) / 60:.1f} min sans relance entre {L.mmss(a)} et {L.mmss(b2)} (au plus 3 min)")

    # ---- 2.6 oralité
    adr = s.get("adresse")
    if adr not in ("tu", "vous"):
        say("ALERTE", "2.6", "« adresse » doit valoir « tu » ou « vous »")
    qtimes = []
    for p in ph:
        txt = hors_citations(p["dit"])
        for sent in re.split(r"(?<=[.!?…])\s+", p["dit"]):
            n = len(L.words(sent))
            if n and n < 5:
                say("ALERTE", "2.6", f"{p['key']} : phrase de {n} mots (au moins 5) : « {sent} »")
            elif n > 30:
                say("ALERTE", "2.6", f"{p['key']} : phrase de {n} mots (au plus 30 ; viser 5-25)")
            elif n > 25:
                say("ATTENTION", "2.6", f"{p['key']} : phrase de {n} mots (viser 5-25)")
        inv = INVERSION_RE.search(txt)
        if inv:
            say("ALERTE", "2.6", f"{p['key']} : question par inversion « {inv.group(0)} » (écrit, mal lu par la voix) : « est-ce que… » ou ordre normal")
        if re.search(r"\d|%", p["dit"]):
            say("ALERTE", "2.6", f"{p['key']} : chiffres ou % en chiffres dans le texte dit (les écrire en lettres) : {p['dit'][:60]}")
        if adr == "tu" and VOUS_RE.search(txt) and not p.get("rituel"):
            say("ALERTE", "2.6", f"{p['key']} : « vous » alors que l'adresse est « tu »")
        if adr == "vous" and TU_RE.search(txt) and not p.get("rituel"):
            say("ALERTE", "2.6", f"{p['key']} : « tu » alors que l'adresse est « vous »")
        if p["dit"].rstrip().endswith("?"):
            qtimes.append((tm[p["key"]][0], p["key"]))
    for (t1, k1), (t2, k2) in zip(qtimes, qtimes[1:]):
        if t2 - t1 < 45:
            say("ATTENTION", "2.6", f"deux questions à {t2 - t1:.0f} s d'écart ({k1}, {k2}) : au plus une toutes les 45 s")

    # ---- accueil / outro (décision de h, 2/11/2026)
    acc = [p for p in ph if p.get("rituel") == "accueil"]
    outro = [p for p in ph if p.get("rituel") == "outro"]
    if len(acc) > 2 or len(outro) > 2:
        say("ALERTE", "2.7", f"{len(acc)} phrase(s) d'accueil et {len(outro)} d'outro (2 au plus chacune)")
    pr_ = s.get("ouverture", {}).get("promesse")
    for p in acc:
        if tm[p["key"]][0] > 60 or (pr_ in tm and tm[p["key"]][0] < tm[pr_][0]):
            say("ALERTE", "2.1", f"{p['key']} : l'accueil vient juste après la promesse, avant 60 s (l'accroche reste en premier)")
    if outro and [p["key"] for p in ph[-len(outro):]] != [p["key"] for p in outro]:
        say("ALERTE", "2.7", "les phrases d'outro doivent être les dernières du texte")
    corps = [p for p in ph if p.get("rituel") != "outro"]

    # ---- 2.7 fin
    last = corps[-1]
    lk = ref("ligne_cle", s.get("ligne_cle"))
    if lk and lk["ci"] != nch - 1:
        say("ALERTE", "2.7", "la ligne « à retenir » n'est pas dans le dernier chapitre")
    if len(L.words(last["dit"])) > 15:
        say("ALERTE", "2.7", f"dernière phrase de {len(L.words(last['dit']))} mots (au plus 15) : arrêt net")
    for p in ph:
        if p.get("rituel"):
            continue
        low = p["dit"].lower()
        for w in FIN_INTERDITS:
            if re.search(r"(?<![\w])" + re.escape(w), low):
                say("ALERTE", "2.7", f"« {w} » ({p['key']}) : ne jamais annoncer la fin ni demander l'abonnement à la voix")

    # ---- 2.9 originalité
    orig = [x for x in s.get("originalite", []) if str(x).strip()]
    if len(orig) < 3:
        say("ALERTE", "2.9", f"{len(orig)} élément(s) d'originalité (au moins 3 : exemple daté et sourcé FR/BE, calcul pour le spectateur, position tranchée)")

    # ---- 2.10 durée
    lo, hi = s.get("duree_cible", [840, 960])
    if not lo <= total <= hi:
        say("ALERTE", "2.10", f"durée {L.mmss(total)} ({total:.0f} s) hors de {lo}-{hi} s{' (estimée à 2,6 mots/s)' if est else ''}")
    else:
        say("", "2.10", f"durée {L.mmss(total)} dans {lo}-{hi} s")

    # ---- 2.13 deux colonnes voix / image
    relk = set(s.get("relances", []))
    acc = 0
    for p in ph:
        imgs = p.get("images") or []
        if len(imgs) != len(p["segments"]):
            say("ALERTE", "2.13", f"{p['key']} : {len(p['segments'])} segment(s) de voix pour {len(imgs)} image(s) (une image par segment `|`)")
            acc = 0
            continue
        lim = 5 if (tm[p["key"]][0] < 30 or p["key"] in relk) else 12
        for seg, img in zip(p["segments"], imgs):
            n = len(L.words(seg))
            acc = acc + n if str(img).strip() == "=" else n
            if acc > lim:
                say("ALERTE", "2.13", f"{p['key']} : {acc} mots sur la même image (au plus {lim}{' : ouverture ou relance' if lim == 5 else ''}) : « {seg[:50]} »")
                acc = 0

    # ---- 2.14 persona (bloquant)
    auts = AUTORITES + list(s.get("autorites", []))
    aut_re = re.compile(r"(?<![\w])(" + "|".join(re.escape(a) for a in sorted(auts, key=len, reverse=True)) + r")(?![\w])", re.I)
    n_conseils = 0
    for p in ph:
        txt = hors_citations(p["dit"])
        low = txt.lower()
        for w in PERSONA:
            if w in low:
                say("ALERTE", "2.14", f"{p['key']} : formule de persona « {w} » (le narrateur ne se présente jamais comme une personne ni un expert)")
        m = JE_RE.search(txt)
        if m:
            say("ALERTE", "2.14", f"{p['key']} : première personne « {m.group(0)} » hors citation (le narrateur dit « on »)")
        is_adv = p.get("conseil")
        if is_adv is None:
            is_adv = bool(CONSEIL_RE.search(txt))
        if is_adv:
            n_conseils += 1
            if not aut_re.search(p["dit"]):
                say("ALERTE", "2.14", f"{p['key']} : conseil sans autorité nommée dans la phrase (« l'ARS conseille… ») : {p['dit'][:70]}"
                    + ("" if p.get("conseil") else "  [détecté ; si ce n'est pas un conseil, mettre \"conseil\": false]"))
    say("", "2.14", f"{n_conseils} conseil(s) repéré(s), chacun doit nommer son autorité")
    # 2.14 bis (15/11, ép. 2) : une seule autorité répétée dans chaque phrase sonne « brochure » (juges 3/3 : « l'ADEME »
    # ≈ 35 fois en 15 min). Annoncer la source une fois, ne pas attribuer les faits, varier (« l'agence », « le guide »).
    for ch in s["chapitres"]:
        cnt = {}
        for p in (q for q in ph if q["key"].startswith(ch["id"] + "p")):
            for m in aut_re.finditer(hors_citations(p["dit"])):
                cnt[m.group(1).lower()] = cnt.get(m.group(1).lower(), 0) + 1
        for a, k in cnt.items():
            if k > 3:
                say("ATTENTION", "2.14", f"{ch['id']} : « {a} » dit {k} fois (au plus 3 par chapitre) : la source une fois, puis « l'agence », « le guide »…")

    # ---- 2.15 le spectateur agit
    agit = [p for p in ph if AGIT_RE.search(hors_citations(p["dit"])) and not p.get("rituel")]
    if len(agit) < 3:
        say("ALERTE", "2.15", f"{len(agit)} moment(s) où le spectateur agit (au moins 3 : « regarde autour de toi… », « devine… »)")
    else:
        say("", "2.15", f"{len(agit)} moments où le spectateur agit ({', '.join(p['key'] for p in agit[:6])}…)")
    bornes = [0] + sorted(tm[p["key"]][0] for p in agit) + [total]
    trou = max(b - a for a, b in zip(bornes, bornes[1:]))
    if trou > 300:
        say("ATTENTION", "2.15", f"{trou / 60:.1f} min sans que le spectateur ait rien à faire (au plus 5)")
    # ---- 2.16 format liste
    if s.get("structure") == "liste":
        pe = ref("ouverture.premier_element", o.get("premier_element"))
        if pe and tm[pe["key"]][0] > 35:
            say("ALERTE", "2.16", f"1er élément de la liste à {tm[pe['key']][0]:.0f} s (au plus 35 s) : entrer dans le sujet du titre tout de suite")
        elif pe:
            say("", "2.16", f"1er élément à {tm[pe['key']][0]:.0f} s")
        for ch in s["chapitres"][1:]:
            deux = [q for q in ph if q["key"].startswith(ch["id"] + "p")][:2]
            if deux and not any(REPERE_RE.search(q["dit"]) for q in deux):
                say("ATTENTION", "2.16", f"{ch['id']} : aucun repère « où on en est » dans les 2 premières phrases (numéro, rang, moitié…)")

    n = len(say.alerts)
    print(f"{n} ALERTE, {len(say.warns)} ATTENTION" + (" : bon pour la relecture de h (2.12)" if not n else ""))
    return 1 if n else 0


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--long"]
    if not a:
        sys.exit(__doc__)
    sys.exit(main(a[0]))
