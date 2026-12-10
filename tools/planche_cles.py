#!/usr/bin/env python3
"""Compose `images_cles.jpg` : les trois images clés d'un film (ouverture, erreur, payoff) au-dessus de celles de deux ou
trois gagnants, pour la barre R24 de la recette V2 (`editorial/recette.md`, « Trois gagnants pour CE Reel »). Le fil qui
fabrique compose la planche ; un fil séparé la juge (`tools/verrou_regles.py --gabarit essais/<nom> images`).

  python3 tools/planche_cles.py essais/<nom> cles/1_ouverture.jpg cles/2_erreur.jpg cles/3_reponse.jpg \\
      --gagnant "la pince=/chemin/pince.mp4@0.5,14,24" --gagnant "la clé morte=/chemin/cle_morte.mp4@0.5,6,18"
  python3 tools/planche_cles.py --essai          (planche d'essai dans un dossier temporaire, sans toucher au dépôt)

Les trois images du film sont des chemins relatifs à essais/<nom>. Chaque gagnant : nom=film.mp4@t1,t2,t3 (secondes ; ffmpeg
en tire les images). Écrit essais/<nom>/images_cles.jpg (1620 px de large, une rangée par film, son nom au-dessus) et
affiche son SHA-256, à comparer à celui du gabarit du verdict. Ne juge rien."""
import argparse, hashlib, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

L, H, BANDE = 540, 960, 64


def police(taille):
    for nom in ("DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(nom, taille)
        except OSError:
            pass
    return ImageFont.load_default()


def image_du_film(film, t, sortie):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(t), "-i", film, "-frames:v", "1", sortie], check=True)
    return sortie


def composer(rangees, sortie):
    """rangees : [(titre, [chemin, chemin, chemin])]"""
    planche = Image.new("RGB", (3 * L, len(rangees) * (H + BANDE)), "#0E1621")
    d, f = ImageDraw.Draw(planche), police(34)
    for i, (titre, images) in enumerate(rangees):
        y = i * (H + BANDE)
        d.text((20, y + 12), titre, fill="#F4F1EA", font=f)
        for j, chemin in enumerate(images):
            planche.paste(Image.open(chemin).convert("RGB").resize((L, H), Image.LANCZOS), (j * L, y + BANDE))
    planche.save(sortie, quality=90)
    return hashlib.sha256(open(sortie, "rb").read()).hexdigest()


def essai():
    with tempfile.TemporaryDirectory() as tmp:
        images = []
        for k, couleur in enumerate(("#803020", "#208030", "#203080")):
            chemin = os.path.join(tmp, f"{k}.png")
            Image.new("RGB", (1080, 1920), couleur).save(chemin)
            images.append(chemin)
        sortie = os.path.join(tmp, "images_cles.jpg")
        sha = composer([("ce film : 0,8 s, 8,8 s, 21,8 s", images), ("un gagnant", images)], sortie)
        taille = Image.open(sortie).size
        attendu = (3 * L, 2 * (H + BANDE))
        ok = taille == attendu and len(sha) == 64
        print(f"planche d'essai : {taille[0]}×{taille[1]} (attendu {attendu[0]}×{attendu[1]}) : {'comme attendu' if ok else 'ÉCHEC'}")
        return 0 if ok else 1


def main():
    if "--essai" in sys.argv:
        sys.exit(essai())
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dossier")
    ap.add_argument("cles", nargs=3)
    ap.add_argument("--gagnant", action="append", default=[], help='nom=film.mp4@t1,t2,t3')
    ap.add_argument("--titre", default="ce film : ouverture, erreur, réponse")
    a = ap.parse_args()
    if not 2 <= len(a.gagnant) <= 3:
        sys.exit("il faut deux ou trois gagnants (--gagnant nom=film.mp4@t1,t2,t3)")
    rangees = [(a.titre, [os.path.join(a.dossier, c) for c in a.cles])]
    with tempfile.TemporaryDirectory() as tmp:
        for n, g in enumerate(a.gagnant):
            nom, reste = g.split("=", 1)
            film, temps = reste.rsplit("@", 1)
            ts = temps.split(",")
            if len(ts) != 3 or not os.path.exists(film):
                sys.exit(f"gagnant illisible : {g}")
            rangees.append((f"gagnant : {nom} ({', '.join(ts)} s)", [image_du_film(film, t, os.path.join(tmp, f"g{n}_{k}.png")) for k, t in enumerate(ts)]))
        sortie = os.path.join(a.dossier, "images_cles.jpg")
        sha = composer(rangees, sortie)
    print(f"{sortie}\nSHA-256 : {sha}")


if __name__ == "__main__":
    main()
