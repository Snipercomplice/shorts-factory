#!/usr/bin/env python3
"""Montage de médias réels (photos et vidéos existantes) : un découpage JSON → un MP4 muet, 1080×1920 par défaut.

L'outil ne fabrique aucune image : il cadre (caméra virtuelle : cadre de départ → cadre d'arrivée, zoom, roulis,
dérive lente), raccorde (coupe, fondu enchaîné, fondu au noir), étalonne (blanc de référence pris sur les pétales,
exposition, contraste, saturation, température, virage ombres / hautes lumières), simule une mise au point (flou
animé), ajoute vignette, grain et textes. Chaque source doit figurer dans bibliotheque/medias.csv avec un statut
« retenu… » : pas de droits contrôlés, pas de rendu.

Usage :
  python3 tools/montage.py decoupage.json sortie.mp4               # rendu complet (muet)
  python3 tools/montage.py decoupage.json --planche planche.jpg    # deux images par plan (début, fin), pour contrôle
  python3 tools/montage.py decoupage.json --image 7.5 image.png    # l'image à t = 7,5 s
  python3 tools/montage.py decoupage.json sortie.mp4 --echelle 0.5 # brouillon rapide en demi-définition
  python3 tools/montage.py decoupage.json --manifeste sources.md   # tableau plan → source → licence → auteur
  options : --debut S --fin S (ne rendre qu'un passage), --crf N (15 par défaut),
            --sans-controle (brouillon de travail : ne vérifie pas l'index des médias)

Format du découpage : docs/montage_medias_reels.md. Dépendances : numpy, opencv-python-headless (Apache 2.0), Pillow, ffmpeg.
"""
import argparse, csv, json, math, os, re, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageFilter

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT_VIDEO = ('.mp4', '.mov', '.webm', '.mkv', '.m4v', '.ogv')
POLICES = {
    'serif': '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',
    'serif-italique': '/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf',
    'sans': '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
}
EMOJI = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
RE_EMOJI = re.compile('([\U0001F000-\U0001FAFF☀-➿️‍]+)')


def lisse(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


COURBES = {'lineaire': (lambda u: u, 1.0), 'lisse': (lisse, 0.0), 'entree': (lambda u: u * u, 2.0), 'sortie': (lambda u: 1 - (1 - u) ** 2, 0.0)}


def anime(v, t):
    """Nombre fixe, ou clés [[t, v], ...] en secondes depuis le début du plan (passage lissé d'une clé à l'autre)."""
    if isinstance(v, (int, float)):
        return float(v)
    if not v:
        return 0.0
    if t <= v[0][0]:
        return float(v[0][1])
    for (t0, a), (t1, b) in zip(v, v[1:]):
        if t <= t1:
            return a + (b - a) * lisse((t - t0) / max(1e-9, t1 - t0))
    return float(v[-1][1])


def cadre_a(plan, tr, k=0):
    """Cadre [cx, cy, h, rot] à tr secondes du début du plan. cx, cy : centre visé, en fraction de la source ;
    h : part de la hauteur de la source couverte par l'image (1 = toute la hauteur) ; rot : roulis en degrés.
    Le mouvement se prolonge au-delà de la fin du plan (nécessaire pendant un fondu)."""
    c = plan.get('cadre') or {'de': [0.5, 0.5, 1.0, 0.0]}
    dur = plan['fin'] - plan['debut']
    if 'cles' in c:  # [[t, cx, cy, h, rot], ...] en secondes depuis le début du plan
        ks = c['cles']
        if tr <= ks[0][0]:
            cx, cy, h, rot = (list(ks[0][1:]) + [0.0])[:4]
        elif tr >= ks[-1][0]:
            cx, cy, h, rot = (list(ks[-1][1:]) + [0.0])[:4]
        else:
            for a, b in zip(ks, ks[1:]):
                if tr <= b[0]:
                    w = lisse((tr - a[0]) / max(1e-9, b[0] - a[0]))
                    A = (list(a[1:]) + [0.0])[:4]
                    B = (list(b[1:]) + [0.0])[:4]
                    cx, cy, rot = A[0] + (B[0] - A[0]) * w, A[1] + (B[1] - A[1]) * w, A[3] + (B[3] - A[3]) * w
                    h = A[2] * (B[2] / A[2]) ** w
                    break
    else:
        de = (list(c['de']) + [0.0])[:4]
        a = (list(c.get('a', c['de'])) + [0.0])[:4]
        f, pente = COURBES[c.get('courbe', 'lineaire')]
        u = tr / max(1e-9, dur)
        w = f(u) if u <= 1 else 1 + (u - 1) * pente
        cx, cy, rot = de[0] + (a[0] - de[0]) * w, de[1] + (a[1] - de[1]) * w, de[3] + (a[3] - de[3]) * w
        h = de[2] * (a[2] / de[2]) ** w  # zoom géométrique : vitesse perçue constante
    d = plan.get('derive', 0.0)  # dérive lente de caméra tenue, en fraction du champ
    if d:
        p = 1.7 * k
        cx += d * h * (math.sin(2 * math.pi * (0.11 * tr + 0.13 + p)) + 0.5 * math.sin(2 * math.pi * (0.23 * tr + 0.41 + p)))
        cy += d * h * (math.sin(2 * math.pi * (0.09 * tr + 0.57 + p)) + 0.5 * math.sin(2 * math.pi * (0.19 * tr + 0.29 + p)))
        rot += d * 45 * math.sin(2 * math.pi * (0.07 * tr + 0.77 + p))
    return cx, cy, h, rot


def matrice(cx, cy, h, rot, ws, hs, W, H, sx=1.0, sy=1.0):
    """Matrice sortie → source (pour cv2.warpAffine avec WARP_INVERSE_MAP), source éventuellement réduite de (sx, sy)."""
    r = h * hs / H  # pixels de source par pixel de sortie
    co, si = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    a, b, c, d = r * co, -r * si, r * si, r * co
    ox, oy = 0.5 - W / 2, 0.5 - H / 2
    tx = cx * ws + a * ox + b * oy
    ty = cy * hs + c * ox + d * oy
    return np.array([[sx * a, sx * b, sx * tx - 0.5], [sy * c, sy * d, sy * ty - 0.5]], np.float64), r


def hors_champ(cx, cy, h, rot, ws, hs, W, H):
    """Vrai si un coin de l'image sort de la source (il serait rempli par effet miroir)."""
    M, _ = matrice(cx, cy, h, rot, ws, hs, W, H)
    for x, y in ((0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)):
        u = M[0, 0] * x + M[0, 1] * y + M[0, 2]
        v = M[1, 0] * x + M[1, 1] * y + M[1, 2]
        if u < -1 or v < -1 or u > ws or v > hs:
            return True
    return False


class Photo:
    """Photo chargée une fois, avec une pyramide de réductions (pas de 1/√2) pour zoomer sans scintillement."""

    def __init__(self, f, miroir=False):
        im = ImageOps.exif_transpose(Image.open(f)).convert('RGB')
        a = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)
        if miroir:
            a = cv2.flip(a, 1)
        self.hs, self.ws = a.shape[:2]
        self.niv = [a]
        s = 1.0
        while min(self.ws, self.hs) * s / math.sqrt(2) >= 480:
            s /= math.sqrt(2)
            self.niv.append(cv2.resize(a, (max(1, round(self.ws * s)), max(1, round(self.hs * s))), interpolation=cv2.INTER_AREA))

    def _niveau(self, k, cx, cy, h, rot, W, H):
        n = self.niv[k]
        M, r = matrice(cx, cy, h, rot, self.ws, self.hs, W, H, n.shape[1] / self.ws, n.shape[0] / self.hs)
        interp = cv2.INTER_LANCZOS4 if (k == 0 and r < 1) else cv2.INTER_CUBIC
        return cv2.warpAffine(n, M, (W, H), flags=interp | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT_101)

    def image(self, tr, cadre, W, H):
        cx, cy, h, rot = cadre
        r = h * self.hs / H
        if r <= 1 or len(self.niv) == 1:
            return self._niveau(0, cx, cy, h, rot, W, H).astype(np.float32) / 255
        kf = min(2 * math.log2(r), len(self.niv) - 1)
        k = int(kf)
        f = kf - k
        a = self._niveau(k, cx, cy, h, rot, W, H).astype(np.float32)
        if f > 0.02 and k + 1 < len(self.niv):
            a = a * (1 - f) + self._niveau(k + 1, cx, cy, h, rot, W, H).astype(np.float32) * f
        return a / 255

    def ferme(self):
        self.niv = []


class Video:
    """Vidéo lue en continu par ffmpeg (une image par image de sortie), ralentie ou accélérée, sans rien garder en mémoire."""

    def __init__(self, f, ips, depart=0.0, vitesse=1.0, interp='proche', miroir=False, filtres=''):
        self.f, self.ips, self.depart, self.vitesse, self.interp, self.miroir = f, ips, depart, vitesse, interp, miroir
        png = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(depart), '-i', f, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'],
                             capture_output=True, check=True).stdout
        im = cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR)
        self.hs, self.ws = im.shape[:2]
        self.p = None
        self.j = -1
        self.derniere = im
        self.echelle = 1.0
        self.lw, self.lh = self.ws, self.hs
        self.filtres = filtres

    def _filtres(self):
        v = [self.filtres] if self.filtres else []  # filtres ffmpeg libres avant tout (ex. deshake, hqdn3d)
        v.append('setpts=(PTS-STARTPTS)/%.6f' % self.vitesse)
        if self.interp == 'mouvement':
            v.append('minterpolate=fps=%s:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1' % self.ips)
        elif self.interp == 'melange':
            v.append('framerate=fps=%s' % self.ips)
        else:
            v.append('fps=%s' % self.ips)
        if self.echelle < 0.999:
            v.append('scale=%d:%d:flags=area' % (self.lw, self.lh))
        if self.miroir:
            v.append('hflip')
        return ','.join(v)

    def prepare(self, r_min):
        """r_min : plus petit rapport source/sortie du plan ; au-delà de 1, ffmpeg réduit d'abord (moyenne de surface)."""
        self.echelle = min(1.0, 1.0 / r_min) if r_min > 1.05 else 1.0
        self.lw, self.lh = max(2, round(self.ws * self.echelle)), max(2, round(self.hs * self.echelle))

    def _ouvre(self, tr):
        self.ferme()
        self.j0 = round(tr * self.ips)
        ss = self.depart + self.j0 / self.ips * self.vitesse
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', '%.4f' % ss, '-i', self.f, '-vf', self._filtres(), '-an',
                                   '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
        self.j = self.j0 - 1

    def brute(self, tr):
        j = round(tr * self.ips)
        if self.p is None or j < self.j:
            self._ouvre(tr)
        n = self.lw * self.lh * 3
        while self.j < j:
            b = self.p.stdout.read(n)
            if len(b) < n:  # fin de la source : on garde la dernière image
                break
            self.derniere = np.frombuffer(b, np.uint8).reshape(self.lh, self.lw, 3)
            self.j += 1
        return self.derniere

    def image(self, tr, cadre, W, H):
        cx, cy, h, rot = cadre
        im = self.brute(tr)
        M, r = matrice(cx, cy, h, rot, self.ws, self.hs, W, H, im.shape[1] / self.ws, im.shape[0] / self.hs)
        interp = cv2.INTER_LANCZOS4 if r * self.echelle < 1 else cv2.INTER_CUBIC
        return cv2.warpAffine(im, M, (W, H), flags=interp | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT_101).astype(np.float32) / 255

    def ferme(self):
        if self.p is not None:
            self.p.kill()  # d'abord l'arrêt, puis le tuyau : ffmpeg n'écrit pas dans un tuyau fermé
            self.p.stdout.close()
            self.p.wait()
            self.p = None


def luminance(x):
    return x[..., 0] * 0.114 + x[..., 1] * 0.587 + x[..., 2] * 0.299


def mesure_blanc(img, b):
    """Gains B, V, R qui ramènent les pixels les plus clairs (les pétales) vers un blanc cible, et leur luminance vers
    une valeur cible : la référence commune qui fait tenir ensemble des images d'origines différentes."""
    H, W = img.shape[:2]
    x0, y0, x1, y1 = b.get('zone', [0, 0, 1, 1])
    z = img[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)].reshape(-1, 3)
    lum = luminance(z)
    ok = z.max(1) < 0.985  # on ignore les pixels brûlés
    if ok.sum() < 200:
        ok = np.ones(len(z), bool)
    seuil = np.percentile(lum[ok], b.get('centile', 97))
    m = z[ok & (lum >= seuil)].mean(0)
    cible = np.array(b.get('cible', [1.0, 0.985, 0.955])[::-1], np.float32)  # donné en R, V, B
    g = (cible / cible.mean()) / (m / m.mean())
    g = 1 + b.get('force', 0.7) * (g - 1)
    if 'lum' in b:
        l = float(luminance((m * g)[None])[0])
        g = g * (1 + b.get('force_lum', 1.0) * (b['lum'] / max(1e-4, l) - 1))
    return g.astype(np.float32)


def etalonne(x, e, gains=None):
    """Étalonnage d'un plan (image BGR flottante 0–1)."""
    if gains is not None:
        x = x * gains
    ex = e.get('exposition', 0.0)  # en diaphragmes
    if ex:
        x = x * (2 ** (ex / 2.2))
    te, ti = e.get('temperature', 0.0), e.get('teinte', 0.0)  # + = plus chaud ; + = plus magenta
    if te or ti:
        x = x * np.array([1 - 0.25 * te, 1 - 0.15 * ti, 1 + 0.25 * te], np.float32)
    co = e.get('contraste', 1.0)
    if co != 1.0:
        pv = e.get('pivot', 0.40)
        x = (x - pv) * co + pv
    no = e.get('noirs', 0.0)  # + = noirs relevés (voile), − = noirs enfoncés
    if no:
        x = x + no * (1 - x) if no > 0 else (x + no) / (1 + no)
    x = np.clip(x, 0, None)
    ga = e.get('gamma', 1.0)
    if ga != 1.0:
        x = x ** (1 / ga)
    sa, ve = e.get('saturation', 1.0), e.get('verts', 1.0)
    if sa != 1.0 or ve != 1.0:
        lum = luminance(x)[..., None]
        s = sa
        if ve != 1.0:  # saturation propre aux verts (feuillage), sans toucher aux blancs
            b, g, r = x[..., 0], x[..., 1], x[..., 2]
            vert = np.clip((g - np.maximum(b, r)) / np.maximum(g, 1e-3) * 4, 0, 1)[..., None]
            s = sa * (1 + (ve - 1) * vert)
        x = lum + (x - lum) * s
    # épaule douce : les hautes lumières s'arrondissent au lieu d'écrêter
    x = np.ascontiguousarray(x, np.float32)
    m = x > 0.8
    x[m] = 0.8 + 0.2 * np.tanh((x[m] - 0.8) / 0.2)
    return x


def look_commun(x, lk, vign, grain, j):
    if lk.get('contraste', 1.0) != 1.0:
        x = (x - 0.4) * lk['contraste'] + 0.4
    if lk.get('saturation', 1.0) != 1.0:
        lum = luminance(x)[..., None]
        x = lum + (x - lum) * lk['saturation']
    f = lk.get('force', 0.0)
    if f:
        w = np.clip(luminance(x), 0, 1)
        w = (w * w * (3 - 2 * w))[..., None]
        om = np.array(lk.get('ombres', [1, 1, 1])[::-1], np.float32)
        ha = np.array(lk.get('hautes', [1, 1, 1])[::-1], np.float32)
        x = x * (1 + f * (om * (1 - w) + ha * w - 1))
    if vign is not None:
        x = x * vign
    if grain:
        g = np.random.default_rng(1000 + j).standard_normal(x.shape[:2]).astype(np.float32)
        g = cv2.GaussianBlur(g, (0, 0), 0.7)
        x = x + (g * grain * 1.6)[..., None] * (1.15 - 0.6 * np.clip(luminance(x), 0, 1))[..., None]
    return x


def calque_texte(tx, W, H):
    """Texte centré rendu une fois (RGBA flottant) ; les émojis sont pris dans Noto Color Emoji."""
    taille = max(8, round(tx.get('taille', 44) * H / 1920))
    police = ImageFont.truetype(POLICES.get(tx.get('police', 'serif-italique'), tx.get('police', '')), taille)
    inter = tx.get('interlettrage', 0) * H / 1920
    lignes = tx['texte'].split('\n')
    calque = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(calque)
    coul = tuple(tx.get('couleur', [244, 241, 234]))
    y = tx.get('y', 0.8) * H - len(lignes) * taille * 1.3 / 2
    emo = ImageFont.truetype(EMOJI, 109) if os.path.exists(EMOJI) else None
    for ligne in lignes:
        segs = [s for s in RE_EMOJI.split(ligne) if s]
        larg = []
        for s in segs:
            if RE_EMOJI.fullmatch(s):
                larg.append(taille * 1.12 * len(s.replace('️', '').replace('‍', '')))
            else:
                larg.append(sum(police.getlength(ch) + inter for ch in s))
        x = (W - sum(larg)) / 2 + tx.get('x', 0) * W
        for s, l in zip(segs, larg):
            if RE_EMOJI.fullmatch(s) and emo:
                e = Image.new('RGBA', (int(emo.getlength(s)) + 20, 140), (0, 0, 0, 0))
                ImageDraw.Draw(e).text((0, 0), s, font=emo, embedded_color=True)
                bb = e.getbbox()
                if bb:
                    e = e.crop(bb)
                    hh = round(taille * 1.02)
                    e = e.resize((max(1, round(e.width * hh / e.height)), hh), Image.LANCZOS)
                    calque.alpha_composite(e, (round(x + taille * 0.06), round(y + taille * 0.14)))
            else:
                xx = x
                for ch in s:
                    d.text((xx, y), ch, font=police, fill=coul + (255,))
                    xx += police.getlength(ch) + inter
            x += l
        y += taille * 1.3
    a = np.asarray(calque).astype(np.float32) / 255
    out = np.concatenate([a[..., 2::-1], a[..., 3:]], 2)  # BGR + alpha
    om = tx.get('ombre', 0.35)
    if om:  # ombre douce pour rester lisible sur une image claire
        al = np.asarray(calque.getchannel('A').filter(ImageFilter.GaussianBlur(taille * 0.18))).astype(np.float32) / 255
        out = np.concatenate([out, (al * om)[..., None]], 2)
    return out


def controle_index(dec, sans):
    """Chaque source doit être dans bibliotheque/medias.csv avec un statut « retenu… »."""
    idx = {}
    f = os.path.join(RACINE, 'bibliotheque', 'medias.csv')
    if os.path.exists(f):
        for r in csv.DictReader(open(f, encoding='utf-8')):
            idx[r['url'].strip()] = r
    fautes, lignes = [], []
    utiles = {p['source'] for p in dec['plans']}
    for cle in sorted(utiles):
        s = dec['sources'][cle]
        r = idx.get((s.get('page') or '').strip())
        if r is None:
            fautes.append('%s : page absente de bibliotheque/medias.csv (%s)' % (cle, s.get('page')))
            lignes.append((cle, s.get('page', ''), s.get('licence', '?'), s.get('auteur', ''), 'NON INDEXÉ'))
            continue
        st = r['statut'].strip().lower()
        if not st.startswith('retenu'):
            fautes.append('%s : statut « %s » dans l\'index (attendu : retenu)' % (cle, r['statut']))
        credit = r['credit_obligatoire'].strip().lower().startswith('oui')
        if credit and not dec.get('credits_acceptes'):
            fautes.append('%s : licence %s avec crédit obligatoire, et « credits_acceptes » n\'est pas vrai dans le découpage' % (cle, r['licence']))
        lignes.append((cle, r['url'], r['licence'], r['credit_obligatoire'], r['statut']))
    if fautes and not sans:
        print('MONTAGE REFUSÉ : droits non contrôlés\n  ' + '\n  '.join(fautes), file=sys.stderr)
        sys.exit(1)
    for x in fautes:
        print('ATTENTION (brouillon) : ' + x, file=sys.stderr)
    return lignes


class Montage:
    def __init__(self, dec, echelle=1.0):
        self.dec = dec
        fm = dec.get('format', {})
        self.W = int(round(fm.get('l', 1080) * echelle / 2) * 2)
        self.H = int(round(fm.get('h', 1920) * echelle / 2) * 2)
        self.ips = fm.get('ips', 30)
        self.plans = sorted(dec['plans'], key=lambda p: p['debut'])
        self.duree = dec.get('duree', max(p['fin'] for p in self.plans))
        self.src = {}
        self.gains = {}
        self.textes = [(t, calque_texte(t, self.W, self.H)) for t in dec.get('textes', [])]
        lk = dec.get('look', {})
        self.look = lk
        v = lk.get('vignette', 0.0)
        if v:
            yy, xx = np.mgrid[0:self.H, 0:self.W].astype(np.float32)
            rr = np.sqrt(((xx - self.W / 2) / (self.W / 2)) ** 2 + ((yy - self.H / 2) / (self.H / 2)) ** 2) / math.sqrt(2)
            w = np.clip((rr - 0.25) / 0.75, 0, 1)
            self.vign = (1 - v * w * w * (3 - 2 * w))[..., None].astype(np.float32)
        else:
            self.vign = None
        # prolongation de chaque plan pendant le fondu d'entrée du suivant
        for i, p in enumerate(self.plans):
            nx = self.plans[i + 1] if i + 1 < len(self.plans) else None
            e = (nx or {}).get('entree', {})
            p['_ext'] = e.get('duree', 0.0) if nx and e.get('type') in ('fondu', 'fondu_noir') else 0.0
            p['_k'] = i

    def source(self, p):
        k = p['_k']
        if k not in self.src:
            s = self.dec['sources'][p['source']]
            f = s['fichier'] if os.path.isabs(s['fichier']) else os.path.join(RACINE, s['fichier'])
            if f.lower().endswith(EXT_VIDEO):
                v = p.get('video', {})
                o = Video(f, self.ips, v.get('depart', 0.0), v.get('vitesse', 1.0), v.get('interp', 'proche'), p.get('miroir', False), v.get('filtres', ''))
                dur = p['fin'] - p['debut'] + p['_ext']
                o.prepare(min(cadre_a(p, u * dur, k)[2] for u in np.linspace(0, 1, 9)) * o.hs / self.H)
            else:
                o = Photo(f, p.get('miroir', False))
            dur = p['fin'] - p['debut']
            for u in np.linspace(0, 1, 9):
                if hors_champ(*cadre_a(p, u * dur, k), o.ws, o.hs, self.W, self.H):
                    print('ATTENTION : plan %d (%s) : le cadre sort de la source vers %.1f s' % (k + 1, p['source'], p['debut'] + u * dur), file=sys.stderr)
                    break
            self.src[k] = o
        return self.src[k]

    def image_plan(self, p, t):
        k = p['_k']
        tr = t - p['debut']
        o = self.source(p)
        e = p.get('etalonnage', {})
        if k not in self.gains:
            g = None
            if 'blanc' in e:  # mesuré une fois, au milieu du plan : pas de pompage
                tm = (p['fin'] - p['debut']) / 2
                if isinstance(o, Video):
                    v = p.get('video', {})
                    ref = Video(o.f, self.ips, v.get('depart', 0.0) + tm * v.get('vitesse', 1.0), 1.0, 'proche', p.get('miroir', False), v.get('filtres', ''))
                    ref.prepare(1.0)
                    g = mesure_blanc(ref.image(0, cadre_a(p, tm, k), self.W, self.H), e['blanc'])
                    ref.ferme()
                else:
                    g = mesure_blanc(o.image(tm, cadre_a(p, tm, k), self.W, self.H), e['blanc'])
            self.gains[k] = g
        x = o.image(tr, cadre_a(p, tr, k), self.W, self.H)
        e2 = dict(e)
        for cle in ('exposition', 'saturation', 'contraste', 'temperature'):
            if isinstance(e.get(cle), list):
                e2[cle] = anime(e[cle], tr)
        x = etalonne(x, e2, self.gains[k])
        fl = anime(p.get('flou', 0), tr) * self.H / 1920
        if fl > 0.15:
            x = cv2.GaussianBlur(x, (0, 0), fl)
        return x

    def image(self, t, j=0):
        actifs = [p for p in self.plans if p['debut'] <= t + 1e-6 < p['fin'] + p['_ext']]
        for k in [k for k in self.src if all(q['_k'] != k for q in actifs) and self.plans[k]['fin'] + self.plans[k]['_ext'] <= t]:
            self.src.pop(k).ferme()  # libère les sources passées
        if not actifs:
            x = np.zeros((self.H, self.W, 3), np.float32)
        else:
            x = self.image_plan(actifs[0], t)
            for p in actifs[1:]:
                e = p.get('entree', {})
                d = max(1e-6, e.get('duree', 0.0))
                u = min(1.0, (t - p['debut']) / d)
                y = self.image_plan(p, t)
                if e.get('type') == 'fondu_noir':
                    x = x * (1 - lisse(u * 2)) + y * lisse(u * 2 - 1)
                else:
                    a = lisse(u)
                    x = x * (1 - a) + y * a
        x = look_commun(x, self.look, self.vign, self.look.get('grain', 0.0), j)
        ou, fe = self.dec.get('ouverture', 0.0), self.dec.get('fermeture', 0.0)
        if ou and t < ou:
            x = x * lisse(t / ou)
        if fe and t > self.duree - fe:
            x = x * lisse((self.duree - t) / fe)
        for tx, c in self.textes:
            if tx['debut'] <= t < tx['fin']:
                fo = tx.get('fondu', 0.5)
                a = lisse((t - tx['debut']) / max(1e-6, fo)) * lisse((tx['fin'] - t) / max(1e-6, tx.get('fondu_sortie', fo)))
                if c.shape[2] == 5:
                    x = x * (1 - c[..., 4:5] * a)
                x = x * (1 - c[..., 3:4] * a) + c[..., :3] * c[..., 3:4] * a
        return (np.clip(x, 0, 1) * 255 + 0.5).astype(np.uint8)

    def ferme(self):
        for o in self.src.values():
            o.ferme()
        self.src = {}


def etiquette(im, txt):
    p = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
    d = ImageDraw.Draw(p)
    f = ImageFont.truetype(POLICES['sans'], 15)
    d.rectangle([0, 0, p.width, 22], fill=(0, 0, 0))
    d.text((4, 2), txt, font=f, fill=(255, 255, 255))
    return cv2.cvtColor(np.asarray(p), cv2.COLOR_RGB2BGR)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('decoupage')
    ap.add_argument('sortie', nargs='?')
    ap.add_argument('--planche')
    ap.add_argument('--image', nargs=2, metavar=('T', 'FICHIER'))
    ap.add_argument('--manifeste')
    ap.add_argument('--echelle', type=float, default=1.0)
    ap.add_argument('--debut', type=float, default=0.0)
    ap.add_argument('--fin', type=float)
    ap.add_argument('--crf', type=int, default=15)
    ap.add_argument('--sans-controle', action='store_true')
    a = ap.parse_args()
    dec = json.load(open(a.decoupage, encoding='utf-8'))
    lignes = controle_index(dec, a.sans_controle)
    print('Sources (clé, page, licence, crédit, statut) :')
    for l in lignes:
        print('  ' + ' | '.join(str(x) for x in l))
    if a.manifeste:
        with open(a.manifeste, 'w', encoding='utf-8') as f:
            f.write('| Plan | Temps | Source | Auteur | Licence | Crédit obligatoire | Page |\n|---|---|---|---|---|---|---|\n')
            par = {l[0]: l for l in lignes}
            for i, p in enumerate(sorted(dec['plans'], key=lambda p: p['debut'])):
                s = dec['sources'][p['source']]
                l = par[p['source']]
                f.write('| %d | %.1f–%.1f s | %s | %s | %s | %s | %s |\n' % (i + 1, p['debut'], p['fin'], p['source'], s.get('auteur', ''), l[2], l[3], l[1]))
    if a.planche:
        m = Montage(dec, 0.25)
        vues = []
        for i, p in enumerate(m.plans):
            d = p['fin'] - p['debut']
            for u in (0.08, 0.92):
                t = p['debut'] + u * d
                vues.append(etiquette(m.image(t), '%d %s %.1fs' % (i + 1, p['source'][:14], t)))
            m.ferme()
        col = min(8, len(vues))
        while len(vues) % col:
            vues.append(np.zeros_like(vues[0]))
        cv2.imwrite(a.planche, np.vstack([np.hstack(vues[k:k + col]) for k in range(0, len(vues), col)]), [cv2.IMWRITE_JPEG_QUALITY, 90])
        print('planche :', a.planche)
    if a.image:
        m = Montage(dec, a.echelle)
        cv2.imwrite(a.image[1], m.image(float(a.image[0]), int(float(a.image[0]) * m.ips)))
        m.ferme()
        print('image :', a.image[1])
    if a.sortie:
        m = Montage(dec, a.echelle)
        fin = a.fin if a.fin is not None else m.duree
        j0, j1 = int(round(a.debut * m.ips)), int(round(fin * m.ips))
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (m.W, m.H), '-r', str(m.ips), '-i', '-',
                                '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int', '-c:v', 'libx264', '-preset', 'slow',
                                '-crf', str(a.crf), '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
                                '-movflags', '+faststart', a.sortie], stdin=subprocess.PIPE)
        for j in range(j0, j1):
            enc.stdin.write(m.image(j / m.ips, j).tobytes())
            if (j - j0) % (m.ips * 2) == 0:
                print('  %.1f / %.1f s' % (j / m.ips, fin), flush=True)
        enc.stdin.close()
        enc.wait()
        m.ferme()
        print('vidéo :', a.sortie)


if __name__ == '__main__':
    main()
